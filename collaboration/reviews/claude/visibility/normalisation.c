/* Independent numerical check that the limiting laws (20) and (31) of
   collision/visibility/manuscript.md have mass one, i.e.
     E_*[(inf_{i>=1} S_i)^+] = mu   (tilted letters 3*4^-e, S_i = sum log(3/2^e)),
     E_P[(inf_{i>=1} T_i)^+] = d    (original letters 2^-e, T_i = -S_i).
   Decomposition: inf_{i>=1} S_i = X - W with X the first increment and
   W = sup_{n>=0}(-S'_n) for an independent copy S'. So
     E_*[M^+] = (3/4) int_0^L P(W < w) dw            (only e = 1 gives X > 0),
     E_P[M^+] = sum_{e>=2} 2^-e int_0^{Y_e} P(W_- < w) dw,  Y_e = e log2 - log3.
   P(W < w) is computed by a survival DP on the letter sum, with a rigorous
   Lundberg bound (exponent 1 in both cases) for the truncated future, and
   the integrals are bracketed by monotone Riemann sums.
   Build: cc -O2 -o normalisation normalisation.c -lm                       */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static const double LOG2 = 0.69314718055994530942, LOG3 = 1.09861228866810969140;

/* Tilted case: P(W < w) bounds, W = sup_n (s_n log2 - n log3), s_n sum of n
   letters with P(e)=3*4^-e.  Survive iff s_n log2 - n log3 < w for all n. */
static void tilted(double w, int N, double *lo, double *hi) {
    int S = (int)((w + N * LOG3) / LOG2) + 3;
    double *f = calloc(S + 1, sizeof(double)), *g = calloc(S + 1, sizeof(double));
    f[0] = 1.0;                                   /* n = 0: -S_0 = 0 < w needs w > 0 */
    if (!(w > 0)) { *lo = *hi = 0; free(f); free(g); return; }
    for (int n = 1; n <= N; n++) {
        /* cap: largest s with s log2 - n log3 < w */
        int cap = (int)ceil((w + n * LOG3) / LOG2) - 1;
        if (cap > S) cap = S;
        double run = 0;                           /* g(s) = sum_{e>=1} f(s-e) 3 4^-e */
        for (int s = 0; s <= S; s++) {
            double prev = (s >= 1) ? f[s - 1] : 0;
            run = 0.75 * prev + 0.25 * run;
            g[s] = (s <= cap) ? run : 0;
        }
        double *t = f; f = g; g = t;
    }
    double surv = 0, tail = 0;
    for (int s = 0; s <= S; s++) if (f[s] > 0) {
        double slack = w + N * LOG3 - s * LOG2;
        surv += f[s]; tail += f[s] * exp(-slack);
    }
    *hi = surv; *lo = surv - tail;
    free(f); free(g);
}

/* Original case: W_- = sup_n (n log3 - s_n log2), letters P(e) = 2^-e.
   Survive iff s_n log2 > n log3 - w for all n. States with slack
   s log2 - n log3 + w >= GABS are absorbed (survive with prob >= 1 - e^-slack). */
static void original(double w, int N, double GABS, double *lo, double *hi) {
    if (!(w > 0)) { *lo = *hi = 0; return; }
    int S = 4 * N + 400;
    double *f = calloc(S + 1, sizeof(double)), *g = calloc(S + 1, sizeof(double));
    f[0] = 1.0;
    double abs_lo = 0, abs_hi = 0;
    for (int n = 1; n <= N; n++) {
        int low = (int)floor((n * LOG3 - w) / LOG2) + 1;      /* need s >= low */
        if (low < n) low = n;
        int top = (int)ceil((GABS + n * LOG3 - w) / LOG2);     /* s >= top absorbed */
        if (top > S) { fprintf(stderr, "S too small\n"); exit(1); }
        double run = 0;
        for (int s = 0; s <= top; s++) {
            double prev = (s >= 1) ? f[s - 1] : 0;
            run = 0.5 * prev + 0.5 * run;                      /* mass at exactly s */
            g[s] = (s >= low && s < top) ? run : 0;
        }
        /* mass landing at s >= top: sum_{s'} f(s') 2^{-(top-1-s')} for s' < top */
        double beyond = 0;
        for (int s = 0; s < top; s++) if (f[s] > 0) beyond += f[s] * ldexp(1.0, -(top - 1 - s));
        abs_hi += beyond;
        abs_lo += beyond * (1 - exp(-(top * LOG2 - n * LOG3 + w)));
        for (int s = top; s <= S; s++) g[s] = 0;
        double *t = f; f = g; g = t;
    }
    double surv = 0, slo = 0;
    for (int s = 0; s <= S; s++) if (f[s] > 0) {
        double slack = s * LOG2 - N * LOG3 + w;
        surv += f[s]; slo += f[s] * (1 - exp(-slack));
    }
    *hi = surv + abs_hi; *lo = slo + abs_lo;
    free(f); free(g);
}

int main(void) {
    const double L = log(1.5), mu = LOG3 - 4.0 / 3 * LOG2, d = log(4.0 / 3);
    /* ---- tilted: E_*[M^+] = (3/4) int_0^L P(W<w) dw ---- */
    int K = 4000, N = 700;
    double dw = L / K, lowsum = 0, upsum = 0, trap = 0, prevmid = 0;
    for (int j = 0; j <= K; j++) {
        double lo, hi; tilted(j * dw, N, &lo, &hi);
        if (j < K) lowsum += lo * dw;
        if (j > 0) upsum += hi * dw;
        double mid = 0.5 * (lo + hi);
        if (j > 0) trap += 0.5 * (mid + prevmid) * dw;
        prevmid = mid;
    }
    printf("tilted:   E_*[(inf S)^+] in [%.6f, %.6f], trapezoid %.7f ; mu = %.7f\n",
           0.75 * lowsum, 0.75 * upsum, 0.75 * trap, mu);
    int okA = 0.75 * lowsum <= mu && mu <= 0.75 * upsum;
    /* E_*[W] = int_0^inf P(W >= w) dw, with P(W >= w) <= e^-w beyond 40 */
    double EW_lo = 0, EW_hi = 0; double dz = 0.002; int KZ = (int)(40 / dz);
    double prev_lo = 0, prev_hi = 0;
    for (int j = 0; j <= KZ; j++) {
        double lo, hi; tilted(j * dz, N, &lo, &hi);
        /* 1 - P(W<w) is nonincreasing */
        if (j > 0) { EW_hi += (1 - prev_lo) * dz; EW_lo += (1 - hi) * dz; }
        prev_lo = lo; prev_hi = hi;
    }
    EW_hi += exp(-40.0);
    printf("tilted:   E_*[W] in [%.5f, %.5f]  (W = sup_n -S_n, the tight term in (13))\n", EW_lo, EW_hi);

    /* ---- original: E_P[M^+] = sum_{e>=2} 2^-e int_0^{Y_e} P(W_-<w) dw ---- */
    double WMAX = 40.0, h = 0.004; int KW = (int)(WMAX / h + 0.5);
    double *Glo = malloc((KW + 1) * sizeof(double)), *Ghi = malloc((KW + 1) * sizeof(double));
    for (int j = 0; j <= KW; j++) original(j * h, 900, 45.0, &Glo[j], &Ghi[j]);
    /* I(y) = int_0^y P(W_-<w) dw bracketed with monotone sums; for y > WMAX use 1 >= G >= Glo[KW] */
    double tot_lo = 0, tot_hi = 0;
    for (int e = 2; e <= 200; e++) {
        double Y = e * LOG2 - LOG3, ilo = 0, ihi = 0;
        int j = 0;
        while (j < KW && (j + 1) * h <= Y) { ilo += Glo[j] * h; ihi += Ghi[j + 1] * h; j++; }
        double rest = Y - j * h;            /* from w_j to Y */
        if (j < KW) { ilo += Glo[j] * rest; ihi += Ghi[j + 1 <= KW ? j + 1 : KW] * rest; }
        else        { ilo += Glo[KW] * rest; ihi += 1.0 * rest; }
        tot_lo += ldexp(ilo, -e); tot_hi += ldexp(ihi, -e);
    }
    printf("original: E_P[(inf T)^+] in [%.6f, %.6f] ; d = %.7f\n", tot_lo, tot_hi, d);
    int okB = tot_lo <= d && d <= tot_hi;
    printf("P(W_- < 0.5): [%.6f, %.6f]  P(W_- < 5): [%.6f, %.6f]\n",
           Glo[(int)(0.5 / h)], Ghi[(int)(0.5 / h)], Glo[(int)(5 / h)], Ghi[(int)(5 / h)]);
    printf(okA && okB ? "normalisation PASS\n" : "normalisation FAIL\n");
    return !(okA && okB);
}
