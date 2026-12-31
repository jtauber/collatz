/* Claude's independent computation of E_n = Haar mean of M_n^2, where M_n(y) is the largest gain
   3^k/2^s of an inverse word of at most n letters admissible at the 3-adic endpoint y.
   M_n depends only on y mod 3^n and satisfies
       M_0 = 1,  M_j(y) = max(1, max over letters l with 2^l y = 1 mod 3 of (3/2^l) M_{j-1}((2^l y - 1)/3)).
   For each depth the program prints the histogram of the exponent pairs (k, s) of M_j over all
   3^j residues, so the mean of M_j^2 = 9^k/4^s can be summed exactly afterwards (moments.py).
   Shares no code with Gemini's audit_ancestor_d18.c or Astra's scripts. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 16;
    const double L3 = log2(3.0);
    uint64_t size = 1;               /* 3^j */
    uint8_t *pk = calloc(1, 1), *ps = calloc(1, 1);   /* depth 0: one residue, k = s = 0 */
    for (int j = 1; j <= N; j++) {
        uint64_t prev = size; size *= 3;
        uint8_t *ck = malloc(size), *cs = malloc(size);
        if (!ck || !cs) { fprintf(stderr, "out of memory at depth %d\n", j); return 1; }
        /* largest useful letter: 3/2^l * (3/2)^(j-1) must exceed 1 */
        int lmax = (int)ceil(log2(3.0) + (j - 1) * log2(1.5)) + 1;
        uint64_t pw[64]; pw[0] = 1 % size;
        for (int l = 1; l <= lmax; l++) pw[l] = (pw[l - 1] * 2) % size;
        static uint64_t hist[64][256];
        for (int a = 0; a < 64; a++) for (int b = 0; b < 256; b++) hist[a][b] = 0;
        for (uint64_t y = 0; y < size; y++) {
            int bk = 0, bs = 0; double best = 0.0;   /* empty word: gain 1, log2 gain 0 */
            int r = (int)(y % 3);
            if (r != 0) {
                for (int l = (r == 2 ? 1 : 2); l <= lmax; l += 2) {
                    uint64_t t = (pw[l] * y) % size;          /* 2^l y mod 3^j, = 1 mod 3 */
                    uint64_t yp = ((t + size - 1) % size) / 3; /* (2^l y - 1)/3 mod 3^(j-1) */
                    int k2 = pk[yp] + 1, s2 = ps[yp] + l;
                    double v = k2 * L3 - s2;
                    if (v > best) { best = v; bk = k2; bs = s2; }
                }
            }
            ck[y] = (uint8_t)bk; cs[y] = (uint8_t)bs;
            hist[bk][bs]++;
        }
        (void)prev;
        free(pk); free(ps); pk = ck; ps = cs;
        printf("depth %d\n", j);
        for (int a = 0; a < 64; a++) for (int b = 0; b < 256; b++)
            if (hist[a][b]) printf("%d %d %llu\n", a, b, (unsigned long long)hist[a][b]);
        fflush(stdout);
    }
    return 0;
}
