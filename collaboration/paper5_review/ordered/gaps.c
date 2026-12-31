/* Claude's independent check of ordered.md section 4 (part C), 31 Dec 2026.
 *
 * For each N = 2, 4, ..., 64: build the greedy block sequence of section 4, then
 * push ACTUAL gap sets through it, using the allowed words of each type found by
 * walking every residue (suffix ratios computed from the walked bits).
 *   - three up blocks from gap 9 must reach every gap in [-16, 16];
 *   - after each extra block, R = the largest radius with [-R, R] contained in the
 *     outputs from inputs in [-R_prev, R_prev]; compare with the note's recursion
 *     K -> lambda K + delta (interval growth), and require R >= floor(K);
 *   - at the end R >= 4N, so every 8z with |z| <= N/2 is reachable and (2) follows.
 * cc -O2 -o gaps gaps.c -lm && ./gaps
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int s, f, cap, D, P;
    double lambda, delta;
    int *state, *allowed, *list, nlist;
} Type;

static void build(Type *t, int s, int f, int cap, double delta) {
    t->s = s; t->f = f; t->cap = cap; t->D = 1 << s; t->delta = delta;
    t->P = 1; for (int i = 0; i < f; i++) t->P *= 3;
    t->lambda = (double)t->P / t->D;
    t->state = malloc(sizeof(int) * t->D);
    t->allowed = calloc(t->D, sizeof(int));
    t->list = malloc(sizeof(int) * t->D);
    t->nlist = 0;
    for (int x = 0; x < t->D; x++) {
        long long y = x; int bits[32], a = 0;
        for (int i = 0; i < s; i++) { bits[i] = (int)(y & 1); if (y & 1) { y = 3 * y + 1; a++; } y >>= 1; }
        t->state[x] = (int)y;
        if (a != f) continue;
        /* every suffix bits[j..s-1]: 3^ones <= cap * 2^(s-j) */
        int ok = 1; long long p3 = 1;
        for (int j = s - 1; j >= 0 && ok; j--) {
            if (bits[j]) p3 *= 3;
            if (p3 > (long long)cap << (s - j)) ok = 0;
        }
        if (ok) { t->allowed[x] = 1; t->list[t->nlist++] = x; }
    }
}

/* outputs reachable in one block from gap g, marked into out[] (offset by OFF) */
#define OFF 100000
static void step(const Type *t, int g, char *out) {
    for (int i = 0; i < t->nlist; i++) {
        int x = t->list[i];
        long long yy = (long long)x + g;
        long long ry = ((yy % t->D) + t->D) % t->D;
        long long lift = (yy - ry) / t->D;
        if (!t->allowed[ry]) continue;
        long long o = t->state[ry] + (long long)t->P * lift - t->state[x];
        if (o > -OFF && o < OFF) out[o + OFF] = 1;
    }
}

int main(void) {
    Type up, down;
    build(&up, 19, 12, 5, 3.0);
    build(&down, 16, 10, 4, 1.5);
    printf("allowed words: up %d, down %d\n", up.nlist, down.nlist);
    int fails = 0;
    char *cur = calloc(2 * OFF, 1), *nxt = calloc(2 * OFF, 1);

    /* seed: three up blocks from 9, full sets */
    cur[9 + OFF] = 1;
    for (int b = 0; b < 3; b++) {
        memset(nxt, 0, 2 * OFF);
        for (int g = -OFF + 1; g < OFF; g++) if (cur[g + OFF]) step(&up, g, nxt);
        char *tmp = cur; cur = nxt; nxt = tmp;
        int lo = OFF, hi = -OFF, cnt = 0;
        for (int g = -OFF + 1; g < OFF; g++) if (cur[g + OFF]) { cnt++; if (g < lo) lo = g; if (g > hi) hi = g; }
        printf("seed %d: size %d, min %d, max %d\n", b + 1, cnt, lo, hi);
    }
    for (int g = -16; g <= 16; g++) if (!cur[g + OFF]) { printf("FAIL seed misses %d\n", g); fails++; }

    for (int e = 1; e <= 6; e++) {
        int N = 1 << e, T0 = (8 * N + 4) / 5;
        double logp = 3 * log(up.lambda);
        int L = 57 + 3, r = 36, downs = 0;
        int R = 16; double K = 16.0, worst = 1e9;
        for (int t = 0; t < T0; t++) {
            Type *ty = (logp + log(down.lambda) >= 0) ? &down : &up;
            if (fabs(logp + log(down.lambda)) < 1e-9) { printf("FAIL near tie N=%d\n", N); fails++; }
            if (ty == &down) downs++;
            if (t == 0 && ty != &up) { printf("FAIL first extra block not up N=%d\n", N); fails++; }
            logp += log(ty->lambda); L += ty->s; r += ty->f;
            memset(nxt, 0, 2 * OFF);
            for (int g = -R; g <= R; g++) step(ty, g, nxt);
            int R2 = 0;
            while (nxt[R2 + 1 + OFF] && nxt[-(R2 + 1) + OFF]) R2++;
            if (!nxt[OFF]) R2 = -1;
            K = ty->lambda * K + ty->delta;
            if (R2 < (int)floor(K)) { printf("FAIL N=%d block %d: R=%d < floor(K)=%d\n", N, t, R2, (int)floor(K)); fails++; }
            if (R2 - K < worst) worst = R2 - K;
            R = R2;
        }
        printf("N=%2d: T0=%3d down=%2d L=%5d r=%5d  actual radius %5d, note's bound K=%8.2f (min slack %.2f), need 4N=%d  %s\n",
               N, T0, downs, L, r, R, K, worst, 4 * N, R >= 4 * N ? "ok" : "FAIL");
        if (R < 4 * N) fails++;
    }
    printf(fails ? "%d FAILURES\n" : "PART C PASSED\n", fails);
    return fails != 0;
}
