/* pairfwd.c -- forward pair walk for the lemmas (4)-(7) of pairs.md.
 * Claude's review; shares no code with the author.
 *
 * X from x, Y from x+gamma, independent, steps -beta (p) and +1 (q).
 * After i steps with n+1-steps: X = x + nX*gamma - i*beta,
 * Y = x + gamma + nY*gamma - i*beta.  Live set S_i: X > 0 and nY >= nX.
 * Reports, at selected j:
 *   P(S_j), V_j = E[c_j;S_j] (c = Y+1), E[H4;S_j], E[H6;S_j] (a = X+1),
 *   P(S_j, X_j >= d sqrt j, Y_j - X_j >= d sqrt j, Y_j <= D sqrt j).
 * Usage: pairfwd J x d D
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static const double G = 1.5849625007211561814537389;

int main(int argc, char **argv) {
    long J = atol(argv[1]);
    double x = atof(argv[2]), d = atof(argv[3]), D = atof(argv[4]);
    double BETA = G - 1.0, P = 1.0 / G, Q = BETA / G;
    long W = J + 2;
    double *a = calloc((size_t)W * W, sizeof(double));
    double *b = calloc((size_t)W * W, sizeof(double));
    a[0] = 1.0;                              /* nX = nY = 0 */
    long xlo = 0;                            /* live nX range [xlo, i] */
    double K0 = x * (x + G) * G * (2 * x + G - (1 - BETA));
    double A0 = x + 1, C0 = x + G + 1;
    double H40 = A0 * C0 * (C0 * C0 - A0 * A0);
    printf("# x=%g d=%g D=%g  K(x,x+g)=%.10f  H4(x+1,x+1+g)=%.10f\n",
           x, d, D, K0, H40);
    printf("# j  j^2*P(S_j)  j^1.5*V_j  E[H4;S_j]  E[H6;S_j]/(j+1)"
           "  j^2*P(region)\n");
    for (long i = 1; i <= J; i++) {
        long nlo = (long)floor((i * BETA - x) / G) + 1;  /* X > 0 */
        if (nlo < 0) nlo = 0;
        while (nlo > 0 && x + (nlo - 1) * G - i * BETA > 0) nlo--;
        while (x + nlo * G - i * BETA <= 0) nlo++;
        for (long nx = nlo; nx <= i; nx++) {
            for (long ny = nx; ny <= i; ny++) {
                /* predecessors: (nx or nx-1, ny or ny-1) at level i-1 */
                double s = 0.0;
                long px[2] = {nx, nx - 1}; double wx[2] = {P, Q};
                long py[2] = {ny, ny - 1}; double wy[2] = {P, Q};
                for (int u = 0; u < 2; u++) {
                    long ax = px[u];
                    if (ax < xlo || ax > i - 1) continue;
                    for (int v = 0; v < 2; v++) {
                        long ay = py[v];
                        if (ay < ax || ay > i - 1) continue;
                        s += wx[u] * wy[v] * a[ax * W + ay];
                    }
                }
                b[nx * W + ny] = s;
            }
        }
        double *t = a; a = b; b = t;
        xlo = nlo;
        if (i == 10 || i == 20 || i == 50 || i == 100 || i == 200 ||
            i == 400 || i == 700 || i == 1000 || i == 1500 || i == 2000 ||
            i == 3000) {
            double ps = 0, vj = 0, h4 = 0, h6 = 0, reg = 0;
            double sq = sqrt((double)i);
            for (long nx = xlo; nx <= i; nx++)
                for (long ny = nx; ny <= i; ny++) {
                    double w = a[nx * W + ny];
                    if (w == 0.0) continue;
                    double X = x + nx * G - i * BETA;
                    double Y = x + G + ny * G - i * BETA;
                    double aa = X + 1, cc = Y + 1;
                    ps += w; vj += w * cc;
                    h4 += w * aa * cc * (cc * cc - aa * aa);
                    h6 += w * (aa * pow(cc, 5) - pow(aa, 5) * cc);
                    if (X >= d * sq && Y - X >= d * sq && Y <= D * sq) reg += w;
                }
            printf("%ld %.6f %.6f %.6f %.6f %.6f\n", i, (double)i * i * ps,
                   pow((double)i, 1.5) * vj, h4, h6 / (i + 1),
                   (double)i * i * reg);
            fflush(stdout);
        }
    }
    return 0;
}
