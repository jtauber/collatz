/* Exact-integer 2-adic 2+3 Meet-in-the-Middle FiveRise search engine.
 * Finds ALL odd x < 2^N whose first 5 consecutive Collatz odd-step rises
 * total at least K (proving Cap 5 N (K-1) when zero witnesses exist).
 * Supports T-shift normalization (s1' == 1 mod (T+1)), pthreads, and
 * top-pbits hash partitioning. Zero floating point in any proof step.
 *
 * Companion verifier & note:
 *   collaboration/five_rise_audit.py
 *   collaboration/FiveRiseMITM.md
 *
 * Build: cc -O3 -std=c11 -Wall -Wextra -pthread -o five_rise_mitm five_rise_mitm.c
 * Usage: ./five_rise_mitm <N> <K> [T=0] [nthreads=8] [pbits=0]
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#include <pthread.h>
#include <sys/time.h>

typedef unsigned __int128 u128;

#define NLIMBS 16   /* 1024 bits for L (supports K2' + N' <= 1000) */
#define RLIMBS 8    /* 512 bits for R (supports K2' <= 500) */

typedef struct { uint64_t w[NLIMBS]; } u1024;
typedef struct { uint64_t w[RLIMBS]; } u512;

static double now_sec(void) {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (double)tv.tv_sec + 1e-6 * (double)tv.tv_usec;
}

/* --- Exact 512-bit unsigned arithmetic (for R) --- */
static inline u512 r_zero(void) { u512 r; memset(&r, 0, sizeof(r)); return r; }

static inline u512 r_add(u512 a, u512 b) {
    u512 r; u128 c = 0;
    for (int i = 0; i < RLIMBS; i++) {
        c = (u128)a.w[i] + b.w[i] + (c >> 64);
        r.w[i] = (uint64_t)c;
    }
    return r;
}

static inline u512 r_sub(u512 a, u512 b) {
    u512 r; uint64_t br = 0;
    for (int i = 0; i < RLIMBS; i++) {
        u128 s = (u128)b.w[i] + br;
        br = ((u128)a.w[i] < s);
        r.w[i] = (uint64_t)((u128)a.w[i] - s);
    }
    return r;
}

static inline u512 r_shl(u512 a, int sh) {
    u512 r = r_zero();
    if (sh >= RLIMBS * 64) return r;
    int ws = sh >> 6, bs = sh & 63;
    if (bs == 0) {
        for (int i = RLIMBS - 1; i >= ws; i--) r.w[i] = a.w[i - ws];
    } else {
        for (int i = RLIMBS - 1; i > ws; i--)
            r.w[i] = (a.w[i - ws] << bs) | (a.w[i - ws - 1] >> (64 - bs));
        r.w[ws] = a.w[0] << bs;
    }
    return r;
}

static inline u512 r_mask(u512 a, int bits) {
    if (bits >= RLIMBS * 64) return a;
    int ws = bits >> 6, bs = bits & 63;
    if (bs > 0) a.w[ws] &= ((1ULL << bs) - 1); else a.w[ws] = 0;
    for (int i = ws + 1; i < RLIMBS; i++) a.w[i] = 0;
    return a;
}

static inline uint64_t r_top64(u512 a, int bits) {
    if (bits <= 64) return a.w[0] << (64 - bits);
    int sh = bits - 64; int ws = sh >> 6, bs = sh & 63;
    if (bs == 0) return a.w[ws];
    uint64_t lo = a.w[ws] >> bs;
    uint64_t hi = (ws + 1 < RLIMBS) ? (a.w[ws + 1] << (64 - bs)) : 0;
    return lo | hi;
}

/* --- Exact 1024-bit unsigned arithmetic (for L) --- */
static inline u1024 u_zero(void) { u1024 r; memset(&r, 0, sizeof(r)); return r; }
static inline u1024 u_u64(uint64_t v) { u1024 r = u_zero(); r.w[0] = v; return r; }
static inline u1024 u_from_r(u512 a) {
    u1024 r = u_zero(); for (int i = 0; i < RLIMBS; i++) r.w[i] = a.w[i]; return r;
}
static inline u512 r_from_u(u1024 a) {
    u512 r; for (int i = 0; i < RLIMBS; i++) r.w[i] = a.w[i]; return r;
}

static inline u1024 u_add(u1024 a, u1024 b) {
    u1024 r; u128 c = 0;
    for (int i = 0; i < NLIMBS; i++) {
        c = (u128)a.w[i] + b.w[i] + (c >> 64);
        r.w[i] = (uint64_t)c;
    }
    return r;
}

static inline u1024 u_sub(u1024 a, u1024 b) {
    u1024 r; uint64_t br = 0;
    for (int i = 0; i < NLIMBS; i++) {
        u128 s = (u128)b.w[i] + br;
        br = ((u128)a.w[i] < s);
        r.w[i] = (uint64_t)((u128)a.w[i] - s);
    }
    return r;
}

static inline u1024 u_shl(u1024 a, int sh) {
    u1024 r = u_zero();
    if (sh >= NLIMBS * 64) return r;
    int ws = sh >> 6, bs = sh & 63;
    if (bs == 0) {
        for (int i = NLIMBS - 1; i >= ws; i--) r.w[i] = a.w[i - ws];
    } else {
        for (int i = NLIMBS - 1; i > ws; i--)
            r.w[i] = (a.w[i - ws] << bs) | (a.w[i - ws - 1] >> (64 - bs));
        r.w[ws] = a.w[0] << bs;
    }
    return r;
}

static inline u1024 u_shr(u1024 a, int sh) {
    u1024 r = u_zero();
    if (sh >= NLIMBS * 64) return r;
    int ws = sh >> 6, bs = sh & 63;
    if (bs == 0) {
        for (int i = 0; i < NLIMBS - ws; i++) r.w[i] = a.w[i + ws];
    } else {
        for (int i = 0; i < NLIMBS - ws - 1; i++)
            r.w[i] = (a.w[i + ws] >> bs) | (a.w[i + ws + 1] << (64 - bs));
        r.w[NLIMBS - ws - 1] = a.w[NLIMBS - 1] >> bs;
    }
    return r;
}

static inline u1024 u_mask(u1024 a, int bits) {
    if (bits >= NLIMBS * 64) return a;
    int ws = bits >> 6, bs = bits & 63;
    if (bs > 0) a.w[ws] &= ((1ULL << bs) - 1); else a.w[ws] = 0;
    for (int i = ws + 1; i < NLIMBS; i++) a.w[i] = 0;
    return a;
}

static inline u1024 u_neg_mod(u1024 a, int bits) {
    return u_mask(u_sub(u_zero(), a), bits);
}

static inline int u_lt_pow2(u1024 a, int bits) {
    if (bits >= NLIMBS * 64) return 1;
    int ws = bits >> 6, bs = bits & 63;
    for (int i = ws + 1; i < NLIMBS; i++) if (a.w[i]) return 0;
    if (bs == 0) return a.w[ws] == 0;
    return (a.w[ws] >> bs) == 0;
}

static inline uint64_t u_top64(u1024 a, int bits) {
    if (bits <= 64) return a.w[0] << (64 - bits);
    int sh = bits - 64; int ws = sh >> 6, bs = sh & 63;
    if (bs == 0) return a.w[ws];
    uint64_t lo = a.w[ws] >> bs;
    uint64_t hi = (ws + 1 < NLIMBS) ? (a.w[ws + 1] << (64 - bs)) : 0;
    return lo | hi;
}

static u1024 u_mul(u1024 a, u1024 b) {
    u1024 r = u_zero();
    for (int i = 0; i < NLIMBS; i++) {
        if (!a.w[i]) continue;
        u128 c = 0;
        for (int j = 0; i + j < NLIMBS; j++) {
            c = (u128)a.w[i] * b.w[j] + r.w[i + j] + (c >> 64);
            r.w[i + j] = (uint64_t)c;
        }
    }
    return r;
}

static u1024 inv3_mod_1024(void) {
    u1024 x = u_u64(0xaaaaaaaaaaaaaaabULL);
    for (int it = 0; it < 5; it++) {
        u1024 tx = u_add(u_add(x, x), x);
        x = u_mul(x, u_sub(u_u64(2), tx));
    }
    return x;
}

/* Exact 4096-bit big integer for Collatz 5-rise replay & backward lift. */
#define BIGL 64
typedef struct { uint64_t w[BIGL]; int len; } big;

static void big_norm(big *a) { while (a->len > 0 && a->w[a->len - 1] == 0) a->len--; }

static big big_from_u(u1024 x) {
    big r; memset(&r, 0, sizeof(r));
    for (int i = 0; i < NLIMBS; i++) r.w[i] = x.w[i];
    r.len = NLIMBS; big_norm(&r); return r;
}

static u1024 u_from_big(const big *a) {
    u1024 r = u_zero();
    int lim = a->len < NLIMBS ? a->len : NLIMBS;
    for (int i = 0; i < lim; i++) r.w[i] = a->w[i];
    return r;
}

static void big_add_u64(big *a, uint64_t v) {
    u128 c = v;
    for (int i = 0; i < BIGL && c; i++) {
        c += a->w[i]; a->w[i] = (uint64_t)c; c >>= 64;
        if (i + 1 > a->len) a->len = i + 1;
    }
}

static void big_sub_u64(big *a, uint64_t v) {
    uint64_t br = v;
    for (int i = 0; i < a->len && br; i++) {
        uint64_t prev = a->w[i]; a->w[i] = prev - br; br = (prev < br);
    }
    big_norm(a);
}

static void big_mul_u64(big *a, uint64_t m) {
    u128 c = 0;
    for (int i = 0; i < a->len; i++) {
        c = (u128)a->w[i] * m + (c >> 64); a->w[i] = (uint64_t)c;
    }
    if (c >> 64) {
        if (a->len >= BIGL) { fprintf(stderr, "BIGL overflow\n"); exit(9); }
        a->w[a->len++] = (uint64_t)(c >> 64);
    }
}

static uint64_t big_div_u64(big *a, uint64_t d) {
    u128 rem = 0;
    for (int i = a->len - 1; i >= 0; i--) {
        u128 cur = (rem << 64) | a->w[i];
        a->w[i] = (uint64_t)(cur / d);
        rem = cur % d;
    }
    big_norm(a);
    return (uint64_t)rem;
}

static int big_ctz(const big *a) {
    for (int i = 0; i < a->len; i++) if (a->w[i]) return i * 64 + __builtin_ctzll(a->w[i]);
    return -1;
}

static void big_shr(big *a, int sh) {
    int ws = sh >> 6, bs = sh & 63;
    if (ws >= a->len) { a->len = 0; memset(a->w, 0, sizeof(a->w)); return; }
    int nlen = a->len - ws;
    if (bs == 0) { for (int i = 0; i < nlen; i++) a->w[i] = a->w[i + ws]; }
    else {
        for (int i = 0; i < nlen - 1; i++)
            a->w[i] = (a->w[i + ws] >> bs) | (a->w[i + ws + 1] << (64 - bs));
        a->w[nlen - 1] = a->w[a->len - 1] >> bs;
    }
    for (int i = nlen; i < a->len; i++) a->w[i] = 0;
    a->len = nlen; big_norm(a);
}

static int five_rise_sum(u1024 x) {
    if ((x.w[0] & 1) == 0) return -1;
    big y = big_from_u(x);
    int total = 0;
    for (int step = 0; step < 5; step++) {
        big_add_u64(&y, 1);
        int a = big_ctz(&y);
        total += a;
        big_shr(&y, a);
        int rem = a;
        while (rem > 0) {
            int ch = rem > 39 ? 39 : rem;
            uint64_t p3 = 1; for (int t = 0; t < ch; t++) p3 *= 3;
            big_mul_u64(&y, p3);
            rem -= ch;
        }
        big_sub_u64(&y, 1);
        if (step < 4) { int l = big_ctz(&y); big_shr(&y, l); }
    }
    return total;
}

static void print_u1024_hex(u1024 x) {
    int top = NLIMBS - 1;
    while (top > 0 && x.w[top] == 0) top--;
    printf("0x%" PRIx64, x.w[top]);
    for (int i = top - 1; i >= 0; i--) printf("%016" PRIx64, x.w[i]);
}

/* Global parameters */
static int N_orig, K_orig, T_shift, G_step;
static int N_eff, K_eff, K2_eff;
static int nthreads, pbits, hbits;
static uint32_t nbuckets, hmask, gmask;
static int gshift;

static u1024 inv3_u[512];
static u512  inv3_r[512];

typedef struct {
    uint64_t top64;
    uint64_t tag;
} Entry;

static pthread_mutex_t wit_mtx = PTHREAD_MUTEX_INITIALIZER;
static u1024 witnesses[4096];
static int n_witnesses = 0;

static void record_orig(u1024 x) {
    if (!u_lt_pow2(x, N_orig) || (x.w[0] & 1) == 0) return;
    int s = five_rise_sum(x);
    if (s >= K_orig) {
        pthread_mutex_lock(&wit_mtx);
        int dup = 0;
        for (int i = 0; i < n_witnesses; i++) {
            if (memcmp(&witnesses[i], &x, sizeof(x)) == 0) { dup = 1; break; }
        }
        if (!dup) {
            if (n_witnesses < 4096) witnesses[n_witnesses++] = x;
            printf("WITNESS sum=%d x=", s);
            print_u1024_hex(x);
            printf("\n");
            fflush(stdout);
        }
        pthread_mutex_unlock(&wit_mtx);
    }
}

/* Test a shifted candidate x' < 2^{N_eff}: first check five_rise_sum(x') >= K_eff,
 * then check all backward lifts t = 0..T_shift: x = 2^t*(x'+1)/3^t - 1 < 2^{N_orig}. */
static void test_shifted(u1024 xp) {
    if (!u_lt_pow2(xp, N_eff) || (xp.w[0] & 1) == 0) return;
    int sp = five_rise_sum(xp);
    if (sp < K_eff) return;
    if (T_shift == 0) {
        record_orig(xp);
        return;
    }
    big cur = big_from_u(xp);
    big_add_u64(&cur, 1);
    for (int t = 0; t <= T_shift; t++) {
        if (t > 0) {
            if (big_div_u64(&cur, 3) != 0) break;
            big_mul_u64(&cur, 2);
        }
        if (cur.len <= NLIMBS) {
            u1024 x1 = u_from_big(&cur);
            u1024 x = u_sub(x1, u_u64(1));
            if (u_lt_pow2(x, N_orig)) record_orig(x);
        }
    }
}

static inline u512 reconstruct_R(uint64_t tag) {
    int s3 = (int)((tag >> 48) & 0xffff);
    int l3 = (int)((tag >> 32) & 0xffff);
    int s4 = (int)((tag >> 16) & 0xffff);
    int l4 = (int)(tag & 0xffff);
    u512 u3 = r_mask(r_shl(inv3_r[s3], s3), K2_eff);
    if (l3 == 0) return u3;
    u512 t3 = r_mask(r_sub(u3, r_shl(u3, l3)), K2_eff);
    if (s4 == 0) return t3;
    u512 u4 = r_mask(r_shl(inv3_r[s4], s4 + l3), K2_eff);
    u512 t34 = r_mask(r_add(t3, u4), K2_eff);
    if (l4 == 0) return t34;
    return r_mask(r_sub(t34, r_shl(u4, l4)), K2_eff);
}

/* --- Multi-threaded Partition Pass --- */
static uint32_t cur_part;
static int cur_pshift;
static uint32_t *g_off = NULL;
static Entry *g_entries = NULL;

typedef struct {
    int tid;
    uint32_t *local_cnt;
    uint32_t *local_pos;
    uint64_t n_R;
    uint64_t n_L;
    uint64_t n_cand;
} Worker;

static inline int in_part(uint64_t t64) {
    return (pbits == 0) || ((uint32_t)(t64 >> cur_pshift) == cur_part);
}
static inline uint32_t bucket_of(uint64_t t64) {
    return (uint32_t)((t64 >> gshift) & hmask);
}

static void *worker_count_R(void *arg) {
    Worker *wk = (Worker *)arg;
    uint32_t *lc = wk->local_cnt;
    uint64_t nr = 0;
    for (int s3 = 3 + wk->tid; s3 <= N_eff - 3; s3 += nthreads) {
        u512 u3 = r_mask(r_shl(inv3_r[s3], s3), K2_eff);
        uint64_t t64 = r_top64(u3, K2_eff);
        if (in_part(t64)) { lc[bucket_of(t64)]++; nr++; }
        for (int l3 = 1; s3 + l3 < K2_eff; l3++) {
            u512 t3 = r_mask(r_sub(u3, r_shl(u3, l3)), K2_eff);
            t64 = r_top64(t3, K2_eff);
            if (in_part(t64)) { lc[bucket_of(t64)]++; nr++; }
            for (int s4 = s3 + 1; s4 + l3 < K2_eff; s4++) {
                u512 u4 = r_mask(r_shl(inv3_r[s4], s4 + l3), K2_eff);
                u512 t34 = r_mask(r_add(t3, u4), K2_eff);
                t64 = r_top64(t34, K2_eff);
                if (in_part(t64)) { lc[bucket_of(t64)]++; nr++; }
                for (int l4 = 1; s4 + l3 + l4 < K2_eff; l4++) {
                    u512 val = r_mask(r_sub(t34, r_shl(u4, l4)), K2_eff);
                    t64 = r_top64(val, K2_eff);
                    if (in_part(t64)) { lc[bucket_of(t64)]++; nr++; }
                }
            }
        }
    }
    wk->n_R = nr;
    return NULL;
}

static void *worker_fill_R(void *arg) {
    Worker *wk = (Worker *)arg;
    uint32_t *lp = wk->local_pos;
    for (int s3 = 3 + wk->tid; s3 <= N_eff - 3; s3 += nthreads) {
        u512 u3 = r_mask(r_shl(inv3_r[s3], s3), K2_eff);
        uint64_t t64 = r_top64(u3, K2_eff);
        if (in_part(t64)) g_entries[lp[bucket_of(t64)]++] = (Entry){t64, ((uint64_t)s3 << 48)};
        for (int l3 = 1; s3 + l3 < K2_eff; l3++) {
            u512 t3 = r_mask(r_sub(u3, r_shl(u3, l3)), K2_eff);
            t64 = r_top64(t3, K2_eff);
            if (in_part(t64)) g_entries[lp[bucket_of(t64)]++] = (Entry){t64, ((uint64_t)s3 << 48) | ((uint64_t)l3 << 32)};
            for (int s4 = s3 + 1; s4 + l3 < K2_eff; s4++) {
                u512 u4 = r_mask(r_shl(inv3_r[s4], s4 + l3), K2_eff);
                u512 t34 = r_mask(r_add(t3, u4), K2_eff);
                t64 = r_top64(t34, K2_eff);
                if (in_part(t64)) g_entries[lp[bucket_of(t64)]++] = (Entry){t64, ((uint64_t)s3 << 48) | ((uint64_t)l3 << 32) | ((uint64_t)s4 << 16)};
                for (int l4 = 1; s4 + l3 + l4 < K2_eff; l4++) {
                    u512 val = r_mask(r_sub(t34, r_shl(u4, l4)), K2_eff);
                    t64 = r_top64(val, K2_eff);
                    if (in_part(t64)) g_entries[lp[bucket_of(t64)]++] = (Entry){t64, ((uint64_t)s3 << 48) | ((uint64_t)l3 << 32) | ((uint64_t)s4 << 16) | (uint64_t)l4};
                }
            }
        }
    }
    return NULL;
}

static void *worker_probe_L(void *arg) {
    Worker *wk = (Worker *)arg;
    u1024 one = u_u64(1);
    uint64_t nl = 0, nc = 0;
    int idx_s1 = 0;
    for (int s1 = 1; s1 < N_eff; s1 += G_step, idx_s1++) {
        if (idx_s1 % nthreads != wk->tid) continue;
        u1024 u1 = u_shl(inv3_u[s1], s1);
        for (int f1 = 1; s1 + f1 < N_eff; f1++) {
            u1024 t1 = u_sub(u1, u_shl(u1, f1));
            for (int s2 = s1 + 1; s2 + f1 < N_eff; s2++) {
                u1024 u2 = u_shl(inv3_u[s2], s2 + f1);
                for (int l2 = 1; s2 + f1 + l2 < N_eff; l2++) {
                    int f2 = f1 + l2;
                    u1024 L = u_mask(u_add(t1, u_sub(u2, u_shl(u2, l2))), K2_eff + f2);
                    nl++;
                    if (cur_part == 0) {
                        test_shifted(u_mask(u_sub(L, one), N_eff));
                    }
                    u1024 L_hi = u_shr(L, f2);
                    u1024 neg_hi = u_neg_mod(L_hi, K2_eff);
                    uint64_t neg_top = u_top64(neg_hi, K2_eff);
                    uint32_t g0 = (uint32_t)(neg_top >> gshift);
                    uint32_t g1 = (g0 + 1U) & gmask;

                    uint32_t b_list[2];
                    int nb = 0;
                    if (pbits == 0 || (g0 >> hbits) == cur_part) b_list[nb++] = g0 & hmask;
                    if (g1 != g0 && (pbits == 0 || (g1 >> hbits) == cur_part)) b_list[nb++] = g1 & hmask;
                    if (nb == 0) continue;

                    uint64_t L_top = u_top64(L_hi, K2_eff);
                    int mbits = K2_eff - (N_eff - f2);
                    if (mbits > 64) mbits = 64;
                    int sm = 64 - mbits;
                    u1024 L_lo = u_mask(L, f2);

                    for (int bi = 0; bi < nb; bi++) {
                        uint32_t b = b_list[bi];
                        uint32_t e0 = g_off[b], e1 = g_off[b + 1];
                        for (uint32_t e = e0; e < e1; e++) {
                            uint64_t st = L_top + g_entries[e].top64;
                            if ((st >> sm) == 0 || ((st + 1ULL) >> sm) == 0) {
                                u512 R = reconstruct_R(g_entries[e].tag);
                                u1024 q = u_mask(u_add(L_hi, u_from_r(R)), K2_eff);
                                if (u_lt_pow2(q, N_eff - f2)) {
                                    nc++;
                                    u1024 xp = u_sub(u_add(L_lo, u_shl(q, f2)), one);
                                    test_shifted(xp);
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    wk->n_L = nl;
    wk->n_cand = nc;
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <N> <K> [T=0] [nthreads=8] [pbits=0]\n", argv[0]);
        return 1;
    }
    N_orig = atoi(argv[1]);
    K_orig = atoi(argv[2]);
    T_shift = (argc >= 4) ? atoi(argv[3]) : 0;
    nthreads = (argc >= 5) ? atoi(argv[4]) : 8;
    pbits = (argc >= 6) ? atoi(argv[5]) : 0;
    G_step = T_shift + 1;

    /* Exact smallest N_eff with 3^T * 2^{N - T} <= 2^{N_eff} */
    int extra = 0;
    {
        u1024 p3 = u_u64(1);
        for (int t = 0; t < T_shift; t++) p3 = u_add(u_add(p3, p3), p3);
        while (!u_lt_pow2(p3, T_shift + extra)) {
            if (T_shift == 0) break;
            extra++;
        }
    }
    N_eff = N_orig + extra;
    K_eff = K_orig - T_shift;
    K2_eff = K_eff + 2;

    if (N_eff < 6 || K_eff < N_eff || K2_eff > 500 || K2_eff + N_eff > 1000 || nthreads < 1 || nthreads > 32) {
        fprintf(stderr, "Bad params: N=%d K=%d T=%d -> N'=%d K'=%d K2'=%d\n",
                N_orig, K_orig, T_shift, N_eff, K_eff, K2_eff);
        return 2;
    }
    int avail = K2_eff - (N_eff - 2);
    if (pbits < 0 || pbits >= avail) {
        fprintf(stderr, "pbits=%d invalid for avail=%d\n", pbits, avail);
        return 2;
    }
    hbits = avail - pbits;
    if (hbits > 23) hbits = 23;
    if (hbits < 1) hbits = 1;
    nbuckets = 1U << hbits;
    hmask = nbuckets - 1;
    int gbits = pbits + hbits;
    gmask = (1U << gbits) - 1;
    gshift = 64 - gbits;
    cur_pshift = 64 - pbits;

    double t0 = now_sec();
    fprintf(stderr, "Config: N=%d K=%d T=%d (G=%d) -> N'=%d K'=%d K2'=%d avail=%d pbits=%d hbits=%d threads=%d\n",
            N_orig, K_orig, T_shift, G_step, N_eff, K_eff, K2_eff, avail, pbits, hbits, nthreads);

    u1024 inv1 = inv3_mod_1024();
    inv3_u[0] = u_u64(1);
    inv3_r[0] = r_from_u(inv3_u[0]);
    for (int i = 1; i <= K2_eff + 2; i++) {
        inv3_u[i] = u_mul(inv3_u[i - 1], inv1);
        inv3_r[i] = r_from_u(inv3_u[i]);
    }
    u1024 chk = u_add(u_add(inv1, inv1), inv1);
    if (chk.w[0] != 1) { fprintf(stderr, "inv3 failed\n"); return 3; }

    /* Case 0 (x = 2^N - 1) and Cases 1, 2, 3 (shifted) */
    u1024 one = u_u64(1);
    record_orig(u_mask(u_sub(u_shl(one, N_orig), one), N_orig));
    for (int s1 = 1; s1 < N_eff; s1 += G_step) {
        u1024 u1 = u_shl(inv3_u[s1], s1);
        test_shifted(u_mask(u_sub(u1, one), N_eff));
        for (int f1 = 1; s1 + f1 < N_eff; f1++) {
            u1024 t1 = u_sub(u1, u_shl(u1, f1));
            test_shifted(u_mask(u_sub(t1, one), N_eff));
            for (int s2 = s1 + 1; s2 + f1 < N_eff; s2++) {
                u1024 v = u_add(t1, u_shl(inv3_u[s2], s2 + f1));
                test_shifted(u_mask(u_sub(v, one), N_eff));
            }
        }
    }

    uint32_t nparts = 1U << pbits;
    g_off = malloc((size_t)(nbuckets + 1) * sizeof(uint32_t));
    Worker *wks = calloc((size_t)nthreads, sizeof(Worker));
    pthread_t *ths = calloc((size_t)nthreads, sizeof(pthread_t));
    for (int t = 0; t < nthreads; t++) {
        wks[t].tid = t;
        wks[t].local_cnt = malloc((size_t)nbuckets * sizeof(uint32_t));
        wks[t].local_pos = malloc((size_t)nbuckets * sizeof(uint32_t));
    }

    uint64_t sum_R = 0, sum_L = 0, sum_cand = 0;
    for (uint32_t p = 0; p < nparts; p++) {
        cur_part = p;
        double tp0 = now_sec();
        for (int t = 0; t < nthreads; t++) memset(wks[t].local_cnt, 0, (size_t)nbuckets * sizeof(uint32_t));
        for (int t = 0; t < nthreads; t++) pthread_create(&ths[t], NULL, worker_count_R, &wks[t]);
        uint64_t part_R = 0;
        for (int t = 0; t < nthreads; t++) { pthread_join(ths[t], NULL); part_R += wks[t].n_R; }

        uint32_t acc = 0;
        for (uint32_t b = 0; b < nbuckets; b++) {
            g_off[b] = acc;
            for (int t = 0; t < nthreads; t++) {
                wks[t].local_pos[b] = acc;
                acc += wks[t].local_cnt[b];
            }
        }
        g_off[nbuckets] = acc;

        g_entries = malloc((size_t)part_R * sizeof(Entry));
        if (!g_entries) { perror("malloc g_entries"); return 5; }
        for (int t = 0; t < nthreads; t++) pthread_create(&ths[t], NULL, worker_fill_R, &wks[t]);
        for (int t = 0; t < nthreads; t++) pthread_join(ths[t], NULL);

        double tp1 = now_sec();
        for (int t = 0; t < nthreads; t++) pthread_create(&ths[t], NULL, worker_probe_L, &wks[t]);
        uint64_t part_L = 0, part_cand = 0;
        for (int t = 0; t < nthreads; t++) {
            pthread_join(ths[t], NULL);
            part_L += wks[t].n_L;
            part_cand += wks[t].n_cand;
        }
        free(g_entries); g_entries = NULL;
        sum_R += part_R;
        if (p == 0) sum_L = part_L;
        sum_cand += part_cand;
        double tp2 = now_sec();
        fprintf(stderr, "Part %u/%u: R=%" PRIu64 " build=%.2fs probe=%.2fs cand=%" PRIu64 "\n",
                p + 1, nparts, part_R, tp1 - tp0, tp2 - tp1, part_cand);
    }

    double t_end = now_sec();
    printf("DONE N=%d K=%d T=%d: L=%" PRIu64 " R=%" PRIu64 " candidates=%" PRIu64 " witnesses=%d time=%.2fs\n",
           N_orig, K_orig, T_shift, sum_L, sum_R, sum_cand, n_witnesses, t_end - t0);

    for (int t = 0; t < nthreads; t++) { free(wks[t].local_cnt); free(wks[t].local_pos); }
    free(wks); free(ths); free(g_off);
    return 0;
}
