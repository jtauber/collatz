// GMP stand-in for a gmpy2 version of `pairs(B, H, g)` from collaboration/CLAUDE_CODEX.md.
//
//   rowgmp ref    B H g   faithful replica: full z=3^a, Newton with the unmasked product z*u,
//                         final check z*u mod M == 1, mpz-level masks (as in the Python and Lean code)
//   rowgmp chain  B H g   same test, cheaper inputs: ONE Newton inverse U = 3^-a_max mod 2^D0, then
//                         u_j = u_{j+1} * 3^(a_{j+1}-a_j) mod 2^D0 (small multiplier), fused limb masks
//   rowgmp bisect B g [ref|chain]   smallest passing H (same bisection as extend_table.py)
//
// Prints one JSON line.  Build: cc -O2 -o rowgmp rowgmp.c -I/opt/homebrew/opt/gmp/include
//                                  -L/opt/homebrew/opt/gmp/lib -lgmp -lm
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>

static double cpu(void) { struct timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t); return t.tv_sec + 1e-9*t.tv_nsec; }
static double wallt(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9*t.tv_nsec; }

typedef struct { double T, small, pow3, newton, check, chain, mask; long full, skipped, nsmall, wmin, wmax; } stats;
static void st_init(stats *s) { memset(s, 0, sizeof *s); s->wmin = 1L<<60; s->wmax = -1; }

// small-D path (D <= 256): direct residue check for every shift, exactly as in the notes
static int small_check(long a, long D, mpz_t T) {
    mpz_t M, z, u, t3, tmp; mpz_inits(M, z, u, t3, tmp, NULL);
    mpz_set_ui(M, 1); mpz_mul_2exp(M, M, D);
    mpz_set_ui(t3, 3); mpz_powm_ui(z, t3, a, M);
    int ok = mpz_invert(u, z, M);
    for (long l = 1; ok && l <= D; l++) {      // ((1-2^l)*u) % M > T
        mpz_mul_2exp(tmp, u, l); mpz_sub(tmp, u, tmp); mpz_fdiv_r_2exp(tmp, tmp, D);
        if (mpz_cmp(tmp, T) <= 0) ok = 0;
    }
    mpz_clears(M, z, u, t3, tmp, NULL);
    return ok;
}

// mpz-level masks (faithful): for v in (X, X-1): live = M-1; for i<w: col=(u<<(w-i))&(M-1); ...
static int masks_mpz(mpz_t u, long D, long w, mpz_t X) {
    mpz_t Mm1, live, col, v; mpz_inits(Mm1, live, col, v, NULL);
    mpz_set_ui(Mm1, 1); mpz_mul_2exp(Mm1, Mm1, D); mpz_sub_ui(Mm1, Mm1, 1);
    int ok = 1;
    for (int r = 0; r < 2 && ok; r++) {
        mpz_set(v, X); if (r) mpz_sub_ui(v, v, 1);
        mpz_set(live, Mm1);
        for (long i = 0; i < w; i++) {
            mpz_mul_2exp(col, u, w-i); mpz_fdiv_r_2exp(col, col, D);
            if (!mpz_tstbit(v, i)) mpz_xor(col, col, Mm1);
            mpz_and(live, live, col);
        }
        if (mpz_sgn(live) != 0) ok = 0;
    }
    mpz_clears(Mm1, live, col, v, NULL);
    return ok;
}

// fused limb-level masks (same test; one pass over the limbs per v, w <= 63)
static int masks_fused(mpz_t u, long D, long w, unsigned long Xv) {
    if (w > 63) {                                    // not reached for realistic rows
        mpz_t X; mpz_init(X); mpz_fdiv_q_2exp(X, u, D-w);
        int ok = masks_mpz(u, D, w, X); mpz_clear(X); return ok;
    }
    long n = (D + 63) / 64;
    long nu = mpz_size(u);
    const mp_limb_t *up = mpz_limbs_read(u);
    mp_limb_t topmask = (D % 64) ? ((((mp_limb_t)1) << (D % 64)) - 1) : ~(mp_limb_t)0;
    for (int r = 0; r < 2; r++) {
        unsigned long v = Xv - r;
        mp_limb_t acc = 0, prev = 0;
        for (long k = 0; k < n; k++) {
            mp_limb_t cur = k < nu ? up[k] : 0;
            mp_limb_t live = (k == n-1) ? topmask : ~(mp_limb_t)0;
            for (long i = 0; i < w; i++) {
                long s = w - i;     // 1..w <= 63
                mp_limb_t col = (cur << s) | (prev >> (64 - s));
                live &= ((v >> i) & 1) ? col : ~col;
            }
            acc |= live;
            prev = cur;
        }
        if (acc) return 0;
    }
    return 1;
}

static void T_of(mpz_t T, long B, long a, long b) { mpz_ui_pow_ui(T, 3, b-a); mpz_mul_2exp(T, T, B-b); }

// ---------------------------------------------------------------- faithful replica
int pairs_ref(long B, long H, long g, stats *s) {
    if (!(1 <= g && g <= B && B < H)) return 0;
    mpz_t T, z, u, tmp, X; mpz_inits(T, z, u, tmp, X, NULL);
    int ok = 1;
    for (long j = 0; j < g && ok; j++) {
        long a = j*B/g + 1, b = (j+1)*B/g, D = H - b;
        double t0 = cpu();
        T_of(T, B, a, b);
        s->T += cpu()-t0;
        if (D <= 256) { t0 = cpu(); ok = small_check(a, D, T); s->small += cpu()-t0; s->nsmall++; continue; }
        if (485*b <= 306*(H-1-B)) { s->skipped++; continue; }
        s->full++;
        t0 = cpu();
        mpz_ui_pow_ui(z, 3, a);
        double t1 = cpu(); s->pow3 += t1-t0;
        mpz_set_ui(u, 1);
        for (long t = 1; t < D; ) {
            t = 2*t < D ? 2*t : D;
            mpz_mul(tmp, z, u); mpz_fdiv_r_2exp(tmp, tmp, t);   // (z*u) & mask
            mpz_ui_sub(tmp, 2, tmp);                            // 2 - (...)
            mpz_mul(tmp, u, tmp); mpz_fdiv_r_2exp(u, tmp, t);   // & mask
        }
        double t2 = cpu(); s->newton += t2-t1;
        mpz_mul(tmp, z, u); mpz_fdiv_r_2exp(tmp, tmp, D);
        ok = mpz_sgn(u) > 0 && (long)mpz_sizeinbase(u, 2) <= D && mpz_cmp_ui(tmp, 1) == 0;
        s->check += cpu()-t2;
        if (!ok) break;
        long w = D - (long)mpz_sizeinbase(T, 2);
        if (w < s->wmin) s->wmin = w;
        if (w > s->wmax) s->wmax = w;
        if (w <= 0) { ok = 0; break; }
        mpz_fdiv_q_2exp(X, u, D-w);
        if (mpz_cmp_ui(X, 1) <= 0) { ok = 0; break; }
        t0 = cpu();
        ok = masks_mpz(u, D, w, X);
        s->mask += cpu()-t0;
    }
    mpz_clears(T, z, u, tmp, X, NULL);
    return ok;
}

// ---------------------------------------------------------------- ref with z masked (shortcut 2)
int pairs_refm(long B, long H, long g, stats *s) {
    if (!(1 <= g && g <= B && B < H)) return 0;
    mpz_t T, z, u, tmp, X; mpz_inits(T, z, u, tmp, X, NULL);
    int ok = 1;
    for (long j = 0; j < g && ok; j++) {
        long a = j*B/g + 1, b = (j+1)*B/g, D = H - b;
        double t0 = cpu();
        T_of(T, B, a, b);
        s->T += cpu()-t0;
        if (D <= 256) { t0 = cpu(); ok = small_check(a, D, T); s->small += cpu()-t0; s->nsmall++; continue; }
        if (485*b <= 306*(H-1-B)) { s->skipped++; continue; }
        s->full++;
        t0 = cpu();
        mpz_ui_pow_ui(z, 3, a); mpz_fdiv_r_2exp(z, z, D);
        double t1 = cpu(); s->pow3 += t1-t0;
        mpz_t zt; mpz_init(zt);
        mpz_set_ui(u, 1);
        for (long t = 1; t < D; ) {
            t = 2*t < D ? 2*t : D;
            mpz_fdiv_r_2exp(zt, z, t); mpz_mul(tmp, zt, u); mpz_fdiv_r_2exp(tmp, tmp, t);
            mpz_ui_sub(tmp, 2, tmp);                            // 2 - (...)
            mpz_mul(tmp, u, tmp); mpz_fdiv_r_2exp(u, tmp, t);   // & mask
        }
        mpz_clear(zt);
        double t2 = cpu(); s->newton += t2-t1;
        mpz_mul(tmp, z, u); mpz_fdiv_r_2exp(tmp, tmp, D);
        ok = mpz_sgn(u) > 0 && (long)mpz_sizeinbase(u, 2) <= D && mpz_cmp_ui(tmp, 1) == 0;
        s->check += cpu()-t2;
        if (!ok) break;
        long w = D - (long)mpz_sizeinbase(T, 2);
        if (w < s->wmin) s->wmin = w;
        if (w > s->wmax) s->wmax = w;
        if (w <= 0) { ok = 0; break; }
        mpz_fdiv_q_2exp(X, u, D-w);
        if (mpz_cmp_ui(X, 1) <= 0) { ok = 0; break; }
        t0 = cpu();
        ok = masks_mpz(u, D, w, X);
        s->mask += cpu()-t0;
    }
    mpz_clears(T, z, u, tmp, X, NULL);
    return ok;
}

// Newton inverse of odd z modulo 2^D, truncating z at each precision
static void inv2k(mpz_t u, const mpz_t z, long D) {
    mpz_t zt, e; mpz_inits(zt, e, NULL);
    mpz_set_ui(u, 1);
    for (long t = 1; t < D; ) {
        t = 2*t < D ? 2*t : D;
        mpz_fdiv_r_2exp(zt, z, t);
        mpz_mul(e, zt, u); mpz_fdiv_r_2exp(e, e, t);
        mpz_ui_sub(e, 2, e);
        mpz_mul(e, u, e); mpz_fdiv_r_2exp(u, e, t);
    }
    mpz_clears(zt, e, NULL);
}

// ---------------------------------------------------------------- chain variant
int pairs_chain(long B, long H, long g, stats *s) {
    if (!(1 <= g && g <= B && B < H)) return 0;
    mpz_t T, z, V, tmp, p3, X, uj; mpz_inits(T, z, V, tmp, p3, X, uj, NULL);
    int ok = 1;
    long *act = malloc(sizeof(long)*g); long na = 0;
    for (long j = 0; j < g && ok; j++) {
        long a = j*B/g + 1, b = (j+1)*B/g, D = H - b;
        if (D <= 256) { double t0 = cpu(); T_of(T, B, a, b); ok = small_check(a, D, T); s->small += cpu()-t0; s->nsmall++; continue; }
        if (485*b <= 306*(H-1-B)) { s->skipped++; continue; }
        act[na++] = j;
    }
    if (ok && na > 0) {
        long jm = act[na-1], am = jm*B/g + 1;
        long D0 = H - (act[0]+1)*B/g;
        double t0 = cpu();
        mpz_ui_pow_ui(z, 3, am); mpz_fdiv_r_2exp(z, z, D0);
        double t1 = cpu(); s->pow3 += t1-t0;
        inv2k(V, z, D0);                                  // V = 3^-a_max mod 2^D0
        double t2 = cpu(); s->newton += t2-t1;
        mpz_mul(tmp, z, V); mpz_fdiv_r_2exp(tmp, tmp, D0);
        ok = mpz_cmp_ui(tmp, 1) == 0;
        s->check += cpu()-t2;
        long prev_a = am;
        for (long q = na-1; q >= 0 && ok; q--) {
            long j = act[q], a = j*B/g + 1, b = (j+1)*B/g, D = H - b;
            t0 = cpu();
            if (a != prev_a) {                            // V <- V * 3^(prev_a - a) mod 2^D0
                mpz_ui_pow_ui(p3, 3, prev_a - a);
                mpz_mul(V, V, p3); mpz_fdiv_r_2exp(V, V, D0);
                prev_a = a;
            }
            mpz_fdiv_r_2exp(uj, V, D);                    // u_j = 3^-a mod 2^D
            s->chain += cpu()-t0;
            t0 = cpu();
            T_of(T, B, a, b);
            s->T += cpu()-t0;
            s->full++;
            long w = D - (long)mpz_sizeinbase(T, 2);
            if (w < s->wmin) s->wmin = w;
            if (w > s->wmax) s->wmax = w;
            if (w <= 0 || mpz_sgn(uj) == 0) { ok = 0; break; }
            mpz_fdiv_q_2exp(X, uj, D-w);
            if (mpz_cmp_ui(X, 1) <= 0) { ok = 0; break; }
            t0 = cpu();
            ok = w > 63 ? masks_mpz(uj, D, w, X) : masks_fused(uj, D, w, mpz_get_ui(X));
            s->mask += cpu()-t0;
        }
    }
    free(act);
    mpz_clears(T, z, V, tmp, p3, X, uj, NULL);
    return ok;
}

typedef int (*pfn)(long, long, long, stats *);

static long bisect(long B, long g, pfn f, int *calls) {
    long dmax = 0;
    for (long j = 0; j < g; j++) { long d = (j+1)*B/g - j*B/g - 1; if (d > dmax) dmax = d; }
    long lo = B + 2 + (long)floor(dmax*log2(3.0));
    stats s; st_init(&s);
    *calls = 1;
    if (f(B, lo, g, &s)) return lo;
    long step = 32, hi = lo + step;
    for (;;) { st_init(&s); (*calls)++; if (f(B, hi, g, &s)) break; lo = hi; step *= 2; hi = lo + step; }
    while (hi - lo > 1) {
        long mid = (lo + hi)/2; st_init(&s); (*calls)++;
        if (f(B, mid, g, &s)) hi = mid; else lo = mid;
    }
    return hi;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: rowgmp ref|chain B H g | bisect B g [ref|chain]\n"); return 2; }
    if (!strcmp(argv[1], "bisect")) {
        long B = atol(argv[2]), g = atol(argv[3]);
        pfn f = (argc > 4 && !strcmp(argv[4], "ref")) ? pairs_ref : pairs_chain;
        int calls; double c0 = cpu(), w0 = wallt();
        long H = bisect(B, g, f, &calls);
        printf("{\"B\": %ld, \"g\": %ld, \"H\": %ld, \"E\": %ld, \"calls\": %d, \"cpu\": %.3f, \"wall\": %.3f}\n",
               B, g, H, H-B, calls, cpu()-c0, wallt()-w0);
        return 0;
    }
    long B = atol(argv[2]), H = atol(argv[3]), g = atol(argv[4]);
    pfn f = !strcmp(argv[1], "ref") ? pairs_ref : !strcmp(argv[1], "refm") ? pairs_refm : pairs_chain;
    stats s; st_init(&s);
    double c0 = cpu(), w0 = wallt();
    int ok = f(B, H, g, &s);
    double c = cpu()-c0, w = wallt()-w0;
    printf("{\"mode\": \"%s\", \"B\": %ld, \"H\": %ld, \"g\": %ld, \"pass\": %s, \"cpu\": %.4f, \"wall\": %.4f, "
           "\"phases\": {\"T\": %.4f, \"small\": %.4f, \"pow3\": %.4f, \"newton\": %.4f, \"check\": %.4f, \"chain\": %.4f, \"mask\": %.4f}, "
           "\"full\": %ld, \"skipped\": %ld, \"small\": %ld, \"wmin\": %ld, \"wmax\": %ld}\n",
           argv[1], B, H, g, ok ? "true" : "false", c, w, s.T, s.small, s.pow3, s.newton, s.check, s.chain, s.mask,
           s.full, s.skipped, s.nsmall, s.wmin, s.wmax);
    return ok ? 0 : 1;
}
