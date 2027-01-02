/*
 * Certificate generator, self-verifier, and Lean 4 slice emitter for
 * NineRise.test7 (B=46, M=63, k=3, r=3, d=3) and NineRise.test53 (B=43, M=72, k=5, r=3, d=14).
 *
 * Build: cc -O3 -std=c11 -Wall -Wextra -Werror collaboration/NineCert/gen_cert.c -o /tmp/ninecert_gen
 * Run:   /tmp/ninecert_gen --emit
 *
 * All emitted binary tables are strictly < 50 MB (well below stock Lean 4's
 * 128 MB LEAN_NAT_MAX_SIZE default; zero environment variables required).
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <time.h>

typedef unsigned __int128 u128;

#define DIR_OUT "collaboration/NineCert"
#define BIN_OUT "collaboration/NineCert/bin"

static const uint64_t XS_NINE[21] = {
    2471608981503ULL, 2696265334783ULL, 2957716855807ULL,
    3900957859839ULL, 4044398002175ULL, 4455065516191ULL,
    4555718787071ULL, 4636780947967ULL, 5392530669567ULL,
    5660814665727ULL, 5851436789759ULL, 5915433711615ULL,
    6066597003263ULL, 6682598274287ULL, 6871113426943ULL,
    6955171421951ULL, 7363374252031ULL, 8088796004351ULL,
    8491221998591ULL, 8538394984447ULL, 8777155184639ULL
};

static const u128 MASK43  = ((u128)1 << 43) - 1;
static const u128 MASK46  = ((u128)1 << 46) - 1;
static const u128 MASK63  = ((u128)1 << 63) - 1;
static const u128 MASK72  = ((u128)1 << 72) - 1;
static const u128 MASK105 = ((u128)1 << 105) - 1;
static const u128 MASK110 = ((u128)1 << 110) - 1;

static u128 v128;
static u128 vpow128[74];
static uint64_t vpow43[74], vpow46[74], vpow7R[74], vpow53R[74];
static u128 vpow105[74], vpow110[74];

static void die(const char *msg) {
    fprintf(stderr, "FATAL: %s\n", msg);
    exit(1);
}

static void *xcalloc(size_t n, size_t sz) {
    void *p = calloc(n ? n : 1, sz);
    if (!p) die("out of memory");
    return p;
}

static void init_vpow(void) {
    u128 inv = 1;
    for (int i = 0; i < 7; ++i) inv *= (u128)2 - (u128)3 * inv;
    if ((u128)3 * inv != 1) die("3*inv != 1");
    v128 = (u128)2 * inv;
    /* Verify exact match to NineRise.Split.v = 113427455640312821154458202477256070486 */
    u128 expect = ((u128)0x5555555555555555ULL << 64) | 0x5555555555555556ULL;
    if (v128 != expect) die("v128 mismatch");
    vpow128[0] = 1;
    for (int s = 1; s <= 73; ++s) vpow128[s] = vpow128[s - 1] * v128;
    for (int s = 0; s <= 73; ++s) {
        vpow43[s]  = (uint64_t)(vpow128[s] & MASK43);
        vpow46[s]  = (uint64_t)(vpow128[s] & MASK46);
        vpow105[s] = vpow128[s] & MASK105;
        vpow110[s] = vpow128[s] & MASK110;
        vpow7R[s]  = (uint64_t)((vpow128[s] & MASK63) >> 4);
        vpow53R[s] = (uint64_t)((vpow128[s] & MASK72) >> 15);
    }
}

static inline int ctz128(u128 x) {
    uint64_t lo = (uint64_t)x;
    return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((uint64_t)(x >> 64));
}

static inline uint64_t sub64(uint64_t a, uint64_t b, uint64_t mask) {
    return (a - b) & mask;
}

static inline u128 sub128(u128 a, u128 b, u128 mask) {
    return (a - b) & mask;
}

static inline int gmax9(int i, int s, int off) {
    int rhs = 179 * s;
    int bias = (i == 0) ? 0 : 918;
    if (rhs < bias) return 0;
    int q = (rhs - bias) / 305;
    return q > off ? (q - off) : 0;
}

static inline int min_int(int a, int b) { return a < b ? a : b; }

static inline void bit_set(uint8_t *bs, uint64_t idx) {
    bs[idx >> 3] |= (uint8_t)(1u << (idx & 7));
}

static inline int bit_get(const uint8_t *bs, uint64_t idx) {
    return (bs[idx >> 3] >> (idx & 7)) & 1;
}

static void write_bin_file(const char *path, const uint8_t *buf, size_t nbytes) {
    if ((uint64_t)nbytes * 8ULL >= (1ULL << 30)) {
        fprintf(stderr, "FATAL: %s is %zu bytes (>= 128 MB LEAN_NAT_MAX_SIZE)\n", path, nbytes);
        exit(1);
    }
    FILE *f = fopen(path, "wb");
    if (!f) die("cannot open binary output");
    if (nbytes && fwrite(buf, 1, nbytes, f) != nbytes) die("fwrite failed");
    if (fclose(f) != 0) die("fclose failed");
    printf("  wrote %-42s %8.2f MB (%zu bytes)\n", path, (double)nbytes / (1024.0 * 1024.0), nbytes);
}

/* ===== Exact Collatz rise checkers matching Kernel.lean ===== */

static int steps7_gt59(uint64_t x) {
    u128 y = x;
    int s = 0;
    for (int i = 0; i < 7; ++i) {
        int a = ctz128(y + 1);
        s += a;
        if (s > 59) return 1;
        if (i == 6) return 0;
        u128 w = (y + 1) >> a;
        for (int j = 0; j < a; ++j) w *= 3;
        u128 p = w - 1;
        y = p >> ctz128(p);
    }
    return 0;
}

static int qualifies9(uint64_t x) {
    if (x < 1024ULL) return 0;
    u128 y = x;
    int s = 0;
    for (int i = 1; i <= 8; ++i) {
        int a = ctz128(y + 1);
        s += a;
        if (i <= 7 && s > 59) return 0;
        u128 w = (y + 1) >> a;
        for (int j = 0; j < a; ++j) w *= 3;
        u128 p = w - 1;
        y = p >> ctz128(p);
        uint64_t floor_v = (i == 1) ? (1ULL << 43) : (1ULL << 46);
        if (y < floor_v) return 0;
    }
    if (s >= 69) return 1;
    int rem = 69 - s;
    return (((y + 1) & (((u128)1 << rem) - 1)) == 0);
}

static int in_xs9(uint64_t x) {
    for (int i = 0; i < 21; ++i) if (XS_NINE[i] == x) return 1;
    return 0;
}

/* ===== Dynamic arrays & sorted hit collection ===== */

typedef struct {
    uint64_t *a;
    size_t len, cap;
} Vec64;

static void vec_push(Vec64 *v, uint64_t x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 65536;
        v->a = realloc(v->a, v->cap * sizeof(uint64_t));
        if (!v->a) die("realloc failed");
    }
    v->a[v->len++] = x;
}

static int cmp_u64(const void *p, const void *q) {
    uint64_t a = *(const uint64_t *)p, b = *(const uint64_t *)q;
    return (a > b) - (a < b);
}

static size_t sort_unique(Vec64 *v) {
    if (!v->len) return 0;
    qsort(v->a, v->len, sizeof(uint64_t), cmp_u64);
    size_t w = 1;
    for (size_t i = 1; i < v->len; ++i) {
        if (v->a[i] != v->a[w - 1]) v->a[w++] = v->a[i];
    }
    v->len = w;
    return w;
}

static int bsearch_u64(const uint64_t *a, size_t n, uint64_t x) {
    size_t lo = 0, hi = n;
    while (lo < hi) {
        size_t mid = (lo + hi) >> 1;
        if (a[mid] == x) return 1;
        if (x < a[mid]) hi = mid; else lo = mid + 1;
    }
    return 0;
}

/* ===== Packed SplitTable builder & reader (2^23 buckets, 40-bit slots) ===== */

enum { NUM_BUCKS = 1 << 23 };

typedef struct {
    uint32_t *buck_start;  /* size NUM_BUCKS + 1 */
    uint64_t *sorted_vals; /* unique values grouped by bucket */
    size_t n_vals;
    uint8_t *offsets_bin;
    size_t offsets_bytes;
    uint8_t *values_bin;
    size_t values_bytes;
    int val_bits;
    int shift_buck;
    uint32_t max_cnt;
} PackedTable;

static void write_bits(uint8_t *buf, uint64_t bit_pos, uint64_t val, int nbits) {
    for (int i = 0; i < nbits; ++i) {
        if ((val >> i) & 1ULL) {
            uint64_t p = bit_pos + (uint64_t)i;
            buf[p >> 3] |= (uint8_t)(1u << (p & 7));
        }
    }
}

static uint64_t read_bits(const uint8_t *buf, size_t buf_bytes, uint64_t bit_pos, int nbits) {
    uint64_t out = 0;
    for (int i = 0; i < nbits; ++i) {
        uint64_t p = bit_pos + (uint64_t)i;
        if ((p >> 3) < buf_bytes && ((buf[p >> 3] >> (p & 7)) & 1u)) {
            out |= (1ULL << i);
        }
    }
    return out;
}

static void build_packed_table(PackedTable *pt, Vec64 *raw, int val_bits, int shift_buck) {
    memset(pt, 0, sizeof(*pt));
    pt->val_bits = val_bits;
    pt->shift_buck = shift_buck;
    size_t n = sort_unique(raw);
    pt->n_vals = n;
    pt->sorted_vals = raw->a;

    uint32_t *cnts = xcalloc(NUM_BUCKS, sizeof(uint32_t));
    for (size_t i = 0; i < n; ++i) {
        uint32_t b = (uint32_t)(raw->a[i] >> shift_buck);
        if (b >= NUM_BUCKS) die("bucket out of range");
        cnts[b]++;
    }
    pt->buck_start = xcalloc(NUM_BUCKS + 1, sizeof(uint32_t));
    uint32_t max_cnt = 0;
    for (uint32_t b = 0; b < NUM_BUCKS; ++b) {
        pt->buck_start[b + 1] = pt->buck_start[b] + cnts[b];
        if (cnts[b] > max_cnt) max_cnt = cnts[b];
    }
    pt->max_cnt = max_cnt;
    if (max_cnt > 1023) die("max_cnt > 1023");
    if (8191ULL + (uint64_t)max_cnt * (uint64_t)val_bits > 16384ULL) {
        die("bucket exceeds 16384-bit slab window");
    }
    free(cnts);

    /* Pack values bit-tightly (val_bits per entry) and 40-bit slots (10-bit cnt | 30-bit bit_off) */
    uint64_t total_val_bits = (uint64_t)n * (uint64_t)val_bits;
    if (total_val_bits >= (1ULL << 30)) die("values_bin exceeds 2^30 bits");
    pt->values_bytes = (size_t)((total_val_bits + 7ULL) >> 3);
    pt->values_bin = xcalloc(pt->values_bytes, 1);

    uint64_t total_off_bits = (uint64_t)NUM_BUCKS * 40ULL;
    pt->offsets_bytes = (size_t)((total_off_bits + 7ULL) >> 3);
    pt->offsets_bin = xcalloc(pt->offsets_bytes, 1);

    uint64_t cur_bit = 0;
    for (uint32_t b = 0; b < NUM_BUCKS; ++b) {
        uint32_t s = pt->buck_start[b];
        uint32_t c = pt->buck_start[b + 1] - s;
        uint64_t slot = ((uint64_t)cur_bit << 10) | (uint64_t)c;
        write_bits(pt->offsets_bin, (uint64_t)b * 40ULL, slot, 40);
        for (uint32_t k = 0; k < c; ++k) {
            write_bits(pt->values_bin, cur_bit, pt->sorted_vals[s + k], val_bits);
            cur_bit += (uint64_t)val_bits;
        }
    }
    if (cur_bit != total_val_bits) die("cur_bit mismatch");
}

static int packed_table_contains(const PackedTable *pt, uint32_t b, uint64_t rval) {
    uint64_t slot = read_bits(pt->offsets_bin, pt->offsets_bytes, (uint64_t)b * 40ULL, 40);
    uint32_t cnt = (uint32_t)(slot & 1023ULL);
    uint64_t off = slot >> 10;
    for (uint32_t k = 0; k < cnt; ++k) {
        uint64_t v = read_bits(pt->values_bin, pt->values_bytes,
                               off + (uint64_t)k * (uint64_t)pt->val_bits, pt->val_bits);
        if (v == rval) return 1;
    }
    return 0;
}

/* ===== Balanced contiguous interval partitioner ===== */

static void partition_weights(const uint64_t *w, int N, int K, int *cuts) {
    uint64_t total = 0;
    for (int i = 0; i < N; ++i) total += w[i];
    cuts[0] = 0;
    cuts[K] = N;
    uint64_t acc = 0;
    int idx = 0;
    for (int s = 1; s < K; ++s) {
        uint64_t target = (total * (uint64_t)s) / (uint64_t)K;
        while (idx < N && acc + w[idx] < target) {
            acc += w[idx++];
        }
        if (idx < N && (target - acc) * 2 >= w[idx]) {
            acc += w[idx++];
        }
        cuts[s] = idx;
    }
}

static void emit_slice_module(
    const char *mod_name,
    const char *thm_name,
    const char *fn_expr,
    const char *extra_imports,
    const uint64_t *weights,
    int lo, int hi, int n_sub
) {
    char path[256];
    snprintf(path, sizeof(path), "%s/%s.lean", DIR_OUT, mod_name);
    FILE *f = fopen(path, "w");
    if (!f) die("cannot open slice lean file");

    int actual_sub = n_sub;
    if (hi - lo < actual_sub) actual_sub = (hi > lo) ? (hi - lo) : 1;
    int *sub_cuts = xcalloc((size_t)(actual_sub + 1), sizeof(int));
    if (hi > lo) {
        partition_weights(weights + lo, hi - lo, actual_sub, sub_cuts);
        for (int s = 0; s <= actual_sub; ++s) sub_cuts[s] += lo;
    } else {
        sub_cuts[0] = lo;
        sub_cuts[1] = hi;
    }

    fprintf(f, "import NineCert.Kernel\n");
    if (extra_imports && extra_imports[0]) fprintf(f, "%s\n", extra_imports);
    fprintf(f, "\nnamespace NineCert\n\n");
    fprintf(f, "set_option maxRecDepth 20000\n");
    fprintf(f, "set_option maxHeartbeats 0\n\n");

    /* Emit sub-theorems (skip empty sub-intervals) */
    int kept = 0;
    int *k_lo = xcalloc((size_t)actual_sub, sizeof(int));
    int *k_hi = xcalloc((size_t)actual_sub, sizeof(int));
    for (int s = 0; s < actual_sub; ++s) {
        if (sub_cuts[s] < sub_cuts[s + 1] || (actual_sub == 1 && s == 0)) {
            k_lo[kept] = sub_cuts[s];
            k_hi[kept] = sub_cuts[s + 1];
            fprintf(f, "private theorem sub_%02d : PureDone (%s) %d %d :=\n",
                    kept, fn_expr, k_lo[kept], k_hi[kept]);
            fprintf(f, "  pureOfInterval (by decide +kernel)\n\n");
            kept++;
        }
    }

    fprintf(f, "theorem %s : PureDone (%s) %d %d :=\n", thm_name, fn_expr, lo, hi);
    if (kept == 1) {
        fprintf(f, "  sub_00\n");
    } else {
        fprintf(f, "  ");
        for (int k = 0; k < kept - 1; ++k) fprintf(f, "(PureDone.append ");
        fprintf(f, "sub_00");
        for (int k = 1; k < kept; ++k) fprintf(f, " sub_%02d)", k);
        fprintf(f, "\n");
    }
    fprintf(f, "\nend NineCert\n");
    fclose(f);
    free(sub_cuts);
    free(k_lo);
    free(k_hi);
}

/* ===== PART A: test7 enumeration & self-verification ===== */

static uint8_t *presL7_bin; /* 16 MB = 2^27 bits */
static uint8_t *presR7_bin; /*  2 MB = 2^24 bits */
static PackedTable tr7;
static Vec64 seven_hits;
static uint64_t *w_direct7, *w_stage1_7, *w_stage2_7, *w_stage3_7;

static void check_direct7_q(uint64_t q, uint64_t *probes) {
    (*probes)++;
    uint64_t x = (q + ((1ULL << 46) - 1)) & ((1ULL << 46) - 1);
    if (steps7_gt59(x)) vec_push(&seven_hits, x);
}

static void run_direct7_collect(void) {
    w_direct7 = xcalloc(46 * 46, sizeof(uint64_t));
    uint64_t total_probes = 0;
    /* Heads: q=0 and open1 */
    check_direct7_q(0, &total_probes);
    for (int s1 = 1; s1 < 46; ++s1) check_direct7_q(vpow46[s1], &total_probes);
    for (int s1 = 1; s1 < 46; ++s1) {
        uint64_t t1 = vpow46[s1];
        for (int f1 = 1; s1 + f1 < 46; ++f1) {
            uint64_t p = 0;
            uint64_t q1 = sub64(t1, (t1 << f1) & ((1ULL << 46) - 1), (1ULL << 46) - 1);
            check_direct7_q(q1, &p);
            for (int s2 = s1 + 1; s2 + f1 < 46; ++s2) {
                uint64_t t2 = vpow46[s2];
                uint64_t op2 = (q1 + ((t2 << f1) & ((1ULL << 46) - 1))) & ((1ULL << 46) - 1);
                check_direct7_q(op2, &p);
                for (int f2 = f1 + 1; s2 + f2 < 46; ++f2) {
                    uint64_t q2 = sub64(op2, (t2 << f2) & ((1ULL << 46) - 1), (1ULL << 46) - 1);
                    check_direct7_q(q2, &p);
                    for (int s3 = s2 + 1; s3 + f2 < 46; ++s3) {
                        uint64_t op3 = (q2 + ((vpow46[s3] << f2) & ((1ULL << 46) - 1))) & ((1ULL << 46) - 1);
                        check_direct7_q(op3, &p);
                    }
                }
            }
            w_direct7[s1 * 46 + f1] = p;
            total_probes += p;
        }
    }
    printf("[test7 Direct ] probes=%" PRIu64 " hits_raw=%zu\n", total_probes, seven_hits.len);
    if (total_probes != 1385980ULL) die("test7 direct probe count mismatch");
}

static void run_stage1_7_build(void) {
    presL7_bin = xcalloc(1 << 24, 1); /* 16 MB = 2^27 bits */
    w_stage1_7 = xcalloc(46 * 46 * 46, sizeof(uint64_t));
    uint64_t full_cnt = 0, mark_cnt = 0;
    for (int s1 = 1; s1 < 46; ++s1) {
        u128 t1 = vpow105[s1];
        for (int f1 = 1; s1 + f1 < 46; ++f1) {
            u128 q1 = sub128(t1, (t1 << f1) & MASK105, MASK105);
            for (int s2 = s1 + 1; s2 + f1 < 46; ++s2) {
                u128 t2 = vpow105[s2];
                u128 op2 = (q1 + ((t2 << f1) & MASK105)) & MASK105;
                uint64_t w = 0;
                for (int f2 = f1 + 1; s2 + f2 < 46; ++f2) {
                    u128 q2 = sub128(op2, (t2 << f2) & MASK105, MASK105);
                    for (int s3 = s2 + 1; s3 + f2 < 46; ++s3) {
                        u128 t3 = vpow105[s3];
                        u128 op3 = (q2 + ((t3 << f2) & MASK105)) & MASK105;
                        for (int f3 = f2 + 1; s3 + f3 < 46; ++f3) {
                            u128 L = sub128(op3, (t3 << f3) & MASK105, MASK105);
                            uint64_t qhi = (uint64_t)((L >> f3) & MASK63);
                            uint64_t lo = ((1ULL << 63) - qhi) & ((1ULL << 63) - 1);
                            uint64_t W = 1ULL << (46 - f3);
                            uint64_t b0 = lo >> 36;
                            uint64_t cnt = (((lo & ((1ULL << 36) - 1)) + W - 1) >> 36) + 1;
                            for (uint64_t j = 0; j < cnt; ++j) {
                                bit_set(presL7_bin, (b0 + j) & ((1ULL << 27) - 1));
                            }
                            full_cnt++;
                            mark_cnt += cnt;
                            w += cnt + 1;
                        }
                    }
                }
                w_stage1_7[s1 * 2116 + f1 * 46 + s2] = w;
            }
        }
    }
    uint64_t pop = 0;
    for (size_t i = 0; i < (1u << 24); ++i) pop += (uint64_t)__builtin_popcount(presL7_bin[i]);
    printf("[test7 Stage1 ] full=%" PRIu64 " marks=%" PRIu64 " presL7_fill=%.4f (%" PRIu64 "/134217728)\n",
           full_cnt, mark_cnt, (double)pop / 134217728.0, pop);
    if (full_cnt != 8145060ULL) die("test7 full left count mismatch");
}

static void enum_right7_rec(int rem, int s, int f, uint64_t q, Vec64 *surv, uint64_t *rcnt, uint64_t *w) {
    (*rcnt)++;
    (*w)++;
    if (bit_get(presL7_bin, q >> 32)) {
        vec_push(surv, q);
        (*w) += 2;
    }
    if (rem == 0) return;
    for (int sp = s + 1; sp + f < 63; ++sp) {
        uint64_t t = vpow7R[sp];
        uint64_t op = (q + ((t << f) & ((1ULL << 59) - 1))) & ((1ULL << 59) - 1);
        (*rcnt)++;
        (*w)++;
        if (bit_get(presL7_bin, op >> 32)) {
            vec_push(surv, op);
            (*w) += 2;
        }
        for (int g = f + 1; sp + g < 63; ++g) {
            uint64_t qp = sub64(op, (t << g) & ((1ULL << 59) - 1), (1ULL << 59) - 1);
            enum_right7_rec(rem - 1, sp, g, qp, surv, rcnt, w);
        }
    }
}

static void run_stage2_7_build(void) {
    Vec64 surv = {0};
    w_stage2_7 = xcalloc(63 * 63 * 63, sizeof(uint64_t));
    uint64_t rcnt = 0;

    /* Heads: q=0, open4, q4 */
    rcnt++;
    if (bit_get(presL7_bin, 0)) vec_push(&surv, 0);
    for (int s4 = 4; s4 < 63; ++s4) {
        uint64_t t4 = vpow7R[s4];
        rcnt++;
        if (bit_get(presL7_bin, t4 >> 32)) vec_push(&surv, t4);
        for (int f4 = 1; s4 + f4 < 63; ++f4) {
            uint64_t q4 = sub64(t4, (t4 << f4) & ((1ULL << 59) - 1), (1ULL << 59) - 1);
            rcnt++;
            if (bit_get(presL7_bin, q4 >> 32)) vec_push(&surv, q4);
            for (int s5 = s4 + 1; s5 + f4 < 63; ++s5) {
                uint64_t t5 = vpow7R[s5];
                uint64_t op5 = (q4 + ((t5 << f4) & ((1ULL << 59) - 1))) & ((1ULL << 59) - 1);
                uint64_t w = 1;
                rcnt++;
                if (bit_get(presL7_bin, op5 >> 32)) {
                    vec_push(&surv, op5);
                    w += 2;
                }
                for (int f5 = f4 + 1; s5 + f5 < 63; ++f5) {
                    uint64_t q5 = sub64(op5, (t5 << f5) & ((1ULL << 59) - 1), (1ULL << 59) - 1);
                    enum_right7_rec(1, s5, f5, q5, &surv, &rcnt, &w);
                }
                w_stage2_7[s4 * 3969 + f4 * 63 + s5] = w;
            }
        }
    }
    if (rcnt != 50553266ULL) die("test7 right count mismatch");

    size_t raw_surv = surv.len;
    build_packed_table(&tr7, &surv, 59, 36);
    presR7_bin = xcalloc(1 << 21, 1); /* 2 MB = 2^24 bits */
    for (size_t i = 0; i < tr7.n_vals; ++i) {
        bit_set(presR7_bin, tr7.sorted_vals[i] >> 35);
    }
    uint64_t popR = 0;
    for (size_t i = 0; i < (1u << 21); ++i) popR += (uint64_t)__builtin_popcount(presR7_bin[i]);
    printf("[test7 Stage2 ] right=%" PRIu64 " surv_raw=%zu unique=%zu max_cnt=%u presR7_fill=%.4f tr7_val=%.2fMB\n",
           rcnt, raw_surv, tr7.n_vals, tr7.max_cnt, (double)popR / 16777216.0,
           (double)tr7.values_bytes / (1024.0 * 1024.0));

    /* Self-verify a sample + full TableR7 containment on every surviving value */
    for (size_t i = 0; i < tr7.n_vals; ++i) {
        uint64_t rv = tr7.sorted_vals[i];
        if (!bit_get(presR7_bin, rv >> 35)) die("presR7 missing");
        if (!packed_table_contains(&tr7, (uint32_t)(rv >> 36), rv)) die("tr7 missing");
    }
}

static void run_stage3_7_verify(void) {
    w_stage3_7 = xcalloc(46 * 46 * 46, sizeof(uint64_t));
    uint64_t pres_probes = 0, buck_scans = 0, joined = 0;
    for (int s1 = 1; s1 < 46; ++s1) {
        u128 t1 = vpow105[s1];
        for (int f1 = 1; s1 + f1 < 46; ++f1) {
            u128 q1 = sub128(t1, (t1 << f1) & MASK105, MASK105);
            for (int s2 = s1 + 1; s2 + f1 < 46; ++s2) {
                u128 t2 = vpow105[s2];
                u128 op2 = (q1 + ((t2 << f1) & MASK105)) & MASK105;
                uint64_t w = 0;
                for (int f2 = f1 + 1; s2 + f2 < 46; ++f2) {
                    u128 q2 = sub128(op2, (t2 << f2) & MASK105, MASK105);
                    for (int s3 = s2 + 1; s3 + f2 < 46; ++s3) {
                        u128 t3 = vpow105[s3];
                        u128 op3 = (q2 + ((t3 << f2) & MASK105)) & MASK105;
                        for (int f3 = f2 + 1; s3 + f3 < 46; ++f3) {
                            u128 L = sub128(op3, (t3 << f3) & MASK105, MASK105);
                            uint64_t qhi = (uint64_t)((L >> f3) & MASK63);
                            uint64_t lo = ((1ULL << 63) - qhi) & ((1ULL << 63) - 1);
                            uint64_t W = 1ULL << (46 - f3);
                            uint64_t b0 = lo >> 39;
                            uint64_t cnt = (((lo & ((1ULL << 39) - 1)) + W - 1) >> 39) + 1;
                            for (uint64_t j = 0; j < cnt; ++j) {
                                uint32_t pb = (uint32_t)((b0 + j) & ((1ULL << 24) - 1));
                                pres_probes++;
                                w++;
                                if (!bit_get(presR7_bin, pb)) continue;
                                buck_scans++;
                                w += 2;
                                uint32_t tb = pb >> 1;
                                for (uint32_t k = tr7.buck_start[tb]; k < tr7.buck_start[tb + 1]; ++k) {
                                    uint64_t R = tr7.sorted_vals[k] << 4;
                                    if (((qhi + R) & ((1ULL << 63) - 1)) < W) {
                                        joined++;
                                        w += 2;
                                        uint64_t x = (uint64_t)(((L + ((u128)R << f3)) + MASK46) & MASK46);
                                        if (steps7_gt59(x)) vec_push(&seven_hits, x);
                                    }
                                }
                            }
                        }
                    }
                }
                w_stage3_7[s1 * 2116 + f1 * 46 + s2] = w;
            }
        }
    }
    size_t n7 = sort_unique(&seven_hits);
    uint64_t sum_x = 0;
    for (size_t i = 0; i < n7; ++i) sum_x += seven_hits.a[i];
    printf("[test7 Stage3 ] pres_probes=%" PRIu64 " buck_scans=%" PRIu64 " joined=%" PRIu64 " distinct=%zu sum_x=%" PRIu64 "\n",
           pres_probes, buck_scans, joined, n7, sum_x);
    if (n7 != 3185 || sum_x != 110483389777827093ULL) die("test7 distinct starts mismatch!");

    /* Self-check bsearch on all 3185 starts */
    for (size_t i = 0; i < n7; ++i) {
        if (!bsearch_u64(seven_hits.a, n7, seven_hits.a[i])) die("bsearch7 failed");
    }
}

/* ===== PART B: test53 enumeration & self-verification ===== */

static uint8_t *presR53_bin; /* 16 MB = 2^27 bits */
static PackedTable tr53;
static Vec64 nine_hits;
static uint64_t *w_direct53, *w_right53, *w_left53;

static void check_direct53_q(uint64_t q, uint64_t *probes) {
    (*probes)++;
    uint64_t x = (q + ((1ULL << 43) - 1)) & ((1ULL << 43) - 1);
    if (qualifies9(x)) {
        if (!in_xs9(x)) {
            fprintf(stderr, "FATAL: unexpected nine-rise hit %" PRIu64 "\n", x);
            exit(1);
        }
        vec_push(&nine_hits, x);
    }
}

static void enum_direct53_rec(int rem, int i, int s, int f, uint64_t q, uint64_t *probes) {
    check_direct53_q(q, probes);
    for (int sp = s + 1; sp + f < 43; ++sp) {
        int gm = gmax9(i, sp, 0);
        if (gm <= f) continue;
        uint64_t t = vpow43[sp];
        uint64_t op = (q + ((t << f) & ((1ULL << 43) - 1))) & ((1ULL << 43) - 1);
        if (sp + gm >= 43) check_direct53_q(op, probes);
        if (rem > 0) {
            int g_hi = min_int(gm + 1, 43 - sp);
            for (int g = f + 1; g < g_hi; ++g) {
                uint64_t qp = sub64(op, (t << g) & ((1ULL << 43) - 1), (1ULL << 43) - 1);
                enum_direct53_rec(rem - 1, i + 1, sp, g, qp, probes);
            }
        }
    }
}

static void run_direct53_verify(void) {
    w_direct53 = xcalloc(43 * 16 * 43, sizeof(uint64_t));
    uint64_t total_probes = 0;
    /* Heads: q=0, i=0 openings, i=1 stops */
    check_direct53_q(0, &total_probes);
    for (int s1 = 1; s1 < 43; ++s1) {
        int gm1 = gmax9(0, s1, 0);
        if (gm1 <= 0) continue;
        uint64_t t1 = vpow43[s1];
        if (s1 + gm1 >= 43) check_direct53_q(t1, &total_probes);
        int f1_hi = min_int(gm1 + 1, 43 - s1);
        for (int f1 = 1; f1 < f1_hi; ++f1) {
            if (f1 >= 16) die("f1 >= 16 violated");
            uint64_t q1 = sub64(t1, (t1 << f1) & ((1ULL << 43) - 1), (1ULL << 43) - 1);
            check_direct53_q(q1, &total_probes);
            for (int s2 = s1 + 1; s2 + f1 < 43; ++s2) {
                int gm2 = gmax9(1, s2, 0);
                if (gm2 <= f1) continue;
                uint64_t p = 0;
                uint64_t t2 = vpow43[s2];
                uint64_t op2 = (q1 + ((t2 << f1) & ((1ULL << 43) - 1))) & ((1ULL << 43) - 1);
                if (s2 + gm2 >= 43) check_direct53_q(op2, &p);
                int f2_hi = min_int(gm2 + 1, 43 - s2);
                for (int f2 = f1 + 1; f2 < f2_hi; ++f2) {
                    uint64_t q2 = sub64(op2, (t2 << f2) & ((1ULL << 43) - 1), (1ULL << 43) - 1);
                    enum_direct53_rec(2, 2, s2, f2, q2, &p);
                }
                w_direct53[s1 * 688 + f1 * 43 + s2] = p;
                total_probes += p;
            }
        }
    }
    printf("[test53 Direct] probes=%" PRIu64 " hits_raw=%zu\n", total_probes, nine_hits.len);
    if (total_probes != 22407291ULL) die("test53 direct probe count mismatch");
}

static void enum_right53_rec(int rem, int i, int s, int f, uint64_t q, Vec64 *vals, uint64_t *rcnt, uint64_t *w) {
    vec_push(vals, q);
    (*rcnt)++;
    (*w)++;
    if (rem == 0) return;
    int s_hi = (i <= 6) ? min_int(60, 72 - f) : (72 - f);
    for (int sp = s + 1; sp < s_hi; ++sp) {
        int gm = gmax9(i, sp, 5);
        if (gm <= f) continue;
        uint64_t t = vpow53R[sp];
        uint64_t op = (q + ((t << f) & ((1ULL << 57) - 1))) & ((1ULL << 57) - 1);
        if (sp + gm >= 72) {
            vec_push(vals, op);
            (*rcnt)++;
            (*w)++;
        }
        int g_hi = min_int(gm + 1, 72 - sp);
        for (int g = f + 1; g < g_hi; ++g) {
            uint64_t qp = sub64(op, (t << g) & ((1ULL << 57) - 1), (1ULL << 57) - 1);
            enum_right53_rec(rem - 1, i + 1, sp, g, qp, vals, rcnt, w);
        }
    }
}

static void run_right53_build(void) {
    Vec64 vals = {0};
    w_right53 = xcalloc(45 * 27 * 45, sizeof(uint64_t));
    uint64_t rcnt = 0;

    /* Heads: q=0, open6, q6 */
    vec_push(&vals, 0);
    rcnt++;
    for (int s6 = 15; s6 < 60; ++s6) {
        int gm6 = gmax9(5, s6, 5);
        if (gm6 <= 0) continue;
        uint64_t t6 = vpow53R[s6];
        if (s6 + gm6 >= 72) {
            vec_push(&vals, t6);
            rcnt++;
        }
        int f6_hi = min_int(gm6 + 1, 72 - s6);
        for (int f6 = 1; f6 < f6_hi; ++f6) {
            if (f6 >= 27) die("f6 >= 27 violated");
            uint64_t q6 = sub64(t6, (t6 << f6) & ((1ULL << 57) - 1), (1ULL << 57) - 1);
            vec_push(&vals, q6);
            rcnt++;
            int s7_hi = min_int(60, 72 - f6);
            for (int s7 = s6 + 1; s7 < s7_hi; ++s7) {
                int gm7 = gmax9(6, s7, 5);
                if (gm7 <= f6) continue;
                uint64_t w = 0;
                uint64_t t7 = vpow53R[s7];
                uint64_t op7 = (q6 + ((t7 << f6) & ((1ULL << 57) - 1))) & ((1ULL << 57) - 1);
                if (s7 + gm7 >= 72) {
                    vec_push(&vals, op7);
                    rcnt++;
                    w++;
                }
                int f7_hi = min_int(gm7 + 1, 72 - s7);
                for (int f7 = f6 + 1; f7 < f7_hi; ++f7) {
                    uint64_t q7 = sub64(op7, (t7 << f7) & ((1ULL << 57) - 1), (1ULL << 57) - 1);
                    enum_right53_rec(1, 7, s7, f7, q7, &vals, &rcnt, &w);
                }
                w_right53[(s6 - 15) * 1215 + f6 * 45 + (s7 - 15)] = w;
            }
        }
    }
    if (rcnt != 6066135ULL) die("test53 right count mismatch");

    build_packed_table(&tr53, &vals, 57, 34);
    presR53_bin = xcalloc(1 << 24, 1); /* 16 MB = 2^27 bits */
    for (size_t i = 0; i < tr53.n_vals; ++i) {
        bit_set(presR53_bin, tr53.sorted_vals[i] >> 30);
    }
    uint64_t popR = 0;
    for (size_t i = 0; i < (1u << 24); ++i) popR += (uint64_t)__builtin_popcount(presR53_bin[i]);
    printf("[test53 Right ] right=%" PRIu64 " unique=%zu max_cnt=%u presR53_fill=%.4f tr53_val=%.2fMB\n",
           rcnt, tr53.n_vals, tr53.max_cnt, (double)popR / 134217728.0,
           (double)tr53.values_bytes / (1024.0 * 1024.0));

    for (size_t i = 0; i < tr53.n_vals; ++i) {
        uint64_t rv = tr53.sorted_vals[i];
        if (!bit_get(presR53_bin, rv >> 30)) die("presR53 missing");
        if (!packed_table_contains(&tr53, (uint32_t)(rv >> 34), rv)) die("tr53 missing");
    }
}

static uint64_t g_left53_cnt, g_left53_pres_hits, g_left53_joined;

static void check_buck53_c(int F, u128 L, u128 qhi, u128 W, uint32_t pb, uint64_t *w) {
    (*w)++;
    if (!bit_get(presR53_bin, pb)) return;
    g_left53_pres_hits++;
    (*w) += 2;
    uint32_t tb = pb >> 4;
    for (uint32_t k = tr53.buck_start[tb]; k < tr53.buck_start[tb + 1]; ++k) {
        u128 R = (u128)tr53.sorted_vals[k] << 15;
        if (((qhi + R) & MASK72) < W) {
            g_left53_joined++;
            uint64_t x = (uint64_t)(((L + (R << F)) + MASK43) & MASK43);
            if (qualifies9(x)) {
                if (!in_xs9(x)) die("unexpected joined nine-rise hit");
                vec_push(&nine_hits, x);
            }
        }
    }
}

static void enum_full53_rec(int rem, int i, int s, int f, u128 q, uint64_t *w) {
    if (rem == 0) {
        g_left53_cnt++;
        u128 qhi = (q >> f) & MASK72;
        u128 lo = (((u128)1 << 72) - qhi) & MASK72;
        u128 W = (u128)1 << (43 - f);
        uint32_t b0 = (uint32_t)(lo >> 45);
        uint32_t b1 = (uint32_t)(((lo + W - 1) & MASK72) >> 45);
        check_buck53_c(f, q, qhi, W, b0, w);
        if (b1 != b0) check_buck53_c(f, q, qhi, W, b1, w);
        return;
    }
    for (int sp = s + 1; sp + f < 43; ++sp) {
        int gm = gmax9(i, sp, 0);
        if (gm <= f) continue;
        u128 t = vpow110[sp];
        u128 op = (q + ((t << f) & MASK110)) & MASK110;
        int g_hi = min_int(gm + 1, 43 - sp);
        for (int g = f + 1; g < g_hi; ++g) {
            u128 qp = sub128(op, (t << g) & MASK110, MASK110);
            enum_full53_rec(rem - 1, i + 1, sp, g, qp, w);
        }
    }
}

static void run_left53_verify(void) {
    w_left53 = xcalloc(43 * 16 * 43 * 14, sizeof(uint64_t));
    for (int s1 = 1; s1 < 43; ++s1) {
        int gm1 = gmax9(0, s1, 0);
        if (gm1 <= 0) continue;
        u128 t1 = vpow110[s1];
        int f1_hi = min_int(gm1 + 1, 43 - s1);
        for (int f1 = 1; f1 < f1_hi; ++f1) {
            u128 q1 = sub128(t1, (t1 << f1) & MASK110, MASK110);
            for (int s2 = s1 + 1; s2 + f1 < 43; ++s2) {
                int gm2 = gmax9(1, s2, 0);
                if (gm2 <= f1) continue;
                u128 t2 = vpow110[s2];
                u128 op2 = (q1 + ((t2 << f1) & MASK110)) & MASK110;
                int f2_hi = min_int(gm2 + 1, 43 - s2);
                for (int f2 = f1 + 1; f2 < f2_hi; ++f2) {
                    if (f2 >= 14) die("f2 >= 14 violated");
                    u128 q2 = sub128(op2, (t2 << f2) & MASK110, MASK110);
                    uint64_t w = 0;
                    enum_full53_rec(3, 2, s2, f2, q2, &w);
                    w_left53[s1 * 9632 + f1 * 602 + s2 * 14 + f2] = w;
                }
            }
        }
    }
    size_t n9 = sort_unique(&nine_hits);
    uint64_t sum_x = 0;
    for (size_t i = 0; i < n9; ++i) {
        if (nine_hits.a[i] != XS_NINE[i]) die("nine_hits != XS_NINE");
        sum_x += nine_hits.a[i];
    }
    printf("[test53 Left  ] full=%" PRIu64 " pres_hits=%" PRIu64 " joined=%" PRIu64 " distinct=%zu sum_x=%" PRIu64 "\n",
           g_left53_cnt, g_left53_pres_hits, g_left53_joined, n9, sum_x);
    if (g_left53_cnt != 38215605ULL) die("test53 full left count mismatch");
    if (n9 != 21 || sum_x != 120373150672507ULL) die("test53 distinct starts mismatch!");
}

/* ===== Emit binaries + Data.lean + Heads.lean + all slices + Slices.lean ===== */

enum {
    N_DIRECT7 = 4,  SUB_DIRECT7 = 16,
    N_STAGE17 = 8,  SUB_STAGE17 = 32,
    N_STAGE27 = 32, SUB_STAGE27 = 64,
    N_STAGE37 = 8,  SUB_STAGE37 = 32,
    N_DIRECT53 = 8, SUB_DIRECT53 = 32,
    N_RIGHT53  = 8, SUB_RIGHT53  = 32,
    N_LEFT53   = 16, SUB_LEFT53  = 64
};

static void emit_all(void) {
    mkdir(BIN_OUT, 0755);

    /* Pack seven_sorted.bin: 3185 * 48 bits = 19,110 bytes */
    size_t seven_bytes = 3185 * 6;
    uint8_t *seven_bin = xcalloc(seven_bytes, 1);
    for (size_t i = 0; i < 3185; ++i) {
        write_bits(seven_bin, (uint64_t)i * 48ULL, seven_hits.a[i], 48);
    }
    write_bin_file(BIN_OUT "/seven_sorted.bin", seven_bin, seven_bytes);
    write_bin_file(BIN_OUT "/presL7.bin", presL7_bin, 1 << 24);
    write_bin_file(BIN_OUT "/presR7.bin", presR7_bin, 1 << 21);
    write_bin_file(BIN_OUT "/tr7_offsets.bin", tr7.offsets_bin, tr7.offsets_bytes);
    write_bin_file(BIN_OUT "/tr7_values.bin", tr7.values_bin, tr7.values_bytes);
    write_bin_file(BIN_OUT "/presR53.bin", presR53_bin, 1 << 24);
    write_bin_file(BIN_OUT "/tr53_offsets.bin", tr53.offsets_bin, tr53.offsets_bytes);
    write_bin_file(BIN_OUT "/tr53_values.bin", tr53.values_bin, tr53.values_bytes);
    free(seven_bin);

    /* Emit Data.lean */
    {
        FILE *f = fopen(DIR_OUT "/Data.lean", "w");
        if (!f) die("cannot open Data.lean");
        fprintf(f,
            "import NineCert.Kernel\n"
            "import NineCert.Loader\n\n"
            "namespace NineCert\n\n"
            "def sevenSorted : Nat := binNat%% \"NineCert/bin/seven_sorted.bin\"\n"
            "def presL7      : Nat := binNat%% \"NineCert/bin/presL7.bin\"\n"
            "def presR7      : Nat := binNat%% \"NineCert/bin/presR7.bin\"\n"
            "def tr7Offsets  : Nat := binNat%% \"NineCert/bin/tr7_offsets.bin\"\n"
            "def tr7Values   : Nat := binNat%% \"NineCert/bin/tr7_values.bin\"\n"
            "def presR53     : Nat := binNat%% \"NineCert/bin/presR53.bin\"\n"
            "def tr53Offsets : Nat := binNat%% \"NineCert/bin/tr53_offsets.bin\"\n"
            "def tr53Values  : Nat := binNat%% \"NineCert/bin/tr53_values.bin\"\n\n"
            "def tr7 : SplitTable := ⟨tr7Offsets, tr7Values, 59, mask59⟩\n"
            "def tr53 : SplitTable := ⟨tr53Offsets, tr53Values, 57, mask57⟩\n\n"
            "end NineCert\n");
        fclose(f);
    }

    /* Emit Heads.lean */
    {
        FILE *f = fopen(DIR_OUT "/Heads.lean", "w");
        if (!f) die("cannot open Heads.lean");
        fprintf(f,
            "import NineCert.Kernel\n"
            "import NineCert.Data\n\n"
            "namespace NineCert\n\n"
            "set_option maxRecDepth 20000\n"
            "set_option maxHeartbeats 0\n\n"
            "theorem direct7Heads_ok : direct7Heads sevenSorted = true := by decide +kernel\n"
            "theorem right7Heads_ok  : right7Heads presL7 presR7 tr7 = true := by decide +kernel\n"
            "theorem direct53Heads_ok : direct53Heads = true := by decide +kernel\n"
            "theorem right53Heads_ok  : right53Heads presR53 tr53 = true := by decide +kernel\n\n"
            "end NineCert\n");
        fclose(f);
    }

    /* Partition & emit all 7 slice groups */
    int c_d7[N_DIRECT7 + 1], c_s1[N_STAGE17 + 1], c_s2[N_STAGE27 + 1], c_s3[N_STAGE37 + 1];
    int c_d53[N_DIRECT53 + 1], c_r53[N_RIGHT53 + 1], c_l53[N_LEFT53 + 1];
    partition_weights(w_direct7,  46 * 46,           N_DIRECT7,  c_d7);
    partition_weights(w_stage1_7, 46 * 46 * 46,      N_STAGE17,  c_s1);
    partition_weights(w_stage2_7, 63 * 63 * 63,      N_STAGE27,  c_s2);
    partition_weights(w_stage3_7, 46 * 46 * 46,      N_STAGE37,  c_s3);
    partition_weights(w_direct53, 43 * 16 * 43,      N_DIRECT53, c_d53);
    partition_weights(w_right53,  45 * 27 * 45,      N_RIGHT53,  c_r53);
    partition_weights(w_left53,   43 * 16 * 43 * 14, N_LEFT53,   c_l53);

    char mod[64], thm[64];
    for (int i = 0; i < N_DIRECT7; ++i) {
        snprintf(mod, sizeof(mod), "Direct7_%02d", i);
        snprintf(thm, sizeof(thm), "direct7_%02d", i);
        emit_slice_module(mod, thm, "direct7Idx sevenSorted", "import NineCert.Data",
                          w_direct7, c_d7[i], c_d7[i + 1], SUB_DIRECT7);
    }
    for (int i = 0; i < N_STAGE17; ++i) {
        snprintf(mod, sizeof(mod), "Stage1_7_%02d", i);
        snprintf(thm, sizeof(thm), "stage1_7_%02d", i);
        emit_slice_module(mod, thm, "full7Idx (markPresL7 presL7)", "import NineCert.Data",
                          w_stage1_7, c_s1[i], c_s1[i + 1], SUB_STAGE17);
    }
    for (int i = 0; i < N_STAGE27; ++i) {
        snprintf(mod, sizeof(mod), "Stage2_7_%02d", i);
        snprintf(thm, sizeof(thm), "stage2_7_%02d", i);
        emit_slice_module(mod, thm, "right7Idx presL7 presR7 tr7", "import NineCert.Data",
                          w_stage2_7, c_s2[i], c_s2[i + 1], SUB_STAGE27);
    }
    for (int i = 0; i < N_STAGE37; ++i) {
        snprintf(mod, sizeof(mod), "Stage3_7_%02d", i);
        snprintf(thm, sizeof(thm), "stage3_7_%02d", i);
        emit_slice_module(mod, thm, "full7Idx (join7Leaf sevenSorted presR7 tr7)", "import NineCert.Data",
                          w_stage3_7, c_s3[i], c_s3[i + 1], SUB_STAGE37);
    }
    for (int i = 0; i < N_DIRECT53; ++i) {
        snprintf(mod, sizeof(mod), "Direct53_%02d", i);
        snprintf(thm, sizeof(thm), "direct53_%02d", i);
        emit_slice_module(mod, thm, "direct53Idx", "",
                          w_direct53, c_d53[i], c_d53[i + 1], SUB_DIRECT53);
    }
    for (int i = 0; i < N_RIGHT53; ++i) {
        snprintf(mod, sizeof(mod), "Right53_%02d", i);
        snprintf(thm, sizeof(thm), "right53_%02d", i);
        emit_slice_module(mod, thm, "right53Idx presR53 tr53", "import NineCert.Data",
                          w_right53, c_r53[i], c_r53[i + 1], SUB_RIGHT53);
    }
    for (int i = 0; i < N_LEFT53; ++i) {
        snprintf(mod, sizeof(mod), "Left53_%02d", i);
        snprintf(thm, sizeof(thm), "left53_%02d", i);
        emit_slice_module(mod, thm, "left53Idx presR53 tr53", "import NineCert.Data",
                          w_left53, c_l53[i], c_l53[i + 1], SUB_LEFT53);
    }

    /* Emit Slices.lean stitching all contiguous PureDone slices */
    FILE *f = fopen(DIR_OUT "/Slices.lean", "w");
    if (!f) die("cannot open Slices.lean");
    fprintf(f, "import NineCert.Heads\n");
    for (int i = 0; i < N_DIRECT7; ++i)  fprintf(f, "import NineCert.Direct7_%02d\n", i);
    for (int i = 0; i < N_STAGE17; ++i)  fprintf(f, "import NineCert.Stage1_7_%02d\n", i);
    for (int i = 0; i < N_STAGE27; ++i)  fprintf(f, "import NineCert.Stage2_7_%02d\n", i);
    for (int i = 0; i < N_STAGE37; ++i)  fprintf(f, "import NineCert.Stage3_7_%02d\n", i);
    for (int i = 0; i < N_DIRECT53; ++i) fprintf(f, "import NineCert.Direct53_%02d\n", i);
    for (int i = 0; i < N_RIGHT53; ++i)  fprintf(f, "import NineCert.Right53_%02d\n", i);
    for (int i = 0; i < N_LEFT53; ++i)   fprintf(f, "import NineCert.Left53_%02d\n", i);
    fprintf(f, "\nnamespace NineCert\n\n");

    struct { const char *name; const char *fn; const char *pfx; int n; int hi; } groups[] = {
        { "direct7_done",  "direct7Idx sevenSorted",                      "direct7",  N_DIRECT7,  46 * 46 },
        { "stage1_7_done", "full7Idx (markPresL7 presL7)",                "stage1_7", N_STAGE17,  46 * 46 * 46 },
        { "stage2_7_done", "right7Idx presL7 presR7 tr7",                 "stage2_7", N_STAGE27,  63 * 63 * 63 },
        { "stage3_7_done", "full7Idx (join7Leaf sevenSorted presR7 tr7)", "stage3_7", N_STAGE37,  46 * 46 * 46 },
        { "direct53_done", "direct53Idx",                                 "direct53", N_DIRECT53, 43 * 16 * 43 },
        { "right53_done",  "right53Idx presR53 tr53",                     "right53",  N_RIGHT53,  45 * 27 * 45 },
        { "left53_done",   "left53Idx presR53 tr53",                      "left53",   N_LEFT53,   43 * 16 * 43 * 14 },
    };
    for (size_t g = 0; g < sizeof(groups) / sizeof(groups[0]); ++g) {
        fprintf(f, "theorem %s : PureDone (%s) 0 %d :=\n  ", groups[g].name, groups[g].fn, groups[g].hi);
        for (int i = 0; i < groups[g].n - 1; ++i) fprintf(f, "(PureDone.append ");
        fprintf(f, "%s_00", groups[g].pfx);
        for (int i = 1; i < groups[g].n; ++i) fprintf(f, " %s_%02d)", groups[g].pfx, i);
        fprintf(f, "\n\n");
    }
    fprintf(f, "end NineCert\n");
    fclose(f);
    printf("Emitted Data.lean, Heads.lean, 84 slice modules, and Slices.lean.\n");
}

int main(int argc, char **argv) {
    int do_emit = (argc == 2 && strcmp(argv[1], "--emit") == 0);
    clock_t t0 = clock();
    init_vpow();

    run_direct7_collect();
    run_stage1_7_build();
    run_stage2_7_build();
    run_stage3_7_verify();

    run_direct53_verify();
    run_right53_build();
    run_left53_verify();

    if (do_emit) emit_all();
    printf("ALL C SELF-VERIFICATION CHECKS PASSED in %.2fs!\n",
           (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
