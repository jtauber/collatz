/* Sanity checks for astra-31/threshold.md (review by Claude subagent).
 *
 * Shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd).
 * For every y < N compute
 *   m(y)  = least start x >= 1 with T^j x = y for some j >= 0,
 *   M(y)  = largest gain 3^K/2^n over forward paths ending at y (empty path: 1).
 * Method: for each start x = 1..N-1, follow its orbit until it first drops
 * below x (or returns to x, the 1-2 cycle).  A least ancestor's path, and a
 * maximising path, never drops below its own start, so every pair (start,
 * target) that matters is seen.  W(y) = y/m(y).
 *
 * Output: checks of (1) M <= W <= M exp(c F(m)/m), the exceptional set
 * {m <= sqrt Y}, tail ratios B^2 Pr(W > B) and B^2 Pr(M >= B) on [Y, 2Y)
 * by parity, and the target-class mod 8 split of {W > B} (cf. (3)-(4)).
 * This is a finite sanity check, not a proof.
 *
 * Build: cc -O2 -o anc anc.c -lm ;  run: ./anc LOG2N   (default 25)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

int main(int argc, char **argv) {
    int L = argc > 1 ? atoi(argv[1]) : 25;
    uint64_t N = (uint64_t)1 << L;
    uint32_t *m = calloc(N, sizeof(uint32_t));
    double *lg = malloc(N * sizeof(double));   /* log2 M(y) */
    if (!m || !lg) { fprintf(stderr, "alloc\n"); return 1; }
    for (uint64_t y = 0; y < N; y++) lg[y] = 0.0;
    const double L3 = log2(3.0);
    uint64_t maxv = 0; long maxsteps = 0;
    for (uint64_t x = 1; x < N; x++) {
        uint64_t v = x; long K = 0, n = 0;
        if (m[x] == 0) m[x] = (uint32_t)x;
        for (;;) {
            if (v & 1) { v = (3 * v + 1) / 2; K++; } else { v /= 2; }
            n++;
            if (v < x || v == x) break;
            if (v > maxv) maxv = v;
            if (v < N) {
                if (m[v] == 0) m[v] = (uint32_t)x;
                double g = K * L3 - n;
                if (g > lg[v]) lg[v] = g;
            }
        }
        if (n > maxsteps) maxsteps = n;
    }
    printf("N = 2^%d; max orbit value seen %llu; longest walk %ld steps\n",
           L, (unsigned long long)maxv, maxsteps);

    /* (1): M <= W, and c_emp = max log(W/M) * m / F(m). */
    const double theta = 0.94995552720;   /* H_2(log_3 2) */
    long viol = 0; double worst = 0, cemp = 0; uint64_t ycemp = 0;
    double cemp_big = 0;          /* restricted to m >= 2^10 */
    for (uint64_t y = 1; y < N; y++) {
        double lw = log2((double)y / (double)m[y]);
        double d = lw - lg[y];            /* log2(W/M) >= 0 expected */
        if (d < -1e-9) { viol++; if (d < worst) worst = d; }
        double mm = (double)m[y];
        double F = pow(mm, theta) / pow(1.0 + log2(mm), 1.5);
        double c = d * log(2.0) * mm / F;
        if (c > cemp) { cemp = c; ycemp = y; }
        if (m[y] >= 1024 && c > cemp_big) cemp_big = c;
    }
    printf("\n(1) M <= W: violations %ld (worst log2 diff %.3g)\n", viol, worst);
    printf("(1) empirical c = max ln(W/M) m/F(m) = %.4f at y = %llu (m = %u, W/M = %.6f)\n",
           cemp, (unsigned long long)ycemp, m[ycemp],
           exp2(log2((double)ycemp / m[ycemp]) - lg[ycemp]));
    printf("    same max over y with m(y) >= 1024: %.4f\n", cemp_big);

    /* Exceptional set and W/M on [Y,2Y). */
    printf("\nExceptional set on [Y,2Y): #{m <= sqrt Y}, F(Y), #{W/M > 1.01}, #{W/M > 1.1}, max W/M off {m<=sqrt Y}\n");
    for (int k = 12; k < L; k += 2) {
        uint64_t Y = (uint64_t)1 << k, r = (uint64_t)1 << (k / 2);
        long ex = 0, d1 = 0, d10 = 0; double mx = 0;
        for (uint64_t y = Y; y < 2 * Y; y++) {
            double d = log2((double)y / m[y]) - lg[y];
            if (m[y] <= r) ex++;
            else if (d > mx) mx = d;
            if (d > log2(1.01)) d1++;
            if (d > log2(1.1)) d10++;
        }
        double F = pow((double)Y, theta) / pow(1.0 + k, 1.5);
        printf("  Y=2^%-2d  %8ld  %10.0f  %8ld  %6ld  %.6f\n", k, ex, F, d1, d10, exp2(mx));
    }

    /* Tail ratios. */
    int Bs[] = {2, 3, 4, 8, 16, 32, 64, 128};
    int nB = 8;
    printf("\nB^2 Pr_Y(W > B) [all / odd / even] and B^2 Pr_Y(M >= B) [all], on [Y,2Y)\n");
    for (int k = 16; k < L; k += 2) {
        uint64_t Y = (uint64_t)1 << k;
        printf("  Y=2^%d\n", k);
        for (int bi = 0; bi < nB; bi++) {
            int B = Bs[bi];
            long wa = 0, wo = 0, we = 0, ma = 0, near = 0;
            double lB = log2((double)B);
            for (uint64_t y = Y; y < 2 * Y; y++) {
                if ((uint64_t)B * m[y] < y) { wa++; if (y & 1) wo++; else we++; }
                if (lg[y] >= lB - 1e-12) ma++;
                if (fabs(lg[y] - lB) < 1e-9) near++;
            }
            double b2 = (double)B * B;
            printf("    B=%-4d W: %.4f / %.4f / %.4f   M: %.4f   (counts W %ld, M %ld, near-ties %ld)\n",
                   B, b2 * wa / Y, b2 * wo / (Y / 2), b2 * we / (Y / 2), b2 * ma / Y, wa, ma, near);
        }
    }

    /* Target class mod 8 among {W > B} on [Y,2Y), Y = 2^(L-1). Compare (3)-(4). */
    {
        uint64_t Y = (uint64_t)1 << (L - 1);
        printf("\nClass mod 8 of targets with W > B on [2^%d, 2^%d), as count / (total/8)\n", L - 1, L);
        int Bc[] = {4, 16, 64};
        for (int bi = 0; bi < 3; bi++) {
            long c[8] = {0}, t = 0;
            for (uint64_t y = Y; y < 2 * Y; y++)
                if ((uint64_t)Bc[bi] * m[y] < y) { c[y & 7]++; t++; }
            printf("  B=%-3d total %8ld :", Bc[bi], t);
            for (int a = 0; a < 8; a++) printf(" %.3f", 8.0 * c[a] / t);
            printf("\n");
        }
        /* Forward 3-step parity word (= y mod 8) and the forward gain 3^K/8. */
        printf("  (class mod 8 = forward 3-letter parity word of the target)\n");
    }

    /* Moments: avg over [Y,2Y) of W^p, M^p (p = 0.05, 0.07) and min(W,R), min(M,R), R = Y^0.07. */
    printf("\nShell averages on [Y,2Y): W^0.07, M^0.07, min(W,Y^.07), min(M,Y^.07)\n");
    for (int k = 16; k < L; k += 2) {
        uint64_t Y = (uint64_t)1 << k;
        double R = pow((double)Y, 0.07);
        double s1 = 0, s2 = 0, s3 = 0, s4 = 0;
        for (uint64_t y = Y; y < 2 * Y; y++) {
            double w = (double)y / m[y], mm = exp2(lg[y]);
            s1 += pow(w, 0.07); s2 += pow(mm, 0.07);
            s3 += w < R ? w : R; s4 += mm < R ? mm : R;
        }
        printf("  Y=2^%-2d R=%.3f  %.6f %.6f  %.6f %.6f\n", k, R, s1 / Y, s2 / Y, s3 / Y, s4 / Y);
    }
    free(m); free(lg);
    return 0;
}
