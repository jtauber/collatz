/* Independent numerical check of sharma.md (1), (2) and (5) for Sharma's tilted walk.
   Steps xi = kappa - A (height unit log 2), A ~ Geom(p) on {1,2,...}, p = 1/kappa.
   H_n(a) = E[exp(-lam(a+S_n)); a+S_i >= 0 for i <= n], lam = theta_* log 2 = -log(2q).
   U(a) is computed independently as the expected number of strict descending ladder
   heights of S in [-a,0] (time-reversal of the reflected walk), with a tail correction.
   Lattice points are a = x*kappa - y. Usage: num N NU CAP */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double KAP, P, Q, LAM, *E;
static long fl(double v) { return (long)floor(v); }

/* H[0..N] from a = x0 kappa - y0; if F != NULL store unweighted surviving mass at step js: F[K] */
static void hdp(int x0, int y0, int N, double *H, int js, double *F) {
  double a = x0 * KAP - y0; long Kmax = fl(a + N * KAP) + 3;
  double *o = calloc(Kmax, sizeof *o), *w = calloc(Kmax, sizeof *w);
  long lo = 0, hi = 0; o[0] = 1; H[0] = exp(-LAM * a);
  for (int n = 1; n <= N; n++) {
    long top = fl(a + n * KAP); double prev = 0;
    for (long K = n; K <= top; K++) {
      double ok = (K - 1 >= lo && K - 1 <= hi) ? o[K - 1] : 0;
      prev = P * ok + Q * prev; w[K] = prev;
    }
    for (long K = lo; K <= hi; K++) o[K] = 0;
    double *t = o; o = w; w = t; lo = n; hi = top;
    double s = 0; for (long K = lo; K <= hi; K++) s += o[K] * E[top - K];
    H[n] = s * exp(-LAM * (a + n * KAP - top));
    if (F && n == js) for (long K = lo; K <= hi; K++) F[K] = o[K];
  }
  free(o); free(w);
}

#define MAXA 4096
static int ax[MAXA], ay[MAXA], na = 0;
static double Uv[MAXA];
static int addpt(int x, int y) {
  for (int i = 0; i < na; i++) if (ax[i] == x && ay[i] == y) return i;
  ax[na] = x; ay[na] = y; return na++;
}
/* U for every registered point: strict descending ladder renewal of S, via reflected walk */
static void udp(int NU, long CAPK) {
  long Kmax = fl(NU * KAP) + CAPK + 3;
  double *o = calloc(Kmax, sizeof *o), *w = calloc(Kmax, sizeof *w);
  double *acc = calloc(na, sizeof *acc), *cs = calloc(na, sizeof *cs); int ncs = 0;
  long lo = 0, hi = 0; o[0] = 1;
  for (int k = 0; k < na; k++) acc[k] = 1;  /* time 0, height 0 */
  for (int i = 1; i <= NU; i++) {
    long base = fl(i * KAP), top = base + CAPK, start = lo + 1; double prev = 0;
    for (long K = start; K <= top; K++) {
      double ok = (K - 1 >= lo && K - 1 <= hi) ? o[K - 1] : 0;
      prev = P * ok + Q * prev; w[K] = prev;
    }
    for (long K = lo; K <= hi; K++) o[K] = 0;
    for (long K = start; K <= base; K++) w[K] = 0;      /* killed: W = K - i kappa < 0 */
    double *t = o; o = w; w = t; lo = base + 1; hi = top;
    if (i >= NU / 2) ncs++;
    for (int k = 0; k < na; k++) {
      double a = ax[k] * KAP - ay[k]; long up = fl(a + i * KAP); double d = 0;
      for (long K = lo; K <= up && K <= hi; K++) d += o[K];
      acc[k] += d; if (i >= NU / 2) cs[k] += d * pow(i, 1.5);
    }
  }
  for (int k = 0; k < na; k++) Uv[k] = acc[k] + (cs[k] / ncs) * 2 / sqrt(NU + 0.5);
  free(o); free(w); free(acc); free(cs);
}

int main(int argc, char **argv) {
  int N = atoi(argv[1]), NU = atoi(argv[2]); long CAPK = atol(argv[3]);
  KAP = log2(3); P = 1 / KAP; Q = 1 - P; LAM = -log(2 * Q);
  double sig2 = Q / (P * P), c = 1 / sqrt(2 * M_PI * sig2);
  E = malloc((fl(N * KAP) + 10) * sizeof *E);
  for (long m = 0; m < fl(N * KAP) + 10; m++) E[m] = exp(-LAM * m);
  printf("kappa %.12f  p %.12f  lam %.12f (theta_* log2 = %.12f)  sigma^2 %.12f\n",
         KAP, P, LAM, (log2(KAP / (KAP - 1)) - 1) * log(2), sig2);

  /* prefixes for (1) and (5); harmonicity neighbours; endpoints for (2) */
  int PJ[] = {1, 3, 8, 12, 20, 40, 60}, PK[] = {1, 4, 9, 12, 20, 40, 60}, np = 7;
  int pid[7];
  for (int t = 0; t < np; t++) pid[t] = addpt(PJ[t], PK[t]);
  int o0 = addpt(0, 0);
  int hb[7][64], nh[7];
  for (int t = 0; t < np; t++) {
    double a = PJ[t] * KAP - PK[t]; nh[t] = 0;
    for (int l = 1; l <= fl(a + KAP); l++) hb[t][nh[t]++] = addpt(PJ[t] + 1, PK[t] + l);
  }
  int JS[] = {1, 2, 4, 8, 16, 32}, nj = 6, eid[6][32], ne[6];
  for (int t = 0; t < nj; t++) { ne[t] = 0;
    for (int K = JS[t]; K <= fl(JS[t] * KAP); K++) eid[t][ne[t]++] = addpt(JS[t], K); }
  udp(NU, CAPK);
  printf("U computed at %d lattice points (NU=%d, CAPK=%ld); U(0)=%.12f\n", na, NU, CAPK, Uv[o0]);

  printf("\nharmonicity U(a) = sum_l p q^(l-1) U(a+kappa-l) [l with a+kappa-l >= 0]\n");
  for (int t = 0; t < np; t++) {
    double s = 0; for (int l = 1; l <= nh[t]; l++) s += P * pow(Q, l - 1) * Uv[hb[t][l - 1]];
    double a = PJ[t] * KAP - PK[t];
    printf("  a=%9.5f  U=%.9f  harmonic sum=%.9f  rel diff %.1e\n", a, Uv[pid[t]], s, fabs(s / Uv[pid[t]] - 1));
  }

  double *H0 = malloc((N + 1) * sizeof *H0), *Ha = malloc((N + 1) * sizeof *Ha);
  int Fsz = fl(64 * KAP) + 10; double *Fj[6];
  for (int t = 0; t < nj; t++) {
    Fj[t] = calloc(Fsz, sizeof(double));
    hdp(0, 0, JS[t] + 1, Ha, JS[t], Fj[t]);
  }
  hdp(0, 0, N, H0, 0, NULL);
  /* Psi(t) = (1-e^-lam)^-1 sum_m b_m e^{-lam {t - m kappa}}, b_m = H_m(0), tail by equidistribution */
  int G = 2048; double *psig = malloc(G * sizeof *psig), il = 1 / (1 - exp(-LAM));
  for (int g = 0; g < G; g++) { double tt = (g + 0.5) / G, s = 0;
    for (int m = 0; m <= N; m++) { double f = tt - m * KAP; f -= floor(f); s += H0[m] * exp(-LAM * f); }
    psig[g] = s * il; }
  /* tail(t) ~ il * c * (2/sqrt(N)) * int_0^1 Psi(s) e^{-lam {t-s}} ds */
  #define TAIL(tt) ({ double _s = 0; for (int g = 0; g < G; g++) { double f = (tt) - (g + 0.5) / G; f -= floor(f); _s += psig[g] * exp(-LAM * f); } il * c * 2 / sqrt(N + 0.5) * _s / G; })
  #define PSI(tt) ({ double _s = 0; for (int m = 0; m <= N; m++) { double f = (tt) - m * KAP; f -= floor(f); _s += H0[m] * exp(-LAM * f); } _s * il + TAIL(tt); })

  printf("\n(1): err(r) = [H_{r-j}(a)/H_r(0)]/U(a) - 1 over windows r in [R,2R); scaled = max|err| sqrt(r)/(1+a)\n");
  printf("     control: wrong phase H_{r-j}(a)/H_{r+1}(0) * ((r+1)/r)^1.5\n");
  for (int t = 0; t < np; t++) {
    double a = PJ[t] * KAP - PK[t];
    hdp(PJ[t], PK[t], N, Ha, 0, NULL);
    printf("  prefix j=%d K=%d a=%.5f U=%.6f\n", PJ[t], PK[t], a, Uv[pid[t]]);
    for (int R = 64; 2 * R <= N; R *= 2) {
      double me = 0, ms = 0, mc = 0, m5 = 0;
      for (int r = R; r < 2 * R; r++) {
        if (r - PJ[t] < 1 || r + 1 > N) continue;
        double rat = Ha[r - PJ[t]] / H0[r], e = rat / Uv[pid[t]] - 1;
        double ctl = Ha[r - PJ[t]] / H0[r + 1] * pow((double)(r + 1) / r, 1.5) / Uv[pid[t]] - 1;
        if (fabs(e) > me) me = fabs(e);
        if (fabs(e) * sqrt(r) / (1 + a) > ms) ms = fabs(e) * sqrt(r) / (1 + a);
        if (fabs(ctl) > mc) mc = fabs(ctl);
        if ((r & 31) == 0) { int n = r - PJ[t]; double ph = a + n * KAP; ph -= floor(ph);
          double e5 = pow(n, 1.5) * Ha[n] / (c * Uv[pid[t]] * PSI(ph)) - 1;
          if (fabs(e5) * sqrt(n) / (1 + a) > m5) m5 = fabs(e5) * sqrt(n) / (1 + a); }
      }
      printf("    r in [%5d,%5d): max|err| %.3e  scaled %.3f  | control max|err| %.3e | (5) scaled %.3f\n", R, 2 * R, me, ms, mc, m5);
    }
  }

  printf("\n(2): TV(mu_r^(j), nu^(j)) and TV*sqrt(r/(j+1)); also sum_K F_j(K) U(a_K) (= 1 if U harmonic)\n");
  int RS[] = {256, 1024, 4096, 16384}, nr = 4;
  for (int t = 0; t < nj; t++) {
    int j = JS[t]; double nu = 0, mass = 0;
    for (int e = 0; e < ne[t]; e++) { nu += Fj[t][j + e] * Uv[eid[t][e]]; }
    printf("  j=%2d  sum F U = %.9f\n", j, nu);
    double tv[4] = {0}, musum[4] = {0};
    for (int e = 0; e < ne[t]; e++) {
      int K = j + e; hdp(j, K, N, Ha, 0, NULL);
      for (int s = 0; s < nr; s++) { int r = RS[s]; if (r > N) continue;
        double mu = Fj[t][K] * Ha[r - j] / H0[r];
        musum[s] += mu; tv[s] += fabs(mu - Fj[t][K] * Uv[eid[t][e]]) / 2; }
    }
    for (int s = 0; s < nr; s++) if (RS[s] <= N)
      printf("      r=%5d  mu mass %.12f  TV %.3e  TV*sqrt(r/(j+1)) %.4f\n", RS[s], musum[s], tv[s], tv[s] * sqrt((double)RS[s] / (j + 1)));
    (void)mass;
  }
  return 0;
}
