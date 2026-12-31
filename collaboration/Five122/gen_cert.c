/*
 * gen_cert.c — Exact certificate generator & self-verifier for Cap 5 122 145
 *
 * Parameters:
 *   N = 122, B = 145 (K = 146), T = 3 (G = 4)
 *   N' = 124, K' = 143, K2' = 145, P = 268
 *   w = 29 (r = 116), 4 guard bits => w4 = 33 (r4 = 112), span = 29
 *   5 Bloom filters on L keys: M = 2^23 bits (1 MB each, bmask = 8388607)
 *   T_R: Lookup.Data indexed by b = key >>> 11 (18-bit index, drop = 2 => 65536 slots),
 *        145-bit entries, plus presR (2^20 bits = 128 KB, rmask = 1048575).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#include <assert.h>

#define N_BITS   122
#define B_CAP    145
#define K_TARGET 146
#define T_SHIFT  3
#define G_STEP   4
#define NP_BITS  124
#define KP_BITS  143
#define K2P_BITS 145
#define P_PREC   268
#define W_BITS   29
#define R_SHIFT  116
#define W4_BITS  33
#define R4_SHIFT 112
#define SPAN62   29
#define S3_MIN   8

#define BMASK    8388607ULL      /* 2^23 - 1 */
#define BBYTES   (1 << 20)       /* 1 MB */
#define RMASK    1048575ULL      /* 2^20 - 1 */
#define RBYTES   (1 << 17)       /* 128 KB */
#define TR_SHIFT 11              /* key >>> 11 => 18-bit bucket index */
#define TR_NBUCK (1 << 18)       /* 262144 */
#define TR_DROP  2
#define TR_NSLOT (TR_NBUCK >> TR_DROP) /* 65536 */

/* 320-bit unsigned integer (5 x 64-bit limbs, enough for P = 268) */
typedef struct { uint64_t w[5]; } u320;
/* 192-bit unsigned integer (3 x 64-bit limbs, enough for K2' = 145) */
typedef struct { uint64_t w[3]; } u192;

static inline u320 u320_zero(void) { u320 a = {{0,0,0,0,0}}; return a; }
static inline u320 u320_from(uint64_t v) { u320 a = {{v,0,0,0,0}}; return a; }

static inline void u320_maskP(u320 *a) {
    /* P = 268 = 4*64 + 12 */
    a->w[4] &= (1ULL << 12) - 1;
}

static inline u320 u320_addP(u320 a, u320 b) {
    u320 r;
    __uint128_t c = 0;
    for (int i = 0; i < 5; i++) {
        c += (__uint128_t)a.w[i] + b.w[i];
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    u320_maskP(&r);
    return r;
}

static inline u320 u320_subP(u320 a, u320 b) {
    u320 r;
    uint64_t brw = 0;
    for (int i = 0; i < 5; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi;
        brw = brw1 + brw2;
    }
    u320_maskP(&r);
    return r;
}

static inline u320 u320_shlP(u320 a, int s) {
    u320 r = u320_zero();
    if (s >= P_PREC) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 4; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u320_maskP(&r);
    return r;
}

static inline u320 u320_shr(u320 a, int s) {
    u320 r = u320_zero();
    if (s >= 320) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 0; i + ws < 5; i++) {
        uint64_t v = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 5) v |= a.w[i + ws + 1] << (64 - bs);
        r.w[i] = v;
    }
    return r;
}

static inline u320 u320_mul3P(u320 a) {
    u320 a2 = u320_shlP(a, 1);
    return u320_addP(a, a2);
}

static inline u320 u320_mulP(u320 a, u320 b) {
    u320 r = u320_zero();
    for (int i = 0; i < 5; i++) {
        __uint128_t c = 0;
        for (int j = 0; i + j < 5; j++) {
            c += (__uint128_t)a.w[i] * b.w[j] + r.w[i + j];
            r.w[i + j] = (uint64_t)c;
            c >>= 64;
        }
    }
    u320_maskP(&r);
    return r;
}

static inline u192 u192_from_u320(u320 a) {
    u192 r;
    r.w[0] = a.w[0];
    r.w[1] = a.w[1];
    r.w[2] = a.w[2] & ((1ULL << 17) - 1); /* 145 = 128 + 17 */
    return r;
}

static inline void u192_maskK2(u192 *a) {
    a->w[2] &= (1ULL << 17) - 1;
}

static inline u192 u192_addK2(u192 a, u192 b) {
    u192 r;
    __uint128_t c = (__uint128_t)a.w[0] + b.w[0];
    r.w[0] = (uint64_t)c; c >>= 64;
    c += (__uint128_t)a.w[1] + b.w[1];
    r.w[1] = (uint64_t)c; c >>= 64;
    r.w[2] = (a.w[2] + b.w[2] + (uint64_t)c) & ((1ULL << 17) - 1);
    return r;
}

static inline u192 u192_subK2(u192 a, u192 b) {
    u192 r;
    uint64_t brw = 0;
    for (int i = 0; i < 3; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi;
        brw = brw1 + brw2;
    }
    u192_maskK2(&r);
    return r;
}

static inline u192 u192_shlK2(u192 a, int s) {
    u192 r = {{0,0,0}};
    if (s >= K2P_BITS) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 2; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u192_maskK2(&r);
    return r;
}

static inline uint64_t u192_top29(u192 a) {
    /* a >>> 116: bits 116..144 => bits 52..63 of w[1] (12 bits) + bits 0..16 of w[2] (17 bits) */
    return (a.w[1] >> 52) | (a.w[2] << 12);
}

static inline uint64_t u192_top33(u192 a) {
    /* a >>> 112: bits 48..63 of w[1] (16 bits) + bits 0..16 of w[2] (17 bits) */
    return (a.w[1] >> 48) | (a.w[2] << 16);
}

static inline uint64_t u192_word62(u192 a, int sh) {
    /* (a >>> sh) & (2^62 - 1) */
    uint64_t res = 0;
    int ws = sh >> 6, bs = sh & 63;
    if (ws < 3) {
        res = a.w[ws] >> bs;
        if (bs && ws + 1 < 3) res |= a.w[ws + 1] << (64 - bs);
    }
    return res & ((1ULL << 62) - 1);
}

static inline bool u192_eq(u192 a, u192 b) {
    return a.w[0] == b.w[0] && a.w[1] == b.w[1] && a.w[2] == b.w[2];
}

/* 5 Bloom hashes (unboxed 62-bit exact match with Lean) */
static inline uint32_t h1(uint64_t k) { return (uint32_t)(((k * 2654435761ULL) >> 9) & BMASK); }
static inline uint32_t h2(uint64_t k) { return (uint32_t)(((k * 2246822519ULL) >> 10) & BMASK); }
static inline uint32_t h3(uint64_t k) { return (uint32_t)(((k * 3266489917ULL) >> 11) & BMASK); }
static inline uint32_t h4(uint64_t k) { return (uint32_t)(((k * 668265263ULL) >> 8) & BMASK); }
static inline uint32_t h5(uint64_t k) { return (uint32_t)(((k * 374761393ULL) >> 7) & BMASK); }
static inline uint32_t buckR(uint64_t k) {
    /* Multiplicative hash into 18-bit bucket index [0, 262144) */
    return (uint32_t)(((k * 2654435761ULL) >> 14) & (TR_NBUCK - 1));
}

static uint8_t b1[BBYTES], b2[BBYTES], b3[BBYTES], b4[BBYTES], b5[BBYTES];
static uint8_t presR[RBYTES];
static uint8_t tr_present[TR_NBUCK / 8];

static inline void setbit(uint8_t *arr, uint32_t i) { arr[i >> 3] |= (uint8_t)(1u << (i & 7)); }
static inline bool getbit(const uint8_t *arr, uint32_t i) { return (arr[i >> 3] >> (i & 7)) & 1u; }

static inline bool bloom_active(uint64_t k) {
    return getbit(b1, h1(k)) && getbit(b2, h2(k)) && getbit(b3, h3(k)) &&
           getbit(b4, h4(k)) && getbit(b5, h5(k));
}

/* Compute u[i] = 2^i * 3^{-i} mod 2^P */
static u320 uP[KP_BITS];
static u192 uR[KP_BITS];

static void compute_inverses(void) {
    /* Hensel lift inv3 mod 2^268: start with inv3 = 1 mod 2 */
    u320 inv3 = u320_from(1);
    u320 two = u320_from(2);
    for (int step = 0; step < 9; step++) {
        /* inv3 = inv3 * (2 - 3*inv3) mod 2^P */
        u320 t = u320_subP(two, u320_mul3P(inv3));
        inv3 = u320_mulP(inv3, t);
    }
    /* Verify 3 * inv3 == 1 mod 2^P */
    u320 chk = u320_mul3P(inv3);
    assert(chk.w[0] == 1 && chk.w[1] == 0 && chk.w[2] == 0 && chk.w[3] == 0 && chk.w[4] == 0);

    u320 cur = u320_from(1);
    for (int i = 0; i < KP_BITS; i++) {
        uP[i] = u320_shlP(cur, i);
        uR[i] = u192_from_u320(uP[i]);
        cur = u320_mulP(cur, inv3);
    }
    /* Verify 3^i * uP[i] == 2^i mod 2^P for all i */
    u320 p3 = u320_from(1);
    for (int i = 0; i < KP_BITS; i++) {
        u320 prod = u320_mulP(p3, uP[i]);
        u320 exp2 = u320_shlP(u320_from(1), i);
        assert(memcmp(&prod, &exp2, sizeof(u320)) == 0);
        p3 = u320_mul3P(p3);
    }
}

/* Dynamic array of surviving R_val entries */
typedef struct {
    u192 val;
    uint32_t slot;
    uint32_t buck;
    uint64_t key;
} EntryR;

static EntryR *surv = NULL;
static size_t n_surv = 0, cap_surv = 0;

static inline uint32_t hR(uint64_t k) { return (uint32_t)(((k * 2654435761ULL) >> 12) & RMASK); }

static void add_surv(u192 rval) {
    uint64_t k = u192_top29(rval);
    if (!bloom_active(k)) return;
    if (n_surv == cap_surv) {
        cap_surv = cap_surv ? cap_surv * 2 : 131072;
        surv = (EntryR *)realloc(surv, cap_surv * sizeof(EntryR));
        assert(surv != NULL);
    }
    EntryR e;
    e.val = rval;
    e.key = k;
    e.buck = buckR(k);
    e.slot = e.buck >> TR_DROP;
    surv[n_surv++] = e;
}

static int cmp_entry(const void *pa, const void *pb) {
    const EntryR *a = (const EntryR *)pa;
    const EntryR *b = (const EntryR *)pb;
    if (a->slot != b->slot) return (a->slot < b->slot) ? -1 : 1;
    if (a->val.w[2] != b->val.w[2]) return (a->val.w[2] < b->val.w[2]) ? -1 : 1;
    if (a->val.w[1] != b->val.w[1]) return (a->val.w[1] < b->val.w[1]) ? -1 : 1;
    if (a->val.w[0] != b->val.w[0]) return (a->val.w[0] < b->val.w[0]) ? -1 : 1;
    return 0;
}

/* Big int for exact 5-rise replay (up to 3^145 * 2^122 < 2^360 -> 8 limbs = 512 bits) */
typedef struct { uint64_t w[8]; } u512;

static int u512_ctz(u512 a) {
    for (int i = 0; i < 8; i++) if (a.w[i]) return i * 64 + __builtin_ctzll(a.w[i]);
    return 512;
}

static u512 u512_shr(u512 a, int s) {
    u512 r = {{0}};
    int ws = s >> 6, bs = s & 63;
    for (int i = 0; i + ws < 8; i++) {
        uint64_t v = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 8) v |= a.w[i + ws + 1] << (64 - bs);
        r.w[i] = v;
    }
    return r;
}

static u512 u512_add1(u512 a) {
    for (int i = 0; i < 8; i++) { if (++a.w[i] != 0) break; }
    return a;
}

static u512 u512_sub1(u512 a) {
    for (int i = 0; i < 8; i++) { if (a.w[i]-- != 0) break; }
    return a;
}

static u512 u512_mul3(u512 a) {
    u512 r = {{0}};
    __uint128_t c = 0;
    for (int i = 0; i < 8; i++) {
        c += (__uint128_t)a.w[i] * 3;
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    assert(c == 0);
    return r;
}

static int steps5_exact(__uint128_t x) {
    u512 cur = {{(uint64_t)x, (uint64_t)(x >> 64), 0,0,0,0,0,0}};
    int tot = 0;
    for (int r = 0; r < 5; r++) {
        u512 p = u512_add1(cur);
        int a = u512_ctz(p);
        tot += a;
        if (r == 4) break;
        u512 w = u512_shr(p, a);
        for (int j = 0; j < a; j++) w = u512_mul3(w);
        u512 z = u512_sub1(w);
        int l = u512_ctz(z);
        cur = u512_shr(z, l);
    }
    return tot;
}

static int max_steps5_seen = 0;
static int restore5_calls = 0;

static bool restore5_check(__uint128_t z, int remT) {
    const __uint128_t twoN = ((__uint128_t)1) << N_BITS;
    if (z < twoN) {
        restore5_calls++;
        int s = steps5_exact(z);
        if (s > max_steps5_seen) max_steps5_seen = s;
        if (s > B_CAP) {
            fprintf(stderr, "COUNTEREXAMPLE! s=%d\n", s);
            return false;
        }
    }
    if (remT == 0) return true;
    __uint128_t z1 = z + 1;
    if (z1 % 3 == 0) {
        __uint128_t bz = 2 * (z1 / 3) - 1;
        return restore5_check(bz, remT - 1);
    }
    return true;
}

/* Write raw little-endian bytes to a binary file */
static void write_bin_file(const char *path, const uint8_t *buf, size_t nbytes) {
    FILE *fp = fopen(path, "wb");
    assert(fp != NULL);
    assert(fwrite(buf, 1, nbytes, fp) == nbytes);
    fclose(fp);
}

/* Bit-packer for arbitrary-width values */
static void pack_bits(uint8_t *buf, size_t bit_off, const uint64_t *limbs, int nbits) {
    for (int b = 0; b < nbits; b++) {
        if ((limbs[b >> 6] >> (b & 63)) & 1ULL) {
            size_t p = bit_off + (size_t)b;
            buf[p >> 3] |= (uint8_t)(1u << (p & 7));
        }
    }
}

int main(void) {
    compute_inverses();

    /* ===== STAGE 1: Populate 5 Bloom filters from ALL L ===== */
    uint64_t L_count = 0, key_ins = 0;
    const uint64_t maskW = (1ULL << W_BITS) - 1;
    static uint64_t L_pair_work[31 * 122];
    memset(L_pair_work, 0, sizeof(L_pair_work));

    for (int i = 0; i < 31; i++) {
        int s1 = 1 + G_STEP * i;
        u320 u1 = uP[s1];
        /* oneA = (u1 + 2^P - 1) mod 2^P */
        u320 oneA = u320_subP(u1, u320_from(1));
        for (int s2 = s1 + 1; s2 < 122; s2++) {
            u320 u2 = uP[s2];
            u192 u2R = uR[s2];
            /* stepZ = (2^P - u1 + u2) mod 2^P */
            u320 stepZ = u320_subP(u2, u1);
            int max_f2 = NP_BITS - s2 - 1; /* f2 <= 123 - s2 */
            if (max_f2 < 2) continue;
            uint64_t pwork = 0;
            for (int f1 = 1; f1 < max_f2; f1++) {
                u320 base = u320_addP(oneA, u320_shlP(stepZ, f1));
                u320 bcur = u320_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    L_count++;
                    u192 b145 = u192_from_u320(bcur);
                    u192 neg_hi = u192_subK2(u2R, b145);
                    uint64_t k_lo = u192_top29(neg_hi);
                    /* rem = neg_hi mod 2^116 */
                    u192 rem = neg_hi;
                    rem.w[1] &= (1ULL << 52) - 1;
                    rem.w[2] = 0;
                    /* max_q = 2^(124 - f2) - 1 */
                    int qbits = NP_BITS - f2;
                    u192 maxq = {{0,0,0}};
                    if (qbits <= 64) {
                        maxq.w[0] = (qbits == 64) ? ~0ULL : ((1ULL << qbits) - 1);
                    } else {
                        maxq.w[0] = ~0ULL;
                        maxq.w[1] = (1ULL << (qbits - 64)) - 1;
                    }
                    /* span = (rem + maxq) >>> 116 */
                    u192 ssum = u192_addK2(rem, maxq);
                    uint64_t span = u192_top29(ssum);
                    uint64_t cnt = span + 1;
                    key_ins += cnt;
                    pwork += cnt;
                    for (uint64_t j = 0; j < cnt; j++) {
                        uint64_t k = (k_lo + j) & maskW;
                        setbit(b1, h1(k));
                        setbit(b2, h2(k));
                        setbit(b3, h3(k));
                        setbit(b4, h4(k));
                        setbit(b5, h5(k));
                    }
                    bcur = u320_shr(bcur, 1);
                }
            }
            L_pair_work[i * 122 + s2] = pwork;
        }
    }
    size_t pop1 = 0, pop2 = 0, pop3 = 0, pop4 = 0, pop5 = 0;
    for (int j = 0; j < BBYTES; j++) {
        pop1 += __builtin_popcount(b1[j]); pop2 += __builtin_popcount(b2[j]);
        pop3 += __builtin_popcount(b3[j]); pop4 += __builtin_popcount(b4[j]);
        pop5 += __builtin_popcount(b5[j]);
    }
    printf("Stage 1: L_count = %llu, key_ins = %llu, bloom pops = %.3f/%.3f/%.3f/%.3f/%.3f\n",
           (unsigned long long)L_count, (unsigned long long)key_ins,
           pop1/8388608.0, pop2/8388608.0, pop3/8388608.0, pop4/8388608.0, pop5/8388608.0);

    /* ===== STAGE 2: Scan ALL R-Cases A, B, C, D and collect survivors ===== */
    /* R-Case A: 4 values {0, 2^143, 2^144, 3*2^143} */
    for (uint64_t m = 0; m < 4; m++) {
        u192 rval = {{0, 0, m << 15}}; /* 143 - 128 = 15 */
        add_surv(rval);
    }
    /* R-Case B: s3 in [3..142]:
     *   - s3 + l3 >= 145: {uR[s3], uR[s3] + 2^144}
     *   - 1 <= l3 < 145 - s3: {(uR[s3] - 2^l3 * uR[s3]), + 2^144} */
    const u192 bit144 = {{0, 0, 1ULL << 16}};
    for (int s3 = S3_MIN; s3 < KP_BITS; s3++) {
        u192 u3 = uR[s3];
        add_surv(u3);
        add_surv(u192_addK2(u3, bit144));
        for (int l3 = 1; l3 < K2P_BITS - s3; l3++) {
            u192 rv = u192_subK2(u3, u192_shlK2(u3, l3));
            add_surv(rv);
            add_surv(u192_addK2(rv, bit144));
        }
    }
    /* R-Case C & D: S3_MIN <= s3 < s4 < 143 */
    static uint64_t R_pair_work[KP_BITS * KP_BITS];
    memset(R_pair_work, 0, sizeof(R_pair_work));
    uint64_t R_main_count = 0;
    uint64_t sweep_hits_verified = 0;
    const uint64_t maskW4 = (1ULL << W4_BITS) - 1;
    const uint64_t twoW4 = 1ULL << W4_BITS;

    for (int s3 = S3_MIN; s3 < KP_BITS - 1; s3++) {
        u192 u3 = uR[s3];
        for (int s4 = s3 + 1; s4 < KP_BITS; s4++) {
            u192 u4 = uR[s4];
            u192 diff = u192_subK2(u4, u3);
            uint64_t pwork = 0;
            /* R-Case C: 1 <= l3 < 145 - s3, A = u3 + 2^l3 * (u4 - u3) */
            for (int l3 = 1; l3 < K2P_BITS - s3; l3++) {
                u192 A = u192_addK2(u3, u192_shlK2(diff, l3));
                add_surv(A);
                /* R-Case D: l3 + 1 <= f < 145 - s4 */
                int f_lo = l3 + 1;
                int f_hi = K2P_BITS - s4; /* exclusive */
                if (f_lo >= f_hi) continue;
                pwork += (uint64_t)(f_hi - f_lo);
                R_main_count += (uint64_t)(f_hi - f_lo);

                /* Exact check AND verify 4-guard-bit sweep matches 100%! */
                uint64_t Ahi4 = u192_top33(A);
                int f_mid = (f_hi < R4_SHIFT + 1) ? f_hi : (R4_SHIFT + 1);
                /* Sweep region f in [f_lo, f_mid): e = 112 - f in [112 - (f_mid - 1), 112 - f_lo] */
                for (int f = f_lo; f < f_mid; f++) {
                    u192 rval = u192_subK2(A, u192_shlK2(u4, f));
                    uint64_t true_k = u192_top29(rval);
                    uint64_t Vhi4 = u192_word62(u4, R4_SHIFT - f) & maskW4;
                    uint64_t d = (Ahi4 + twoW4 - Vhi4) & maskW4;
                    uint64_t k_est = d >> 4;
                    if ((d & 15) != 0) {
                        assert(k_est == true_k);
                    } else {
                        uint64_t k_m1 = (k_est + (1ULL << W_BITS) - 1) & maskW;
                        assert(true_k == k_est || true_k == k_m1);
                    }
                    if (bloom_active(true_k)) {
                        add_surv(rval);
                        sweep_hits_verified++;
                    }
                }
                /* Tail region f in [f_tail, f_hi) */
                int f_tail = (f_lo > f_mid) ? f_lo : f_mid;
                for (int f = f_tail; f < f_hi; f++) {
                    u192 rval = u192_subK2(A, u192_shlK2(u4, f));
                    add_surv(rval);
                }
            }
            R_pair_work[s3 * KP_BITS + s4] = pwork;
        }
    }
    printf("Stage 2: R_main = %llu, sweep_hits = %llu, raw_surv = %zu\n",
           (unsigned long long)R_main_count, (unsigned long long)sweep_hits_verified, n_surv);

    /* Sort & deduplicate surv by (slot, val) */
    qsort(surv, n_surv, sizeof(EntryR), cmp_entry);
    size_t n_uniq = 0;
    for (size_t i = 0; i < n_surv; i++) {
        if (n_uniq == 0 || !u192_eq(surv[i].val, surv[n_uniq - 1].val) || surv[i].slot != surv[n_uniq - 1].slot) {
            surv[n_uniq++] = surv[i];
        }
    }
    n_surv = n_uniq;
    printf("Stage 2: unique T_R entries = %zu\n", n_surv);

    /* Build T_R Lookup.Data (offsets: 65536 x 40 bits, present: 262144 bits, values: n_surv x 145 bits, presR: 2^20 bits) */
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
    for (uint32_t sl = 0; sl < TR_NSLOT; sl++) {
        if (slot_cnt[sl] > max_slot_cnt) max_slot_cnt = slot_cnt[sl];
    }
    printf("T_R max_slot_cnt = %u (must be <= 56 for 145-bit slab!)\n", max_slot_cnt);
    assert(max_slot_cnt <= 56);

    /* Pack T_R values with slab alignment safety:
     * In RiseSource.Lookup.slab(z, bit_off):
     *   bit_off % 8192 + cnt * 145 <= 16384!
     * Since max_slot_cnt <= 56, 56 * 145 = 8120 <= 8192, so bit_off % 8192 + 8120 <= 8191 + 8120 = 16311 <= 16384 ALWAYS!!
     * Zero padding needed! */
    assert(8191 + (size_t)max_slot_cnt * K2P_BITS <= 16384);

    size_t val_bits = n_surv * K2P_BITS;
    size_t val_bytes = (val_bits + 7) / 8;
    uint8_t *tr_values = (uint8_t *)calloc(val_bytes + 8, 1);
    assert(tr_values != NULL);
    for (size_t i = 0; i < n_surv; i++) {
        pack_bits(tr_values, i * K2P_BITS, surv[i].val.w, K2P_BITS);
    }

    size_t off_bits = (size_t)TR_NSLOT * 40;
    size_t off_bytes = (off_bits + 7) / 8;
    uint8_t *tr_offsets = (uint8_t *)calloc(off_bytes + 8, 1);
    assert(tr_offsets != NULL);
    for (uint32_t sl = 0; sl < TR_NSLOT; sl++) {
        uint64_t bit_off = (uint64_t)slot_start[sl] * K2P_BITS;
        uint64_t entry40 = (bit_off << 10) | (uint64_t)slot_cnt[sl];
        assert(slot_cnt[sl] < 1024);
        assert(entry40 < (1ULL << 40));
        pack_bits(tr_offsets, (size_t)sl * 40, &entry40, 40);
    }

    /* ===== STAGE 3 SELF-CHECK IN C ===== */
    uint64_t stg3_presR_hits = 0, stg3_q_hits = 0;
    for (int i = 0; i < 31; i++) {
        int s1 = 1 + G_STEP * i;
        u320 u1 = uP[s1];
        u320 oneA = u320_subP(u1, u320_from(1));
        for (int s2 = s1 + 1; s2 < 122; s2++) {
            u320 u2 = uP[s2];
            u192 u2R = uR[s2];
            u320 stepZ = u320_subP(u2, u1);
            int max_f2 = NP_BITS - s2 - 1;
            if (max_f2 < 2) continue;
            for (int f1 = 1; f1 < max_f2; f1++) {
                u320 base = u320_addP(oneA, u320_shlP(stepZ, f1));
                u320 bcur = u320_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    u192 b145 = u192_from_u320(bcur);
                    u192 neg_hi = u192_subK2(u2R, b145);
                    uint64_t k_lo = u192_top29(neg_hi);
                    u192 rem = neg_hi;
                    rem.w[1] &= (1ULL << 52) - 1;
                    rem.w[2] = 0;
                    int qbits = NP_BITS - f2;
                    u192 maxq = {{0,0,0}};
                    if (qbits <= 64) maxq.w[0] = (qbits == 64) ? ~0ULL : ((1ULL << qbits) - 1);
                    else { maxq.w[0] = ~0ULL; maxq.w[1] = (1ULL << (qbits - 64)) - 1; }
                    u192 ssum = u192_addK2(rem, maxq);
                    uint64_t cnt = u192_top29(ssum) + 1;
                    for (uint64_t j = 0; j < cnt; j++) {
                        uint64_t k = (k_lo + j) & maskW;
                        uint32_t buck = buckR(k);
                        if (!getbit(presR, hR(k)) || !getbit(tr_present, buck)) continue;
                        stg3_presR_hits++;
                        uint32_t sl = buck >> TR_DROP;
                        for (uint32_t t = 0; t < slot_cnt[sl]; t++) {
                            u192 rv = surv[slot_start[sl] + t].val;
                            u192 q = u192_subK2(rv, neg_hi);
                            /* Check q < 2^(124 - f2) */
                            bool q_ok = (q.w[2] == 0);
                            if (q_ok) {
                                __uint128_t q128 = ((__uint128_t)q.w[1] << 64) | q.w[0];
                                __uint128_t bound = ((__uint128_t)1) << qbits;
                                if (q128 < bound) {
                                    stg3_q_hits++;
                                    __uint128_t L_lo = (((__uint128_t)base.w[1] << 64) | base.w[0]) & ((((__uint128_t)1) << f2) - 1);
                                    __uint128_t xp = (q128 << f2) + L_lo;
                                    assert(restore5_check(xp, T_SHIFT));
                                }
                            }
                        }
                    }
                    bcur = u320_shr(bcur, 1);
                }
            }
        }
    }
    printf("Stage 3 self-check PASS! presR+active hits = %llu, q_hits = %llu, restore5_calls = %d, max_steps5 = %d\n",
           (unsigned long long)stg3_presR_hits, (unsigned long long)stg3_q_hits,
           restore5_calls, max_steps5_seen);
    assert(max_steps5_seen == 145);

    /* ===== EMIT Data.lean ===== */
    /* Pack inv table: 143 x 268 bits */
    size_t inv_bits = (size_t)KP_BITS * P_PREC;
    size_t inv_bytes = (inv_bits + 7) / 8;
    uint8_t *inv_buf = (uint8_t *)calloc(inv_bytes + 8, 1);
    for (int i = 0; i < KP_BITS; i++) {
        pack_bits(inv_buf, (size_t)i * P_PREC, uP[i].w, P_PREC);
    }

    write_bin_file("Five122/bin/inv.bin", inv_buf, inv_bytes);
    write_bin_file("Five122/bin/b1.bin", b1, BBYTES);
    write_bin_file("Five122/bin/b2.bin", b2, BBYTES);
    write_bin_file("Five122/bin/b3.bin", b3, BBYTES);
    write_bin_file("Five122/bin/b4.bin", b4, BBYTES);
    write_bin_file("Five122/bin/b5.bin", b5, BBYTES);
    write_bin_file("Five122/bin/presR.bin", presR, RBYTES);
    write_bin_file("Five122/bin/tr_present.bin", tr_present, TR_NBUCK / 8);
    write_bin_file("Five122/bin/tr_offsets.bin", tr_offsets, off_bytes);
    write_bin_file("Five122/bin/tr_values.bin", tr_values, val_bytes);

    FILE *fp = fopen("Five122/Data.lean", "w");
    assert(fp != NULL);
    fprintf(fp, "import Five122.Kernel\nimport Five122.Loader\n\n");
    fprintf(fp, "namespace Five122\n\n");
    fprintf(fp, "def invNat    : Nat := binNat%% \"Five122/bin/inv.bin\"\n");
    fprintf(fp, "def bloomB1   : Nat := binNat%% \"Five122/bin/b1.bin\"\n");
    fprintf(fp, "def bloomB2   : Nat := binNat%% \"Five122/bin/b2.bin\"\n");
    fprintf(fp, "def bloomB3   : Nat := binNat%% \"Five122/bin/b3.bin\"\n");
    fprintf(fp, "def bloomB4   : Nat := binNat%% \"Five122/bin/b4.bin\"\n");
    fprintf(fp, "def bloomB5   : Nat := binNat%% \"Five122/bin/b5.bin\"\n");
    fprintf(fp, "def bloomL    : Bloom5 := ⟨bloomB1, bloomB2, bloomB3, bloomB4, bloomB5⟩\n");
    fprintf(fp, "def presRNat  : Nat := binNat%% \"Five122/bin/presR.bin\"\n");
    fprintf(fp, "def trPresent : Nat := binNat%% \"Five122/bin/tr_present.bin\"\n");
    fprintf(fp, "def trOffsets : Nat := binNat%% \"Five122/bin/tr_offsets.bin\"\n");
    fprintf(fp, "def trValues  : Nat := binNat%% \"Five122/bin/tr_values.bin\"\n");
    fprintf(fp, "def trData    : Collatz.FourRise.Data := ⟨invNat, trPresent, trOffsets, trValues, 2⟩\n");
    fprintf(fp, "def tableR    : TableR := ⟨trData, presRNat⟩\n\n");
    fprintf(fp, "end Five122\n");
    fclose(fp);
    printf("Wrote Five122/bin/*.bin and Five122/Data.lean\n");

    /* ===== EMIT BALANCED SLICE FILES ===== */
    /* Helper to split array of work[0..N-1] into K slices */
    /* Stage 1: 12 slices over 0..3782, each split into 4 sub-theorems */
    const int NS1 = 12;
    int s1_bounds[13];
    s1_bounds[0] = 0; s1_bounds[NS1] = 31 * 122;
    {
        uint64_t tot = 0;
        for (int p = 0; p < 31 * 122; p++) tot += L_pair_work[p];
        uint64_t acc = 0;
        int k = 1;
        for (int p = 0; p < 31 * 122 && k < NS1; p++) {
            acc += L_pair_work[p];
            if (acc * (uint64_t)NS1 >= tot * (uint64_t)k) {
                s1_bounds[k++] = p + 1;
            }
        }
        while (k < NS1) s1_bounds[k++] = 31 * 122;
    }
    for (int s = 0; s < NS1; s++) {
        char fname[128];
        snprintf(fname, sizeof(fname), "Five122/Stage1_%02d.lean", s);
        FILE *sf = fopen(fname, "w"); assert(sf);
        int lo = s1_bounds[s], hi = s1_bounds[s + 1];
        /* Split [lo, hi) into 4 sub-chunks by work */
        uint64_t stot = 0;
        for (int p = lo; p < hi; p++) stot += L_pair_work[p];
        int sub[5]; sub[0] = lo; sub[4] = hi;
        uint64_t acc = 0; int k = 1;
        for (int p = lo; p < hi && k < 4; p++) {
            acc += L_pair_work[p];
            if (acc * 4 >= stot * (uint64_t)k) sub[k++] = p + 1;
        }
        while (k < 4) sub[k++] = hi;
        fprintf(sf, "import Five122.Data\n\nnamespace Five122\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < 4; c++) {
            fprintf(sf, "private theorem s1_%02d_%d : pureInterval (checkStage1Pair invNat bloomL) %d %d = true := by decide +kernel\n",
                    s, c, sub[c], sub[c + 1]);
        }
        fprintf(sf, "\ntheorem stage1_%02d : PureDone (checkStage1Pair invNat bloomL) %d %d :=\n", s, lo, hi);
        fprintf(sf, "  ((pureOfInterval s1_%02d_0).append (pureOfInterval s1_%02d_1)).append\n", s, s);
        fprintf(sf, "    ((pureOfInterval s1_%02d_2).append (pureOfInterval s1_%02d_3))\n\nend Five122\n", s, s);
        fclose(sf);
    }

    /* Stage 2: 16 slices over 0..20449, each split into 6 sub-theorems */
    const int NS2 = 16;
    int s2_bounds[17];
    s2_bounds[0] = 0; s2_bounds[NS2] = KP_BITS * KP_BITS;
    {
        uint64_t tot = 0;
        for (int p = 0; p < KP_BITS * KP_BITS; p++) tot += R_pair_work[p];
        uint64_t acc = 0; int k = 1;
        for (int p = 0; p < KP_BITS * KP_BITS && k < NS2; p++) {
            acc += R_pair_work[p];
            if (acc * (uint64_t)NS2 >= tot * (uint64_t)k) s2_bounds[k++] = p + 1;
        }
        while (k < NS2) s2_bounds[k++] = KP_BITS * KP_BITS;
    }
    for (int s = 0; s < NS2; s++) {
        char fname[128];
        snprintf(fname, sizeof(fname), "Five122/Stage2_%02d.lean", s);
        FILE *sf = fopen(fname, "w"); assert(sf);
        int lo = s2_bounds[s], hi = s2_bounds[s + 1];
        uint64_t stot = 0;
        for (int p = lo; p < hi; p++) stot += R_pair_work[p];
        int sub[7]; sub[0] = lo; sub[6] = hi;
        uint64_t acc = 0; int k = 1;
        for (int p = lo; p < hi && k < 6; p++) {
            acc += R_pair_work[p];
            if (acc * 6 >= stot * (uint64_t)k) sub[k++] = p + 1;
        }
        while (k < 6) sub[k++] = hi;
        fprintf(sf, "import Five122.Data\n\nnamespace Five122\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < 6; c++) {
            fprintf(sf, "private theorem s2_%02d_%d : pureInterval (checkStage2Pair invNat bloomL tableR) %d %d = true := by decide +kernel\n",
                    s, c, sub[c], sub[c + 1]);
        }
        fprintf(sf, "\ntheorem stage2_%02d : PureDone (checkStage2Pair invNat bloomL tableR) %d %d :=\n", s, lo, hi);
        fprintf(sf, "  (((pureOfInterval s2_%02d_0).append (pureOfInterval s2_%02d_1)).append (pureOfInterval s2_%02d_2)).append\n", s, s, s);
        fprintf(sf, "    (((pureOfInterval s2_%02d_3).append (pureOfInterval s2_%02d_4)).append (pureOfInterval s2_%02d_5))\n\nend Five122\n", s, s, s);
        fclose(sf);
    }

    /* Stage 3: 8 slices over 0..3782, each split into 4 sub-theorems */
    const int NS3 = 8;
    int s3_bounds[9];
    s3_bounds[0] = 0; s3_bounds[NS3] = 31 * 122;
    {
        uint64_t tot = 0;
        for (int p = 0; p < 31 * 122; p++) tot += L_pair_work[p];
        uint64_t acc = 0; int k = 1;
        for (int p = 0; p < 31 * 122 && k < NS3; p++) {
            acc += L_pair_work[p];
            if (acc * (uint64_t)NS3 >= tot * (uint64_t)k) s3_bounds[k++] = p + 1;
        }
        while (k < NS3) s3_bounds[k++] = 31 * 122;
    }
    for (int s = 0; s < NS3; s++) {
        char fname[128];
        snprintf(fname, sizeof(fname), "Five122/Stage3_%02d.lean", s);
        FILE *sf = fopen(fname, "w"); assert(sf);
        int lo = s3_bounds[s], hi = s3_bounds[s + 1];
        uint64_t stot = 0;
        for (int p = lo; p < hi; p++) stot += L_pair_work[p];
        int sub[5]; sub[0] = lo; sub[4] = hi;
        uint64_t acc = 0; int k = 1;
        for (int p = lo; p < hi && k < 4; p++) {
            acc += L_pair_work[p];
            if (acc * 4 >= stot * (uint64_t)k) sub[k++] = p + 1;
        }
        while (k < 4) sub[k++] = hi;
        fprintf(sf, "import Five122.Data\n\nnamespace Five122\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < 4; c++) {
            fprintf(sf, "private theorem s3_%02d_%d : pureInterval (checkStage3Pair invNat tableR) %d %d = true := by decide +kernel\n",
                    s, c, sub[c], sub[c + 1]);
        }
        fprintf(sf, "\ntheorem stage3_%02d : PureDone (checkStage3Pair invNat tableR) %d %d :=\n", s, lo, hi);
        fprintf(sf, "  ((pureOfInterval s3_%02d_0).append (pureOfInterval s3_%02d_1)).append\n", s, s);
        fprintf(sf, "    ((pureOfInterval s3_%02d_2).append (pureOfInterval s3_%02d_3))\n\nend Five122\n", s, s);
        fclose(sf);
    }

    /* Emit Boundary.lean */
    FILE *bf = fopen("Five122/Boundary.lean", "w"); assert(bf);
    fprintf(bf, "import Five122.Data\n\nnamespace Five122\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
    fprintf(bf, "theorem inv_ok : checkInv5 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem cap2_125_ok : checkCap2_125 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case2_a : pureInterval (checkBoundary2Pair invNat) 0 800 = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case2_b : pureInterval (checkBoundary2Pair invNat) 800 1800 = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case2_c : pureInterval (checkBoundary2Pair invNat) 1800 3813 = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 3813 :=\n");
    fprintf(bf, "  ((pureOfInterval bound_case2_a).append (pureOfInterval bound_case2_b)).append (pureOfInterval bound_case2_c)\n");
    fprintf(bf, "theorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel\n\n");
    fprintf(bf, "end Five122\n");
    fclose(bf);

    /* Emit Slices.lean combining all slices (still zero Mathlib!) */
    FILE *cf = fopen("Five122/Slices.lean", "w"); assert(cf);
    fprintf(cf, "import Five122.Boundary\n");
    for (int s = 0; s < NS1; s++) fprintf(cf, "import Five122.Stage1_%02d\n", s);
    for (int s = 0; s < NS2; s++) fprintf(cf, "import Five122.Stage2_%02d\n", s);
    for (int s = 0; s < NS3; s++) fprintf(cf, "import Five122.Stage3_%02d\n", s);
    fprintf(cf, "\nnamespace Five122\n\n");

    fprintf(cf, "theorem stage1_all : PureDone (checkStage1Pair invNat bloomL) 0 3782 :=\n  ");
    for (int s = 0; s < NS1 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage1_00");
    for (int s = 1; s < NS1; s++) fprintf(cf, ".append stage1_%02d)", s);
    fprintf(cf, "\n\n");

    fprintf(cf, "theorem stage2_all : PureDone (checkStage2Pair invNat bloomL tableR) 0 20449 :=\n  ");
    for (int s = 0; s < NS2 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage2_00");
    for (int s = 1; s < NS2; s++) fprintf(cf, ".append stage2_%02d)", s);
    fprintf(cf, "\n\n");

    fprintf(cf, "theorem stage3_all : PureDone (checkStage3Pair invNat tableR) 0 3782 :=\n  ");
    for (int s = 0; s < NS3 - 1; s++) fprintf(cf, "(");
    fprintf(cf, "stage3_00");
    for (int s = 1; s < NS3; s++) fprintf(cf, ".append stage3_%02d)", s);
    fprintf(cf, "\n\nend Five122\n");
    fclose(cf);

    printf("All slice files emitted cleanly!\n");
    free(surv); free(tr_values); free(tr_offsets); free(inv_buf);
    return 0;
}
