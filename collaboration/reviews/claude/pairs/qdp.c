/* qdp.c -- one-walk masses Q(m,b) and the renewal function R for pairs.md.
 * Claude's review; shares no code with the author.
 *
 * Q(m,b) = P_{m,b} p^b q^(m-b): probability that the walk with steps +beta
 * (prob p) and -1 (prob q) from 0 stays strictly positive at times 1..m and
 * ends at h(m,b) = gamma*b - m.  Computed by the forward recursion
 *   Q(m,b) = p Q(m-1,b-1) + q Q(m-1,b)   at positive heights,
 * in double precision for m <= M, pruning heights above YCAP + 12 sd + 10.
 *
 * R(y) = sum of Q over heights in [0,y).  R_M is the truncation at m <= M.
 * The estimate Rhat_M adds the leading tail: heights h(m,a), m > M, carry
 * mass ~ c m^(-3/2) R(h) with density 1/gamma per unit height, so
 *   Rhat = R_M + kappa * int_0^y Rhat,  kappa = c Z(M) / gamma,
 *   Z(M) = sum_{m>M} m^(-3/2),  c = (2 pi p q)^(-1/2),
 * i.e. Rhat(y) = sum_{h<y} Q e^{kappa (y-h)}.  This uses the asymptotic
 * Q ~ c m^(-3/2) R (curve.md (7)) only to estimate a tail; the check
 * R(1) = 1/q and the comparison of M with M/4 measure its accuracy.
 *
 * Also: mu (mean ladder height) by Spitzer's formula, independent of Q.
 *
 * Usage: qdp M MQ YCAP > qdp_raw.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static const double G = 1.5849625007211561814537389;   /* log2 3 */
static double P, Qp, BETA;

typedef struct { long b, m; double h; int kind; long id; } Query;

static int cmp_h(const void *a, const void *b) {
    double x = ((const Query *)a)->h, y = ((const Query *)b)->h;
    return (x > y) - (x < y);
}

static double hgt(long b, long m) { return G * (double)b - (double)m; }

/* Spitzer: E[H+] = sigma/sqrt2 * exp( sum_n (1/n)(P(S_n <= 0) - 1/2) ).
 * Walk: +up w.p. pu, -dn w.p. 1-pu.  S_n <= 0 iff B_n <= n*dn/(up+dn),
 * B_n ~ Bin(n,pu).  thr(n) = floor(n*dn/(up+dn)) computed in long double. */
static long double spitzer(long double pu, long double up, long double dn,
                           long N, long double tailcoef) {
    long double qu = 1.0L - pu;
    long double frac = dn / (up + dn);
    long k = (long)floorl(frac * 1.0L);          /* n = 1 */
    long double pm, cdf;                          /* P(B=k), P(B<=k) */
    if (k == 0) { pm = qu; cdf = qu; } else { pm = pu; cdf = 1.0L; }
    long double S = (cdf - 0.5L);
    for (long n = 1; n < N; n++) {
        /* move to n+1 with the same k */
        cdf = cdf - pu * pm;
        pm = pm * qu * (long double)(n + 1) / (long double)(n + 1 - k);
        long kn = (long)floorl(frac * (long double)(n + 1));
        while (k < kn) {
            pm = pm * (long double)(n + 1 - k) * pu / ((long double)(k + 1) * qu);
            k++;
            cdf += pm;
        }
        S += (cdf - 0.5L) / (long double)(n + 1);
    }
    /* tail: mean of (P - 1/2) ~ tailcoef / sqrt(n) */
    long double Z = 2.0L / sqrtl((long double)N + 0.5L);
    S += tailcoef * Z;
    long double var = pu * up * up + qu * dn * dn;
    return sqrtl(var / 2.0L) * expl(S);
}

int main(int argc, char **argv) {
    long M = argc > 1 ? atol(argv[1]) : 1000000;
    long MQ = argc > 2 ? atol(argv[2]) : 1500;
    double YCAP = argc > 3 ? atof(argv[3]) : 210.0;
    long M4 = M / 4;
    BETA = G - 1.0; P = 1.0 / G; Qp = BETA / G;
    double c = 1.0 / sqrt(2.0 * M_PI * P * Qp);
    double ZM = 2.0 / sqrt((double)M + 0.5), Z4 = 2.0 / sqrt((double)M4 + 0.5);
    double kapM = c * ZM / G, kap4 = c * Z4 / G;
    const double XLO = 0.2, XHI = 5.0;

    /* ---- Spitzer mu ---- */
    long double sp = 1.0L / (long double)G;   /* not used directly */
    (void)sp;
    long double pL = 1.0L / 1.5849625007211561814537389L;
    long double qL = 1.0L - pL;
    long double coef = 0.3989422804014327L * (1.0L - 2.0L * pL)
                       / (6.0L * sqrtl(pL * qL));
    long Nsp = 50000000;
    long double mu = spitzer(pL, 1.5849625007211561814537389L - 1.0L, 1.0L,
                             Nsp, coef);
    long double mu_half = spitzer(pL, 1.5849625007211561814537389L - 1.0L,
                                  1.0L, Nsp / 4, coef);
    /* sanity: two walks with ladder height exactly 1 */
    long double sk = spitzer(2.0L / 3.0L, 1.0L, 2.0L, 20000000, 0.0L);
    printf("# spitzer mu = %.12Lf (N=%ld), %.12Lf (N=%ld)\n", mu, Nsp,
           mu_half, Nsp / 4);
    printf("# spitzer sanity: skip-free +1/-2 walk, E[H+] should be 1:"
           " %.8Lf\n", sk);

    /* ---- queries ---- */
    long cap = 4 * (long)(MQ * (XHI - XLO) / G + 10) + 2000;
    Query *qs = malloc(sizeof(Query) * cap);
    long nq = 0, id = 0;
    for (long m = 1; m <= MQ; m++) {
        long b0 = (long)ceil((m + XLO) / G), b1 = (long)floor((m + XHI) / G);
        for (long b = b0; b <= b1; b++) {
            double h = hgt(b, m);
            if (h < XLO || h > XHI || b > m) continue;
            qs[nq++] = (Query){b, m, h, 0, id};
            qs[nq++] = (Query){b + 1, m, hgt(b + 1, m), 1, id};
            id++;
        }
    }
    long JMAX = (long)((YCAP - 1.0) / G);
    for (long j = 1; j <= JMAX; j++) qs[nq++] = (Query){j, 0, hgt(j, 0), 2, j};
    /* harmonic test triples y, y-beta, y+1 at y = h(m,b) */
    long tm[] = {7, 37, 101, 523, 1001, 1499};
    long tid = 0;
    for (int t = 0; t < 6; t++) {
        long m = tm[t];
        for (long b = (long)ceil((m + 0.3) / G); hgt(b, m) < 4.0; b++) {
            qs[nq++] = (Query){b, m, hgt(b, m), 3, tid};
            qs[nq++] = (Query){b - 1, m - 1, hgt(b - 1, m - 1), 4, tid};
            qs[nq++] = (Query){b, m - 1, hgt(b, m - 1), 5, tid};
            tid++;
        }
    }
    qs[nq++] = (Query){0, -1, 1.0, 6, 0};       /* y = 1 : R(1) = 1/q */
    qsort(qs, nq, sizeof(Query), cmp_h);
    double *qh = malloc(sizeof(double) * nq);
    for (long i = 0; i < nq; i++) qh[i] = qs[i].h;

    /* Q at query lattice points: map by m.  Build index sorted by m. */
    double *qval = calloc(nq, sizeof(double));
    long *bym = malloc(sizeof(long) * nq);
    for (long i = 0; i < nq; i++) bym[i] = i;
    /* simple counting sort by m (m in -1..MQ) */
    long *cnt = calloc(MQ + 3, sizeof(long));
    for (long i = 0; i < nq; i++) cnt[qs[i].m + 1 + 1]++;
    for (long k = 1; k < MQ + 3; k++) cnt[k] += cnt[k - 1];
    long *pos = malloc(sizeof(long) * (MQ + 3));
    memcpy(pos, cnt, sizeof(long) * (MQ + 3));
    for (long i = 0; i < nq; i++) bym[pos[qs[i].m + 1]++] = i;

    /* bins */
    double *b0M = calloc(nq + 1, sizeof(double));   /* plain, m<=M  */
    double *b04 = calloc(nq + 1, sizeof(double));   /* plain, m<=M4 */
    double *beM = calloc(nq + 1, sizeof(double));   /* Q e^{-kapM h}, m<=M */
    double *be4 = calloc(nq + 1, sizeof(double));   /* Q e^{-kap4 h}, m<=M4 */

    long BMAX = (long)((M + YCAP + 12.0 * sqrt(BETA * M) + 20) / G) + 10;
    double *A = calloc(BMAX + 2, sizeof(double));
    double *Bv = calloc(BMAX + 2, sizeof(double));
    double *prev = A, *cur = Bv;
    prev[0] = 1.0; long plo = 0, phi = 0;
    /* m = 0 mass: height 0 -> bins */
    {
        double h = 0.0;
        long lo = 0, hi = nq;
        while (lo < hi) { long mid = (lo + hi) / 2; if (qh[mid] > h) hi = mid; else lo = mid + 1; }
        b0M[lo] += 1; b04[lo] += 1; beM[lo] += 1; be4[lo] += 1;
    }
    /* t * max_b Q(t,b) at selected t */
    printf("# t, t*max_b Q(t,b)  [pairs.md section 2: O(1/t) uniformly]\n");
    for (long m = 1; m <= M; m++) {
        long lo = (long)floor((double)m / G) + 1;
        while (hgt(lo, m) <= 0) lo++;
        while (lo > 0 && hgt(lo - 1, m) > 0) lo--;
        double hcap = YCAP + 12.0 * sqrt(BETA * (double)m) + 10.0;
        long hi = (long)floor((m + hcap) / G);
        if (hi > m) hi = m;
        double qmax = 0;
        for (long b = lo; b <= hi; b++) {
            double a1 = (b - 1 >= plo && b - 1 <= phi) ? prev[b - 1] : 0.0;
            double a0 = (b >= plo && b <= phi) ? prev[b] : 0.0;
            double v = P * a1 + Qp * a0;
            cur[b] = v;
            if (v > qmax) qmax = v;
        }
        plo = lo; phi = hi;
        /* bins for heights < YCAP */
        for (long b = lo; b <= hi; b++) {
            double h = hgt(b, m);
            if (h >= YCAP) break;
            double v = cur[b];
            if (v == 0.0) continue;
            long l = 0, r = nq;
            while (l < r) { long mid = (l + r) / 2; if (qh[mid] > h) r = mid; else l = mid + 1; }
            b0M[l] += v; beM[l] += v * exp(-kapM * h);
            if (m <= M4) { b04[l] += v; be4[l] += v * exp(-kap4 * h); }
        }
        if (m <= MQ) {
            for (long k = cnt[m + 1]; k < cnt[m + 2]; k++) {
                long i = bym[k];
                long b = qs[i].b;
                qval[i] = (b >= lo && b <= hi) ? cur[b] : 0.0;
            }
        }
        if (m == 1 || m == 2 || m == 5 || m == 10 || m == 30 || m == 100 ||
            m == 300 || m == 1000 || m == 3000 || m == 10000 ||
            m == 30000 || m == 100000 || m == 300000 || m == 1000000)
            printf("# tmax %ld %.6f\n", m, m * qmax);
        double *t = prev; prev = cur; cur = t;
    }
    /* prefix sums -> R at each query (R(y_k) = sum bins[0..k]) */
    printf("# M=%ld M4=%ld YCAP=%g kappaM=%.6e kappa4=%.6e c=%.12f\n",
           M, M4, YCAP, kapM, kap4, c);
    printf("# columns: kind id b m h Q(m,b) R_M R_M4 Rhat_M Rhat_M4\n");
    double s0M = 0, s04 = 0, seM = 0, se4 = 0;
    for (long i = 0; i < nq; i++) {
        s0M += b0M[i]; s04 += b04[i]; seM += beM[i]; se4 += be4[i];
        double y = qh[i];
        printf("%d %ld %ld %ld %.15f %.17e %.15f %.15f %.15f %.15f\n",
               qs[i].kind, qs[i].id, qs[i].b, qs[i].m, y, qval[i],
               s0M, s04, exp(kapM * y) * seM, exp(kap4 * y) * se4);
    }
    return 0;
}
