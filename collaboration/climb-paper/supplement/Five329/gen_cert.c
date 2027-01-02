/*
 * gen_cert.c — Exact certificate generator & complete self-verifier for NextRise.complete329
 *
 * Proves: ∀ odd x < 2^329, RunBridge.count 5 x > 356 → x ∈ NextRise.exceptions329 (6 entries).
 *
 * Parameters (T = 3, G = 4 shift normalization — exact G = T + 1, optimal K2' - N' = 25 balance):
 *   N = 329, B = 356 (K = 357), T = 3 (G = 4, 3^3 = 27 <= 4 * 2^3 = 32 => dN = 2)
 *   N' = 331, K' = 354, K2' = 356, P = 686 (= N' + K2' - 1)
 *   s3_min = 12 (unshifted via Cap 2 333 345, exact max 342, zero exceptions) => s3_min' = 9
 *   s4_min = 20 (unshifted via Cap 1 four_blocks_rise_lt_337, pure arithmetic) => s4_min' = 17
 *   w = 35 (r = 321), 4 guard bits => w4 = 39 (r4 = 317), chunk span = 23 (62 - 39)
 *   5 Bloom filters on L keys: M = 2^29 bits (64 MB each, bmask = 536870911, fill ~0.215 => 1.275 probes/step,
 *        keeps tr_values.bin ~32 MB, strictly below Lean 4's default 128 MB LEAN_NAT_MAX_SIZE!)
 *   T_R: indexed by buckR(k) (23-bit, drop = 2 => 2,097,152 slots, 48-bit offset|count entries),
 *        356-bit entries, plus INDEPENDENT presR hash hR(k) into [0, 2^25) (4 MB).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#include <assert.h>
#include <sys/stat.h>

#define N_BITS     329
#define B_CAP      356
#define K_TARGET   357
#define T_SHIFT    3
#define G_STRIDE   4
#define NP_BITS    331
#define KP_BITS    354
#define K2P_BITS   356
#define P_PREC     686
#define CAP2_BITS  333
#define CAP2_BOUND 345
#define S3_MIN     9      /* 12 - 3 */
#define S4_MIN     17     /* 20 - 3 */
#define N_I        83     /* ceil((331 - 1) / 4) = 83: s1 = 1 + 4*i in {1,5,...,329} */

#define W_BITS     35
#define R_SHIFT    321
#define W4_BITS    39
#define R4_SHIFT   317
#define SPAN62     23     /* 62 - 39 */

#define BMASK      536870911ULL    /* 2^29 - 1 */
#define BBYTES     (1U << 26)      /* 64 MB per Bloom filter */
#define RMASK      33554431ULL     /* 2^25 - 1 */
#define RBYTES     (1U << 22)      /* 4 MB presR */
#define TR_NBUCK   (1U << 23)      /* 8,388,608 buckets (1 MB tr_present) */
#define TR_DROP    2
#define TR_NSLOT   (TR_NBUCK >> TR_DROP) /* 2,097,152 slots (12 MB tr_offsets, 48-bit each) */

/* Slice counts for parallel Lean kernel builds (tunable without touching Bridge.lean!)
 * Sub-theorem counts tuned by Lean 4.38.0-rc2 kernel microbenchmark: keeping ~60k–120k
 * probes per sub-theorem avoids WHNF cache thrashing (1.87x speedup & ~6x lower RAM). */
#define NS1        32
#define SUB1       64
#define NS2        64
#define SUB2       96
#define NS3        32
#define SUB3       64

typedef unsigned __int128 u128;

/* ===== Exact 768-bit unsigned arithmetic (12 limbs; covers P = 686 = 10*64 + 46 & 5-rise replay < 2^540) ===== */
typedef struct { uint64_t w[12]; } u768;

static inline u768 u768_zero(void) { u768 a = {{0}}; return a; }
static inline u768 u768_from(uint64_t v) { u768 a = {{v,0,0,0,0,0,0,0,0,0,0,0}}; return a; }
static inline void u768_maskP(u768 *a) {
    /* P = 686 = 10 * 64 + 46 */
    a->w[10] &= (1ULL << 46) - 1;
    a->w[11] = 0;
}
static inline u768 u768_addP(u768 a, u768 b) {
    u768 r; u128 c = 0;
    for (int i = 0; i < 11; i++) { c += (u128)a.w[i] + b.w[i]; r.w[i] = (uint64_t)c; c >>= 64; }
    r.w[11] = 0; u768_maskP(&r); return r;
}
static inline u768 u768_subP(u768 a, u768 b) {
    u768 r; uint64_t brw = 0;
    for (int i = 0; i < 11; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi; brw = brw1 + brw2;
    }
    r.w[11] = 0; u768_maskP(&r); return r;
}
static inline u768 u768_shlP(u768 a, int s) {
    u768 r = u768_zero();
    if (s >= P_PREC) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 10; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u768_maskP(&r); return r;
}
static inline u768 u768_shr(u768 a, int s) {
    u768 r = u768_zero();
    if (s >= 768) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 0; i + ws < 12; i++) {
        uint64_t v = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 12) v |= a.w[i + ws + 1] << (64 - bs);
        r.w[i] = v;
    }
    return r;
}
static inline u768 u768_mulP_u64(u768 a, uint64_t m) {
    u768 r; u128 c = 0;
    for (int i = 0; i < 11; i++) { c += (u128)a.w[i] * m; r.w[i] = (uint64_t)c; c >>= 64; }
    r.w[11] = 0; u768_maskP(&r); return r;
}
static inline u768 u768_mulP(u768 a, u768 b) {
    u768 r = u768_zero();
    for (int i = 0; i < 11; i++) {
        u128 c = 0;
        for (int j = 0; i + j < 11; j++) {
            c += (u128)r.w[i + j] + (u128)a.w[i] * b.w[j];
            r.w[i + j] = (uint64_t)c;
            c >>= 64;
        }
    }
    u768_maskP(&r); return r;
}
static inline u768 u768_invP(u768 a) {
    /* Hensel lift 3^{-1} mod 2^686 */
    u768 x = u768_from(1);
    u768 two = u768_from(2);
    for (int step = 0; step < 11; step++) {
        u768 ax = u768_mulP(a, x);
        u768 factor = u768_subP(two, ax);
        x = u768_mulP(x, factor);
    }
    return x;
}
static inline bool u768_eq(u768 a, u768 b) {
    for (int i = 0; i < 12; i++) if (a.w[i] != b.w[i]) return false;
    return true;
}

/* ===== Exact 384-bit unsigned arithmetic (6 limbs; covers K2' = 356 = 5*64 + 36, CAP2 = 333, NP = 331) ===== */
typedef struct { uint64_t w[6]; } u384;

static inline u384 u384_zero(void) { u384 a = {{0}}; return a; }
static inline u384 u384_from768(u768 a) {
    u384 r = {{a.w[0], a.w[1], a.w[2], a.w[3], a.w[4], a.w[5] & ((1ULL << 36) - 1)}};
    return r;
}
static inline void u384_maskK2(u384 *a) { a->w[5] &= (1ULL << 36) - 1; }
static inline void u384_maskNP(u384 *a) { a->w[5] &= (1ULL << 11) - 1; }
static inline void u384_mask333(u384 *a) { a->w[5] &= (1ULL << 13) - 1; }
static inline u384 u384_add(u384 a, u384 b) {
    u384 r; u128 c = 0;
    for (int i = 0; i < 6; i++) { c += (u128)a.w[i] + b.w[i]; r.w[i] = (uint64_t)c; c >>= 64; }
    return r;
}
static inline u384 u384_addK2(u384 a, u384 b) { u384 r = u384_add(a, b); u384_maskK2(&r); return r; }
static inline u384 u384_subK2(u384 a, u384 b) {
    u384 r; uint64_t brw = 0;
    for (int i = 0; i < 6; i++) {
        uint64_t bi = b.w[i] + brw;
        uint64_t brw1 = (bi < b.w[i]) ? 1 : 0;
        uint64_t brw2 = (a.w[i] < bi) ? 1 : 0;
        r.w[i] = a.w[i] - bi; brw = brw1 + brw2;
    }
    u384_maskK2(&r); return r;
}
static inline u384 u384_shl1K2(u384 a) {
    u384 r;
    r.w[5] = ((a.w[5] << 1) | (a.w[4] >> 63)) & ((1ULL << 36) - 1);
    r.w[4] = (a.w[4] << 1) | (a.w[3] >> 63);
    r.w[3] = (a.w[3] << 1) | (a.w[2] >> 63);
    r.w[2] = (a.w[2] << 1) | (a.w[1] >> 63);
    r.w[1] = (a.w[1] << 1) | (a.w[0] >> 63);
    r.w[0] = a.w[0] << 1;
    return r;
}
static inline u384 u384_shlK2(u384 a, int s) {
    u384 r = u384_zero();
    if (s >= K2P_BITS) return r;
    int ws = s >> 6, bs = s & 63;
    for (int i = 5; i >= ws; i--) {
        uint64_t v = a.w[i - ws] << bs;
        if (bs && i - ws - 1 >= 0) v |= a.w[i - ws - 1] >> (64 - bs);
        r.w[i] = v;
    }
    u384_maskK2(&r); return r;
}
static inline uint64_t u384_key(u384 a) {
    /* Extract bits [321, 356) = w[5] >> 1 (35 bits!) */
    return (a.w[5] >> 1) & ((1ULL << 35) - 1);
}
static inline uint64_t u384_hi4(u384 a) {
    /* Extract bits [317, 356) = 39 bits: top 3 bits of w[4] and 36 bits of w[5] */
    return ((a.w[4] >> 61) | (a.w[5] << 3)) & ((1ULL << 39) - 1);
}
static inline uint64_t u384_word62(u384 a, int sh) {
    /* Extract 62 bits starting at bit sh (0 <= sh <= 317) */
    int ws = sh >> 6, bs = sh & 63;
    uint64_t lo = (ws < 6) ? (a.w[ws] >> bs) : 0;
    uint64_t hi = (bs && ws + 1 < 6) ? (a.w[ws + 1] << (64 - bs)) : 0;
    return (lo | hi) & ((1ULL << 62) - 1);
}
static inline bool u384_eq(u384 a, u384 b) {
    return a.w[0]==b.w[0] && a.w[1]==b.w[1] && a.w[2]==b.w[2] &&
           a.w[3]==b.w[3] && a.w[4]==b.w[4] && a.w[5]==b.w[5];
}
static inline int u384_cmp(u384 a, u384 b) {
    for (int i = 5; i >= 0; i--) {
        if (a.w[i] < b.w[i]) return -1;
        if (a.w[i] > b.w[i]) return 1;
    }
    return 0;
}

/* ===== Exact unboxed 62-bit multiplicative hashes on 35-bit keys (matches Five329/Kernel.lean bit-for-bit!) ===== */
static inline uint64_t h1(uint64_t k) { return ((k * 82951123ULL) >> 12) & BMASK; }
static inline uint64_t h2(uint64_t k) { return ((k * 101480753ULL) >> 15) & BMASK; }
static inline uint64_t h3(uint64_t k) { return ((k * 115852391ULL) >> 18) & BMASK; }
static inline uint64_t h4(uint64_t k) { return ((k * 91815599ULL) >> 21) & BMASK; }
static inline uint64_t h5(uint64_t k) { return ((k * 121942357ULL) >> 24) & BMASK; }
static inline uint64_t hR(uint64_t k) { return ((k * 110966063ULL) >> 16) & RMASK; }
static inline uint64_t buckR(uint64_t k) { return ((k * 97591223ULL) >> 19) & (TR_NBUCK - 1); }

/* ===== NextRise.exceptions329 (6 entries, exact verbatim hex) ===== */
static const char *EXC329_HEX[6] = {
    "1bfb94616a54ee28785d12769ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff",
    "12a7b840f18df41afae8b6f9bffffffffffffffffffffffffffffffffffffffffffffffffffffffffff",
    "16e574d5c541be82aa50142f3b9d89ffbb4fdd06e0edad401aae9ffffffffffffffffffffffffffffff",
    "18dfa0569767f023f936494cfffffffffffffffffffffffffffffffffffffffffffffffffffffffffff",
    "1f24aaf1afd0f820148a5b291454bc0867f41886d3098e8c4331e4ab9b29bffffffffffffffffffffff",
    "c6fd02b4bb3f811fc9b24a67ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
};
static u384 exc329_val[6];

static u384 parse_hex_u384(const char *hex) {
    u384 r = u384_zero();
    size_t len = strlen(hex);
    for (size_t i = 0; i < len; i++) {
        char c = hex[i];
        uint64_t d = (c >= '0' && c <= '9') ? (uint64_t)(c - '0')
                   : (c >= 'a' && c <= 'f') ? (uint64_t)(c - 'a' + 10)
                   : (uint64_t)(c - 'A' + 10);
        uint64_t carry = d;
        for (int j = 0; j < 6; j++) {
            uint64_t next = r.w[j] >> 60;
            r.w[j] = (r.w[j] << 4) | carry;
            carry = next;
        }
        assert(carry == 0);
    }
    return r;
}

static inline int is_exc329(u384 z) {
    for (int i = 0; i < 6; i++) if (u384_eq(z, exc329_val[i])) return i;
    return -1;
}
static inline bool lt_twoN329(u384 z) {
    /* z < 2^329 <=> w[5] < 2^9 (= 512) */
    return z.w[5] < (1ULL << 9);
}

/* Exact multi-rise Collatz step count on u768 */
static int u768_ctz(u768 a) {
    for (int i = 0; i < 12; i++) if (a.w[i]) return i * 64 + __builtin_ctzll(a.w[i]);
    return 768;
}
static u768 u768_add1(u768 a) {
    u128 c = 1;
    for (int i = 0; i < 12; i++) { c += a.w[i]; a.w[i] = (uint64_t)c; c >>= 64; }
    assert(c == 0);
    return a;
}
static u768 u768_sub1(u768 a) {
    uint64_t brw = 1;
    for (int i = 0; i < 12; i++) {
        uint64_t v = a.w[i];
        a.w[i] = v - brw;
        brw = (v < brw) ? 1 : 0;
    }
    assert(brw == 0);
    return a;
}
static u768 u768_mul3(u768 a) {
    u128 c = 0;
    for (int i = 0; i < 12; i++) { c += (u128)a.w[i] * 3; a.w[i] = (uint64_t)c; c >>= 64; }
    assert(c == 0);
    return a;
}
static int exact_steps(u384 x0, int nrises) {
    u768 x = u768_zero();
    for (int i = 0; i < 6; i++) x.w[i] = x0.w[i];
    int tot = 0;
    for (int r = 0; r < nrises; r++) {
        u768 xp1 = u768_add1(x);
        int a = u768_ctz(xp1);
        tot += a;
        if (r == nrises - 1) break;
        u768 w = u768_shr(xp1, a);
        for (int k = 0; k < a; k++) w = u768_mul3(w);
        u768 z = u768_sub1(w);
        int l = u768_ctz(z);
        x = u768_shr(z, l);
    }
    return tot;
}

/* Backward restore matching Five329/Kernel.lean restore5 3 */
static uint64_t exc_seen_mask = 0;
static int max_non_exc_steps = 0;
static uint64_t total_replays = 0;

static bool valid_start329(u384 z) {
    if ((z.w[0] & 1ULL) == 0) return true;
    if (!lt_twoN329(z)) return true;
    int ei = is_exc329(z);
    if (ei >= 0) { exc_seen_mask |= (1ULL << ei); return true; }
    total_replays++;
    int s = exact_steps(z, 5);
    if (s > max_non_exc_steps) max_non_exc_steps = s;
    if (s > B_CAP) {
        fprintf(stderr, "ERROR: non-exception x < 2^329 with steps5 = %d > %d!\n", s, B_CAP);
        return false;
    }
    return true;
}

static bool u384_add1_div3(u384 z, u384 *out) {
    u384 zp1 = z;
    u128 c = 1;
    for (int i = 0; i < 6; i++) { c += zp1.w[i]; zp1.w[i] = (uint64_t)c; c >>= 64; }
    uint64_t rem = 0;
    u384 q = u384_zero();
    for (int i = 5; i >= 0; i--) {
        u128 cur = ((u128)rem << 64) | zp1.w[i];
        q.w[i] = (uint64_t)(cur / 3);
        rem = (uint64_t)(cur % 3);
    }
    if (rem != 0) return false;
    u384 r;
    u128 c2 = 0;
    for (int i = 0; i < 6; i++) { c2 += (u128)q.w[i] * 2; r.w[i] = (uint64_t)c2; c2 >>= 64; }
    uint64_t brw = 1;
    for (int i = 0; i < 6; i++) {
        uint64_t v = r.w[i];
        r.w[i] = v - brw;
        brw = (v < brw) ? 1 : 0;
    }
    *out = r;
    return true;
}

static bool restore5_check(int t, u384 z) {
    if (!valid_start329(z)) return false;
    if (t == 0) return true;
    u384 prev;
    if (u384_add1_div3(z, &prev)) {
        if (!restore5_check(t - 1, prev)) return false;
    }
    return true;
}

/* ===== Bloom5 (5 x 64 MB) & presR (4 MB) ===== */
static uint8_t bloom[5][BBYTES];
static uint8_t presR[RBYTES];
static uint8_t tr_present[TR_NBUCK / 8];

static inline void bset(uint8_t *arr, uint64_t bit) { arr[bit >> 3] |= (uint8_t)(1U << (bit & 7)); }
static inline bool bget(const uint8_t *arr, uint64_t bit) { return (arr[bit >> 3] >> (bit & 7)) & 1U; }
static inline void bloom_add(uint64_t k) {
    bset(bloom[0], h1(k)); bset(bloom[1], h2(k));
    bset(bloom[2], h3(k)); bset(bloom[3], h4(k));
    bset(bloom[4], h5(k));
}
static inline bool bloom_test(uint64_t k) {
    return bget(bloom[0], h1(k)) && bget(bloom[1], h2(k)) &&
           bget(bloom[2], h3(k)) && bget(bloom[3], h4(k)) &&
           bget(bloom[4], h5(k));
}

/* ===== Surviving T_R records ===== */
typedef struct {
    uint32_t slot;
    uint32_t buck;
    u384 val;
} SurvRec;

static SurvRec *surv = NULL;
static size_t surv_n = 0, surv_cap = 0;

static void surv_push(uint64_t k, u384 rval) {
    uint32_t b = (uint32_t)buckR(k);
    bset(presR, hR(k));
    bset(tr_present, b);
    if (surv_n == surv_cap) {
        surv_cap = surv_cap ? surv_cap * 2 : (1U << 22);
        surv = (SurvRec *)realloc(surv, surv_cap * sizeof(SurvRec));
        assert(surv != NULL);
    }
    surv[surv_n].slot = b >> TR_DROP;
    surv[surv_n].buck = b;
    surv[surv_n].val = rval;
    surv_n++;
}

static int cmp_surv(const void *pa, const void *pb) {
    const SurvRec *a = (const SurvRec *)pa;
    const SurvRec *b = (const SurvRec *)pb;
    if (a->slot != b->slot) return (a->slot < b->slot) ? -1 : 1;
    return u384_cmp(a->val, b->val);
}

static void write_bin_file(const char *path, const void *buf, size_t nbytes) {
    FILE *f = fopen(path, "wb");
    assert(f != NULL);
    assert(fwrite(buf, 1, nbytes, f) == nbytes);
    fclose(f);
}

static void pack_bits(uint8_t *buf, uint64_t bit_pos, const uint64_t *limbs, int nbits) {
    for (int i = 0; i < nbits; i++) {
        if ((limbs[i >> 6] >> (i & 63)) & 1ULL) {
            uint64_t p = bit_pos + (uint64_t)i;
            buf[p >> 3] |= (uint8_t)(1U << (p & 7));
        }
    }
}

int main(int argc, char **argv) {
    bool do_emit = false;
    const char *dir = "collaboration/Five329";
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--emit") == 0) do_emit = true;
        else dir = argv[i];
    }

    /* 0. Parse & verify all 6 NextRise.exceptions329 */
    for (int i = 0; i < 6; i++) {
        exc329_val[i] = parse_hex_u384(EXC329_HEX[i]);
        assert((exc329_val[i].w[0] & 1ULL) == 1ULL);
        assert(lt_twoN329(exc329_val[i]));
        int s = exact_steps(exc329_val[i], 5);
        assert(s > B_CAP);
        printf("Exception %d: steps5 = %d (> %d OK)\n", i, s, B_CAP);
    }

    /* 1. Compute u(i) = 2^i * 3^{-i} mod 2^686 for 0 <= i < 354 */
    static u768 U[KP_BITS];
    u768 inv3 = u768_invP(u768_from(3));
    u768 stepU = u768_shlP(inv3, 1); /* 2 * 3^{-1} mod 2^686 */
    U[0] = u768_from(1);
    for (int i = 1; i < KP_BITS; i++) U[i] = u768_mulP(U[i - 1], stepU);
    /* Self-check 3^i * U[i] == 2^i mod 2^686 */
    u768 p3 = u768_from(1);
    for (int i = 0; i < KP_BITS; i++) {
        u768 lhs = u768_mulP(p3, U[i]);
        u768 rhs = u768_shlP(u768_from(1), i);
        assert(u768_eq(lhs, rhs));
        p3 = u768_mulP_u64(p3, 3);
    }

    /* 2. Self-check Cap 2 333 345 (proves s3 >= 12 unshifted => s3' >= 9 with zero exceptions) */
    {
        u384 mask333;
        for (int j = 0; j < 5; j++) mask333.w[j] = ~0ULL;
        mask333.w[5] = (1ULL << 13) - 1;
        int cap2_max = 0;
        {
            int s = exact_steps(mask333, 2);
            if (s > cap2_max) cap2_max = s;
            assert(s <= CAP2_BOUND);
        }
        for (int a1 = 1; a1 < CAP2_BITS; a1++) {
            u384 u1 = u384_from768(U[a1]); u384_mask333(&u1);
            u384 oneA = u384_add(u1, mask333); u384_mask333(&oneA);
            if (oneA.w[0] & 1ULL) {
                int s = exact_steps(oneA, 2);
                if (s > cap2_max) cap2_max = s;
                assert(s <= CAP2_BOUND);
            }
            u384 two333 = u384_zero(); two333.w[5] = 1ULL << 13;
            u384 negU = u384_subK2(two333, u1); u384_mask333(&negU);
            u384 sh = u384_shl1K2(negU); u384_mask333(&sh);
            for (int l1 = 1; l1 <= CAP2_BITS - 1 - a1; l1++) {
                u384 y = u384_add(oneA, sh); u384_mask333(&y);
                if (y.w[0] & 1ULL) {
                    int s = exact_steps(y, 2);
                    if (s > cap2_max) cap2_max = s;
                    assert(s <= CAP2_BOUND);
                }
                sh = u384_shl1K2(sh); u384_mask333(&sh);
            }
        }
        printf("Cap 2 %d %d self-check PASS! exact max = %d <= %d\n",
               CAP2_BITS, CAP2_BOUND, cap2_max, CAP2_BOUND);
    }

    /* 3. Self-check Boundary Cases 0, 1a, 1b, 2 */
    {
        u384 maskNP;
        for (int j = 0; j < 5; j++) maskNP.w[j] = ~0ULL;
        maskNP.w[5] = (1ULL << 11) - 1;
        u384 twoNP = u384_zero(); twoNP.w[5] = 1ULL << 11;
        assert(restore5_check(T_SHIFT, maskNP));
        for (int i = 0; i < N_I; i++) {
            int s1 = 1 + G_STRIDE * i;
            u384 u1 = u384_from768(U[s1]); u384_maskNP(&u1);
            u384 oneA = u384_add(u1, maskNP); u384_maskNP(&oneA);
            assert(restore5_check(T_SHIFT, oneA));
            u384 negU = u384_subK2(twoNP, u1); u384_maskNP(&negU);
            u384 sh = u384_shl1K2(negU); u384_maskNP(&sh);
            for (int l1 = 1; l1 <= NP_BITS - 1 - s1; l1++) {
                u384 z = u384_add(oneA, sh); u384_maskNP(&z);
                assert(restore5_check(T_SHIFT, z));
                sh = u384_shl1K2(sh); u384_maskNP(&sh);
            }
        }
        for (int i = 0; i < N_I; i++) {
            int s1 = 1 + G_STRIDE * i;
            u384 u1 = u384_from768(U[s1]); u384_maskNP(&u1);
            u384 oneA = u384_add(u1, maskNP); u384_maskNP(&oneA);
            for (int s2 = s1 + 1; s2 < NP_BITS - 1; s2++) {
                u384 u2 = u384_from768(U[s2]); u384_maskNP(&u2);
                u384 stepZ = u384_subK2(u384_add(u2, twoNP), u1); u384_maskNP(&stepZ);
                u384 sh = u384_shl1K2(stepZ); u384_maskNP(&sh);
                for (int f1 = 1; f1 <= NP_BITS - 1 - s2; f1++) {
                    u384 z = u384_add(oneA, sh); u384_maskNP(&z);
                    assert(restore5_check(T_SHIFT, z));
                    sh = u384_shl1K2(sh); u384_maskNP(&sh);
                }
            }
        }
        printf("Boundary 0/1/2 self-check PASS! exc_seen = 0x%llx, max_non_exc = %d, replays = %llu\n",
               (unsigned long long)exc_seen_mask, max_non_exc_steps, (unsigned long long)total_replays);
    }

    /* 4. Stage 1: Populate Bloom5 (5 x 64 MB) and record per-pair work for balanced slicing */
    const int L_GRID = N_I * (NP_BITS - 2);
    static uint64_t L_pair_work[N_I * (NP_BITS - 2)];
    memset(L_pair_work, 0, sizeof(L_pair_work));
    uint64_t L_count = 0, key_ins = 0;
    u768 maskP;
    for (int j = 0; j < 10; j++) maskP.w[j] = ~0ULL;
    maskP.w[10] = (1ULL << 46) - 1; maskP.w[11] = 0;

    for (int i = 0; i < N_I; i++) {
        int s1 = 1 + G_STRIDE * i;
        u768 u1 = U[s1];
        u768 oneA = u768_addP(u1, maskP);
        for (int s2 = s1 + 1; s2 < NP_BITS - 2; s2++) {
            int max_f2 = NP_BITS - 1 - s2;
            if (max_f2 <= 1) continue;
            u768 u2 = U[s2];
            u384 u2R = u384_from768(u2);
            u768 stepZ = u768_subP(u2, u1);
            u768 shStep = u768_shlP(stepZ, 1);
            uint64_t pair_f2 = 0, pair_keys = 0;
            for (int f1 = 1; f1 < max_f2; f1++) {
                u768 base = u768_addP(oneA, shStep);
                u768 bcur = u768_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    L_count++; pair_f2++;
                    u384 neg_hi = u384_subK2(u2R, u384_from768(bcur));
                    uint64_t k_lo = u384_key(neg_hi);
                    /* span = ((neg_hi & (2^321 - 1)) + (2^(331 - f2) - 1)) >> 321 */
                    int wbits = NP_BITS - f2;
                    u384 rem = neg_hi; rem.w[5] &= 1ULL;
                    u384 addv = u384_zero();
                    if (wbits > 0) {
                        int wb = (wbits - 1) >> 6, bb = (wbits - 1) & 63;
                        for (int j = 0; j < wb; j++) addv.w[j] = ~0ULL;
                        addv.w[wb] = (bb == 63) ? ~0ULL : ((1ULL << (bb + 1)) - 1);
                    }
                    u384 sum = u384_add(rem, addv);
                    uint64_t span = sum.w[5] >> 1; /* exact >> 321! */
                    for (uint64_t t = 0; t <= span; t++) {
                        bloom_add((k_lo + t) & ((1ULL << W_BITS) - 1));
                        key_ins++; pair_keys++;
                    }
                    bcur = u768_shr(bcur, 1);
                }
                shStep = u768_shlP(shStep, 1);
            }
            /* Weight by f2 + keys, discounting i==0 (s1=1 period-2 WHNF collapse) by 0.25x */
            uint64_t wt = pair_f2 + pair_keys;
            if (i == 0) wt = (wt + 3) / 4;
            L_pair_work[i * (NP_BITS - 2) + s2] = wt;
        }
    }
    double pop[5];
    for (int f = 0; f < 5; f++) {
        uint64_t cnt = 0;
        for (size_t j = 0; j < BBYTES; j++) cnt += (uint64_t)__builtin_popcount(bloom[f][j]);
        pop[f] = (double)cnt / (double)(BBYTES * 8ULL);
    }
    printf("Stage 1: L_count = %llu, key_ins = %llu, bloom pops = %.3f/%.3f/%.3f/%.3f/%.3f\n",
           (unsigned long long)L_count, (unsigned long long)key_ins,
           pop[0], pop[1], pop[2], pop[3], pop[4]);
    fflush(stdout);

    /* 5. Stage 2: R-Case A/B + main 4-guard 62-bit sweep -> populate T_R */
    u384 bit354 = u384_zero(); bit354.w[5] = 1ULL << 34;
    u384 bit355 = u384_zero(); bit355.w[5] = 1ULL << 35;
    u384 bit354_355 = u384_zero(); bit354_355.w[5] = 3ULL << 34;
    #define CHECK_R_ONE(rv) do { \
        uint64_t _k = u384_key(rv); \
        if (bloom_test(_k)) surv_push(_k, rv); \
    } while (0)

    /* R-Case A */
    CHECK_R_ONE(u384_zero());
    CHECK_R_ONE(bit354);
    CHECK_R_ONE(bit355);
    CHECK_R_ONE(bit354_355);
    /* R-Case B: S3_MIN <= s3 < KP_BITS */
    for (int s3 = S3_MIN; s3 < KP_BITS; s3++) {
        u384 u3 = u384_from768(U[s3]);
        CHECK_R_ONE(u3);
        CHECK_R_ONE(u384_addK2(u3, bit355));
        u384 sh = u384_shl1K2(u3);
        for (int l3 = 1; l3 <= K2P_BITS - 1 - s3; l3++) {
            u384 rv = u384_subK2(u3, sh);
            CHECK_R_ONE(rv);
            CHECK_R_ONE(u384_addK2(rv, bit355));
            sh = u384_shl1K2(sh);
        }
    }

    const int R_GRID = KP_BITS * KP_BITS;
    static uint64_t R_pair_work[KP_BITS * KP_BITS];
    memset(R_pair_work, 0, sizeof(R_pair_work));
    uint64_t R_main = 0, sweep_hits = 0;

    for (int s3 = S3_MIN; s3 < KP_BITS; s3++) {
        u384 u3 = u384_from768(U[s3]);
        for (int s4 = s3 + 1; s4 < KP_BITS; s4++) {
            if (s4 < S4_MIN) continue;
            u384 u4 = u384_from768(U[s4]);
            u384 diff = u384_subK2(u4, u3);
            u384 shDiff = u384_shl1K2(diff);
            int f_hi = K2P_BITS - s4;
            uint64_t pw = 0;
            for (int l3 = 1; l3 <= K2P_BITS - 1 - s3; l3++) {
                u384 A = u384_addK2(u3, shDiff);
                CHECK_R_ONE(A);
                int f_lo = l3 + 1;
                if (f_lo < f_hi) {
                    int f_mid = (R4_SHIFT + 1 < f_hi) ? (R4_SHIFT + 1) : f_hi; /* min(318, f_hi) */
                    int f_tail = (f_lo > f_mid) ? f_lo : f_mid;
                    if (f_lo < f_mid) {
                        int nSw = f_mid - f_lo;
                        pw += (uint64_t)nSw;
                        R_main += (uint64_t)nSw;
                        uint64_t Ahi4 = u384_hi4(A);
                        int nch = (nSw + SPAN62 - 1) / SPAN62;
                        int fTop = f_mid - 1, rem = nSw;
                        for (int ch = 0; ch < nch; ch++) {
                            int cnt = (rem < SPAN62) ? rem : SPAN62;
                            uint64_t word = u384_word62(u4, R4_SHIFT - fTop);
                            int f = fTop;
                            for (int t = 0; t < cnt; t++) {
                                uint64_t d = (Ahi4 + (1ULL << W4_BITS) - (word & ((1ULL << W4_BITS) - 1))) & ((1ULL << W4_BITS) - 1);
                                uint64_t k = d >> 4;
                                bool hit = bloom_test(k) || (((d & 15ULL) == 0) && bloom_test((k + ((1ULL << W_BITS) - 1)) & ((1ULL << W_BITS) - 1)));
                                if (hit) {
                                    sweep_hits++;
                                    u384 rv = u384_subK2(A, u384_shlK2(u4, f));
                                    CHECK_R_ONE(rv);
                                }
                                word >>= 1;
                                f--;
                            }
                            fTop -= SPAN62;
                            rem -= SPAN62;
                        }
                    }
                    for (int f = f_tail; f < f_hi; f++) {
                        pw++; R_main++;
                        u384 rv = u384_subK2(A, u384_shlK2(u4, f));
                        CHECK_R_ONE(rv);
                    }
                }
                shDiff = u384_shl1K2(shDiff);
            }
            R_pair_work[s3 * KP_BITS + s4] = pw + 1;
        }
    }
    printf("Stage 2: R_main = %llu, sweep_hits = %llu, raw_surv = %zu\n",
           (unsigned long long)R_main, (unsigned long long)sweep_hits, surv_n);
    fflush(stdout);

    /* Sort & deduplicate T_R per slot */
    qsort(surv, surv_n, sizeof(SurvRec), cmp_surv);
    size_t uniq = 0;
    for (size_t i = 0; i < surv_n; i++) {
        if (uniq == 0 || surv[i].slot != surv[uniq - 1].slot || !u384_eq(surv[i].val, surv[uniq - 1].val))
            surv[uniq++] = surv[i];
    }
    surv_n = uniq;
    uint64_t tr_val_bits = (uint64_t)surv_n * K2P_BITS;
    size_t tr_val_bytes = (size_t)((tr_val_bits + 7) / 8) + 2048; /* 2 KB padding for 16384-bit slab */
    printf("Stage 2: unique T_R entries = %zu (%.2f MB values)\n",
           surv_n, (double)tr_val_bytes / (1024.0 * 1024.0));

    /* Build 48-bit (6-byte) slot offset table: (bit_offset << 10) | count */
    static uint32_t slot_start[TR_NSLOT], slot_cnt[TR_NSLOT];
    memset(slot_start, 0, sizeof(slot_start));
    memset(slot_cnt, 0, sizeof(slot_cnt));
    uint32_t max_slot_cnt = 0;
    for (size_t i = 0; i < surv_n; ) {
        uint32_t sl = surv[i].slot;
        size_t j = i;
        while (j < surv_n && surv[j].slot == sl) j++;
        uint32_t cnt = (uint32_t)(j - i);
        slot_start[sl] = (uint32_t)i;
        slot_cnt[sl] = cnt;
        if (cnt > max_slot_cnt) max_slot_cnt = cnt;
        i = j;
    }
    printf("T_R max_slot_cnt = %u (8191 + %u*%d = %u <= 16384)\n",
           max_slot_cnt, max_slot_cnt, K2P_BITS, 8191 + max_slot_cnt * K2P_BITS);
    assert(max_slot_cnt < 1024);
    assert(8191 + max_slot_cnt * K2P_BITS <= 16384);
    fflush(stdout);

    /* 6. Stage 3 self-check: probe all L key intervals against T_R and verify restore5 3 */
    uint64_t active_k = 0, q_hits = 0, stg3_replays_before = total_replays;
    for (int i = 0; i < N_I; i++) {
        int s1 = 1 + G_STRIDE * i;
        u768 u1 = U[s1];
        u768 oneA = u768_addP(u1, maskP);
        for (int s2 = s1 + 1; s2 < NP_BITS - 2; s2++) {
            int max_f2 = NP_BITS - 1 - s2;
            if (max_f2 <= 1) continue;
            u768 u2 = U[s2];
            u384 u2R = u384_from768(u2);
            u768 stepZ = u768_subP(u2, u1);
            u768 shStep = u768_shlP(stepZ, 1);
            for (int f1 = 1; f1 < max_f2; f1++) {
                u768 base = u768_addP(oneA, shStep);
                u768 bcur = u768_shr(base, f1 + 1);
                for (int f2 = f1 + 1; f2 <= max_f2; f2++) {
                    u384 neg_hi = u384_subK2(u2R, u384_from768(bcur));
                    uint64_t k_lo = u384_key(neg_hi);
                    int wbits = NP_BITS - f2;
                    u384 boundQ = u384_zero();
                    boundQ.w[wbits >> 6] = 1ULL << (wbits & 63);
                    u384 rem = neg_hi; rem.w[5] &= 1ULL;
                    u384 addv = u384_zero();
                    if (wbits > 0) {
                        int wb = (wbits - 1) >> 6, bb = (wbits - 1) & 63;
                        for (int j = 0; j < wb; j++) addv.w[j] = ~0ULL;
                        addv.w[wb] = (bb == 63) ? ~0ULL : ((1ULL << (bb + 1)) - 1);
                    }
                    uint64_t span = u384_add(rem, addv).w[5] >> 1;
                    for (uint64_t t = 0; t <= span; t++) {
                        uint64_t k = (k_lo + t) & ((1ULL << W_BITS) - 1);
                        if (!bget(presR, hR(k))) continue;
                        uint32_t b = (uint32_t)buckR(k);
                        if (!bget(tr_present, b)) continue;
                        active_k++;
                        uint32_t sl = b >> TR_DROP;
                        uint32_t st = slot_start[sl], cn = slot_cnt[sl];
                        for (uint32_t idx = 0; idx < cn; idx++) {
                            u384 q = u384_subK2(surv[st + idx].val, neg_hi);
                            if (u384_cmp(q, boundQ) < 0) {
                                q_hits++;
                                u384 x = u384_shlK2(q, f2);
                                int fb = f2 >> 6, fbit = f2 & 63;
                                for (int j = 0; j < fb; j++) x.w[j] |= base.w[j];
                                if (fbit) x.w[fb] |= base.w[fb] & ((1ULL << fbit) - 1);
                                assert(restore5_check(T_SHIFT, x));
                            }
                        }
                    }
                    bcur = u768_shr(bcur, 1);
                }
                shStep = u768_shlP(shStep, 1);
            }
        }
    }
    int exc_pop = __builtin_popcountll(exc_seen_mask);
    printf("Stage 3 self-check PASS! active = %llu (%.1f%%), q_hits = %llu, stg3_replays = %llu, max_non_exc = %d, exceptions329 = %d/6!\n",
           (unsigned long long)active_k, 100.0 * (double)active_k / (double)key_ins,
           (unsigned long long)q_hits, (unsigned long long)(total_replays - stg3_replays_before),
           max_non_exc_steps, exc_pop);
    assert(exc_pop == 6);
    assert(max_non_exc_steps <= B_CAP);

    if (!do_emit) {
        printf("Dry-run check complete (pass --emit to write bin/*.bin and Lean slices).\n");
        free(surv);
        return 0;
    }

    /* 7. Emit binary files */
    char pbuf[512];
    snprintf(pbuf, sizeof(pbuf), "%s/bin", dir);
    mkdir(dir, 0755);
    mkdir(pbuf, 0755);

    /* inv.bin: 354 * 686 bits */
    size_t inv_bytes = (size_t)((KP_BITS * P_PREC + 7) / 8);
    uint8_t *inv_buf = (uint8_t *)calloc(inv_bytes, 1); assert(inv_buf);
    for (int i = 0; i < KP_BITS; i++) pack_bits(inv_buf, (uint64_t)i * P_PREC, U[i].w, P_PREC);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/inv.bin", dir);
    write_bin_file(pbuf, inv_buf, inv_bytes);

    for (int f = 0; f < 5; f++) {
        snprintf(pbuf, sizeof(pbuf), "%s/bin/bloom%d.bin", dir, f + 1);
        write_bin_file(pbuf, bloom[f], BBYTES);
    }
    snprintf(pbuf, sizeof(pbuf), "%s/bin/presR.bin", dir);
    write_bin_file(pbuf, presR, RBYTES);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_present.bin", dir);
    write_bin_file(pbuf, tr_present, sizeof(tr_present));

    /* tr_offsets.bin: 48 bits (6 bytes) per slot + 2 KB pad */
    size_t off_bytes = (size_t)TR_NSLOT * 6 + 2048;
    uint8_t *tr_offsets = (uint8_t *)calloc(off_bytes, 1); assert(tr_offsets);
    for (uint32_t sl = 0; sl < TR_NSLOT; sl++) {
        uint64_t bit_off = (uint64_t)slot_start[sl] * K2P_BITS;
        uint64_t entry = (bit_off << 10) | (uint64_t)slot_cnt[sl];
        assert(entry < (1ULL << 48));
        for (int b = 0; b < 6; b++) tr_offsets[(size_t)sl * 6 + b] = (uint8_t)((entry >> (8 * b)) & 0xFF);
    }
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_offsets.bin", dir);
    write_bin_file(pbuf, tr_offsets, off_bytes);

    /* tr_values.bin: surv_n * 356 bits + 2 KB pad */
    uint8_t *tr_values = (uint8_t *)calloc(tr_val_bytes, 1); assert(tr_values);
    for (size_t i = 0; i < surv_n; i++) pack_bits(tr_values, (uint64_t)i * K2P_BITS, surv[i].val.w, K2P_BITS);
    snprintf(pbuf, sizeof(pbuf), "%s/bin/tr_values.bin", dir);
    write_bin_file(pbuf, tr_values, tr_val_bytes);

    /* 8. Emit Data.lean */
    snprintf(pbuf, sizeof(pbuf), "%s/Data.lean", dir);
    FILE *df = fopen(pbuf, "w"); assert(df);
    fprintf(df, "import Five329.Kernel\nimport Five329.Loader\n\n");
    fprintf(df, "namespace Five329\nopen Collatz.FourRise\n\n");
    fprintf(df, "def invNat    : Nat := binNat%% \"Five329/bin/inv.bin\"\n");
    fprintf(df, "def bloom1    : Nat := binNat%% \"Five329/bin/bloom1.bin\"\n");
    fprintf(df, "def bloom2    : Nat := binNat%% \"Five329/bin/bloom2.bin\"\n");
    fprintf(df, "def bloom3    : Nat := binNat%% \"Five329/bin/bloom3.bin\"\n");
    fprintf(df, "def bloom4    : Nat := binNat%% \"Five329/bin/bloom4.bin\"\n");
    fprintf(df, "def bloom5    : Nat := binNat%% \"Five329/bin/bloom5.bin\"\n");
    fprintf(df, "def presRNat  : Nat := binNat%% \"Five329/bin/presR.bin\"\n");
    fprintf(df, "def trPresent : Nat := binNat%% \"Five329/bin/tr_present.bin\"\n");
    fprintf(df, "def trOffsets : Nat := binNat%% \"Five329/bin/tr_offsets.bin\"\n");
    fprintf(df, "def trValues  : Nat := binNat%% \"Five329/bin/tr_values.bin\"\n\n");
    fprintf(df, "def bloomL : Bloom5 := { b1 := bloom1, b2 := bloom2, b3 := bloom3, b4 := bloom4, b5 := bloom5 }\n");
    fprintf(df, "def tableR : TableR :=\n");
    fprintf(df, "  { dat := { inv := invNat, present := trPresent, offsets := trOffsets, values := trValues, drop := %d },\n", TR_DROP);
    fprintf(df, "    presR := presRNat }\n\n");
    fprintf(df, "end Five329\n");
    fclose(df);

    /* 9. Emit Balanced Stage 1 (NS1 x SUB1) */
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
        fprintf(sf, "import Five329.Data\n\nnamespace Five329\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB1; c++)
            fprintf(sf, "private theorem s1_%02d_%d : pureInterval (checkStage1Pair invNat bloomL) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage1_%02d : PureDone (checkStage1Pair invNat bloomL) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB1 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s1_%02d_0)", s);
        for (int c = 1; c < SUB1; c++) fprintf(sf, ".append (pureOfInterval s1_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five329\n"); fclose(sf);
    }

    /* 10. Emit Balanced Stage 2 (NS2 x SUB2) */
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
        fprintf(sf, "import Five329.Data\n\nnamespace Five329\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB2; c++)
            fprintf(sf, "private theorem s2_%02d_%d : pureInterval (checkStage2Pair invNat bloomL tableR) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage2_%02d : PureDone (checkStage2Pair invNat bloomL tableR) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB2 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s2_%02d_0)", s);
        for (int c = 1; c < SUB2; c++) fprintf(sf, ".append (pureOfInterval s2_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five329\n"); fclose(sf);
    }

    /* 11. Emit Balanced Stage 3 (NS3 x SUB3) */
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
        fprintf(sf, "import Five329.Data\n\nnamespace Five329\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
        for (int c = 0; c < SUB3; c++)
            fprintf(sf, "private theorem s3_%02d_%d : pureInterval (checkStage3Pair invNat tableR) %d %d = true := by decide +kernel\n", s, c, sub[c], sub[c + 1]);
        fprintf(sf, "\ntheorem stage3_%02d : PureDone (checkStage3Pair invNat tableR) %d %d :=\n  ", s, lo, hi);
        for (int c = 0; c < SUB3 - 1; c++) fprintf(sf, "(");
        fprintf(sf, "(pureOfInterval s3_%02d_0)", s);
        for (int c = 1; c < SUB3; c++) fprintf(sf, ".append (pureOfInterval s3_%02d_%d))", s, c);
        fprintf(sf, "\n\nend Five329\n"); fclose(sf);
    }

    /* 12. Emit Boundary.lean */
    const int B2_GRID = N_I * (NP_BITS - 1);
    snprintf(pbuf, sizeof(pbuf), "%s/Boundary.lean", dir);
    FILE *bf = fopen(pbuf, "w"); assert(bf);
    fprintf(bf, "import Five329.Data\n\nnamespace Five329\nset_option Elab.async false\nset_option maxRecDepth 120000\nset_option maxHeartbeats 0\n\n");
    fprintf(bf, "theorem inv_ok : checkInv329 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem cap2_333_ok : checkCap2_333 invNat = true := by decide +kernel\n");
    fprintf(bf, "theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel\n");
    const int NB2 = 12;
    for (int c = 0; c < NB2; c++) {
        int lo = (c * B2_GRID) / NB2, hi = ((c + 1) * B2_GRID) / NB2;
        fprintf(bf, "private theorem bound_case2_%d : pureInterval (checkBoundary2Pair invNat) %d %d = true := by decide +kernel\n", c, lo, hi);
    }
    fprintf(bf, "theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 %d :=\n  ", B2_GRID);
    for (int c = 0; c < NB2 - 1; c++) fprintf(bf, "(");
    fprintf(bf, "(pureOfInterval bound_case2_0)");
    for (int c = 1; c < NB2; c++) fprintf(bf, ".append (pureOfInterval bound_case2_%d))", c);
    fprintf(bf, "\ntheorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel\n\n");
    fprintf(bf, "end Five329\n"); fclose(bf);

    /* 13. Emit Slices.lean */
    snprintf(pbuf, sizeof(pbuf), "%s/Slices.lean", dir);
    FILE *cf = fopen(pbuf, "w"); assert(cf);
    fprintf(cf, "import Five329.Boundary\n");
    for (int s = 0; s < NS1; s++) fprintf(cf, "import Five329.Stage1_%02d\n", s);
    for (int s = 0; s < NS2; s++) fprintf(cf, "import Five329.Stage2_%02d\n", s);
    for (int s = 0; s < NS3; s++) fprintf(cf, "import Five329.Stage3_%02d\n", s);
    fprintf(cf, "\nnamespace Five329\n\n");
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
    fprintf(cf, "\n\nend Five329\n"); fclose(cf);

    printf("All Five329 binary tables and %d Lean slice/data files emitted cleanly!\n",
           2 + NS1 + NS2 + NS3 + 1);
    free(surv); free(tr_values); free(tr_offsets); free(inv_buf);
    return 0;
}
