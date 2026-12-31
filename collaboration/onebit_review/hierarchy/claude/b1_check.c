/* Claude's check of hierarchy.md (2) for b = 1 (frozen 89e4654b4ab1d956).
   Valuation walk: step kappa - l, l >= 1 w.p. p q^(l-1), killed below zero; heights a = i*kappa - K at time i.
   Doob law nu: weight P(prefix) h(a)/h(0), h(a) = V(a + beta), computed by a backward recursion from horizon R
   with terminal values z + beta + cbar (cbar = mean undershoot, from a long binary run).
   One band: two adjacent terminal levels z1, z2 at horizon r, mixed to match the first 3 valuations exactly
   (bands.md: equivalent to matching the time-3 level K_3 = 4). For each j prints
     TV(j), (r/j)^2 TV vs (1/40) E_gamma|P_2|,  and  E_nu |(r/j)^2 (LR - 1) - g P_2(a^2/(sigma^2 j))|, g = -1/20. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
static double kappa, beta, p, q, sigma2;
static long kmax(long i) { return (long)floor(i*kappa); }          /* largest K with height >= 0 at time i */

/* forward: mass over K at time i -> time i+1 */
static void fwd(const double *a, long i, double *b) {
    double T = 0;
    for (long K = i + 1; K <= kmax(i + 1); K++) { T = p*((K-1 >= i && K-1 <= kmax(i)) ? a[K-1] : 0) + q*T; b[K] = T; }
}
/* backward: values over K at time i+1 -> time i */
static void bwd(const double *a, long i, double *b) {
    double U = 0; long top = kmax(i + 1);
    for (long K = top - 1; K >= i; K--) { U = p*(K+1 <= top ? a[K+1] : 0) + q*U; if (K <= kmax(i)) b[K] = U; }
}
static double cbar_est(void) {  /* late-killed mean undershoot of the binary walk from 0, T = 40000 */
    int T = 40000; double *m = calloc(T + 2, sizeof *m), lk = 0, lu = 0; m[0] = 1;
    for (int t = 1; t <= T; t++) {
        for (int i = t; i >= 0; i--) m[i] = (i > 0 ? p*m[i-1] : 0) + (i < t ? q*m[i] : 0);
        for (int i = 0; i <= t; i++) { double h = -t + i*kappa; if (h < 0) { if (t > 3*T/4) { lk += m[i]; lu += m[i]*(-h); } m[i] = 0; } else break; }
    }
    free(m); return lu/lk;
}
int main(int argc, char **argv) {
    kappa = log2(3.0); beta = kappa - 1; p = 1/kappa; q = 1 - p; sigma2 = kappa*beta;
    long r = atol(argv[1]), R = atol(argv[2]); int nj = argc - 3; long js[32]; for (int k = 0; k < nj; k++) js[k] = atol(argv[3 + k]);
    double cb = cbar_est();
    long W = kmax(R) + 4;
    double *A = calloc(W, sizeof *A), *B = calloc(W, sizeof *B);
    /* h slices at times 0, 3 and each j */
    double **hs = malloc((nj + 2)*sizeof *hs); long ht[34]; int nh = 0;
    ht[nh++] = 0; ht[nh++] = 3; for (int k = 0; k < nj; k++) ht[nh++] = js[k];
    for (int k = 0; k < nh; k++) hs[k] = calloc(W, sizeof **hs);
    for (long K = R; K <= kmax(R); K++) A[K] = R*kappa - K + beta + cb;
    for (long i = R - 1; i >= 0; i--) {
        for (long K = i; K <= kmax(i) + 1; K++) B[K] = 0;
        bwd(A, i, B); double *t = A; A = B; B = t;
        for (int k = 0; k < nh; k++) if (ht[k] == i) for (long K = i; K <= kmax(i); K++) hs[k][K] = A[K];
    }
    double h00 = hs[0][0];
    /* forward from (0, K=0) and from (3, K=4) to r */
    double *P0 = calloc(W, sizeof *P0), *P3 = calloc(W, sizeof *P3);
    for (int pass = 0; pass < 2; pass++) {
        for (long K = 0; K < W; K++) A[K] = 0;
        long i0 = pass ? 3 : 0; A[pass ? 4 : 0] = 1;
        for (long i = i0; i < r; i++) { for (long K = i; K <= kmax(i + 1) + 1; K++) B[K] = 0; fwd(A, i, B); double *t = A; A = B; B = t; }
        for (long K = r; K <= kmax(r); K++) (pass ? P3 : P0)[K] = A[K];
    }
    double h3 = hs[1][4];
    long Kb = -1;  /* rho(K) = (P3/P0) h00/h3; find adjacent K, K+1 bracketing 1 */
    for (long K = r; K < kmax(r); K++) {
        double zz = r*kappa - K, yv = zz*zz/(sigma2*r);
        if (yv < 1 || yv > 6 || P0[K] == 0 || P0[K+1] == 0) continue;   /* bulk only: the extreme levels underflow */
        double r1 = P3[K]/P0[K]*h00/h3, r2 = P3[K+1]/P0[K+1]*h00/h3;
        if ((r1 - 1)*(r2 - 1) <= 0) { Kb = K; break; }
    }
    double rho1 = P3[Kb]/P0[Kb]*h00/h3, rho2 = P3[Kb+1]/P0[Kb+1]*h00/h3, w = (1 - rho2)/(rho1 - rho2);
    double z1 = r*kappa - Kb, z2 = r*kappa - Kb - 1;
    printf("r=%ld R=%ld cbar=%.6f  band z=%.4f,%.4f (y=%.4f,%.4f)  w=%.5f\n", r, R, cb, z1, z2, z1*z1/(sigma2*r), z2*z2/(sigma2*r), w);
    /* backward from each pin, slices at 0 and each j (and 1..3 for the exactness check) */
    double **ps[2]; long pt[40]; int np = 0; pt[np++] = 0; pt[np++] = 1; pt[np++] = 2; pt[np++] = 3; for (int k = 0; k < nj; k++) pt[np++] = js[k];
    double **hh = malloc(np*sizeof *hh);  /* h at the same slices */
    for (int c = 0; c < 2; c++) { ps[c] = malloc(np*sizeof **ps); for (int k = 0; k < np; k++) ps[c][k] = calloc(W, sizeof ***ps); }
    for (int k = 0; k < np; k++) { hh[k] = NULL; for (int m = 0; m < nh; m++) if (ht[m] == pt[k]) hh[k] = hs[m]; }
    /* h at times 1, 2: recompute quickly from the time-3 slice */
    for (int k = 1; k <= 2; k++) hh[k] = calloc(W, sizeof **hh);
    { double *t3 = hs[1]; for (long K = 0; K < W; K++) A[K] = t3[K];
      for (long i = 2; i >= 1; i--) { for (long K = i; K <= kmax(i)+1; K++) B[K] = 0; bwd(A, i, B); double *t = A; A = B; B = t; for (long K = i; K <= kmax(i); K++) hh[i][K] = A[K]; } }
    for (int c = 0; c < 2; c++) {
        for (long K = 0; K < W; K++) A[K] = 0; A[Kb + c] = 1;
        for (long i = r - 1; i >= 0; i--) {
            for (long K = i; K <= kmax(i) + 1; K++) B[K] = 0;
            bwd(A, i, B); double *t = A; A = B; B = t;
            for (int k = 0; k < np; k++) if (pt[k] == i) for (long K = i; K <= kmax(i); K++) ps[c][k][K] = A[K];
        }
    }
    /* E_gamma |P_2| by quadrature on the chi^2_3 density */
    double eabs = 0; for (int k = 0; k < 2000000; k++) { double x = (k + 0.5)*1e-5; double d = sqrt(x)*exp(-x/2)/sqrt(2*M_PI); eabs += fabs(x*x - 10*x + 15)*d*1e-5; }
    printf("E_gamma|P_2| = %.6f  => predicted (r/j)^2 TV -> %.6f\n", eabs, eabs/40);
    /* forward Doob law over time and report */
    for (long K = 0; K < W; K++) A[K] = 0; A[0] = 1; long cur = 0;
    for (int k = 1; k < np; k++) {
        long j = pt[k];
        while (cur < j) { for (long K = cur; K <= kmax(cur+1)+1; K++) B[K] = 0; fwd(A, cur, B); double *t = A; A = B; B = t; cur++; }
        double tv = 0, l1 = 0, mass = 0, maxdev = 0, sc = (double)r*r/((double)j*j);
        for (long K = j; K <= kmax(j); K++) {
            if (A[K] == 0) continue;
            double a = j*kappa - K, nu = A[K]*hh[k][K]/h00;
            double LR = (w*ps[0][k][K]/ps[0][0][0] + (1 - w)*ps[1][k][K]/ps[1][0][0])*h00/hh[k][K];
            double x = a*a/(sigma2*j), pred = -(x*x - 10*x + 15)/20;
            tv += 0.5*nu*fabs(LR - 1); l1 += nu*fabs(sc*(LR - 1) - pred); mass += nu;
            if (j <= 3 && fabs(LR - 1) > maxdev) maxdev = fabs(LR - 1);
        }
        if (j <= 3) printf("j=%ld  max |LR-1| = %.2e  (exact match expected)  Doob mass %.12f\n", j, maxdev, mass);
        else printf("j=%5ld  TV=%.4e  (r/j)^2 TV=%.5f  E_nu|(r/j)^2(LR-1) - pred| = %.5f   Doob mass %.9f\n", j, tv, sc*tv, l1, mass);
        fflush(stdout);
    }
    return 0;
}
