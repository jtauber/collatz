/* Exact-integer 192-bit fixed-point Fourier column scanner for Collatz suffix
 * certificates (56-bit unit scale, 96-bit phase accumulators, 48-bit phase
 * lookup tables, 256-bit weighted Selberg accumulators). Zero floating point.
 *
 * Companion driver and error-bound verifier: collaboration/deep_suffix_cert.py
 *
 * Build: cc -O3 -std=c99 -Wall -Wextra -o deep_suffix_cert deep_suffix_cert.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef unsigned __int128 u128;

#define BITS 56
#define S_VAL (1ULL << BITS)
#define MASK12 4095ULL
#define MAX_CUT 128

/* Signed 192-bit two's-complement integer: lo + 2^64 * mid + 2^128 * hi. */
typedef struct {
    uint64_t lo;
    uint64_t mid;
    int64_t hi;
} i192;

static inline i192 i192_zero(void) {
    i192 r = {0, 0, 0};
    return r;
}

static inline void i192_add_inplace(i192 *a, i192 b) {
    u128 s0 = (u128)a->lo + b.lo;
    u128 s1 = (u128)a->mid + b.mid + (uint64_t)(s0 >> 64);
    a->lo = (uint64_t)s0;
    a->mid = (uint64_t)s1;
    a->hi += b.hi + (int64_t)(uint64_t)(s1 >> 64);
}

static inline i192 i192_sub(i192 a, i192 b) {
    uint64_t b0 = (a.lo < b.lo);
    uint64_t lo = a.lo - b.lo;
    u128 bm = (u128)b.mid + b0;
    uint64_t b1 = ((u128)a.mid < bm);
    uint64_t mid = (uint64_t)((u128)a.mid - bm);
    int64_t hi = a.hi - b.hi - (int64_t)b1;
    i192 r = {lo, mid, hi};
    return r;
}

static inline i192 i192_neg(i192 a) {
    i192 z = {0, 0, 0};
    return i192_sub(z, a);
}

static inline int i192_gt(i192 a, i192 b) {
    if (a.hi != b.hi) return a.hi > b.hi;
    if (a.mid != b.mid) return a.mid > b.mid;
    return a.lo > b.lo;
}

/* Signed i192 * int64_t truncated toward zero by BITS=56 (pure unsigned shift).
 * Satisfies |result - (a * m) / 2^56| < 1 exactly. */
static inline i192 i192_mul_trunc56(i192 a, int64_t m) {
    int neg = 0;
    uint64_t a0 = a.lo, a1 = a.mid, a2 = (uint64_t)a.hi;
    if (a.hi < 0) {
        neg = 1;
        uint64_t c0 = (a0 == 0);
        a0 = (uint64_t)(0ULL - a0);
        uint64_t c1 = (a1 == 0) && c0;
        a1 = ~a1 + c0;
        a2 = ~a2 + c1;
    }
    uint64_t um;
    if (m < 0) {
        um = (uint64_t)(0ULL - (uint64_t)m);
        neg ^= 1;
    } else {
        um = (uint64_t)m;
    }
    u128 p0 = (u128)a0 * um;
    u128 p1 = (u128)a1 * um + (uint64_t)(p0 >> 64);
    uint64_t w0 = (uint64_t)p0;
    uint64_t w1 = (uint64_t)p1;
    uint64_t r0 = (w0 >> BITS) | (w1 << (64 - BITS));
    uint64_t r1, r2;
    if (__builtin_expect(a2 == 0, 1)) {
        uint64_t w2 = (uint64_t)(p1 >> 64);
        r1 = (w1 >> BITS) | (w2 << (64 - BITS));
        r2 = w2 >> BITS;
    } else {
        u128 p2 = (u128)a2 * um + (uint64_t)(p1 >> 64);
        uint64_t w2 = (uint64_t)p2;
        uint64_t w3 = (uint64_t)(p2 >> 64);
        r1 = (w1 >> BITS) | (w2 << (64 - BITS));
        r2 = (w2 >> BITS) | (w3 << (64 - BITS));
    }
    if (neg) {
        uint64_t c0 = (r0 == 0);
        r0 = (uint64_t)(0ULL - r0);
        uint64_t c1 = (r1 == 0) && c0;
        r1 = ~r1 + c0;
        r2 = ~r2 + c1;
    }
    i192 r = {r0, r1, (int64_t)r2};
    return r;
}

/* Portable signed trunc-toward-zero shift by BITS=56 on 128-bit product. */
static inline int64_t i128_trunc56(__int128 v) {
    if (v < 0) {
        u128 uv = (u128)(0 - v);
        return -(int64_t)(uv >> BITS);
    }
    return (int64_t)(((u128)v) >> BITS);
}

static inline void mul64(int64_t x, int64_t y, int64_t a, int64_t b,
                         int64_t *rx, int64_t *ry) {
    __int128 p1 = (__int128)x * a - (__int128)y * b;
    __int128 p2 = (__int128)x * b + (__int128)y * a;
    *rx = i128_trunc56(p1);
    *ry = i128_trunc56(p2);
}

static inline uint64_t isqrt128(u128 n) {
    if (n == 0) return 0;
    int b = 127;
    while (b > 0 && !((n >> b) & 1)) b--;
    u128 x = (u128)1 << ((b >> 1) + 1);
    for (;;) {
        u128 y = (x + n / x) >> 1;
        if (y >= x) return (uint64_t)x;
        x = y;
    }
}

static inline int i192_bitlen_abs(i192 a, uint64_t *o0, uint64_t *o1, uint64_t *o2) {
    if (a.hi < 0) a = i192_neg(a);
    *o0 = a.lo;
    *o1 = a.mid;
    *o2 = (uint64_t)a.hi;
    if (*o2) return 128 + (64 - __builtin_clzll(*o2));
    if (*o1) return 64 + (64 - __builtin_clzll(*o1));
    if (*o0) return 64 - __builtin_clzll(*o0);
    return 0;
}

static inline uint64_t u192_shr_ceil(uint64_t l0, uint64_t l1, uint64_t l2, int sh) {
    if (sh == 0) return l0;
    uint64_t q, rem_nz;
    if (sh < 64) {
        q = (l0 >> sh) | (l1 << (64 - sh));
        rem_nz = (l0 & ((1ULL << sh) - 1)) != 0;
    } else if (sh == 64) {
        q = l1;
        rem_nz = (l0 != 0);
    } else if (sh < 128) {
        int s = sh - 64;
        q = (l1 >> s) | (l2 << (64 - s));
        rem_nz = (l0 != 0) || ((l1 & ((1ULL << s) - 1)) != 0);
    } else {
        int s = sh - 128;
        q = l2 >> s;
        rem_nz = (l0 != 0) || (l1 != 0) || (s > 0 && (l2 & ((1ULL << s) - 1)) != 0);
    }
    return q + rem_nz;
}

/* Strict upper bound on sqrt(x^2 + y^2) as nonnegative i192. */
static inline i192 complex_abs_upper(i192 x, i192 y) {
    uint64_t x0, x1, x2, y0, y1, y2;
    int bx = i192_bitlen_abs(x, &x0, &x1, &x2);
    int by = i192_bitlen_abs(y, &y0, &y1, &y2);
    int b = bx > by ? bx : by;
    if (b == 0) return i192_zero();
    int sh = (b > 62) ? (b - 62) : 0;
    uint64_t hx = u192_shr_ceil(x0, x1, x2, sh);
    uint64_t hy = u192_shr_ceil(y0, y1, y2, sh);
    u128 sq = (u128)hx * hx + (u128)hy * hy;
    uint64_t rt = isqrt128(sq);
    if ((u128)rt * rt < sq) rt++;
    i192 r = {0, 0, 0};
    if (sh == 0) {
        r.lo = rt;
    } else if (sh < 64) {
        r.lo = rt << sh;
        r.mid = rt >> (64 - sh);
    } else if (sh == 64) {
        r.mid = rt;
    } else if (sh < 128) {
        int s = sh - 64;
        r.mid = rt << s;
        r.hi = (int64_t)(rt >> (64 - s));
    } else {
        int s = sh - 128;
        r.hi = (int64_t)(rt << s);
    }
    return r;
}

static int64_t T_re[4][4096], T_im[4][4096];

static inline void phase48(uint64_t u48, int64_t *re, int64_t *im) {
    int64_t x1, y1, x2, y2;
    mul64(T_re[0][u48 >> 36], T_im[0][u48 >> 36],
          T_re[1][(u48 >> 24) & MASK12], T_im[1][(u48 >> 24) & MASK12], &x1, &y1);
    mul64(T_re[2][(u48 >> 12) & MASK12], T_im[2][(u48 >> 12) & MASK12],
          T_re[3][u48 & MASK12], T_im[3][u48 & MASK12], &x2, &y2);
    mul64(x1, y1, x2, y2, re, im);
}

typedef struct { uint64_t w[4]; } u256;

static inline void u256_add_u192_mul_u64(u256 *acc, i192 val, uint64_t c) {
    u128 p0 = (u128)val.lo * c;
    u128 p1 = (u128)val.mid * c + (uint64_t)(p0 >> 64);
    u128 p2 = (u128)(uint64_t)val.hi * c + (uint64_t)(p1 >> 64);
    uint64_t t0 = (uint64_t)p0;
    uint64_t t1 = (uint64_t)p1;
    uint64_t t2 = (uint64_t)p2;
    uint64_t t3 = (uint64_t)(p2 >> 64);
    u128 s = (u128)acc->w[0] + t0; acc->w[0] = (uint64_t)s;
    s = (u128)acc->w[1] + t1 + (uint64_t)(s >> 64); acc->w[1] = (uint64_t)s;
    s = (u128)acc->w[2] + t2 + (uint64_t)(s >> 64); acc->w[2] = (uint64_t)s;
    acc->w[3] += t3 + (uint64_t)(s >> 64);
}

static int CUT = 86;
static int lower_arr[MAX_CUT + 1];
static u128 alpha_step[MAX_CUT][MAX_CUT];
static u128 alpha_cur[MAX_CUT][MAX_CUT];

#define MAX_S 16
static int num_s = 0;
static int s_vals[MAX_S];
static uint64_t L_caps[MAX_S];
static u256 w_std[MAX_CUT + 1];
static u256 w_cap[MAX_S][MAX_CUT + 1];
static i192 peak_a[MAX_CUT + 1];

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <table_file> <D> [s1 s2 ...]\n", argv[0]);
        return 1;
    }
    FILE *fp = fopen(argv[1], "r");
    if (!fp) { perror("fopen"); return 1; }
    uint64_t D = strtoull(argv[2], NULL, 10);
    const uint64_t CSCALE = 1ULL << 48;
    if (D == 0 || (CSCALE % D) != 0 || D > (1ULL << 24)) {
        fprintf(stderr, "D must divide 2^48 and be <= 2^24\n");
        return 1;
    }
    num_s = argc - 3;
    if (num_s > MAX_S) {
        fprintf(stderr, "Too many s values (max %d)\n", MAX_S);
        return 1;
    }
    for (int j = 0; j < num_s; j++) {
        s_vals[j] = atoi(argv[3 + j]);
        if (s_vals[j] < 1 || s_vals[j] > 30) {
            fprintf(stderr, "s must be in [1, 30]\n");
            return 1;
        }
        /* Strict upper bound on 2^48 * 2 * (2^{-s} + 2^{-400}): */
        L_caps[j] = (2ULL << (48 - s_vals[j])) + 1ULL;
    }

    for (int t = 0; t < 4; t++) {
        for (int i = 0; i < 4096; i++) {
            long long re, im;
            if (fscanf(fp, "%lld %lld", &re, &im) != 2) return 2;
            T_re[t][i] = re;
            T_im[t][i] = im;
        }
    }
    if (fscanf(fp, "%d", &CUT) != 1 || CUT <= 0 || CUT > MAX_CUT) return 3;
    for (int i = 0; i <= CUT; i++) {
        if (fscanf(fp, "%d", &lower_arr[i]) != 1) return 4;
    }
    for (int i = 0; i < CUT; i++) {
        for (int k = 0; k <= i; k++) {
            unsigned long long hi32, lo64;
            if (fscanf(fp, "%llu %llu", &hi32, &lo64) != 2) return 5;
            alpha_step[i][k] = (((u128)hi32) << 64) | lo64;
            alpha_cur[i][k] = 0;
        }
    }
    fclose(fp);

    const u128 MASK96 = (((u128)1) << 96) - 1;
    const uint64_t term2 = (2ULL * CSCALE) / D;
    i192 row_re[MAX_CUT + 2], row_im[MAX_CUT + 2];

    for (uint64_t h = 1; h < D; h++) {
        row_re[0].lo = S_VAL; row_re[0].mid = 0; row_re[0].hi = 0;
        row_im[0].lo = 0; row_im[0].mid = 0; row_im[0].hi = 0;
        for (int k = 1; k <= CUT; k++) {
            row_re[k] = i192_zero();
            row_im[k] = i192_zero();
        }

        for (int i = 0; i < CUT; i++) {
            int lo_prev = lower_arr[i];
            int lo_next = lower_arr[i + 1];
            for (int k = i; k >= lo_prev; k--) {
                u128 cur = (alpha_cur[i][k] + alpha_step[i][k]) & MASK96;
                alpha_cur[i][k] = cur;
                i192 rr = row_re[k], ri = row_im[k];
                if ((rr.lo | rr.mid | (uint64_t)rr.hi |
                     ri.lo | ri.mid | (uint64_t)ri.hi) == 0) continue;
                int64_t pr, pi;
                phase48((uint64_t)(cur >> 48), &pr, &pi);
                i192 xr = i192_sub(i192_mul_trunc56(rr, pr), i192_mul_trunc56(ri, pi));
                i192 xi = i192_mul_trunc56(rr, pi);
                i192_add_inplace(&xi, i192_mul_trunc56(ri, pr));
                i192_add_inplace(&row_re[k + 1], xr);
                i192_add_inplace(&row_im[k + 1], xi);
            }
            for (int k = lo_prev; k < lo_next; k++) {
                row_re[k] = i192_zero();
                row_im[k] = i192_zero();
            }
        }

        uint64_t c1 = (2ULL * CSCALE + 3ULL * h - 1ULL) / (3ULL * h);
        uint64_t c_std = c1 + term2;
        uint64_t c_s[MAX_S];
        for (int j = 0; j < num_s; j++) {
            uint64_t m = (c1 < L_caps[j]) ? c1 : L_caps[j];
            c_s[j] = m + term2;
        }
        for (int a = lower_arr[CUT]; a <= CUT; a++) {
            i192 mag = complex_abs_upper(row_re[a], row_im[a]);
            u256_add_u192_mul_u64(&w_std[a], mag, c_std);
            for (int j = 0; j < num_s; j++) {
                u256_add_u192_mul_u64(&w_cap[j][a], mag, c_s[j]);
            }
            if (i192_gt(mag, peak_a[a])) peak_a[a] = mag;
        }
        if ((h & 262143ULL) == 0) {
            fprintf(stderr, "Checked %llu / %llu\n",
                    (unsigned long long)h, (unsigned long long)(D - 1));
            fflush(stderr);
        }
    }

    printf("# D=%llu CUT=%d S_BITS=%d CSCALE_BITS=48 S_LIST=",
           (unsigned long long)D, CUT, BITS);
    for (int j = 0; j < num_s; j++) {
        printf("%s%d", j ? "," : "", s_vals[j]);
    }
    printf("\n");
    for (int a = lower_arr[CUT]; a <= CUT; a++) {
        printf("%d %016llx%016llx%016llx%016llx %016llx%016llx%016llx",
               a,
               (unsigned long long)w_std[a].w[3], (unsigned long long)w_std[a].w[2],
               (unsigned long long)w_std[a].w[1], (unsigned long long)w_std[a].w[0],
               (unsigned long long)(uint64_t)peak_a[a].hi,
               (unsigned long long)peak_a[a].mid,
               (unsigned long long)peak_a[a].lo);
        for (int j = 0; j < num_s; j++) {
            printf(" %016llx%016llx%016llx%016llx",
                   (unsigned long long)w_cap[j][a].w[3],
                   (unsigned long long)w_cap[j][a].w[2],
                   (unsigned long long)w_cap[j][a].w[1],
                   (unsigned long long)w_cap[j][a].w[0]);
        }
        printf("\n");
    }
    return 0;
}
