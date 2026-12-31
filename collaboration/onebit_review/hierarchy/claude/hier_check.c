/* Claude's numerical check of hierarchy.md (3) and (6) for n = 3 (frozen 89e4654b4ab1d956).
   Binary walk +beta w.p. p = 1/kappa, -1 w.p. q, killed below zero; sigma^2 = kappa*beta.
   Starts at time s: u_i = k_i*kappa - s.

   pins s k1 k2 k3 r...  : for each r and several label triples, D = (beta kappa r)^3 det[V(u_i) R_{z_j}(s,u_i)] / C_3,
                           C_3 = det[c_k(y_j)], y_j = z_j^2/(sigma^2 r) of the actual lattice pin (or * = free column).
                           (6) says D -> Q_3(u) for every triple.
   Q s k1 k2 k3 L every  : three ordered walks from u, prints E[H(X_l);S_l] and E[F(X_l);S_l] (both -> Q_3(u), (5)). */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "gcoef.h"

static double kappa, beta, p, q, sigma2;

static double ev(const double *co, int deg, double x) { double s = 0; for (int k = deg; k >= 0; k--) s = s*x + co[k]; return s; }
static double det3(double M[3][3]) {
    return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
}
static double Hf(double x1, double x2, double x3) {
    double M[3][3] = {{ev(G1,1,x1), ev(G3,3,x1), ev(G5,5,x1)}, {ev(G1,1,x2), ev(G3,3,x2), ev(G5,5,x2)}, {ev(G1,1,x3), ev(G3,3,x3), ev(G5,5,x3)}};
    return det3(M);
}
static double Ff(double x1, double x2, double x3) { return x1*x2*x3*(x2*x2-x1*x1)*(x3*x3-x1*x1)*(x3*x3-x2*x2); }
static double ck(int k, double y) {  /* c_k(y) = [h^k] e^{-h/2} sinh(sqrt(yh))/sqrt(yh); y < 0 means the free column */
    if (y < 0) return k == 0;
    double s = 0, f2 = 1;
    for (int m = 0; m <= k; m++) {
        double a = 1; for (int i = 2; i <= 2*m+1; i++) a *= i;
        double b = 1; for (int i = 2; i <= k-m; i++) b *= i;
        s += pow(y, m)/a * pow(-0.5, k-m)/b; (void)f2;
    }
    return s;
}

/* One killed walk from height x for T steps; returns mass[idx[k]] at time tm[k] (tm nondecreasing) in out[k]. */
static void dp(double x, int T, int nq, const int *tm, const int *idx, double *out) {
    double *mass = calloc((size_t)T + 2, sizeof *mass);
    mass[0] = 1; int r = 0;
    while (r < nq && tm[r] == 0) { out[r] = idx[r] == 0; r++; }
    for (int t = 1; t <= T && r < nq; t++) {
        for (int i = t; i >= 0; i--) mass[i] = (i > 0 ? p*mass[i-1] : 0) + (i < t ? q*mass[i] : 0);
        for (int i = 0; i <= t; i++) { if (x - t + i*kappa < 0) mass[i] = 0; else break; }
        while (r < nq && tm[r] == t) { out[r] = (idx[r] >= 0 && idx[r] <= t) ? mass[idx[r]] : 0; r++; }
    }
    free(mass);
}
/* V(x) = x + E_x(undershoot) ~ E[X_T; alive] + cbar P(alive), as in the leading.md check */
static double V(double x, int T) {
    double *mass = calloc((size_t)T + 2, sizeof *mass); mass[0] = 1;
    double lk = 0, lu = 0;
    for (int t = 1; t <= T; t++) {
        for (int i = t; i >= 0; i--) mass[i] = (i > 0 ? p*mass[i-1] : 0) + (i < t ? q*mass[i] : 0);
        for (int i = 0; i <= t; i++) { double h = x - t + i*kappa; if (h < 0) { if (t > 3*T/4) { lk += mass[i]; lu += mass[i]*(-h); } mass[i] = 0; } else break; }
    }
    double ex = 0, al = 0;
    for (int i = 0; i <= T; i++) { ex += mass[i]*(x - T + i*kappa); al += mass[i]; }
    free(mass);
    return ex + (lu/lk)*al;
}

static int cmpq(const void *a, const void *b) { const int *x = a, *y = b; return x[0] - y[0]; }

static void pins(int s, const int *k, int nr, char **rs) {
    double u[3]; for (int i = 0; i < 3; i++) u[i] = k[i]*kappa - s;
    double V0 = V(0, 40000), Vu[3]; for (int i = 0; i < 3; i++) Vu[i] = V(u[i], 40000);
    printf("u = %.6f %.6f %.6f   V(0) = %.6f  V(u) = %.6f %.6f %.6f   F(u) = %.4f  H(u) = %.4f\n",
           u[0], u[1], u[2], V0, Vu[0], Vu[1], Vu[2], Ff(u[0],u[1],u[2]), Hf(u[0],u[1],u[2]));
    const double sets[][3] = {{0.5, 2.0, 5.0}, {1.0, 3.0, 6.0}, {0.8, 4.0, -1}, {1.5, 2.5, 4.5}, {3.0, 7.0, -1}};
    int ns = sizeof sets / sizeof sets[0];
    for (int a = 0; a < nr; a++) {
        long r = atol(rs[a]);
        double rk = r*kappa, fr = rk - floor(rk);
        /* pins for all sets */
        int np = 0; double zz[16], yy[16]; long mm[16]; int slot[8][3];
        for (int si = 0; si < ns; si++) for (int j = 0; j < 3; j++) {
            if (sets[si][j] < 0) { slot[si][j] = -1; continue; }
            double zt = sqrt(sets[si][j]*sigma2*r), z = fr + floor(zt - fr + 0.5);
            zz[np] = z; mm[np] = (long)llround(rk - z); yy[np] = z*z/(sigma2*r); slot[si][j] = np++;
        }
        /* A_m(z) from 0: index r ones at time m; K_{m-s}(u_i, z): r - k_i ones at time m - s */
        int qs[16][3]; double A[16], K[3][16];
        for (int j = 0; j < np; j++) { qs[j][0] = (int)mm[j]; qs[j][1] = (int)r; qs[j][2] = j; }
        qsort(qs, np, sizeof qs[0], cmpq);
        { int tm[16], ix[16]; double out[16]; for (int j = 0; j < np; j++) { tm[j] = qs[j][0]; ix[j] = qs[j][1]; }
          dp(0, tm[np-1], np, tm, ix, out); for (int j = 0; j < np; j++) A[qs[j][2]] = out[j]; }
        for (int i = 0; i < 3; i++) {
            int tm[16], ix[16]; double out[16];
            for (int j = 0; j < np; j++) { tm[j] = qs[j][0] - s; ix[j] = (int)r - k[i]; }
            dp(u[i], tm[np-1], np, tm, ix, out);
            for (int j = 0; j < np; j++) K[i][qs[j][2]] = out[j];
        }
        double sc = pow(beta*kappa*r, 3);
        printf("r=%6ld ", r);
        for (int si = 0; si < ns; si++) {
            double M[3][3], C[3][3];
            for (int j = 0; j < 3; j++) {
                int pj = slot[si][j];
                for (int i = 0; i < 3; i++) M[i][j] = pj < 0 ? Vu[i] : V0*K[i][pj]/A[pj];
                for (int kk = 0; kk < 3; kk++) C[kk][j] = ck(kk, pj < 0 ? -1 : yy[pj]);
            }
            printf(" %12.5f", sc*det3(M)/det3(C));
        }
        printf("\n"); fflush(stdout);
    }
}

static void Q3(int s, const int *k, int L, int every) {
    int n = L + 1; size_t N = (size_t)n*n*n;
    double *a = calloc(N, sizeof *a), *b = calloc(N, sizeof *b);
    if (!a || !b) { fputs("alloc\n", stderr); exit(1); }
    a[0] = 1;
    double u[3]; for (int i = 0; i < 3; i++) u[i] = k[i]*kappa - s;
    printf("Q3 u = %.6f %.6f %.6f  H(u) = %.6f  F(u) = %.6f\n", u[0], u[1], u[2], Hf(u[0],u[1],u[2]), Ff(u[0],u[1],u[2]));
    for (int l = 1; l <= L; l++) {
        memset(b, 0, sizeof(double)*N);
        for (int i = 0; i < l; i++) for (int j = 0; j < l; j++) for (int m = 0; m < l; m++) {
            double w = a[((size_t)i*n + j)*n + m]; if (w == 0) continue;
            for (int d = 0; d < 8; d++) {
                int i2 = i + (d & 1), j2 = j + ((d >> 1) & 1), m2 = m + ((d >> 2) & 1);
                int n1 = k[0] + i2, n2 = k[1] + j2, n3 = k[2] + m2;
                if (!(n1 < n2 && n2 < n3)) continue;               /* collision: killed */
                if (n1*kappa - s - l < 0) continue;               /* bottom walk below zero: killed */
                double pr = ((d & 1) ? p : q)*(((d >> 1) & 1) ? p : q)*(((d >> 2) & 1) ? p : q);
                b[((size_t)i2*n + j2)*n + m2] += w*pr;
            }
        }
        double *t = a; a = b; b = t;
        if (l % every == 0) {
            double eh = 0, ef = 0, sv = 0;
            for (int i = 0; i <= l; i++) for (int j = 0; j <= l; j++) for (int m = 0; m <= l; m++) {
                double w = a[((size_t)i*n + j)*n + m]; if (w == 0) continue;
                double x1 = (k[0]+i)*kappa - s - l, x2 = (k[1]+j)*kappa - s - l, x3 = (k[2]+m)*kappa - s - l;
                eh += w*Hf(x1,x2,x3); ef += w*Ff(x1,x2,x3); sv += w;
            }
            printf("l=%5d  E[H;S]=%.8f  E[F;S]=%.8f  P(S)=%.4e\n", l, eh, ef, sv); fflush(stdout);
        }
    }
    free(a); free(b);
}

int main(int argc, char **argv) {
    kappa = log2(3.0); beta = kappa - 1; p = 1/kappa; q = 1 - p; sigma2 = kappa*beta;
    int s = atoi(argv[2]), k[3] = {atoi(argv[3]), atoi(argv[4]), atoi(argv[5])};
    if (!strcmp(argv[1], "pins")) pins(s, k, argc - 6, argv + 6);
    else Q3(s, k, atoi(argv[6]), atoi(argv[7]));
    return 0;
}
