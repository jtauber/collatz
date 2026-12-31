/* Claude's independent numerical check of sharp.md (1) and (2), written without reading sharp.py.
   Valuation walk: height a = n*kappa - K_n, steps kappa - A, A ~ Geom(p) on {1,2,...}, p = 1/kappa,
   killed when the height is negative; terminal weight exp(-lam*height), lam = -log(2q).
   Rows are indexed by d = floor(n*kappa) - K, so height = frac(n*kappa) + d.
   V^R_n(d) = H_{R-n}(height) by exact backward recursion; F_n(d) = surviving forward mass.
   mu_r^(j)(d) = F_j(d) V^r_j(d) / V^r_0(0).  No harmonic function U is computed:
   nu is estimated by Richardson from R1 = 65536 and R2 = 131072, and (2) is tested by
   doubling, E = ratio_R / ratio_2R - 1, which needs no limit at all.
   Heights above 1000 + 15 sqrt(n) are truncated; the Chapman-Kolmogorov check bounds the effect. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double KAP, P, Q, LAM;
static long fl(double v) { return (long)floor(v); }
static long dmax(long n) { long b = 1000 + (long)(15 * sqrt((double)n)), full = fl(n * KAP) - n; return b < full ? b : full; }
static long cn(long n) { return fl((n + 1) * KAP) - fl(n * KAP); }

#define NJ 30
static long J[NJ]; static int nj = 0;
#define NR 10
static long RL[NR] = {256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072};
static double *row[NR][NJ], H0[NR];
static double *F[NJ];

static void backward(int ri) {
  long R = RL[ri], W = dmax(R) + 8;
  double *v = calloc(W + 4, sizeof *v), *w = calloc(W + 4, sizeof *w), *S = calloc(W + 8, sizeof *S);
  for (long d = 0; d <= dmax(R); d++) v[d] = exp(-LAM * ((R * KAP - fl(R * KAP)) + d));
  for (int k = 0; k < nj; k++) if (J[k] == R) { row[ri][k] = malloc((dmax(R) + 1) * sizeof(double));
      for (long d = 0; d <= dmax(R); d++) row[ri][k][d] = v[d]; }
  for (long n = R - 1; n >= 0; n--) {
    long c = cn(n), top = dmax(n + 1), mx = dmax(n);
    S[0] = 0; for (long m = 1; m <= mx + c; m++) S[m] = Q * S[m - 1] + P * (m - 1 <= top ? v[m - 1] : 0);
    for (long d = 0; d <= mx; d++) w[d] = S[c + d];
    for (long d = mx + 1; d < W; d++) w[d] = 0;
    double *t = v; v = w; w = t;
    for (int k = 0; k < nj; k++) if (J[k] == n) { row[ri][k] = malloc((mx + 1) * sizeof(double));
        for (long d = 0; d <= mx; d++) row[ri][k][d] = v[d]; }
  }
  H0[ri] = v[0]; free(v); free(w); free(S);
}

static void forward(void) {
  long N = J[nj - 1], W = dmax(N) + 8;
  double *f = calloc(W + 4, sizeof *f), *g = calloc(W + 4, sizeof *g), *G = calloc(W + 8, sizeof *G);
  f[0] = 1;
  for (long n = 0; n <= N; n++) {
    for (int k = 0; k < nj; k++) if (J[k] == n) { F[k] = malloc((dmax(n) + 1) * sizeof(double));
        for (long d = 0; d <= dmax(n); d++) F[k][d] = f[d]; }
    if (n == N) break;
    long c = cn(n), mx = dmax(n), mx1 = dmax(n + 1);
    /* G[m + c] = sum_{l>=1} p q^(l-1) f[m + l], m >= -c */
    for (long i = mx + c + 2; i >= 0; i--) { long m = i - c;
      double fm1 = (m + 1 >= 0 && m + 1 <= mx) ? f[m + 1] : 0;
      G[i] = P * fm1 + Q * (i + 1 <= mx + c + 2 ? G[i + 1] : 0); }
    for (long d = 0; d <= mx1; d++) g[d] = G[d];    /* d' = d: m = d - c, index m + c = d */
    for (long d = mx1 + 1; d < W; d++) g[d] = 0;
    double *t = f; f = g; g = t;
  }
  free(f); free(g); free(G);
}

int main(void) {
  KAP = log2(3); P = 1 / KAP; Q = 1 - P; LAM = -log(2 * Q);
  J[nj++] = 1;
  for (long b = 2; b <= 8192; b *= 2) { J[nj++] = b; if (3 * b / 2 <= 8192 && b >= 2) J[nj++] = 3 * b / 2; }
  /* sort J */
  for (int a = 0; a < nj; a++) for (int b = a + 1; b < nj; b++) if (J[b] < J[a]) { long t = J[a]; J[a] = J[b]; J[b] = t; }
  forward();
  for (int ri = 0; ri < NR; ri++) backward(ri);
  printf("kappa %.12f p %.12f lam %.12f; j values:", KAP, P, LAM);
  for (int k = 0; k < nj; k++) printf(" %ld", J[k]); printf("\n");

  printf("\nChapman-Kolmogorov: sum_d F_j(d) V^R_j(d) / V^R_0(0) - 1 (truncation check), max over j<=R:\n");
  for (int ri = 0; ri < NR; ri++) { double worst = 0;
    for (int k = 0; k < nj; k++) { if (J[k] > RL[ri]) continue; long n = J[k]; double s = 0;
      for (long d = 0; d <= dmax(n); d++) s += F[k][d] * row[ri][k][d];
      if (fabs(s / H0[ri] - 1) > worst) worst = fabs(s / H0[ri] - 1); }
    printf("  R=%6ld  H_R(0)=%.6e  R^1.5 H_R(0)=%.6f  max dev %.1e\n", RL[ri], H0[ri], pow(RL[ri], 1.5) * H0[ri], worst); }

  int r1 = 8, r2 = 9;
  printf("\nRichardson limit nu~ = 2 mu_{R2} - mu_{R1}, R1=%ld, R2=%ld. Mass of nu~ per j, and U(kappa-1) at j=1:\n", RL[r1], RL[r2]);
  for (int k = 0; k < nj; k++) { long n = J[k]; if (n > 4096) continue; double s = 0;
    for (long d = 0; d <= dmax(n); d++) s += F[k][d] * (2 * row[r2][k][d] / H0[r2] - row[r1][k][d] / H0[r1]);
    if (n == 1) printf("  U(kappa-1) from nu~/F: %.9f   (sharma num.c: compare)\n", 2 * row[r2][k][0] / H0[r2] - row[r1][k][0] / H0[r1]);
    if (n == 1 || n == 2 || n == 64 || n == 1024 || n == 4096) printf("  j=%5ld  mass %.10f\n", n, s); }

  printf("\n(1): TV(mu_r^(j), nu~^(j)) * r/j.  Claim: bounded above and below for 2 <= j <= r.\n");
  printf("  %6s", "j \\ r"); for (int ri = 0; ri <= 5; ri++) printf("  %8ld", RL[ri]); printf("\n");
  for (int k = 0; k < nj; k++) { long n = J[k]; printf("  %6ld", n);
    for (int ri = 0; ri <= 5; ri++) { long r = RL[ri]; if (n > r) { printf("  %8s", ""); continue; }
      double tv = 0; for (long d = 0; d <= dmax(n); d++) {
        double nu = F[k][d] * (2 * row[r2][k][d] / H0[r2] - row[r1][k][d] / H0[r1]);
        tv += fabs(F[k][d] * row[ri][k][d] / H0[ri] - nu) / 2; }
      printf("  %8.4f", tv * r / n); }
    printf("\n"); }

  printf("\n(2) by doubling: E = [V^R_j/H_R] / [V^2R_j/H_2R] - 1 at each actual prefix height a.\n");
  printf("  max over prefixes with F_j(d) > 1e-300 of |E| R / (j + (1+a)^2); claim: bounded. Also a-windows of |E| R.\n");
  for (int ri = 0; ri + 1 < NR; ri++) { long R = RL[ri]; double worst = 0; long wj = 0; double wa = 0;
    for (int k = 0; k < nj; k++) { long n = J[k]; if (2 * n > R) continue;
      for (long d = 0; d <= dmax(n); d++) { if (F[k][d] <= 1e-300) continue;
        double a = n * KAP - fl(n * KAP) + d;
        double E = (row[ri][k][d] / H0[ri]) / (row[ri + 1][k][d] / H0[ri + 1]) - 1;
        double s = fabs(E) * R / (n + (1 + a) * (1 + a));
        if (s > worst) { worst = s; wj = n; wa = a; } } }
    printf("  R=%6ld  max %.4f  (at j=%ld, a=%.2f)\n", R, worst, wj, wa); }
  int show[] = {2, 32, 512}; double win[] = {0, 2, 8, 32, 128, 512};
  for (int s = 0; s < 3; s++) { int k = 0; while (J[k] != show[s]) k++; long n = J[k];
    printf("  j=%ld: max |E| R over height windows, R = 16384 and 65536\n", n);
    for (int w = 0; w + 1 < 6; w++) { printf("    a in [%5.0f,%5.0f):", win[w], win[w + 1]);
      for (int ri = 6; ri <= 8; ri += 2) { long R = RL[ri]; double mxe = 0;
        for (long d = 0; d <= dmax(n); d++) { double a = n * KAP - fl(n * KAP) + d; if (a < win[w] || a >= win[w + 1] || F[k][d] <= 1e-300) continue;
          double E = (row[ri][k][d] / H0[ri]) / (row[ri + 1][k][d] / H0[ri + 1]) - 1; if (fabs(E) * R > mxe) mxe = fabs(E) * R; }
        printf("  R=%6ld: %10.3f", R, mxe); }
      printf("   (j + (1+a_lo)^2 = %.0f)\n", n + (1 + win[w]) * (1 + win[w])); } }
  return 0;
}
