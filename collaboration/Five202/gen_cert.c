/*
 * gen_cert.c — Exact certificate generator & complete self-verifier for NextRise.complete202
 *
 * Proves: ∀ odd x < 2^202, RunBridge.count 5 x > 225 → x ∈ NextRise.exceptions202 (4 entries).
 *
 * Parameters (T = 3, G = 4 shift normalization — optimal K2' - N' = 21 balance):
 *   N = 202, B = 225 (K = 226), T = 3 (G = 4, 3^3 = 27 <= 4 * 2^3 => dN = 2)
 *   N' = 204, K' = 223, K2' = 225, P = 428 (= N' + K2' - 1)
 *   s3_min = 12 (unshifted via Cap 2 206 214, zero exceptions) => s3_min' = 9
 *   s4_min = 18 (unshifted via Cap 1 four_blocks_lt_208, pure arithmetic) => s4_min' = 15
 *   w = 31 (r = 194), 4 guard bits => w4 = 35 (r4 = 190), chunk span = 27 (62 - 35)
 *   5 Bloom filters on L keys: M = 2^26 bits (8 MB each, bmask = 67108863, fill ~0.27 => 1.37 probes/step)
 *   T_R: Lookup.Data indexed by buckR(k) (21-bit, drop = 2 => 524288 slots),
 *        225-bit entries, plus INDEPENDENT presR hash hR(k) into [0, 2^23) (1 MB).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#include <assert.h>
#include <sys/stat.h>

#define N_BITS     202
#define B_CAP      225
#define K_TARGET   226
#define T_SHIFT    3
#define G_STRIDE   4
#define NP_BITS    204
#define KP_BITS    223
#define K2P_BITS   225
#define P_PREC     428
#define CAP2_BITS  206
#define CAP2_BOUND 214
#define S3_MIN     9      /* 12 - 3 */
#define S4_MIN     15     /* 18 - 3 */
#define N_I        51     /* ceil((204 - 1) / 4) = 51: s1 = 1 + 4*i in {1,5,...,201} */

#define W_BITS     31
#define R_SHIFT    194
#define W4_BITS    35
#define R4_SHIFT   190
#define SPAN62     27     /* 62 - 35 */

#define BMASK      67108863ULL     /* 2^26 - 1 */
#define BBYTES     (1U << 23)      /* 8 MB per Bloom filter */
#define RMASK      8388607ULL      /* 2^23 - 1 */
#define RBYTES     (1U << 20)      /* 1 MB presR */
#define TR_NBUCK   (1U << 21)      /* 2,097,152 buckets (256 KB tr_present) */
#define TR_DROP    2
#define TR_NSLOT   (TR_NBUCK >> TR_DROP) /* 524,288 slots (2.5 MB tr_offsets) */

/* Slice counts for parallel Lean kernel builds (tunable without touching Bridge.lean!) */
#define NS1        16
#define SUB1       8
#define NS2        32
#define SUB2       16
#define NS3        16
#define SUB3       8

typedef unsigned __int128 u128;

/* ===== Exact 512-bit unsigned arithmetic (8 limbs, covers P = 428 = 6*64 + 44) ===== */
typedef struct { uint64_t w[8]; } u512;

static inline u512 u512_zero(void) { u512 a = {{0}}; return a; }
static inline u512 u512_from(uint64_t v) { u512 a = {{v,0,0,0,0,0,0,0}}; return a; }
static inline void u512_maskP(u512 *a) {
    /* P = 428 = 6 * 64 + 44 */
    a->w[6] &= (1ULL << 44) - 1;
    a->w[7] = 0;
}
static inline u512 u512_addP(u512 a, u512 b) {
    u512 r; u128 c = 0;
    for (int i = 0; i < 7; i++) { c += (u128)a.w[i] + b.w[i]; r.w[i] = (uint64_t)c; c >>= 64; }
    r.w[7] = 0; u512_maskP(&r); return r;
}
static inline u512 u512_subP(u512 a, u512 b) {
    u512 r; uint64_t brw = 0;
    for (int i = 0; i < 7; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi; brw = brw1 + brw2;
    }
    r.w[7] = 0; u512_maskP(&r); return r;
}
static inline u512 u512_shlP(u512 a, int s) {
    u512 r = u512_zero();
    if (s >= P_PREC) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 6; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u512_maskP(&r); return r;
}
static inline u512 u512_shr(u512 a, int s) {
    u512 r = u512_zero();
    if (s >= 512) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 0; i + ws < 8; i++) {
        uint64_t v = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 8) v |= a.w[i + ws + 1] << (64 - bs);
        r.w[i] = v;
    }
    return r;
}
static inline u512 u512_mul3P(u512 a) { return u512_addP(a, u512_shlP(a, 1)); }
static inline u512 u512_mulP(u512 a, u512 b) {
    u512 r = u512_zero();
    for (int i = 0; i < 7; i++) {
        if (!a.w[i]) continue;
        u128 c = 0;
        for (int j = 0; i + j < 7; j++) {
            c += (u128)a.w[i] * b.w[j] + r.w[i + j];
            r.w[i + j] = (uint64_t)c; c >>= 64;
        }
    }
    u512_maskP(&r); return r;
}

/* ===== Exact 256-bit unsigned arithmetic (4 limbs, covers K2' = 225 = 3*64 + 33) ===== */
typedef struct { uint64_t w[4]; } u256;

static inline u256 u256_zero(void) { u256 a = {{0,0,0,0}}; return a; }
static inline u256 u256_from(uint64_t v) { u256 a = {{v,0,0,0}}; return a; }
static inline void u256_maskK2(u256 *a) { a->w[3] &= (1ULL << 33) - 1; }
static inline void u256_mask_bits(u256 *a, int bits) {
    if (bits >= 256) return;
    int ws = bits >> 6, bs = bits & 63;
    if (bs) a->w[ws] &= (1ULL << bs) - 1; else a->w[ws] = 0;
    for (int i = ws + 1; i < 4; i++) a->w[i] = 0;
}
static inline u256 u256_from_u512_K2(u512 a) {
    u256 r = {{a.w[0], a.w[1], a.w[2], a.w[3]}};
    u256_maskK2(&r); return r;
}
static inline u256 u256_from_u512_bits(u512 a, int bits) {
    u256 r = {{a.w[0], a.w[1], a.w[2], a.w[3]}};
    u256_mask_bits(&r, bits); return r;
}
static inline bool u256_eq(u256 a, u256 b) {
    return a.w[0]==b.w[0] && a.w[1]==b.w[1] && a.w[2]==b.w[2] && a.w[3]==b.w[3];
}
static inline int u256_cmp(u256 a, u256 b) {
    for (int i = 3; i >= 0; i--) {
        if (a.w[i] != b.w[i]) return (a.w[i] < b.w[i]) ? -1 : 1;
    }
    return 0;
}
static inline bool u256_lt_pow2(u256 a, int bits) {
    if (bits >= 256) return true;
    int ws = bits >> 6, bs = bits & 63;
    for (int i = ws + 1; i < 4; i++) if (a.w[i]) return false;
    if (bs == 0) return a.w[ws] == 0;
    return (a.w[ws] >> bs) == 0;
}
static inline u256 addK2(u256 a, u256 b) {
    u256 r; u128 c = 0;
    for (int i = 0; i < 4; i++) { c += (u128)a.w[i] + b.w[i]; r.w[i] = (uint64_t)c; c >>= 64; }
    u256_maskK2(&r); return r;
}
static inline u256 subK2(u256 a, u256 b) {
    u256 r; uint64_t brw = 0;
    for (int i = 0; i < 4; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi; brw = brw1 + brw2;
    }
    u256_maskK2(&r); return r;
}
static inline u256 shlK2(u256 a, int s) {
    u256 r = u256_zero();
    if (s >= K2P_BITS) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 3; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u256_maskK2(&r); return r;
}
static inline u256 shl_bits(u256 a, int s, int bits) {
    u256 r = u256_zero();
    if (s >= bits) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 3; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u256_mask_bits(&r, bits); return r;
}
static inline u256 add_bits(u256 a, u256 b, int bits) {
    u256 r; u128 c = 0;
    for (int i = 0; i < 4; i++) { c += (u128)a.w[i] + b.w[i]; r.w[i] = (uint64_t)c; c >>= 64; }
    u256_mask_bits(&r, bits); return r;
}
static inline u256 sub_bits(u256 a, u256 b, int bits) {
    u256 r; uint64_t brw = 0;
    for (int i = 0; i < 4; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi; brw = brw1 + brw2;
    }
    u256_mask_bits(&r, bits); return r;
}
static inline u256 pow2_u256(int b) {
    u256 r = u256_zero();
    if (b < 256) r.w[b >> 6] = 1ULL << (b & 63);
    return r;
}
/* top31(a) = a >> 194  (194 = 3*64 + 2) */
static inline uint64_t top31(u256 a) { return a.w[3] >> 2; }
/* top35(a) = a >> 190  (190 = 2*64 + 62) */
static inline uint64_t top35(u256 a) { return (a.w[2] >> 62) | ((a.w[3] & 0x1ffffffffULL) << 2); }
/* word62(a, sh) = (a >> sh) & (2^62 - 1), for 0 <= sh <= 190 */
static inline uint64_t word62(u256 a, int sh) {
    int ws = sh >> 6, bs = sh & 63;
    uint64_t v = a.w[ws] >> bs;
    if (bs && ws + 1 < 4) v |= a.w[ws + 1] << (64 - bs);
    return v & ((1ULL << 62) - 1);
}
static inline u256 maskR194(u256 a) {
    a.w[3] &= 3ULL; /* 194 = 3*64 + 2 */
    return a;
}

/* ===== 5 Bloom hashes + INDEPENDENT hR and buckR (62-bit unboxed: k < 2^31, mult < 2^31!) ===== */
static inline uint32_t h1(uint64_t k)    { return (uint32_t)(((k * 1327217885ULL) >> 6)  & BMASK); }
static inline uint32_t h2(uint64_t k)    { return (uint32_t)(((k * 1123411259ULL) >> 7)  & BMASK); }
static inline uint32_t h3(uint64_t k)    { return (uint32_t)(((k * 1633244959ULL) >> 8)  & BMASK); }
static inline uint32_t h4(uint64_t k)    { return (uint32_t)(((k * 1668265263ULL) >> 5)  & BMASK); }
static inline uint32_t h5(uint64_t k)    { return (uint32_t)(((k * 1374761393ULL) >> 9)  & BMASK); }
static inline uint32_t hR(uint64_t k)    { return (uint32_t)(((k * 1123411259ULL) >> 10) & RMASK); }
static inline uint32_t buckR(uint64_t k) { return (uint32_t)(((k * 1327217885ULL) >> 12) & (TR_NBUCK - 1)); }

static uint8_t b1[BBYTES], b2[BBYTES], b3[BBYTES], b4[BBYTES], b5[BBYTES];
static uint8_t presR[RBYTES];
static uint8_t tr_present[TR_NBUCK / 8];

static inline void setbit(uint8_t *arr, uint32_t i) { arr[i >> 3] |= (uint8_t)(1u << (i & 7)); }
static inline bool getbit(const uint8_t *arr, uint32_t i) { return (arr[i >> 3] >> (i & 7)) & 1u; }
static inline bool bloom_active(uint64_t k) {
    return getbit(b1, h1(k)) && getbit(b2, h2(k)) && getbit(b3, h3(k)) &&
           getbit(b4, h4(k)) && getbit(b5, h5(k));
}

static u512 uP[KP_BITS];
static u256 uR[KP_BITS];

static void compute_inverses(void) {
    u512 inv3 = u512_from(1), two = u512_from(2);
    for (int step = 0; step < 9; step++) {
        inv3 = u512_mulP(inv3, u512_subP(two, u512_mul3P(inv3)));
    }
    u512 chk = u512_mul3P(inv3);
    assert(chk.w[0] == 1);
    for (int i = 1; i < 8; i++) assert(chk.w[i] == 0);
    u512 cur = u512_from(1);
    for (int i = 0; i < KP_BITS; i++) {
        uP[i] = u512_shlP(cur, i);
        uR[i] = u256_from_u512_K2(uP[i]);
        cur = u512_mulP(cur, inv3);
    }
    u512 p3 = u512_from(1);
    for (int i = 0; i < KP_BITS; i++) {
        u512 prod = u512_mulP(p3, uP[i]);
        u512 exp2 = u512_shlP(u512_from(1), i);
        assert(memcmp(&prod, &exp2, sizeof(u512)) == 0);
        p3 = u512_mul3P(p3);
    }
}

/* ===== Exact 1024-bit replay for self-check ===== */
typedef struct { uint64_t w[16]; } u1024;
static int u1024_ctz(u1024 a) {
    for (int i = 0; i < 16; i++) if (a.w[i]) return i * 64 + __builtin_ctzll(a.w[i]);
    return 1024;
}
static u1024 u1024_shr(u1024 a, int s) {
    u1024 r = {{0}}; int ws = s >> 6, bs = s & 63;
    for (int i = 0; i + ws < 16; i++) {
        uint64_t v = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 16) v |= a.w[i + ws + 1] << (64 - bs);
        r.w[i] = v;
    }
    return r;
}
static u1024 u1024_add1(u1024 a) { for (int i = 0; i < 16; i++) if (++a.w[i] != 0) break; return a; }
static u1024 u1024_sub1(u1024 a) { for (int i = 0; i < 16; i++) if (a.w[i]-- != 0) break; return a; }
static u1024 u1024_mul3(u1024 a) {
    u1024 r = {{0}}; u128 c = 0;
    for (int i = 0; i < 16; i++) { c += (u128)a.w[i] * 3; r.w[i] = (uint64_t)c; c >>= 64; }
    assert(c == 0); return r;
}
static int steps_exact(int nruns, u256 x) {
    u1024 cur = {{x.w[0], x.w[1], x.w[2], x.w[3], 0}};
    int tot = 0;
    for (int r = 0; r < nruns; r++) {
        u1024 p = u1024_add1(cur); int a = u1024_ctz(p); tot += a;
        if (r == nruns - 1) break;
        u1024 w = u1024_shr(p, a);
        for (int j = 0; j < a; j++) w = u1024_mul3(w);
        u1024 z = u1024_sub1(w); int l = u1024_ctz(z); cur = u1024_shr(z, l);
    }
    return tot;
}

/* Exact 4 exceptions from NextRise.exceptions202 */
static u256 parse_hex_u256(const char *hex) {
    u256 r = u256_zero();
    for (const char *p = hex; *p; p++) {
        uint64_t d;
        if (*p >= '0' && *p <= '9') d = (uint64_t)(*p - '0');
        else if (*p >= 'a' && *p <= 'f') d = (uint64_t)(*p - 'a' + 10);
        else if (*p >= 'A' && *p <= 'F') d = (uint64_t)(*p - 'A' + 10);
        else continue;
        r = shl_bits(r, 4, 256);
        r.w[0] |= d;
    }
    return r;
}

static const char *EXC202_HEX[4] = {
    "3e62e2e6e203f7dc871e3b57a87538958b5b3762e7fffffffff",
    "2d6687d3e6014ba5b6ebe27b6d6a1a529d3afddd0ffffffffff",
    "a777432f04f9e0b695006471d7d829ffffffffffffffffffff",
    "14eee865e09f3c16d2a00c8e3afb053ffffffffffffffffffff"
};
static u256 EXC202[4];
static bool exc_seen[4] = {false, false, false, false};

static bool is_exc202(u256 x) {
    for (int i = 0; i < 4; i++) {
        if (u256_eq(x, EXC202[i])) { exc_seen[i] = true; return true; }
    }
    return false;
}

static bool try_back5(u256 z, u256 *out) {
    u256 zp1 = add_bits(z, u256_from(1), 256);
    u256 q = u256_zero();
    uint64_t rem = 0;
    for (int i = 3; i >= 0; i--) {
        u128 cur = ((u128)rem << 64) | zp1.w[i];
        q.w[i] = (uint64_t)(cur / 3);
        rem = (uint64_t)(cur % 3);
    }
    if (rem != 0) return false;
    u256 twoq = shl_bits(q, 1, 256);
    *out = sub_bits(twoq, u256_from(1), 256);
    return true;
}

static int max_non_exc = 0;
static uint64_t n_replays = 0;
static void check_valid_start(u256 x) {
    if ((x.w[0] & 1) == 0) return;
    if (!u256_lt_pow2(x, N_BITS)) return;
    if (is_exc202(x)) return;
    n_replays++;
    int st = steps_exact(5, x);
    if (st > max_non_exc) max_non_exc = st;
    assert(st <= B_CAP);
}

static void check_restore5(int t, u256 z) {
    check_valid_start(z);
    if (t > 0) {
        u256 prev;
        if (try_back5(z, &prev)) check_restore5(t - 1, prev);
    }
}

/* ===== Surviving R table ===== */
typedef struct { u256 val; uint32_t slot; uint32_t buck; uint64_t key; } EntryR;
static EntryR *surv = NULL;
static size_t n_surv = 0, cap_surv = 0;

static void add_surv(u256 rval) {
    uint64_t k = top31(rval);
    if (!bloom_active(k)) return;
    if (n_surv == cap_surv) {
        cap_surv = cap_surv ? cap_surv * 2 : 262144;
        surv = (EntryR *)realloc(surv, cap_surv * sizeof(EntryR));
        assert(surv != NULL);
    }
    EntryR e; e.val = rval; e.key = k; e.buck = buckR(k); e.slot = e.buck >> TR_DROP;
    surv[n_surv++] = e;
}

static int cmp_entry(const void *pa, const void *pb) {
    const EntryR *a = (const EntryR *)pa, *b = (const EntryR *)pb;
    if (a->slot != b->slot) return (a->slot < b->slot) ? -1 : 1;
    return u256_cmp(a->val, b->val);
}

static void write_bin_file(const char *path, const uint8_t *buf, size_t nbytes) {
    FILE *fp = fopen(path, "wb"); assert(fp != NULL);
    assert(fwrite(buf, 1, nbytes, fp) == nbytes); fclose(fp);
}

static void pack_bits(uint8_t *buf, size_t bit_off, const uint64_t *limbs, int nbits) {
    for (int b = 0; b < nbits; b++) {
        if ((limbs[b >> 6] >> (b & 63)) & 1ULL) {
            size_t p = bit_off + (size_t)b;
            buf[p >> 3] |= (uint8_t)(1u << (p & 7));
        }
    }
}

int main(int argc, char **argv) {
    bool emit = (argc > 1 && strcmp(argv[1], "--emit") == 0);
    for (int i = 0; i < 4; i++) {
        EXC202[i] = parse_hex_u256(EXC202_HEX[i]);
        assert((EXC202[i].w[0] & 1) == 1 && u256_lt_pow2(EXC202[i], N_BITS));
        int st = steps_exact(5, EXC202[i]);
        printf("Exception %d: steps5 = %d (> %d OK)\n", i, st, B_CAP);
        assert(st > B_CAP);
    }

    compute_inverses();

    /* ===== SELF-CHECK Cap 2 206 214 ===== */
    {
        u256 m206 = sub_bits(u256_zero(), u256_from(1), CAP2_BITS);
        int mx2 = steps_exact(2, m206);
        for (int a1 = 1; a1 < CAP2_BITS; a1++) {
            u256 u1 = u256_from_u512_bits(uP[a1], CAP2_BITS);
            u256 oneA = sub_bits(u1, u256_from(1), CAP2_BITS);
            int st = steps_exact(2, oneA);
            if (st > mx2) mx2 = st;
            u256 negU = sub_bits(u256_zero(), u1, CAP2_BITS);
            for (int l1 = 1; l1 <= CAP2_BITS - a1; l1++) {
                u256 y = add_bits(oneA, shl_bits(negU, l1, CAP2_BITS), CAP2_BITS);
                if (y.w[0] & 1) {
                    st = steps_exact(2, y);
                    if (st > mx2) mx2 = st;
                }
            }
        }
        printf("Cap 2 %d %d self-check PASS! exact max = %d <= %d\n", CAP2_BITS, CAP2_BOUND, mx2, CAP2_BOUND);
        assert(mx2 <= CAP2_BOUND);
    }

    /* ===== SELF-CHECK Boundary Cases 0, 1a, 1b, 2 ===== */
    {
        u256 mNP = sub_bits(u256_zero(), u256_from(1), NP_BITS);
        check_restore5(T_SHIFT, mNP);
        for (int i = 0; i < N_I; i++) {
            int s1 = 1 + G_STRIDE * i;
            u256 u1 = u256_from_u512_bits(uP[s1], NP_BITS);
            u256 oneA = sub_bits(u1, u256_from(1), NP_BITS);
            check_restore5(T_SHIFT, oneA);
            u256 negU = sub_bits(u256_zero(), u1, NP_BITS);
            for (int j = 0; j < NP_BITS - 1 - s1; j++) {
                check_restore5(T_SHIFT, add_bits(oneA, shl_bits(negU, j + 1, NP_BITS), NP_BITS));
            }
            for (int s2 = s1 + 1; s2 < NP_BITS - 1; s2++) {
                u256 u2 = u256_from_u512_bits(uP[s2], NP_BITS);
                u256 stepZ = sub_bits(u2, u1, NP_BITS);
                for (int j = 0; j < NP_BITS - 1 - s2; j++) {
                    check_restore5(T_SHIFT, add_bits(oneA, shl_bits(stepZ, j + 1, NP_BITS), NP_BITS));
                }
            }
        }
        printf("Boundary 0/1/2 self-check PASS! exc_seen = %d%d%d%d, max_non_exc = %d, replays = %llu\n",
               exc_seen[0], exc_seen[1], exc_seen[2], exc_seen[3], max_non_exc, (unsigned long long)n_replays);
    }

    /* ===== STAGE 1: Populate 5 Bloom filters from ALL L ===== */
    uint64_t L_count = 0, key_ins = 0;
    const uint64_t maskW = (1ULL << W_BITS) - 1;
    static uint64_t L_pair_work[N_I * (NP_BITS - 2)];
    memset(L_pair_work, 0, sizeof(L_pair_work));

    for (int i = 0; i < N_I; i++) {
        int s1 = 1 + G_STRIDE * i;
        u512 u1 = uP[s1];
        u512 oneA = u512_subP(u1, u512_from(1));
        for (int s2 = s1 + 1; s2 < NP_BITS - 2; s2++) {
            u512 u2 = uP[s2];
            u256 u2R = uR[s2];
            u512 stepZ = u512_subP(u2, u1);
            int max_f2 = NP_BITS - 1 - s2; /* f2 <= 203 - s2 */
            if (max_f2 < 2) continue;
            uint64_t pwork = 0;
            for (int f1 = 1; f1 < max_f2; f1++) {
                u512 base = u512_addP(oneA, u512_shlP(stepZ, f1));
                u512 bcur = u512_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    L_count++;
                    u256 bK2 = u256_from_u512_K2(bcur);
                    u256 neg_hi = subK2(u2R, bK2);
                    uint64_t k_lo = top31(neg_hi);
                    u256 rem = maskR194(neg_hi);
                    int qbits = NP_BITS - f2;
                    u256 maxq = sub_bits(pow2_u256(qbits), u256_from(1), 256);
                    uint64_t span = top31(addK2(rem, maxq));
                    uint64_t cnt = span + 1;
                    key_ins += cnt; pwork += cnt;
                    for (uint64_t j = 0; j < cnt; j++) {
                        uint64_t k = (k_lo + j) & maskW;
                        setbit(b1, h1(k)); setbit(b2, h2(k)); setbit(b3, h3(k));
                        setbit(b4, h4(k)); setbit(b5, h5(k));
                    }
                    bcur = u512_shr(bcur, 1);
                }
            }
            L_pair_work[i * (NP_BITS - 2) + s2] = pwork;
        }
    }
    size_t pop[5] = {0};
    for (uint32_t j = 0; j < BBYTES; j++) {
        pop[0] += (size_t)__builtin_popcount(b1[j]); pop[1] += (size_t)__builtin_popcount(b2[j]);
        pop[2] += (size_t)__builtin_popcount(b3[j]); pop[3] += (size_t)__builtin_popcount(b4[j]);
        pop[4] += (size_t)__builtin_popcount(b5[j]);
    }
    printf("Stage 1: L_count = %llu, key_ins = %llu, bloom pops = %.3f/%.3f/%.3f/%.3f/%.3f\n",
           (unsigned long long)L_count, (unsigned long long)key_ins,
           pop[0]/67108864.0, pop[1]/67108864.0, pop[2]/67108864.0,
           pop[3]/67108864.0, pop[4]/67108864.0);

    /* ===== STAGE 2: Scan ALL R-Cases A, B, C, D and collect survivors ===== */
    u256 bit223 = pow2_u256(KP_BITS);
    u256 bit224 = pow2_u256(KP_BITS + 1);
    add_surv(u256_zero()); add_surv(bit223); add_surv(bit224); add_surv(addK2(bit223, bit224));
    for (int s3 = S3_MIN; s3 < KP_BITS; s3++) {
        u256 u3 = uR[s3];
        add_surv(u3); add_surv(addK2(u3, bit224));
        for (int l3 = 1; l3 < K2P_BITS - s3; l3++) {
            u256 rv = subK2(u3, shlK2(u3, l3));
            add_surv(rv); add_surv(addK2(rv, bit224));
        }
    }

    static uint64_t R_pair_work[KP_BITS * KP_BITS];
    memset(R_pair_work, 0, sizeof(R_pair_work));
    uint64_t R_main_count = 0, sweep_hits = 0;
    const uint64_t maskW4 = (1ULL << W4_BITS) - 1;
    const uint64_t twoW4 = 1ULL << W4_BITS;

    for (int s3 = S3_MIN; s3 < KP_BITS - 1; s3++) {
        u256 u3 = uR[s3];
        for (int s4 = s3 + 1; s4 < KP_BITS; s4++) {
            if (s4 < S4_MIN) continue;
            u256 u4 = uR[s4];
            u256 diff = subK2(u4, u3);
            uint64_t pwork = 0;
            for (int l3 = 1; l3 < K2P_BITS - s3; l3++) {
                u256 A = addK2(u3, shlK2(diff, l3));
                add_surv(A);
                int f_lo = l3 + 1, f_hi = K2P_BITS - s4;
                if (f_lo >= f_hi) continue;
                pwork += (uint64_t)(f_hi - f_lo);
                R_main_count += (uint64_t)(f_hi - f_lo);
                uint64_t Ahi4 = top35(A);
                int f_mid = (f_hi < R4_SHIFT + 1) ? f_hi : (R4_SHIFT + 1);
                for (int f = f_lo; f < f_mid; f++) {
                    uint64_t Vhi4 = word62(u4, R4_SHIFT - f) & maskW4;
                    uint64_t d = (Ahi4 + twoW4 - Vhi4) & maskW4;
                    uint64_t k_est = d >> 4;
                    bool hit;
                    if ((d & 15) != 0) {
                        hit = bloom_active(k_est);
                    } else {
                        uint64_t k_m1 = (k_est + maskW) & maskW;
                        hit = bloom_active(k_est) || bloom_active(k_m1);
                    }
                    if (hit) {
                        u256 rval = subK2(A, shlK2(u4, f));
                        uint64_t true_k = top31(rval);
                        if ((d & 15) != 0) assert(k_est == true_k);
                        else {
                            uint64_t k_m1 = (k_est + maskW) & maskW;
                            assert(true_k == k_est || true_k == k_m1);
                        }
                        if (bloom_active(true_k)) { add_surv(rval); sweep_hits++; }
                    }
                }
                int f_tail = (f_lo > f_mid) ? f_lo : f_mid;
                for (int f = f_tail; f < f_hi; f++) add_surv(subK2(A, shlK2(u4, f)));
            }
            R_pair_work[s3 * KP_BITS + s4] = pwork;
        }
    }
    printf("Stage 2: R_main = %llu, sweep_hits = %llu, raw_surv = %zu\n",
           (unsigned long long)R_main_count, (unsigned long long)sweep_hits, n_surv);

    qsort(surv, n_surv, sizeof(EntryR), cmp_entry);
    size_t n_uniq = 0;
    for (size_t i = 0; i < n_surv; i++) {
        if (n_uniq == 0 || !u256_eq(surv[i].val, surv[n_uniq - 1].val) ||
            surv[i].slot != surv[n_uniq - 1].slot)
            surv[n_uniq++] = surv[i];
    }
    n_surv = n_uniq;
    printf("Stage 2: unique T_R entries = %zu (%.2f MB values)\n",
           n_surv, (n_surv * (double)K2P_BITS) / (8.0 * 1024.0 * 1024.0));

    static uint32_t slot_start[TR_NSLOT], slot_cnt[TR_NSLOT];
    memset(slot_start, 0, sizeof(slot_start));
    memset(slot_cnt, 0, sizeof(slot_cnt));
    for (size_t i = 0; i < n_surv; i++) {
        uint32_t sl = surv[i].slot;
        if (slot_cnt[sl] == 0) slot_start[sl] = (uint32_t)i;
        slot_cnt[sl]++;
        setbit(tr_present, surv[i].buck);
        setbit(presR, hR(surv[i].key));
    }
    uint32_t max_slot_cnt = 0;
    for (uint32_t sl = 0; sl < TR_NSLOT; sl++) if (slot_cnt[sl] > max_slot_cnt) max_slot_cnt = slot_cnt[sl];
    printf("T_R max_slot_cnt = %u (8191 + %u*%d = %u <= 16384)\n",
           max_slot_cnt, max_slot_cnt, K2P_BITS, 8191 + max_slot_cnt * K2P_BITS);
    assert(8191 + (size_t)max_slot_cnt * K2P_BITS <= 16384);

    size_t val_bytes = (n_surv * K2P_BITS + 7) / 8;
    uint8_t *tr_values = (uint8_t *)calloc(val_bytes + 8, 1); assert(tr_values);
    for (size_t i = 0; i < n_surv; i++) {
        pack_bits(tr_values, i * K2P_BITS, surv[i].val.w, K2P_BITS);
    }
    size_t off_bytes = ((size_t)TR_NSLOT * 40 + 7) / 8;
    uint8_t *tr_offsets = (uint8_t *)calloc(off_bytes + 8, 1); assert(tr_offsets);
    for (uint32_t sl = 0; sl < TR_NSLOT; sl++) {
        uint64_t bit_off = (uint64_t)slot_start[sl] * K2P_BITS;
        uint64_t entry40 = (bit_off << 10) | (uint64_t)slot_cnt[sl];
        assert(slot_cnt[sl] < 1024 && entry40 < (1ULL << 40));
        pack_bits(tr_offsets, (size_t)sl * 40, &entry40, 40);
    }

    /* ===== STAGE 3 SELF-CHECK IN C ===== */
    uint64_t stg3_active = 0, stg3_q_hits = 0;
    uint64_t replays_before = n_replays;
    for (int i = 0; i < N_I; i++) {
        int s1 = 1 + G_STRIDE * i;
        u512 u1 = uP[s1], oneA = u512_subP(u1, u512_from(1));
        for (int s2 = s1 + 1; s2 < NP_BITS - 2; s2++) {
            u512 u2 = uP[s2], stepZ = u512_subP(u2, u1);
            u256 u2R = uR[s2];
            int max_f2 = NP_BITS - 1 - s2;
            if (max_f2 < 2) continue;
            for (int f1 = 1; f1 < max_f2; f1++) {
                u512 base = u512_addP(oneA, u512_shlP(stepZ, f1));
                u512 bcur = u512_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    u256 bK2 = u256_from_u512_K2(bcur);
                    u256 neg_hi = subK2(u2R, bK2);
                    uint64_t k_lo = top31(neg_hi);
                    int qbits = NP_BITS - f2;
                    u256 maxq = sub_bits(pow2_u256(qbits), u256_from(1), 256);
                    uint64_t cnt = top31(addK2(maskR194(neg_hi), maxq)) + 1;
                    for (uint64_t j = 0; j < cnt; j++) {
                        uint64_t k = (k_lo + j) & maskW;
                        uint32_t buck = buckR(k);
                        if (!getbit(presR, hR(k)) || !getbit(tr_present, buck)) continue;
                        stg3_active++;
                        uint32_t sl = buck >> TR_DROP;
                        for (uint32_t t = 0; t < slot_cnt[sl]; t++) {
                            u256 q = subK2(surv[slot_start[sl] + t].val, neg_hi);
                            if (u256_lt_pow2(q, qbits)) {
                                stg3_q_hits++;
                                u256 L_lo = u256_from_u512_bits(base, f2);
                                u256 z = add_bits(shl_bits(q, f2, 256), L_lo, 256);
                                check_restore5(T_SHIFT, z);
                            }
                        }
                    }
                    bcur = u512_shr(bcur, 1);
                }
            }
        }
    }
    for (int i = 0; i < 4; i++) assert(exc_seen[i]);
    printf("Stage 3 self-check PASS! active = %llu, q_hits = %llu, stg3_replays = %llu, max_non_exc = %d, exceptions202 = 4/4!\n",
           (unsigned long long)stg3_active, (unsigned long long)stg3_q_hits,
           (unsigned long long)(n_replays - replays_before), max_non_exc);

    if (!emit) {
        printf("Dry-run check complete (pass --emit to write bin/*.bin and Lean slices).\n");
        free(surv); free(tr_values); free(tr_offsets);
        return 0;
    }

    /* ===== EMIT binary tables and Lean slice files ===== */
    const char *dir = "collaboration/Five202";
    char pbuf[256];
    snprintf(pbuf, sizeof(pbuf), "%s/bin", dir);
    mkdir(pbuf, 0755);

    size_t inv_bytes = ((size_t)KP_BITS * P_PREC + 7) / 8;
    uint8_t *inv_buf = (uint8_t *)calloc(inv_bytes + 8, 1);
    for (int i = 0; i < KP_BITS; i++) pack_bits(inv_buf, (size_t)i * P_PREC, uP[i].w, P_PREC);

    snprintf(pbuf, sizeof(pbuf), "%s/bin/inv.bin", dir);        write_bin_file(pbuf, inv_buf, inv_bytes);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/b1.bin", dir);         write_bin_file(pbuf, b1, BBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/b2.bin", dir);         write_bin_file(pbuf, b2, BBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/b3.bin", dir);         write_bin_file(pbuf, b3, BBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/b4.bin", dir);         write_bin_file(pbuf, b4, BBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/b5.bin", dir);         write_bin_file(pbuf, b5, BBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/presR.bin", dir);      write_bin_file(pbuf, presR, RBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_present.bin", dir); write_bin_file(pbuf, tr_present, TR_NBUCK / 8);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_offsets.bin", dir); write_bin_file(pbuf, tr_offsets, off_bytes);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_values.bin", dir);  write_bin_file(pbuf, tr_values, val_bytes);

    /* Data.lean */
    snprintf(pbuf, sizeof(pbuf), "%s/Data.lean", dir);
    FILE *fp = fopen(pbuf, "w"); assert(fp);
    fprintf(fp, "import Five202.Kernel\nimport Five202.Loader\n\n");
    fprintf(fp, "namespace Five202\n\n");
    fprintf(fp, "def invNat    : Nat := binNat%% \"Five202/bin/inv.bin\"\n");
    fprintf(fp, "def bloomB1   : Nat := binNat%% \"Five202/bin/b1.bin\"\n");
    fprintf(fp, "def bloomB2   : Nat := binNat%% \"Five202/bin/b2.bin\"\n");
    fprintf(fp, "def bloomB3   : Nat := binNat%% \"Five202/bin/b3.bin\"\n");
    fprintf(fp, "def bloomB4   : Nat := binNat%% \"Five202/bin/b4.bin\"\n");
    fprintf(fp, "def bloomB5   : Nat := binNat%% \"Five202/bin/b5.bin\"\n");
    fprintf(fp, "def bloomL    : Bloom5 := ⟨bloomB1, bloomB2, bloomB3, bloomB4, bloomB5⟩\n");
    fprintf(fp, "def presRNat  : Nat := binNat%% \"Five202/bin/presR.bin\"\n");
    fprintf(fp, "def trPresent : Nat := binNat%% \"Five202/bin/tr_present.bin\"\n");
    fprintf(fp, "def trOffsets : Nat := binNat%% \"Five202/bin/tr_offsets.bin\"\n");
    fprintf(fp, "def trValues  : Nat := binNat%% \"Five202/bin/tr_values.bin\"\n");
    fprintf(fp, "def trData    : Collatz.FourRise.Data := ⟨invNat, trPresent, trOffsets, trValues, 2⟩\n");
    fprintf(fp, "def tableR    : TableR := ⟨trData, presRNat⟩\n\n");
    fprintf(fp, "end Five202\n");
    fclose(fp);

    const int L_GRID = N_I * (NP_BITS - 2);   /* 51 * 202 = 10302 */
    const int B2_GRID = N_I * (NP_BITS - 1);  /* 51 * 203 = 10353 */
    const int R_GRID = KP_BITS * KP_BITS;     /* 223 * 223 = 49729 */

    /* Balanced Stage 1 (NS1 files x SUB1 sub-theorems) */
    int s1_b[NS1 + 1]; s1_b[0] = 0; s1_b[NS1] = L_GRID;
    {
        uint64_t tot = 0, acc = 0; int k = 1;
        for (int p = 0; p < L_GRID; p++) tot += L_pair_work[p];
        for (int p = 0; p < L_GRID && k < NS1; p++) {
            acc += L_pair_work[p]; if (acc * NS1 >= tot * k) s1_b[k++] = p + 1;
        }
        while (k < NS1) s1_b[k++] = L_GRID;
    }
    for (int s = 0; s < NS1; s++) {
        snprintf(pbuf, sizeof(pbuf), "%s/Stage1_%02d.lean", dir, s);
        FILE *sf = fopen(pbuf, "w"); assert(sf);
        int lo = s1_b[s], hi = s1_b[s + 1];
        uint64_t stot = 0, acc = 0; int sub[SUB1 + 1], k = 1; sub[0] = lo; sub[SUB1] = hi;
        for (int p = lo; p < hi; p++) stot += L_pair_work[p];
        for (int p = lo; p < hi && k < SUB1; p++) {
            acc += L_pair_work[p]; if (acc * SUB1 >= stot * k) sub[k++] = p + 1;
        }
        while (k < SUB1) sub[k++] = hi;
        fprintf(sf, "import Five202.Data\n\nnamespace Five202\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB1; c++)
            fprintf(sf, "private theorem s1_%02d_%d : pureInterval (checkStage1Pair invNat bloomL) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage1_%02d : PureDone (checkStage1Pair invNat bloomL) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB1 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s1_%02d_0)", s);
        for (int c = 1; c < SUB1; c++) fprintf(sf, ".append (pureOfInterval s1_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five202\n"); fclose(sf);
    }

    /* Balanced Stage 2 (NS2 files x SUB2 sub-theorems) */
    int s2_b[NS2 + 1]; s2_b[0] = 0; s2_b[NS2] = R_GRID;
    {
        uint64_t tot = 0, acc = 0; int k = 1;
        for (int p = 0; p < R_GRID; p++) tot += R_pair_work[p];
        for (int p = 0; p < R_GRID && k < NS2; p++) {
            acc += R_pair_work[p]; if (acc * NS2 >= tot * k) s2_b[k++] = p + 1;
        }
        while (k < NS2) s2_b[k++] = R_GRID;
    }
    for (int s = 0; s < NS2; s++) {
        snprintf(pbuf, sizeof(pbuf), "%s/Stage2_%02d.lean", dir, s);
        FILE *sf = fopen(pbuf, "w"); assert(sf);
        int lo = s2_b[s], hi = s2_b[s + 1];
        uint64_t stot = 0, acc = 0; int sub[SUB2 + 1], k = 1; sub[0] = lo; sub[SUB2] = hi;
        for (int p = lo; p < hi; p++) stot += R_pair_work[p];
        for (int p = lo; p < hi && k < SUB2; p++) {
            acc += R_pair_work[p]; if (acc * SUB2 >= stot * k) sub[k++] = p + 1;
        }
        while (k < SUB2) sub[k++] = hi;
        fprintf(sf, "import Five202.Data\n\nnamespace Five202\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB2; c++)
            fprintf(sf, "private theorem s2_%02d_%d : pureInterval (checkStage2Pair invNat bloomL tableR) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage2_%02d : PureDone (checkStage2Pair invNat bloomL tableR) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB2 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s2_%02d_0)", s);
        for (int c = 1; c < SUB2; c++) fprintf(sf, ".append (pureOfInterval s2_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five202\n"); fclose(sf);
    }

    /* Balanced Stage 3 (NS3 files x SUB3 sub-theorems) */
    int s3_b[NS3 + 1]; s3_b[0] = 0; s3_b[NS3] = L_GRID;
    {
        uint64_t tot = 0, acc = 0; int k = 1;
        for (int p = 0; p < L_GRID; p++) tot += L_pair_work[p];
        for (int p = 0; p < L_GRID && k < NS3; p++) {
            acc += L_pair_work[p]; if (acc * NS3 >= tot * k) s3_b[k++] = p + 1;
        }
        while (k < NS3) s3_b[k++] = L_GRID;
    }
    for (int s = 0; s < NS3; s++) {
        snprintf(pbuf, sizeof(pbuf), "%s/Stage3_%02d.lean", dir, s);
        FILE *sf = fopen(pbuf, "w"); assert(sf);
        int lo = s3_b[s], hi = s3_b[s + 1];
        uint64_t stot = 0, acc = 0; int sub[SUB3 + 1], k = 1; sub[0] = lo; sub[SUB3] = hi;
        for (int p = lo; p < hi; p++) stot += L_pair_work[p];
        for (int p = lo; p < hi && k < SUB3; p++) {
            acc += L_pair_work[p]; if (acc * SUB3 >= stot * k) sub[k++] = p + 1;
        }
        while (k < SUB3) sub[k++] = hi;
        fprintf(sf, "import Five202.Data\n\nnamespace Five202\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB3; c++)
            fprintf(sf, "private theorem s3_%02d_%d : pureInterval (checkStage3Pair invNat tableR) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage3_%02d : PureDone (checkStage3Pair invNat tableR) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB3 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s3_%02d_0)", s);
        for (int c = 1; c < SUB3; c++) fprintf(sf, ".append (pureOfInterval s3_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five202\n"); fclose(sf);
    }

    /* Boundary.lean (chunked for low peak RAM) */
    snprintf(pbuf, sizeof(pbuf), "%s/Boundary.lean", dir);
    FILE *bf = fopen(pbuf, "w"); assert(bf);
    fprintf(bf, "import Five202.Data\n\nnamespace Five202\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
    fprintf(bf, "theorem inv_ok : checkInv202 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem cap2_206_ok : checkCap2_206 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel\n");
    const int NB2 = 6;
    for (int c = 0; c < NB2; c++) {
        int lo = (c * B2_GRID) / NB2, hi = ((c + 1) * B2_GRID) / NB2;
        fprintf(bf, "private theorem bound_case2_%d : pureInterval (checkBoundary2Pair invNat) %d %d = true := by decide +kernel\n", c, lo, hi);
    }
    fprintf(bf, "theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 %d :=\n  ", B2_GRID);
    for (int c = 0; c < NB2 - 1; c++) fprintf(bf, "(");
    fprintf(bf, "(pureOfInterval bound_case2_0)");
    for (int c = 1; c < NB2; c++) fprintf(bf, ".append (pureOfInterval bound_case2_%d))", c);
    fprintf(bf, "\ntheorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel\n\n");
    fprintf(bf, "end Five202\n"); fclose(bf);

    /* Slices.lean */
    snprintf(pbuf, sizeof(pbuf), "%s/Slices.lean", dir);
    FILE *cf = fopen(pbuf, "w"); assert(cf);
    fprintf(cf, "import Five202.Boundary\n");
    for (int s = 0; s < NS1; s++) fprintf(cf, "import Five202.Stage1_%02d\n", s);
    for (int s = 0; s < NS2; s++) fprintf(cf, "import Five202.Stage2_%02d\n", s);
    for (int s = 0; s < NS3; s++) fprintf(cf, "import Five202.Stage3_%02d\n", s);
    fprintf(cf, "\nnamespace Five202\n\n");
    fprintf(cf, "theorem stage1_all : PureDone (checkStage1Pair invNat bloomL) 0 %d :=\n  ", L_GRID);
    for (int s = 0; s < NS1 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage1_00");
    for (int s = 1; s < NS1; s++) fprintf(cf, ".append stage1_%02d)", s);
    fprintf(cf, "\n\ntheorem stage2_all : PureDone (checkStage2Pair invNat bloomL tableR) 0 %d :=\n  ", R_GRID);
    for (int s = 0; s < NS2 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage2_00");
    for (int s = 1; s < NS2; s++) fprintf(cf, ".append stage2_%02d)", s);
    fprintf(cf, "\n\ntheorem stage3_all : PureDone (checkStage3Pair invNat tableR) 0 %d :=\n  ", L_GRID);
    for (int s = 0; s < NS3 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage3_00");
    for (int s = 1; s < NS3; s++) fprintf(cf, ".append stage3_%02d)", s);
    fprintf(cf, "\n\nend Five202\n"); fclose(cf);

    printf("All Five202 binary tables and %d Lean slice/data files emitted cleanly!\n",
           2 + NS1 + NS2 + NS3 + 1);
    free(surv); free(tr_values); free(tr_offsets); free(inv_buf);
    return 0;
}
