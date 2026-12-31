/* Claude's independent check of leading.md §§3-4 (the quartic Q and the determinant asymptotic (8)).
   Binary walk: +beta w.p. p = 1/kappa, -1 w.p. q, kappa = log2 3, beta = kappa - 1; killed below zero.
   Starts u < v with v - u = m*kappa, so both walks share every terminal lattice.

   Part A (section 3): Q(u,v) = lim E[P(X_l,Y_l); S_l], from the monotone bounds
     E[P(X,Y);S_l] increasing, E[P(1+X,1+Y);S_l] decreasing, P(u,v) = uv(v-u)(u+v-rho), rho = beta-1.
     Also checks that P is exactly harmonic for the pair (one step, at random points).
   Part B (section 4): by (8) and (3), R_t = K_t(u,z)/K_t(v,z) = (V(u)/V(v)) (1 + Q/(2 beta t V(u) V(v)) + o(1/t))
     for bounded z. Fit R_t = R + A/t + B/t^1.5 + C/t^2 and compare A/R with Q/(2 beta V(u) V(v)).
     V(x) = x + E_x(undershoot) is computed from the same forward run. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double kappa, beta, p, q, rho;

static double P(double u, double v) { return u*v*(v-u)*(u+v-rho); }

/* Two walks from u and v = u + m*kappa, ordered and positive. X = u - l + i*kappa, Y = u - l + (j+m)*kappa. */
static void quartic(double u, int m, int L, int every) {
    int n = L + m + 2;
    double *a = calloc((size_t)n*n, sizeof *a), *b = calloc((size_t)n*n, sizeof *b);
    if (!a || !b) { fputs("alloc\n", stderr); exit(1); }
    a[0*n + 0] = 1;  /* i = j = 0 at l = 0 */
    for (int l = 1; l <= L; l++) {
        for (int k = 0; k < n*n; k++) b[k] = 0;
        for (int i = 0; i < l; i++) for (int j = 0; j < l; j++) {
            double w = a[i*n + j]; if (w == 0) continue;
            for (int di = 0; di < 2; di++) for (int dj = 0; dj < 2; dj++) {
                int i2 = i + di, j2 = j + dj;
                double X = u - l + i2*kappa, Y = u - l + (j2 + m)*kappa;
                if (X <= 0 || X >= Y - 1e-9) continue;  /* killed: below zero or met */
                b[i2*n + j2] += w*(di ? p : q)*(dj ? p : q);
            }
        }
        double *t = a; a = b; b = t;
        if (l % every == 0) {
            double lo = 0, hi = 0, mid = 0, surv = 0;
            for (int i = 0; i <= l; i++) for (int j = 0; j <= l; j++) {
                double w = a[i*n + j]; if (w == 0) continue;
                double X = u - l + i*kappa, Y = u - l + (j + m)*kappa;
                lo += w*P(X, Y); hi += w*P(1+X, 1+Y); mid += w*P(X+0.5, Y+0.5); surv += w;
            }
            printf("Q  u=%.4f m=%d  l=%5d  lower %.6f  upper %.6f  mid %.6f  P(S_l) %.3e\n", u, m, l, lo, hi, mid, surv);
        }
    }
    free(a); free(b);
}

/* One walk from x, killed below zero, for T steps. Returns the mass array at time T via out (index i = up-steps)
   and V(x) = x + E_x(undershoot) estimated as E[X_T; alive] + cbar * P(alive at T), cbar the mean
   undershoot of the mass killed in the last quarter (the late, stationary undershoot). */
static double run(double x, int T, double **rows, int *ts, int nts) {
    double *mass = calloc((size_t)T + 2, sizeof *mass);
    mass[0] = 1;
    double under = 0, lateKilled = 0, lateUnder = 0;
    int r = 0;
    for (int t = 1; t <= T; t++) {
        for (int i = t; i >= 0; i--) {
            double up = i > 0 ? p*mass[i-1] : 0, down = i < t ? q*mass[i] : 0;
            mass[i] = up + down;
        }
        for (int i = 0; i <= t; i++) {
            double h = x - t + i*kappa;
            if (h < 0) {
                if (mass[i] != 0) { under += mass[i]*(-h); if (t > 3*T/4) { lateKilled += mass[i]; lateUnder += mass[i]*(-h); } }
                mass[i] = 0;
            } else break;
        }
        if (r < nts && t == ts[r]) { for (int i = 0; i <= t; i++) rows[r][i] = mass[i]; r++; }
    }
    double ex = 0, alive = 0;
    for (int i = 0; i <= T; i++) { ex += mass[i]*(x - T + i*kappa); alive += mass[i]; }
    double cbar = lateUnder/lateKilled;
    free(mass);
    (void)under;  /* E[X_T; alive] = x + E[undershoot; killed by T] already */
    return ex + cbar*alive;
}

/* Least squares R_t = c0 + c1/t + c2/t^1.5 + c3/t^2 */
static void fit(int n, const double *t, const double *y, double *c) {
    double M[4][5] = {{0}};
    for (int k = 0; k < n; k++) {
        double f[4] = {1, 1/t[k], pow(t[k], -1.5), 1/(t[k]*t[k])};
        for (int a = 0; a < 4; a++) { for (int b = 0; b < 4; b++) M[a][b] += f[a]*f[b]; M[a][4] += f[a]*y[k]; }
    }
    for (int a = 0; a < 4; a++) {
        int piv = a; for (int b = a+1; b < 4; b++) if (fabs(M[b][a]) > fabs(M[piv][a])) piv = b;
        for (int b = 0; b < 5; b++) { double s = M[a][b]; M[a][b] = M[piv][b]; M[piv][b] = s; }
        for (int b = 0; b < 4; b++) if (b != a) { double f = M[b][a]/M[a][a]; for (int e = 0; e < 5; e++) M[b][e] -= f*M[a][e]; }
    }
    for (int a = 0; a < 4; a++) c[a] = M[a][4]/M[a][a];
}

int main(int argc, char **argv) {
    kappa = log2(3.0); beta = kappa - 1; p = 1/kappa; q = 1 - p; rho = beta - 1;
    /* Harmonicity of P for the pair, at a few random points. */
    double worst = 0;
    srand(1);
    for (int k = 0; k < 1000; k++) {
        double u = 10.0*rand()/RAND_MAX - 3, v = 10.0*rand()/RAND_MAX - 3, e = 0;
        for (int di = 0; di < 2; di++) for (int dj = 0; dj < 2; dj++)
            e += (di ? p : q)*(dj ? p : q)*P(u + (di ? beta : -1), v + (dj ? beta : -1));
        if (fabs(e - P(u, v)) > worst) worst = fabs(e - P(u, v));
    }
    printf("harmonic P: worst |E P(u+xi,v+eta) - P(u,v)| over 1000 points = %.2e\n", worst);
    if (argc > 1 && argv[1][0] == 'Q') {  /* Q only */
        double u = atof(argv[2]); int m = atoi(argv[3]), L = atoi(argv[4]), every = atoi(argv[5]);
        quartic(u, m, L, every);
        return 0;
    }
    double u = atof(argv[1]); int m = atoi(argv[2]), T = atoi(argv[3]), zk = argc > 4 ? atoi(argv[4]) : 0;
    double v = u + m*kappa;
    int nts = 0, ts[400];
    for (int t = T/8; t <= T; t += T/200) ts[nts++] = t;
    double **ru = malloc(nts*sizeof *ru), **rv = malloc(nts*sizeof *rv);
    for (int k = 0; k < nts; k++) { ru[k] = calloc((size_t)ts[k]+2, sizeof **ru); rv[k] = calloc((size_t)ts[k]+2, sizeof **rv); }
    double Vu = run(u, T, ru, ts, nts), Vv = run(v, T, rv, ts, nts);
    double tt[400], R[400];
    for (int k = 0; k < nts; k++) {
        int t = ts[k];
        int iz = (int)ceil((t - u)/kappa) + zk;            /* zk-th lowest positive terminal point */
        double z = u - t + iz*kappa;
        tt[k] = t; R[k] = ru[k][iz]/rv[k][iz - m];
        if (k % 50 == 0) printf("  t=%6d z=%.4f R_t=%.9f\n", t, z, R[k]);
    }
    double c[4]; fit(nts, tt, R, c);
    printf("u=%.4f v=%.4f T=%d zk=%d  V(u)=%.5f V(v)=%.5f  V(u)/V(v)=%.7f  fit R=%.7f\n", u, v, T, zk, Vu, Vv, Vu/Vv, c[0]);
    printf("   1/t coefficient: A/R = %.5f   => predicted Q = 2 beta V(u)V(v) A/R = %.5f   (F(u,v) = %.5f)\n",
           c[1]/c[0], 2*beta*Vu*Vv*c[1]/c[0], u*v*(v*v - u*u));
    return 0;
}
