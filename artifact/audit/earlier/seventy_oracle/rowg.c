// rowg.c -- exact C/GMP port of Suffix.ok / Suffix.row (collaboration/Adaptive.lean), any group count G.
//
// Lean source (current, 19:37):
//   def bitGuess (n) := n*1584962500721156/1000000000000000+1
//   def ok (B H G j) :=
//     a := j*B/G+1 ; b := (j+1)*B/G ; D := H-b ; M := 2^D ; T := 3^(b-a) <<< (B-b) ; z := 3^a
//     u := inv3 z D (D.log2+1)
//     w := D-(bitGuess (b-a)+(B-b))              [variant "guess", current]
//     w := D-((3^(b-a)).log2+1+(B-b))             [variant "log2", before 19:37]
//     X := u >>> (D-w)
//     decide (485*b <= 306*(H-1-B)) ||
//     (decide (z*u &&& (M-1) = 1) &&
//       if D <= 256 then (List.range D).all fun l => decide (T < ((M+u-((u<<<(l+1)) &&& (M-1))) &&& (M-1)))
//       else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
//   def row (B H G) := decide (0 < G ∧ G <= B ∧ B < H) && (List.range G).all (ok B H G)
// All subtractions are Nat (truncated at 0).
//
// Two independent evaluators of ok:
//   literal: z = 3^a in full, inv3 iterated exactly as in Lean (z masked at each step), check on the
//            full product z*u, live computed with mpz exactly as the Lean recursion (2^D-1, shifts, masks).
//   fast:    u_j = 3^-a_j mod 2^D_j by a chain over groups, checked z_j*u_j == 1 mod 2^D_j per group;
//            live == 0 decided by a fused limb loop (64 positions at a time, early exit).
// A third, slow, check (sliding window over all shifts) can be switched on with -x.
//
// Usage:
//   rowg row   B H G [guess|log2] [-l literal] [-x xcheck] [-q quiet]   per-group JSON
//   rowg batch [guess|log2]          stdin lines "B H G"; prints "B H G row lit_bits fast_bits"
//   rowg scan  B G [guess|log2] [Hhi] [-m margin]   exact pass/fail of every group at every H in (B, Hhi]
//                                    (with precomputed inverses), least H, bisection, window
// Build: cc -O2 -o rowg rowg.c -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <sys/resource.h>

typedef unsigned __int128 u128;
enum { W_GUESS = 0, W_LOG2 = 1 };

static double cpu_now(void) { struct timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t); return t.tv_sec + 1e-9*t.tv_nsec; }
static double wall_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9*t.tv_nsec; }
static double peak_mb(void) { struct rusage r; getrusage(RUSAGE_SELF, &r); return r.ru_maxrss / 1048576.0; } // bytes on macOS

static long nat_sub(long x, long y) { return x > y ? x - y : 0; }
static long nat_log2(long D) { long r = 0; while (D >= 2) { D >>= 1; r++; } return r; }   // Nat.log2, log2 0 = 0
static long bitguess(long n) { return (long)(((u128)n * (u128)1584962500721156ULL) / (u128)1000000000000000ULL) + 1; }

// exact bit length of 3^n (= (3^n).log2 + 1), cached
static long bitlen3(long n) {
    enum { NC = 256 };
    static long cn[NC], cv[NC]; static int nc = 0, rr = 0;
    for (int i = 0; i < nc; i++) if (cn[i] == n) return cv[i];
    mpz_t t; mpz_init(t); mpz_ui_pow_ui(t, 3, (unsigned long)n); long v = (long)mpz_sizeinbase(t, 2); mpz_clear(t);
    if (nc < NC) { cn[nc] = n; cv[nc] = v; nc++; } else { cn[rr] = n; cv[rr] = v; rr = (rr+1) % NC; }
    return v;
}

typedef struct {
    long a, b, D, n, L, Ltrue, BmB, w;
    int growth;
} gparams;

static void params(long B, long H, long G, long j, int variant, gparams *p) {
    p->a = (G ? (j*B)/G : 0) + 1;
    p->b = G ? ((j+1)*B)/G : 0;
    p->D = nat_sub(H, p->b);
    p->n = nat_sub(p->b, p->a);
    p->Ltrue = bitlen3(p->n);
    p->L = variant == W_GUESS ? bitguess(p->n) : p->Ltrue;
    p->BmB = nat_sub(B, p->b);
    p->w = nat_sub(p->D, p->L + p->BmB);
    p->growth = 485*p->b <= 306*nat_sub(nat_sub(H, 1), B);
}

enum { R_PASS_GROWTH = 1, R_PASS_SMALL, R_PASS_MASK,
       R_INV, R_SMALL, R_W0, R_T, R_X, R_LIVEX, R_LIVEX1 };
static const char *rname(int r) {
    switch (r) {
    case R_PASS_GROWTH: return "pass:growth"; case R_PASS_SMALL: return "pass:small"; case R_PASS_MASK: return "pass:mask";
    case R_INV: return "fail:inverse"; case R_SMALL: return "fail:small"; case R_W0: return "fail:w=0";
    case R_T: return "fail:T>=2^(D-w)"; case R_X: return "fail:X<=1"; case R_LIVEX: return "fail:live(X)!=0";
    case R_LIVEX1: return "fail:live(X-1)!=0"; }
    return "?";
}
static int is_pass(int r) { return r == R_PASS_GROWTH || r == R_PASS_SMALL || r == R_PASS_MASK; }

// ------------------------------------------------------------------ literal evaluator
// inv3 z D n exactly as in Lean (z is the full 3^a)
static void inv3_literal(mpz_t u, const mpz_t z, long D, long n) {
    mpz_t M, Mm1, zm, x, y; mpz_inits(M, Mm1, zm, x, y, NULL);
    mpz_set_ui(u, 1);
    for (long t = 1; t <= n; t++) {
        long e = (t >= 62) ? D : ((1L << t) < D ? (1L << t) : D);     // min D (2^t)
        mpz_set_ui(M, 1); mpz_mul_2exp(M, M, (unsigned long)e);
        mpz_sub_ui(Mm1, M, 1);
        mpz_and(zm, z, Mm1);                 // z &&& (M-1)
        mpz_mul(x, zm, u); mpz_and(x, x, Mm1);// (...)*u &&& (M-1)
        mpz_add_ui(y, M, 2); mpz_sub(y, y, x);// M+2-x   (x < M so no truncation)
        if (mpz_sgn(y) < 0) mpz_set_ui(y, 0);
        mpz_mul(x, u, y); mpz_and(u, x, Mm1); // u * (...) &&& (M-1)
    }
    mpz_clears(M, Mm1, zm, x, y, NULL);
}

// live D w u v w == 0, computed as the Lean recursion
static int live_zero_literal(long D, long w, const mpz_t u, const mpz_t v) {
    mpz_t Mm1, live, c; mpz_inits(Mm1, live, c, NULL);
    mpz_set_ui(Mm1, 1); mpz_mul_2exp(Mm1, Mm1, (unsigned long)D); mpz_sub_ui(Mm1, Mm1, 1);
    mpz_set(live, Mm1);
    for (long i = 0; i < w; i++) {
        mpz_mul_2exp(c, u, (unsigned long)(w - i)); mpz_and(c, c, Mm1);
        if (!mpz_tstbit(v, (mp_bitcnt_t)i)) mpz_sub(c, Mm1, c);   // 2^D-1-c
        mpz_and(live, live, c);
    }
    int z = mpz_sgn(live) == 0;
    mpz_clears(Mm1, live, c, NULL);
    return z;
}

// small branch, literal: all l < D: T < ((M+u-((u<<<(l+1)) &&& (M-1))) &&& (M-1))
static int small_literal(long D, const mpz_t u, const mpz_t T, long *bad_l) {
    mpz_t M, Mm1, s, r; mpz_inits(M, Mm1, s, r, NULL);
    mpz_set_ui(M, 1); mpz_mul_2exp(M, M, (unsigned long)D); mpz_sub_ui(Mm1, M, 1);
    int ok = 1;
    for (long l = 0; l < D; l++) {
        mpz_mul_2exp(s, u, (unsigned long)(l+1)); mpz_and(s, s, Mm1);
        mpz_add(r, M, u); mpz_sub(r, r, s);            // M+u-s, s < M so positive
        mpz_and(r, r, Mm1);
        if (!(mpz_cmp(T, r) < 0)) { ok = 0; if (bad_l) *bad_l = l; break; }
    }
    mpz_clears(M, Mm1, s, r, NULL);
    return ok;
}

static int ok_literal(long B, long H, long G, long j, int variant, gparams *pp, long *aux) {
    gparams p; params(B, H, G, j, variant, &p); if (pp) *pp = p;
    if (p.growth) return R_PASS_GROWTH;
    mpz_t z, u, T, M, Mm1, x, X, X1; mpz_inits(z, u, T, M, Mm1, x, X, X1, NULL);
    int res;
    mpz_ui_pow_ui(z, 3, (unsigned long)p.a);
    inv3_literal(u, z, p.D, nat_log2(p.D) + 1);
    mpz_set_ui(M, 1); mpz_mul_2exp(M, M, (unsigned long)p.D); mpz_sub_ui(Mm1, M, 1);
    mpz_mul(x, z, u); mpz_and(x, x, Mm1);
    if (mpz_cmp_ui(x, 1) != 0) { res = R_INV; goto done; }
    mpz_ui_pow_ui(T, 3, (unsigned long)p.n); mpz_mul_2exp(T, T, (unsigned long)p.BmB);
    if (p.D <= 256) { res = small_literal(p.D, u, T, aux) ? R_PASS_SMALL : R_SMALL; goto done; }
    if (!(0 < p.w)) { res = R_W0; goto done; }
    if (!((long)mpz_sizeinbase(T, 2) <= p.D - p.w)) { res = R_T; goto done; }   // T < 2^(D-w)
    mpz_fdiv_q_2exp(X, u, (unsigned long)(p.D - p.w));
    if (!(mpz_cmp_ui(X, 1) > 0)) { res = R_X; goto done; }
    if (!live_zero_literal(p.D, p.w, u, X)) { res = R_LIVEX; goto done; }
    mpz_sub_ui(X1, X, 1);
    if (!live_zero_literal(p.D, p.w, u, X1)) { res = R_LIVEX1; goto done; }
    res = R_PASS_MASK;
done:
    mpz_clears(z, u, T, M, Mm1, x, X, X1, NULL);
    return res;
}

// ------------------------------------------------------------------ fast evaluator
// limb k of (U mod 2^D), 0 outside
static inline mp_limb_t limb_at(const mp_limb_t *U, long nu, long n, mp_limb_t topmask, long k) {
    if (k < 0 || k >= n || k >= nu) return 0;
    return k == n-1 ? (U[k] & topmask) : U[k];
}
// 1 iff live D w u v w == 0, i.e. no p in [0,D) with u[p-w+i] == v_i for all i < w (u := U mod 2^D)
static int nomatch_fused(const mp_limb_t *U, long nu, long D, long w, const mp_limb_t *v, long *first_p) {
    long n = (D + 63) / 64;
    mp_limb_t topmask = (D % 64) ? ((((mp_limb_t)1) << (D % 64)) - 1) : ~(mp_limb_t)0;
    for (long k = 0; k < n; k++) {
        mp_limb_t live = (k == n-1) ? topmask : ~(mp_limb_t)0;
        int interior = (k - ((w + 63) >> 6) - 1 >= 0) && (k < n-1) && (k < nu);
        if (interior) {
            for (long i = 0; i < w && live; i++) {
                long s = w - i, q = s >> 6; int r = (int)(s & 63);
                mp_limb_t hi = U[k-q], col = r ? ((hi << r) | (U[k-q-1] >> (64 - r))) : hi;
                live &= ((v[i >> 6] >> (i & 63)) & 1) ? col : ~col;
            }
        } else {
            for (long i = 0; i < w && live; i++) {
                long s = w - i, q = s >> 6; int r = (int)(s & 63);
                mp_limb_t hi = limb_at(U, nu, n, topmask, k-q);
                mp_limb_t col = r ? ((hi << r) | (limb_at(U, nu, n, topmask, k-q-1) >> (64 - r))) : hi;
                live &= ((v[i >> 6] >> (i & 63)) & 1) ? col : ~col;
            }
        }
        if (live) { if (first_p) *first_p = 64*k + __builtin_ctzll(live); return 0; }
    }
    return 1;
}

// sliding-window cross-check (w <= 64): smallest shift l in [1,D] with top w bits of (u<<l mod 2^D) == v, 0 if none
static uint64_t bits_at(const mp_limb_t *U, long nu, long n, mp_limb_t topmask, long start, int len) {
    // bits [start, start+len) of (U mod 2^D); negative indices read as 0; len <= 64
    uint64_t r = 0;
    if (start < 0) {
        long sh = -start; if (sh >= len) return 0;
        return bits_at(U, nu, n, topmask, 0, (int)(len - sh)) << sh;
    }
    long k = start >> 6; int o = (int)(start & 63);
    r = limb_at(U, nu, n, topmask, k) >> o;
    if (o && len > 64 - o) r |= limb_at(U, nu, n, topmask, k+1) << (64 - o);
    if (len < 64) r &= (((uint64_t)1) << len) - 1;
    return r;
}
static long first_shift_sliding(const mp_limb_t *U, long nu, long D, long w, uint64_t v) {
    long n = (D + 63) / 64;
    mp_limb_t topmask = (D % 64) ? ((((mp_limb_t)1) << (D % 64)) - 1) : ~(mp_limb_t)0;
    for (long l = 1; l <= D; l++) {
        long p = D - l;                       // window bits [p-w, p)
        if (bits_at(U, nu, n, topmask, p - w, (int)w) == v) return l;
    }
    return 0;
}

// per-row precomputation: U[j] = 3^-a_j mod 2^(Hu-b_j), verified z_j*U[j] == 1 mod 2^(Hu-b_j)
typedef struct { long B, G, Hu; int variant; mpz_t *U; long *Dmax; double cpu; } rowpre;

static void inv_newton(mpz_t u, const mpz_t z, long D) {     // u = z^-1 mod 2^D, z odd
    mpz_t zt, e; mpz_inits(zt, e, NULL);
    mpz_set_ui(u, 1);
    for (long t = 1; t < D; ) {
        t = 2*t < D ? 2*t : D;
        mpz_fdiv_r_2exp(zt, z, (mp_bitcnt_t)t);
        mpz_mul(e, zt, u); mpz_fdiv_r_2exp(e, e, (mp_bitcnt_t)t);
        mpz_ui_sub(e, 2, e);
        mpz_mul(e, u, e); mpz_fdiv_r_2exp(u, e, (mp_bitcnt_t)t);
    }
    mpz_clears(zt, e, NULL);
}

static int precompute(rowpre *R, long B, long Hu, long G, int variant) {
    double c0 = cpu_now();
    R->B = B; R->G = G; R->Hu = Hu; R->variant = variant;
    R->U = malloc(sizeof(mpz_t) * G); R->Dmax = malloc(sizeof(long) * G);
    for (long j = 0; j < G; j++) mpz_init(R->U[j]);
    long D0 = nat_sub(Hu, B / G);              // largest D (group 0)
    // distinct increments a_{j+1}-a_j
    long dvals[4]; int nd = 0;
    for (long j = 0; j + 1 < G; j++) {
        long d = ((j+1)*B)/G - (j*B)/G, f = 0;
        for (int i = 0; i < nd; i++) if (dvals[i] == d) f = 1;
        if (!f) { if (nd >= 4) { fprintf(stderr, "too many increments\n"); exit(3); } dvals[nd++] = d; }
    }
    mpz_t Winv[4], P3[4], t3, z, chk; mpz_inits(t3, z, chk, NULL);
    for (int i = 0; i < nd; i++) {
        mpz_inits(Winv[i], P3[i], NULL);
        mpz_ui_pow_ui(P3[i], 3, (unsigned long)dvals[i]);
        mpz_fdiv_r_2exp(t3, P3[i], (mp_bitcnt_t)D0);
        inv_newton(Winv[i], t3, D0);
    }
    int ok = 1;
    for (long j = 0; j < G; j++) {
        long a = (j*B)/G + 1, b = ((j+1)*B)/G, D = nat_sub(Hu, b);
        R->Dmax[j] = D;
        if (j == 0) {
            mpz_set_ui(z, 3); mpz_fdiv_r_2exp(z, z, (mp_bitcnt_t)D);   // 3^1
            inv_newton(R->U[0], z, D);
        } else {
            long d = a - ((j-1)*B/G + 1); int i = 0; while (dvals[i] != d) i++;
            mpz_fdiv_r_2exp(t3, Winv[i], (mp_bitcnt_t)D);
            mpz_fdiv_r_2exp(R->U[j], R->U[j-1], (mp_bitcnt_t)D);
            mpz_mul(R->U[j], R->U[j], t3); mpz_fdiv_r_2exp(R->U[j], R->U[j], (mp_bitcnt_t)D);
            mpz_mul(z, z, P3[i]); mpz_fdiv_r_2exp(z, z, (mp_bitcnt_t)D);   // z = 3^a mod 2^D
        }
        mpz_mul(chk, z, R->U[j]); mpz_fdiv_r_2exp(chk, chk, (mp_bitcnt_t)D);
        if (D == 0 || mpz_cmp_ui(chk, 1) != 0) { ok = 0; fprintf(stderr, "precompute check failed at j=%ld\n", j); }
    }
    for (int i = 0; i < nd; i++) mpz_clears(Winv[i], P3[i], NULL);
    mpz_clears(t3, z, chk, NULL);
    R->cpu = cpu_now() - c0;
    return ok;
}
static void rowpre_free(rowpre *R) { for (long j = 0; j < R->G; j++) mpz_clear(R->U[j]); free(R->U); free(R->Dmax); }

// fast ok at H <= R->Hu using u = U[j] mod 2^D
static int ok_fast(rowpre *R, long H, long j, gparams *pp, long *aux, int xcheck, long *xl) {
    long B = R->B, G = R->G;
    gparams p; params(B, H, G, j, R->variant, &p); if (pp) *pp = p;
    if (p.growth) return R_PASS_GROWTH;
    if (p.D > R->Dmax[j]) { fprintf(stderr, "ok_fast: D=%ld exceeds precomputed %ld\n", p.D, R->Dmax[j]); exit(6); }
    if (p.D == 0) return R_INV;                          // D=0: z*u &&& 0 = 0 != 1
    const mp_limb_t *U = mpz_limbs_read(R->U[j]); long nu = (long)mpz_size(R->U[j]);
    if (p.D <= 256) {
        mpz_t u, T; mpz_inits(u, T, NULL);
        mpz_fdiv_r_2exp(u, R->U[j], (mp_bitcnt_t)p.D);
        mpz_ui_pow_ui(T, 3, (unsigned long)p.n); mpz_mul_2exp(T, T, (unsigned long)p.BmB);
        int r = small_literal(p.D, u, T, aux) ? R_PASS_SMALL : R_SMALL;
        mpz_clears(u, T, NULL);
        return r;
    }
    if (!(0 < p.w)) return R_W0;
    if (!(p.Ltrue + p.BmB <= p.D - p.w)) return R_T;    // bitlen(T) = bitlen(3^n) + (B-b)
    // X = bits [D-w, D) of u, and X-1
    long nv = (p.w + 63) / 64;
    mp_limb_t *v = calloc((size_t)nv + 1, sizeof(mp_limb_t)), *v1 = calloc((size_t)nv + 1, sizeof(mp_limb_t));
    long n = (p.D + 63) / 64;
    mp_limb_t topmask = (p.D % 64) ? ((((mp_limb_t)1) << (p.D % 64)) - 1) : ~(mp_limb_t)0;
    for (long q = 0; q < nv; q++) {
        long st = p.D - p.w + 64*q; int len = (int)((p.w - 64*q) < 64 ? (p.w - 64*q) : 64);
        v[q] = bits_at(U, nu, n, topmask, st, len);
    }
    int Xgt1 = 0; for (long q = 1; q < nv; q++) if (v[q]) Xgt1 = 1; if (v[0] > 1) Xgt1 = 1;
    int r;
    if (!Xgt1) { r = R_X; goto out; }
    memcpy(v1, v, sizeof(mp_limb_t) * (size_t)nv);
    for (long q = 0; q < nv; q++) { if (v1[q]--) break; }          // X-1 (X >= 2)
    long fp = -1;
    if (!nomatch_fused(U, nu, p.D, p.w, v, &fp)) { r = R_LIVEX; if (aux) *aux = p.D - fp; }
    else if (!nomatch_fused(U, nu, p.D, p.w, v1, &fp)) { r = R_LIVEX1; if (aux) *aux = p.D - fp; }
    else r = R_PASS_MASK;
    if (xcheck && p.w <= 64) {      // independent sliding-window search
        long l0 = first_shift_sliding(U, nu, p.D, p.w, v[0]);
        long l1 = l0 ? 0 : first_shift_sliding(U, nu, p.D, p.w, v1[0]);
        int rx = l0 ? R_LIVEX : l1 ? R_LIVEX1 : R_PASS_MASK;
        if (xl) *xl = l0 ? l0 : l1;
        if (rx != r) { fprintf(stderr, "XCHECK MISMATCH B=%ld H=%ld G=%ld j=%ld fused=%s sliding=%s\n",
                               B, H, G, j, rname(r), rname(rx)); exit(5); }
    }
out:
    free(v); free(v1);
    return r;
}

// ------------------------------------------------------------------ drivers
static int row_pre(long B, long H, long G) { return 0 < G && G <= B && B < H; }

static int cmd_row(long B, long H, long G, int variant, int literal, int xcheck, int quiet) {
    double c0 = cpu_now(), w0 = wall_now();
    printf("{\"B\": %ld, \"H\": %ld, \"G\": %ld, \"width\": \"%s\", \"mode\": \"%s\"", B, H, G,
           variant == W_GUESS ? "bitGuess" : "log2", literal ? "literal" : "fast");
    if (!row_pre(B, H, G)) { printf(", \"row\": false, \"reason\": \"precondition\"}\n"); return 1; }
    rowpre R; double pre = 0; int allok = 1;
    if (!literal) { if (!precompute(&R, B, H, G, variant)) { fprintf(stderr, "precompute failed\n"); return 4; } pre = R.cpu; }
    printf(", \"groups\": [");
    long nfail = 0, firstfail = -1, wmin = 1L<<60, wmax = -1, guessdiff = 0, nprinted = 0;
    for (long j = 0; j < G; j++) {
        gparams p; long aux = 0, xl = 0; double t0 = cpu_now();
        int r = literal ? ok_literal(B, H, G, j, variant, &p, &aux) : ok_fast(&R, H, j, &p, &aux, xcheck, &xl);
        double dt = cpu_now() - t0;
        if (!is_pass(r)) { allok = 0; nfail++; if (firstfail < 0) firstfail = j; }
        if (r == R_PASS_MASK || r == R_LIVEX || r == R_LIVEX1) { if (p.w < wmin) wmin = p.w; if (p.w > wmax) wmax = p.w; }
        if (bitguess(p.n) != p.Ltrue) guessdiff++;
        if (!quiet || !is_pass(r))
        {
            printf("%s{\"j\": %ld, \"a\": %ld, \"b\": %ld, \"D\": %ld, \"w\": %ld, \"res\": \"%s\"",
                   nprinted++ ? ", " : "", j, p.a, p.b, p.D, p.w, rname(r));
            if (r == R_LIVEX || r == R_LIVEX1) printf(", \"match_shift_l\": %ld", aux);
            if (r == R_SMALL) printf(", \"small_fail_l\": %ld", aux);
            if (xcheck) printf(", \"xcheck_shift_l\": %ld", xl);
            printf(", \"cpu\": %.3f}", dt);
        }
    }
    printf("], \"row\": %s, \"nfail\": %ld, \"first_fail\": %ld, \"wmin\": %ld, \"wmax\": %ld, \"bitguess_ne_log2\": %ld, "
           "\"pre_cpu\": %.3f, \"cpu\": %.3f, \"wall\": %.3f, \"peak_MB\": %.1f}\n",
           allok ? "true" : "false", nfail, firstfail, wmin == (1L<<60) ? -1 : wmin, wmax, guessdiff, pre,
           cpu_now() - c0, wall_now() - w0, peak_mb());
    if (!literal) rowpre_free(&R);
    return allok ? 0 : 1;
}

static int cmd_batch(int variant) {
    long B, H, G; long n = 0, mism = 0; long rc[16] = {0};
    char *lit = malloc(1 << 20), *fst = malloc(1 << 20);
    while (scanf("%ld %ld %ld", &B, &H, &G) == 3) {
        int pre = row_pre(B, H, G);
        // groups are evaluated for every j < G even when the precondition fails (ok is total)
        long Gs = G;
        int rl = 1, rf = 1;
        for (long j = 0; j < Gs; j++) { int r = ok_literal(B, H, G, j, variant, NULL, NULL); lit[j] = is_pass(r) ? '1' : '0'; rl &= is_pass(r); rc[r]++; }
        lit[Gs] = 0;
        if (pre) {
            rowpre R; precompute(&R, B, H, G, variant);
            for (long j = 0; j < Gs; j++) { int r = ok_fast(&R, H, j, NULL, NULL, 0, NULL); fst[j] = is_pass(r) ? '1' : '0'; rf &= is_pass(r); }
            rowpre_free(&R);
        } else { for (long j = 0; j < Gs; j++) fst[j] = lit[j]; rf = rl; }
        fst[Gs] = 0;
        int row_l = pre && rl, row_f = pre && rf;
        if (strcmp(lit, fst) || row_l != row_f) { mism++; fprintf(stderr, "LIT/FAST MISMATCH %ld %ld %ld\n", B, H, G); }
        printf("%ld %ld %ld %s %s %s\n", B, H, G, row_l ? "true" : "false", G ? lit : "-", G ? fst : "-");
        n++;
    }
    fprintf(stderr, "batch: %ld cases, %ld literal/fast mismatches; group outcomes:", n, mism);
    for (int r = 1; r <= R_LIVEX1; r++) fprintf(stderr, " %s=%ld", rname(r), rc[r]);
    fprintf(stderr, "\n");
    free(lit); free(fst);
    return mism ? 1 : 0;
}

// exact pass/fail matrix for all H in (B, Hhi]; least H; bisection; window
static int cmd_scan(long B, long G, int variant, long Hhi, long margin, int xcheck) {
    double c0 = cpu_now(), w0 = wall_now();
    long maxL = 0;
    for (long j = 0; j < G; j++) { gparams p; params(B, B+1, G, j, variant, &p); if (p.L > maxL) maxL = p.L; }
    if (Hhi <= 0) Hhi = B + maxL + margin;
    rowpre R;
    if (!precompute(&R, B, Hhi, G, variant)) { fprintf(stderr, "precompute failed\n"); return 4; }
    long NH = Hhi - B;                       // H = B+1 .. Hhi  -> index H-B-1
    unsigned char *pass = calloc((size_t)NH * (size_t)G, 1);
    long *least = malloc(sizeof(long) * G); long *nonmono = calloc(G, sizeof(long));
    long nfull = 0;
    double cs = cpu_now();
    for (long j = 0; j < G; j++) {
        least[j] = -1; int prev = 0;
        for (long H = B + 1; H <= Hhi; H++) {
            gparams p; params(B, H, G, j, variant, &p);
            int ok;
            if (p.growth) ok = 1;
            else if (p.D > 256 && p.w == 0) ok = 0;   // large branch with w = 0: decide (0<w ∧ ...) is false
            else { ok = is_pass(ok_fast(&R, H, j, NULL, NULL, 0, NULL)); nfull++; }
            pass[(H-B-1)*G + j] = (unsigned char)ok;
            if (ok && least[j] < 0) least[j] = H;
            if (prev && !ok) nonmono[j]++;
            prev = ok;
        }
    }
    double scan_cpu = cpu_now() - cs;
    long Hstar = -1, nonmono_rows = 0, binding = -1; int prevrow = 0;
    for (long H = B + 1; H <= Hhi; H++) {
        int r = 1; for (long j = 0; j < G; j++) r &= pass[(H-B-1)*G + j];
        if (r && Hstar < 0) Hstar = H;
        if (prevrow && !r) nonmono_rows++;
        prevrow = r;
    }
    if (Hstar > 0) for (long j = 0; j < G; j++) if (least[j] == Hstar) binding = j;
    // bisection on the row value (Lean semantics), over (B, Hhi]
    long lo = B, hi = Hhi, probes = 0;
    int hi_ok = 1; for (long j = 0; j < G; j++) hi_ok &= pass[(Hhi-B-1)*G + j];
    long Hbis = -1;
    if (hi_ok) {
        while (hi - lo > 1) {
            long mid = lo + (hi - lo)/2; int r = 1; probes++;
            for (long j = 0; j < G && r; j++) r &= is_pass(ok_fast(&R, mid, j, NULL, NULL, 0, NULL));
            if (r) hi = mid; else lo = mid;
        }
        Hbis = hi;
    }
    // optional sliding-window cross-check at H* and H*-1
    long xc = 0;
    if (xcheck && Hstar > 0) {
        for (long H = Hstar - 1; H <= Hstar; H++) for (long j = 0; j < G; j++) { long xl; ok_fast(&R, H, j, NULL, NULL, 1, &xl); xc++; }
    }
    printf("{\"B\": %ld, \"G\": %ld, \"width\": \"%s\", \"Hhi\": %ld, \"Hstar\": %ld, \"Hbisect\": %ld, \"bisect_probes\": %ld, "
           "\"rows_nonmonotone_transitions\": %ld, \"binding_group\": %ld, \"window_all_pass_from_Hstar_to_Hhi\": %s, ",
           B, G, variant == W_GUESS ? "bitGuess" : "log2", Hhi, Hstar, Hbis, probes, nonmono_rows, binding,
           (Hstar > 0 && nonmono_rows == 0) ? "true" : "false");
    printf("\"least_per_group\": [");
    for (long j = 0; j < G; j++) printf("%s%ld", j ? "," : "", least[j]);
    printf("], \"group_nonmonotone\": [");
    for (long j = 0; j < G; j++) printf("%s%ld", j ? "," : "", nonmono[j]);
    // failing groups just below H*
    printf("], \"fail_at_Hstar_minus\": {");
    if (Hstar > B + 1) {
        for (long d = 1; d <= 4 && Hstar - d > B; d++) {
            printf("%s\"%ld\": [", d > 1 ? ", " : "", Hstar - d); int c = 0;
            for (long j = 0; j < G; j++) if (!pass[(Hstar-d-B-1)*G + j]) printf("%s%ld", c++ ? "," : "", j);
            printf("]");
        }
    }
    printf("}, \"full_evals\": %ld, \"xchecked\": %ld, \"pre_cpu\": %.3f, \"scan_cpu\": %.3f, \"cpu\": %.3f, \"wall\": %.3f, \"peak_MB\": %.1f}\n",
           nfull, xc, R.cpu, scan_cpu, cpu_now() - c0, wall_now() - w0, peak_mb());
    free(pass); free(least); free(nonmono);
    rowpre_free(&R);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: rowg row B H G [guess|log2] [-l] [-x] [-q] | batch [guess|log2] | scan B G [guess|log2] [Hhi] [-m margin] [-x]\n"); return 2; }
    int variant = W_GUESS, literal = 0, xcheck = 0, quiet = 0; long margin = 64;
    long nums[4]; int nn = 0;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "guess")) variant = W_GUESS;
        else if (!strcmp(argv[i], "log2")) variant = W_LOG2;
        else if (!strcmp(argv[i], "-l")) literal = 1;
        else if (!strcmp(argv[i], "-x")) xcheck = 1;
        else if (!strcmp(argv[i], "-q")) quiet = 1;
        else if (!strcmp(argv[i], "-m") && i+1 < argc) margin = atol(argv[++i]);
        else if (nn < 4) nums[nn++] = atol(argv[i]);
    }
    if (!strcmp(argv[1], "row") && nn >= 3) return cmd_row(nums[0], nums[1], nums[2], variant, literal, xcheck, quiet);
    if (!strcmp(argv[1], "batch")) return cmd_batch(variant);
    if (!strcmp(argv[1], "scan") && nn >= 2) return cmd_scan(nums[0], nums[1], variant, nn >= 3 ? nums[2] : 0, margin, xcheck);
    fprintf(stderr, "bad arguments\n"); return 2;
}
