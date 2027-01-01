/* Empirical early-exit fractions for synchronised.md sections 7-9 (Claude review, 1 Jan 2027).
 *
 * For a cap Y = 2^E, populations:
 *   P4: odd x = 5 mod 32 in (Y/2, Y]     -> limit of P(finite exit) should be 1 - b4 + b4*d_inf
 *   P6: odd x = 21 mod 128 in (Y/2, Y]   -> 1 - b6 + b6*d_inf
 *   J : indices j with z = 53 + 54 j in [Y/250, Y/160], start 8037 + 8192 j (the second start
 *       7957 + 8192 j is checked to give the same label) -> 1 - b0 + b0*d_inf   (equation (10))
 * Every x <= Y < 2^71 is known to reach 1, so any exit here precedes the minimum (d_inf terms are
 * invisible at these caps). Follow the odd map until the first odd value > Y, or until 1.
 * Full enumeration if the population is at most N, otherwise N uniform samples (splitmix64).
 * Usage: early_exits E N seed
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

static uint64_t sm_state;
static uint64_t splitmix(void) {
    uint64_t z = (sm_state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

/* returns k (odd steps) for an exit, or -1 if the orbit reaches 1 first; *s gets total valuation */
static int follow(uint64_t x, uint64_t Y, uint64_t *yout, int *sout) {
    int k = 0, s = 0;
    while (x <= Y) {
        if (x == 1) return -1;
        uint64_t w = 3 * x + 1;
        int v = __builtin_ctzll(w);
        x = w >> v;
        k++; s += v;
    }
    *yout = x; *sout = s;
    return k;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: E N seed\n"); return 1; }
    int E = atoi(argv[1]);
    uint64_t N = strtoull(argv[2], 0, 10);
    sm_state = strtoull(argv[3], 0, 10);
    uint64_t Y = 1ULL << E;
    double L = (double)E;
    const char *names[3] = {"P4", "P6", "J "};
    for (int pop = 0; pop < 3; pop++) {
        uint64_t first, step, count;
        if (pop == 0) { step = 32; first = Y / 2 + 1; while (first % 32 != 5) first++; }
        else if (pop == 1) { step = 128; first = Y / 2 + 1; while (first % 128 != 21) first++; }
        else { step = 1; first = 0; }
        uint64_t jlo = 0, jhi = 0;
        if (pop < 2) {
            count = (Y - first) / step + 1;
        } else {
            /* z = 53 + 54 j in [Y/250, Y/160] (real endpoints) */
            jlo = (Y / 250 > 53) ? (Y / 250 - 53) / 54 : 0;
            while (jlo > 0 && 250 * (53 + 54 * (jlo - 1)) >= Y) jlo--;
            while (250 * (53 + 54 * jlo) < Y) jlo++;
            jhi = (Y / 160 - 53) / 54 + 1;
            while (160 * (53 + 54 * jhi) > Y) jhi--;
            count = jhi - jlo + 1;
        }
        int full = (count <= N);
        uint64_t trials = full ? count : N;
        uint64_t exits = 0, late4L = 0, lateL10 = 0, mismatch = 0;
        int kmax = 0;
        uint64_t khist[8] = {0};
        for (uint64_t i = 0; i < trials; i++) {
            uint64_t idx = full ? i : splitmix() % count;
            uint64_t x, y; int s, k;
            if (pop < 2) x = first + step * idx;
            else x = 8037 + 8192 * (jlo + idx);
            k = follow(x, Y, &y, &s);
            if (pop == 2) {
                uint64_t x2 = 7957 + 8192 * (jlo + idx), y2; int s2, k2;
                k2 = follow(x2, Y, &y2, &s2);
                if (k2 != k || (k >= 0 && (y2 != y || s2 != s))) mismatch++;
            }
            if (k >= 0) {
                exits++;
                if (k > kmax) kmax = k;
                if (k >= 4 * L) late4L++;
                if (k >= L / 10) lateL10++;
                int b = k < 7 ? k : 7; khist[b]++;
            }
        }
        double f = (double)exits / trials;
        double se = sqrt(f * (1 - f) / trials);
        printf("E=%2d %s %s %10llu of %12llu: exit fraction %.6f (se %.6f) max k %3d, k>=4L %llu, k>=L/10 %llu",
               E, names[pop], full ? "full  " : "sample", (unsigned long long)trials, (unsigned long long)count,
               f, full ? 0.0 : se, kmax, (unsigned long long)late4L, (unsigned long long)lateL10);
        if (pop == 2) printf(", label mismatches %llu", (unsigned long long)mismatch);
        printf("\n");
    }
    return 0;
}
