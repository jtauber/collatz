/* Independent double-precision scan of the per-count prefix sums
 *   Y_a(h) = sum over admissible 86-bit prefixes u of count a of e(h Z_u),
 *   Z_u = sum over ones of u at position i (count k before it) of
 *         (2^(i-517) mod 3^(k+1)) / 3^(k+1)   (mod 1),
 * for h = 1..65535, written from SuffixCertificate.md section 1.
 *
 * Angles: exact 128-bit fixed-point fractions from gen_data.py; the product
 * h*f is reduced mod 2^128 exactly (error < h 2^-128 turn), then the top 64
 * bits give a signed angle converted to double.
 *
 * Output per a: sum_h c_h |Y_a(h)| with c_h = 2/(3h)+2/65536 (the note's
 * coefficients before their 2^-80 rounding) and with 2/(pi h)+2/65536,
 * max_h |Y_a(h)| / P_a is printed by the postprocessor. Also |Y_a(h)| at
 * sample frequencies, and the aggregate sum_a (D_a/N)|Y_a(h)| maximum.
 *
 * Build: cc -O2 -o scan scan.c -lm    Run: ./scan > scan_out.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

#define L0 86
#define HMAX 65535

typedef unsigned __int128 u128;

static u128 f[L0][L0 + 1];
static int lower[L0 + 1];
static double weight[L0 + 1];

static const int samples[] = {1, 2, 3, 31, 32, 100, 8190, 12345, 29524,
                              40000, 59049, 63423, 65535};
#define NS (int)(sizeof samples / sizeof samples[0])

int main(void) {
    FILE *fp = fopen("angles.txt", "r");
    int i, k;
    unsigned long long hi, lo;
    while (fscanf(fp, "%d %d %llx %llx", &i, &k, &hi, &lo) == 4)
        f[i][k] = ((u128)hi << 64) | lo;
    fclose(fp);
    fp = fopen("lower.txt", "r");
    int j, c;
    while (fscanf(fp, "%d %d", &j, &c) == 2) lower[j] = c;
    fclose(fp);
    fp = fopen("weights.txt", "r");
    int a;
    double wv;
    while (fscanf(fp, "%d %lf", &a, &wv) == 2) weight[a] = wv;
    fclose(fp);

    static double sum3[L0 + 1], sumpi[L0 + 1], ymax[L0 + 1];
    static int hmax[L0 + 1];
    double aggmax = 0;
    int agg_h = 0;
    const double turn = 2 * M_PI / 18446744073709551616.0;

    for (int h = 1; h <= HMAX; h++) {
        double re[L0 + 2] = {0}, im[L0 + 2] = {0};
        char alive[L0 + 2] = {0};
        re[0] = 1;
        alive[0] = 1;
        for (i = 0; i < L0; i++) {
            double nre[L0 + 2] = {0}, nim[L0 + 2] = {0};
            char nal[L0 + 2] = {0};
            for (k = 0; k <= i; k++) {
                if (!alive[k]) continue;
                nre[k] += re[k];
                nim[k] += im[k];
                nal[k] = 1;
                u128 t = (u128)h * f[i][k];
                int64_t top = (int64_t)(uint64_t)(t >> 64);
                double ang = (double)top * turn;
                double cs = cos(ang), sn = sin(ang);
                nre[k + 1] += re[k] * cs - im[k] * sn;
                nim[k + 1] += re[k] * sn + im[k] * cs;
                nal[k + 1] = 1;
            }
            for (k = 0; k < lower[i + 1]; k++) {
                nre[k] = nim[k] = 0;
                nal[k] = 0;
            }
            for (k = 0; k <= i + 1; k++) {
                re[k] = nre[k];
                im[k] = nim[k];
                alive[k] = nal[k];
            }
        }
        double c3 = 2.0 / (3.0 * h) + 2.0 / 65536.0;
        double cp = 2.0 / (M_PI * h) + 2.0 / 65536.0;
        double agg = 0;
        for (a = 0; a <= L0; a++) {
            double y = hypot(re[a], im[a]);
            sum3[a] += c3 * y;
            sumpi[a] += cp * y;
            if (y > ymax[a]) { ymax[a] = y; hmax[a] = h; }
            agg += weight[a] * y;
        }
        if (agg > aggmax) { aggmax = agg; agg_h = h; }
        for (int q = 0; q < NS; q++)
            if (samples[q] == h)
                for (a = 0; a <= L0; a++)
                    printf("Y %d %d %.17g\n", h, a, hypot(re[a], im[a]));
    }
    for (a = 0; a <= L0; a++)
        printf("A %d %.17g %.17g %.17g %d\n", a, sum3[a], sumpi[a], ymax[a], hmax[a]);
    printf("AGG %.17g %d\n", aggmax, agg_h);
    return 0;
}
