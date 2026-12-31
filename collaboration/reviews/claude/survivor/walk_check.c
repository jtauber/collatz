/* Finite-horizon check of survivor.md (1) for b = 1 band (Claude review).

   Valuation walk: steps beta - l, l >= 0 with mass p q^l, p = 1/log2(3),
   killed when the height becomes negative.  Heights at time i are
   {i beta} + u, u = 0..floor(i beta).

   Computes, for given j < r:
     nu_j   Doob law of the time-j level, A_j(u) V(u) / sum, with V the
            harmonic function, approximated by E_u[X_{j+n} + C; tau > j+n]
            (any constant C gives V in the limit; proportional errors cancel
            after normalisation);
     M      pin columns P(level u at j | survive to r, level z at r);
     D1     min over one band (one level or two adjacent levels) and its
            weight of TV(pin mixture, nu_j) on the time-j level, which equals
            TV on the full j-valuation prefix (common bridge law given level);
     SIM    the hierarchy construction: the pair matching the first J = 3
            valuations exactly with the smallest upper end, evaluated at j.
   Prints (r/j)^2 D1 and (r/j)^2 SIM.  Expected limits 0.1400452 and 0.1750764.

   usage: walk_check j r n      (single core, memory O(j * width))
*/
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double BETA = 0.58496250072115618145373894394781650875981440769248;
static double p, q, bhi, blo;

static double frac_ib(long i) { /* {i*beta}, exact split for i < 2^20 */
    double a = fmod((double)i * bhi, 1.0);
    double f = a + (double)i * blo;
    f -= floor(f);
    return f;
}
static int cstep(long i) { /* floor((i+1)beta) - floor(i beta) */
    double f = frac_ib(i);
    return (f + BETA >= 1.0) ? 1 : 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: j r n\n"); return 1; }
    long j = atol(argv[1]), r = atol(argv[2]), n = atol(argv[3]);
    double kappa = 1.0 + BETA, sigma2 = kappa * BETA;
    p = 1.0 / kappa; q = 1.0 - p;
    bhi = ldexp(floor(ldexp(BETA, 32)), -32);
    blo = BETA - bhi;
    if (j + n >= (1L << 20) || r >= (1L << 20)) { fprintf(stderr, "too long\n"); return 1; }

    /* level counts, checked against the c_i recursion */
    long top = 0;
    for (long i = 0; i < r; i++) top += cstep(i);
    if (top != (long)floor(r * BETA)) { fprintf(stderr, "level count mismatch\n"); return 1; }

    /* 1. A_i(u) = P(survive to i, level u), forward from 0 to j */
    long dj = 1 + (long)floor(j * BETA);
    double *A = calloc(dj + 2, sizeof(double)), *B = calloc(dj + 2, sizeof(double));
    double A3[2] = {0, 0};
    A[0] = 1.0;
    long width = 1;
    for (long i = 0; i < j; i++) {
        int c = cstep(i);
        long nw = width + c;
        /* new(v) = sum_{w >= v} p q^{w-v} old(w - c) */
        double s = 0.0;
        for (long v = nw - 1; v >= 0; v--) {
            double o = (v - c >= 0) ? A[v - c] : 0.0;
            s = p * o + q * s;
            B[v] = s;
        }
        for (long v = 0; v < nw; v++) A[v] = B[v];
        width = nw;
        if (i + 1 == 3) { A3[0] = A[0]; A3[1] = A[1]; if (width != 2) return 2; }
    }
    if (width != dj) { fprintf(stderr, "width %ld dj %ld\n", width, dj); return 1; }

    /* 2. V by backward recursion from time j+n, then on to time 3 */
    double C = 0.5 + BETA;
    long W = dj + (long)(12.0 * sqrt(sigma2 * n)) + 10;
    double *G = malloc((W + 2) * sizeof(double)), *H = malloc((W + 2) * sizeof(double));
    {
        double f = frac_ib(j + n);
        for (long v = 0; v <= W; v++) G[v] = f + v + C;
    }
    double *Vj = malloc(dj * sizeof(double));
    double V3[2];
    for (long i = j + n - 1; i >= 3; i--) {
        int c = cstep(i);
        /* G currently at time i+1, levels 0..W; top refreshed by formula */
        G[W] = frac_ib(i + 1) + W + C;
        double s = 0.0;
        /* S(w) = q S(w-1) + p G(w);  H(u) = S(u + c) */
        long need = W - 1 + c;
        for (long w = 0; w <= need; w++) {
            s = q * s + p * G[w];
            if (w - c >= 0) H[w - c] = s;
        }
        for (long u = 0; u < W; u++) G[u] = H[u];
        if (i == j) for (long u = 0; u < dj; u++) Vj[u] = G[u];
    }
    V3[0] = G[0]; V3[1] = G[1];

    double norm = 0.0;
    double *nu = malloc(dj * sizeof(double));
    for (long u = 0; u < dj; u++) norm += A[u] * Vj[u];
    for (long u = 0; u < dj; u++) nu[u] = A[u] * Vj[u] / norm;
    double n3 = A3[0] * V3[0] + A3[1] * V3[1];
    double nu3low = A3[0] * V3[0] / n3;

    /* 3. pin kernels K(u0 -> z) from time j to r, and from time 3 to r */
    double sr = sqrt(sigma2 * r);
    long Wr = dj + (long)(14.0 * sr) + 10;
    long maxlev = 1 + (long)floor(r * BETA);
    if (Wr > maxlev) Wr = maxlev;
    double *K = calloc((size_t)dj * Wr, sizeof(double));
    double *tmp = malloc((Wr + 1) * sizeof(double));
    for (long u0 = 0; u0 < dj; u0++) {
        double *row = K + (size_t)u0 * Wr;
        row[u0] = 1.0;
        long w = u0 + 1;
        for (long i = j; i < r; i++) {
            int c = cstep(i);
            long nw = w + c; if (nw > Wr) nw = Wr;
            double s = 0.0;
            for (long v = nw - 1; v >= 0; v--) {
                double o = (v - c >= 0 && v - c < w) ? row[v - c] : 0.0;
                s = p * o + q * s;
                tmp[v] = s;
            }
            for (long v = 0; v < nw; v++) row[v] = tmp[v];
            w = nw;
        }
    }
    double *K3 = calloc((size_t)2 * Wr, sizeof(double));
    for (long u0 = 0; u0 < 2; u0++) {
        double *row = K3 + (size_t)u0 * Wr;
        row[u0] = 1.0;
        long w = u0 + 1;
        for (long i = 3; i < r; i++) {
            int c = cstep(i);
            long nw = w + c; if (nw > Wr) nw = Wr;
            double s = 0.0;
            for (long v = nw - 1; v >= 0; v--) {
                double o = (v - c >= 0 && v - c < w) ? row[v - c] : 0.0;
                s = p * o + q * s;
                tmp[v] = s;
            }
            for (long v = 0; v < nw; v++) row[v] = tmp[v];
            w = nw;
        }
    }
    /* terminal masses two ways */
    double *Ar = calloc(Wr, sizeof(double));
    double maxrel = 0.0;
    for (long z = 0; z < Wr; z++) {
        double a = 0.0, b = A3[0] * K3[z] + A3[1] * K3[Wr + z];
        for (long u = 0; u < dj; u++) a += A[u] * K[(size_t)u * Wr + z];
        Ar[z] = a;
        if (a > 1e-250) { double e = fabs(a - b) / a; if (e > maxrel) maxrel = e; }
    }

    /* 4. optimal single band */
    double best = 1e9, besty = 0, besttheta = 0; long bestz = -1;
    double *d0 = malloc(dj * sizeof(double)), *d1 = malloc(dj * sizeof(double));
    double *bp = malloc((dj + 2) * sizeof(double));
    for (long z = 0; z + 1 < Wr; z++) {
        if (Ar[z] < 1e-250 || Ar[z + 1] < 1e-250) continue;
        for (long u = 0; u < dj; u++) {
            double m0 = A[u] * K[(size_t)u * Wr + z] / Ar[z];
            double m1 = A[u] * K[(size_t)u * Wr + z + 1] / Ar[z + 1];
            d0[u] = m0 - m1;      /* coefficient of theta */
            d1[u] = m1 - nu[u];   /* value at theta = 0 */
        }
        long nb = 0;
        bp[nb++] = 0.0; bp[nb++] = 1.0;
        for (long u = 0; u < dj; u++)
            if (d0[u] != 0.0) {
                double th = -d1[u] / d0[u];
                if (th > 0.0 && th < 1.0) bp[nb++] = th;
            }
        for (long k = 0; k < nb; k++) {
            double th = bp[k], tv = 0.0;
            for (long u = 0; u < dj; u++) tv += fabs(th * d0[u] + d1[u]);
            tv *= 0.5;
            if (tv < best) {
                best = tv; bestz = z; besttheta = th;
                double h = frac_ib(r) + z + 1 - th;   /* weighted mean height */
                besty = h * h / (sigma2 * r);
            }
        }
    }

    /* 5. hierarchy construction: exact match at J = 3, smallest upper end */
    double sim = -1; long simz = -1; double simth = 0;
    for (long z = 0; z + 1 < Wr; z++) {
        if (Ar[z] < 1e-250 || Ar[z + 1] < 1e-250) continue;
        double a0 = A3[0] * K3[z] / Ar[z], a1 = A3[0] * K3[z + 1] / Ar[z + 1];
        if (a0 >= nu3low && a1 <= nu3low) {
            double th = (a0 == a1) ? 1.0 : (nu3low - a1) / (a0 - a1);
            double tv = 0.0;
            for (long u = 0; u < dj; u++) {
                double m0 = A[u] * K[(size_t)u * Wr + z] / Ar[z];
                double m1 = A[u] * K[(size_t)u * Wr + z + 1] / Ar[z + 1];
                tv += fabs(th * m0 + (1 - th) * m1 - nu[u]);
            }
            sim = 0.5 * tv; simz = z; simth = th;
            break;
        }
    }
    double t = (double)j / r, s2 = t * t;
    double hs = frac_ib(r) + simz + 1 - simth;
    printf("j=%ld r=%ld n=%ld t=%.5f levels=%ld width=%ld masscheck=%.1e "
           "D1=%.6e D1/t^2=%.6f y*=%.4f  SIM=%.6e SIM/t^2=%.6f ySIM=%.4f ratio=%.4f\n",
           j, r, n, t, dj, Wr, maxrel, best, best / s2, besty, sim, sim / s2,
           hs * hs / (sigma2 * r), best / sim);
    return 0;
}
