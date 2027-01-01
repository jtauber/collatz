/* Exact coincidence rates for synchronised.md (Claude review, 1 Jan 2027).
 * Full enumeration of I_4 (x = 5 mod 32) and I_6 (x = 21 mod 128) in (Y/2, Y], Y = 2^E.
 * Each start follows the odd map to its first odd value above Y (or to 1, which every x <= Y
 * reaches). Reports, with |I_4| |I_6| as denominator:
 *   C_Y   = P(independent samples share the finite exit y)            -> b4 b6 sum d_D^2, (9)
 *   Q_0   = P(share the whole label (y, k, s))                          (1) at b = 0
 *   Q_L10 = same with k >= L/10;  Q_4L = same with k >= 4L             (1) at b = 4 is Q*_Y
 *   max_y P_v(y): the largest single-endpoint mass (section 9 early-exit bound O(Y^-c))
 * Usage: same_exit E      (Y = 2^E)
 *        same_exit -Y N   (Y = N, any integer; prints raw pair counts for comparison with
 *                          the label table in verify_exits.txt)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef struct { uint64_t y; int32_t k, s; } lab;

static int cmp(const void *a, const void *b) {
    const lab *p = a, *q = b;
    if (p->y != q->y) return p->y < q->y ? -1 : 1;
    if (p->k != q->k) return p->k - q->k;
    return p->s - q->s;
}

static size_t collect(uint64_t Y, uint64_t r, uint64_t m, lab **out, uint64_t *pop) {
    uint64_t first = Y / 2 + 1;
    while (first % m != r) first++;
    uint64_t cnt = (Y - first) / m + 1;
    *pop = cnt;
    lab *a = malloc(sizeof(lab) * (cnt / 4 + 16));
    size_t n = 0, cap = cnt / 4 + 16;
    for (uint64_t x0 = first; x0 <= Y; x0 += m) {
        uint64_t x = x0; int k = 0, s = 0;
        while (x <= Y && x != 1) {
            uint64_t w = 3 * x + 1; int v = __builtin_ctzll(w);
            x = w >> v; k++; s += v;
        }
        if (x > Y) {
            if (n == cap) { cap *= 2; a = realloc(a, sizeof(lab) * cap); }
            a[n].y = x; a[n].k = k; a[n].s = s; n++;
        }
    }
    qsort(a, n, sizeof(lab), cmp);
    *out = a;
    return n;
}

int main(int argc, char **argv) {
    int E; uint64_t Y; double L; int raw = 0;
    if (argv[1][0] == '-' && argv[1][1] == 'Y') {
        Y = strtoull(argv[2], 0, 10); raw = 1; E = 0;
        L = log2((double)Y);
    } else { E = atoi(argv[1]); Y = 1ULL << E; L = E; }
    lab *a, *b; uint64_t na, nb;
    size_t ea = collect(Y, 5, 32, &a, &na), eb = collect(Y, 21, 128, &b, &nb);
    /* merge by y, then by full label */
    long double cy = 0, q0 = 0, q10 = 0, q4 = 0;
    uint64_t maxa = 0, maxb = 0;
    size_t i = 0, j = 0;
    /* per-endpoint maxima */
    for (size_t p = 0; p < ea;) { size_t r = p; while (r < ea && a[r].y == a[p].y) r++; if (r - p > maxa) maxa = r - p; p = r; }
    for (size_t p = 0; p < eb;) { size_t r = p; while (r < eb && b[r].y == b[p].y) r++; if (r - p > maxb) maxb = r - p; p = r; }
    while (i < ea && j < eb) {
        if (a[i].y < b[j].y) { i++; continue; }
        if (a[i].y > b[j].y) { j++; continue; }
        uint64_t y = a[i].y;
        size_t i2 = i, j2 = j;
        while (i2 < ea && a[i2].y == y) i2++;
        while (j2 < eb && b[j2].y == y) j2++;
        cy += (long double)(i2 - i) * (j2 - j);
        /* labels within this endpoint */
        for (size_t p = i; p < i2; p++)
            for (size_t q = j; q < j2; q++)
                if (a[p].k == b[q].k && a[p].s == b[q].s) {
                    q0 += 1;
                    if (a[p].k >= L / 10) q10 += 1;
                    if (a[p].k >= 4 * L) q4 += 1;
                }
        i = i2; j = j2;
    }
    long double den = (long double)na * nb;
    if (raw) {
        printf("Y=%8llu population4 %7llu population6 %6llu exit_only %10.0Lf both_clocks %8.0Lf late_clocks %4.0Lf\n",
               (unsigned long long)Y, (unsigned long long)na, (unsigned long long)nb, cy, q0, q4);
        free(a); free(b);
        return 0;
    }
    printf("E=%2d |I4|=%10llu |I6|=%9llu exits %9zu %8zu  C_Y=%.3Le  Q0=%.3Le  Q_L/10=%.3Le  Q*_4L=%.3Le  "
           "max_y P4=%.2Le max_y P6=%.2Le\n",
           E, (unsigned long long)na, (unsigned long long)nb, ea, eb,
           cy / den, q0 / den, q10 / den, q4 / den,
           (long double)maxa / na, (long double)maxb / nb);
    free(a); free(b);
    return 0;
}
