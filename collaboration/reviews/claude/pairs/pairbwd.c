/* pairbwd.c -- right side of pairs.md (2) by backward dynamic programming.
 * Claude's review; shares no code with the author.
 *
 * Two independent reversed walks, steps -beta (prob p) and +1 (prob q).
 * With k steps remaining, the lower walk is at X = l*gamma - k (l = number
 * of -beta steps it still needs) and the upper walk at Y = X + j*gamma.
 *   w_0(0,j) = phi(j*gamma), j >= 1;
 *   w_k(l,j) = p^2 w(l-1,j) + pq w(l-1,j+1) + qp w(l,j-1) + q^2 w(l,j),
 * with w(.) = 0 outside the live set {X > 0, j >= 1} at levels >= 1 and
 * outside {l = 0, j >= 1} at level 0.  Then for x = h(m,b) = b*gamma - m,
 *   W_m(x) = w_m(b,1)  with phi = R,
 * i.e. E[R(Y_m); 0<X_i<Y_i (i<m), X_m = 0, Y_m > 0].
 * Also phi = 1 (probability of the event) and phi(y) = y.
 *
 * Usage: pairbwd M2 qdp_output.txt mu kr jcut > out
 *   phi(j*gamma) = Rhat_M from qdp for j <= jcut, else j*gamma/mu + kr.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static const double G = 1.5849625007211561814537389;

int main(int argc, char **argv) {
    long M2 = atol(argv[1]);
    FILE *f = fopen(argv[2], "r");
    double mu = atof(argv[3]);           /* for extrapolating R beyond file */
    double kr = atof(argv[4]);           /* R(y) ~ y/mu + kr for large y   */
    double BETA = G - 1.0, P = 1.0 / G, Q = BETA / G;
    long JT = M2 + 2;
    double *phi = calloc(JT + 1, sizeof(double));
    long jcut = atol(argv[5]);           /* use Rhat for j <= jcut        */
    char line[512];
    long nread = 0;
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#') continue;
        int kind; long id, bb, mm; double h, qv, r1, r2, r3, r4;
        if (sscanf(line, "%d %ld %ld %ld %lf %lf %lf %lf %lf %lf", &kind, &id,
                   &bb, &mm, &h, &qv, &r1, &r2, &r3, &r4) != 10) continue;
        if (kind == 2 && bb <= jcut && bb <= JT) { phi[bb] = r3; nread++; }
    }
    fclose(f);
    for (long jj = jcut + 1; jj <= JT; jj++) phi[jj] = jj * G / mu + kr;
    fprintf(stderr, "read %ld terminal weights; phi(1)=%.9f phi(%ld)=%.6f\n",
            nread, phi[1], jcut + 1, phi[jcut + 1]);

    long W = M2 + 3;                      /* row stride in j */
    size_t sz = (size_t)(M2 + 2) * W;
    double *a[3], *b[3];
    for (int t = 0; t < 3; t++) {
        a[t] = calloc(sz, sizeof(double));
        b[t] = calloc(sz, sizeof(double));
    }
    /* level 0 */
    for (long jj = 1; jj <= 1 + M2; jj++) {
        a[0][0 * W + jj] = phi[jj];
        a[1][0 * W + jj] = 1.0;
        a[2][0 * W + jj] = jj * G;
    }
    long plo = 0, phi_l = 0;              /* live l-range at previous level */
    double pp = P * P, pq = P * Q, qq = Q * Q;
    printf("# M2=%ld  columns: m b x W_R P_event E[Y_m;event]\n", M2);
    for (long k = 1; k <= M2; k++) {
        long lo = (long)floor(k / G) + 1;  /* l*G - k > 0 */
        while (lo * G - k <= 0) lo++;
        while (lo > 0 && (lo - 1) * G - k > 0) lo--;
        long hi = k;
        long jm = 1 + (M2 - k);
        for (int t = 0; t < 3; t++) {
            double *pr = a[t], *cu = b[t];
            for (long l = lo; l <= hi; l++) {
                int okm = (l - 1 >= plo && l - 1 <= phi_l);
                int ok0 = (l >= plo && l <= phi_l);
                double *rm = pr + (l - 1) * W, *r0 = pr + l * W;
                double *out = cu + l * W;
                for (long jj = 1; jj <= jm; jj++) {
                    double s = 0.0;
                    if (okm) s += pp * rm[jj] + pq * rm[jj + 1];
                    if (ok0) s += qq * r0[jj] + (jj - 1 >= 1 ? pq * r0[jj - 1] : 0.0);
                    out[jj] = s;
                }
                out[jm + 1] = 0.0; out[0] = 0.0;
            }
        }
        /* clear stale rows of the previous level outside the new range is
           unnecessary: reads are guarded by [plo, phi_l]. */
        for (int t = 0; t < 3; t++) { double *tmp = a[t]; a[t] = b[t]; b[t] = tmp; }
        plo = lo; phi_l = hi;
        /* outputs: x = l*G - k in [0.2, 5], j = 1 */
        for (long l = lo; l <= hi; l++) {
            double x = l * G - k;
            if (x < 0.2) continue;
            if (x > 5.0) break;
            printf("%ld %ld %.15f %.17e %.17e %.17e\n", k, l, x,
                   a[0][l * W + 1], a[1][l * W + 1], a[2][l * W + 1]);
        }
    }
    return 0;
}
