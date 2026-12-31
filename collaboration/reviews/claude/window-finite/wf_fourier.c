/* Independent double-precision computation of the Fourier sums Y_a(h) of
   window-finite.md, Section 2.2, and of the error terms E_a of (2.4).

   Written from the draft's statements, not from its code.

   Build: cc -O2 -o wf_fourier wf_fourier.c -lm
   Run:   ./wf_fourier wf_table_main.txt 65535 > wf_fourier_main.txt
          ./wf_fourier wf_table_small.txt 64 0 dump > wf_fourier_small.txt
          ./wf_fourier wf_table_528.txt 4194303 16 > wf_fourier_528.txt
   The optional third argument s > 0 also forms the capped weights of
   window-sixteen.md: min(2/(3h), 2^(1-s) + 2^-48) + 2/(D+1).

   Column recursion: mass 1 at count 0; at position i a zero keeps (count,
   phase), a one from count j moves to j+1 and multiplies by e(frac(h F_ij)).
   After each date t, counts below lowr[t] are discarded.

   Floating-point allowance.  Per prefix word and per position the error
   in the stored sum grows by at most (angle quantisation pi*2^-52 in
   sincospi's argument, sincospi error, complex product and sum rounding)
   which is below 16 u with u = 2^-53.  After L <= 86 positions this is
   below 1400 u < 2^-42.5 per prefix word.  We add ETA = 2^-40 per word,
   per frequency, to every |Y_a(h)|/P_a before forming E_a.  This is an
   a priori allowance with a wide margin, not a formal certificate.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

extern void __sincospi(double, double *, double *);

typedef unsigned __int128 u128;

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    FILE *f = fopen(argv[1], "r");
    long Dmax = atol(argv[2]);
    int scap = argc > 3 ? atoi(argv[3]) : 0;
    int dump = argc > 4;
    int L, N;
    if (fscanf(f, "%d %d", &L, &N) != 2) return 2;
    int *lowr = calloc(L + 1, sizeof(int));
    for (int t = 1; t <= L; t++) if (fscanf(f, "%d", &lowr[t]) != 1) return 3;
    u128 *F = malloc(sizeof(u128) * (size_t)L * (L + 1) / 2 + 16);
    for (int i = 0, idx = 0; i < L; i++)
        for (int j = 0; j <= i; j++, idx++) {
            unsigned long long hi, lo;
            if (fscanf(f, "%llu %llu", &hi, &lo) != 2) return 4;
            F[idx] = ((u128)hi << 64) | lo;
        }
    double *P = calloc(L + 2, sizeof(double));
    char buf[256];
    for (int a = 0; a <= L; a++) { if (fscanf(f, "%255s", buf) != 1) return 5; P[a] = strtod(buf, NULL); }
    fclose(f);

    double *re = calloc(L + 2, sizeof(double)), *im = calloc(L + 2, sizeof(double));
    double *W3 = calloc(L + 2, sizeof(double)), *Wpi = calloc(L + 2, sizeof(double));
    double *amax = calloc(L + 2, sizeof(double));
    double sumc3 = 0, sumcpi = 0;
    const double ETA = ldexp(1.0, -40);
    const double invD1 = 1.0 / (double)(Dmax + 1);

    for (long h = 1; h <= Dmax; h++) {
        memset(re, 0, sizeof(double) * (L + 2));
        memset(im, 0, sizeof(double) * (L + 2));
        re[0] = 1.0;
        int lo = 0, hi = 0;              /* live counts lo..hi */
        for (int i = 0; i < L; i++) {
            const u128 *Fi = F + (size_t)i * (i + 1) / 2;
            /* process counts downwards so that row[k] is read before k is
               overwritten by the one-move from k-1 */
            for (int k = hi; k >= lo; k--) {
                double x = re[k], y = im[k];
                if (x == 0.0 && y == 0.0) continue;
                u128 t = (u128)h * Fi[k];               /* mod 2^128 */
                uint64_t top = (uint64_t)(t >> 64);
                double turn = (double)(top >> 11) * 0x1p-53; /* [0,1) */
                if (turn >= 0.5) turn -= 1.0;
                double s, c;
                __sincospi(2.0 * turn, &s, &c);
                re[k + 1] += x * c - y * s;
                im[k + 1] += x * s + y * c;
            }
            hi++;
            int t = i + 1;
            while (lo < lowr[t]) { re[lo] = 0; im[lo] = 0; lo++; }
        }
        double c3 = 2.0 / (3.0 * h) + 2.0 * invD1;
        double cpi = 2.0 / (M_PI * h) + 2.0 * invD1;
        if (scap > 0) {   /* capped indicator coefficient, window-sixteen.md */
            double cap = ldexp(1.0, 1 - scap) + ldexp(1.0, -48);
            double base = 2.0 / (3.0 * h);
            cpi = (base < cap ? base : cap) + 2.0 * invD1;  /* reuse column */
        }
        sumc3 += c3; sumcpi += cpi;
        for (int a = lo; a <= hi; a++) {
            if (P[a] == 0) continue;
            double amp = hypot(re[a], im[a]) / P[a];
            W3[a] += c3 * amp;
            Wpi[a] += cpi * amp;
            if (amp > amax[a]) amax[a] = amp;
            if (dump) printf("Y %ld %d %.17g %.17g\n", h, a, re[a], im[a]);
        }
    }
    /* E_a upper with the draft's coefficient 2/(3h)+2/(D+1), plus allowance */
    double corr = ldexp(1.0, -(N - L));
    printf("# L=%d N=%d D=%ld ETA=2^-40 sum c3=%.12f sum cpi=%.12f\n", L, N, Dmax, sumc3, sumcpi);
    printf("# a P_a E3_upper %s max_h|Y|/P\n", scap ? "Ecap_upper" : "Epi_upper");
    for (int a = 0; a <= L; a++) {
        if (P[a] == 0) continue;
        /* recursive summation of Dmax nonnegative terms: relative error
           below Dmax * 2^-52 (worst case), added in full */
        double sumfac = 1.0 + (double)Dmax * 0x1p-52;
        double E3 = corr + invD1 + W3[a] * sumfac + ETA * sumc3;
        double Epi = corr + invD1 + Wpi[a] * sumfac + ETA * sumcpi;
        printf("E %d %.6e %.15e %.15e %.6e\n", a, P[a], E3, Epi, amax[a]);
    }
    return 0;
}
