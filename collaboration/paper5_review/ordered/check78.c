/* check78.c: Claude's independent check of ordered.md §§7-8 (frozen copy of 31 Dec, 04:32).

   Shares no code with Astra's scripts. Words come from residues by walking the map directly,
   and a pair of blocks is joined by looking up the residue of the upper input, so the gap
   equation (3) is never used to find pairs (only checked afterwards).

   Build: cc -O2 -std=c11 -o check78 check78.c
   Modes:
     check78 covers                word counts, correction bounds, brute-force difference covers
     check78 bfs SCHED K [DUMP]    forward reachable gaps from 9 through the blocks in SCHED
                                   (U = 19/12 cap 5, D = 16/10 cap 4, F = 18/12 cap 16 and
                                   correction <= 16*3^12); prints the radius after each block,
                                   checks [-K,K] at the end, optionally dumps one predecessor
                                   (level, gap, previous gap, lower residue) per reachable gap
     check78 envelope SMAX         §7.1: exhaustive admissible words of length <= SMAX
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

typedef long long ll;

typedef struct {
    int s, f, n;
    ll D, P, cap, vmax_seen;
    ll *y, *v;
    int *byres;
} Block;

static ll ipow(ll b, int e) { ll r = 1; while (e-- > 0) r *= b; return r; }

static void fail(const char *m) { printf("FAIL: %s\n", m); exit(1); }

/* All residues y mod 2^s whose length-s word has weight f, every suffix slope <= cap,
   and correction 2^s T^s(y) - 3^f y <= vlimit. */
static void build(Block *B, int s, int f, ll cap, ll vlimit) {
    B->s = s; B->f = f; B->cap = cap; B->D = 1LL << s; B->P = ipow(3, f); B->n = 0;
    B->vmax_seen = -1;
    B->y = malloc(sizeof(ll) * B->D); B->v = malloc(sizeof(ll) * B->D);
    B->byres = malloc(sizeof(int) * B->D);
    for (ll y = 0; y < B->D; y++) {
        int bits[64], w = 0; ll x = y;
        B->byres[y] = -1;
        for (int i = 0; i < s; i++) {
            bits[i] = (int)(x & 1);
            if (bits[i]) { x = (3 * x + 1) / 2; w++; } else x /= 2;
        }
        if (w != f) continue;
        int ok = 1, wt = 0;
        for (int i = s - 1; i >= 0 && ok; i--) {      /* suffix bits[i..s-1] */
            wt += bits[i];
            if (ipow(3, wt) > cap * (1LL << (s - i))) ok = 0;
        }
        if (!ok) continue;
        ll v = B->D * x - B->P * y;
        if (v < 0) fail("negative correction");
        if (v > vlimit) continue;
        if (v > B->vmax_seen) B->vmax_seen = v;
        B->byres[y] = B->n; B->y[B->n] = y; B->v[B->n] = v; B->n++;
    }
}

static void get(Block *B, char c) {
    static Block U, Dn, F; static int made = 0;
    if (!made) {
        build(&U, 19, 12, 5, LLONG_MAX);
        build(&Dn, 16, 10, 4, LLONG_MAX);
        build(&F, 18, 12, 16, 16 * ipow(3, 12));
        made = 1;
    }
    *B = c == 'U' ? U : c == 'D' ? Dn : F;
}

/* Every residue mod P occurs as v_j - v_i with v_j - v_i >= lo. Brute force over all pairs. */
static void cover(Block *B, ll lo, const char *name) {
    char *seen = calloc((size_t)B->P, 1); ll count = 0, pairs = 0;
    for (int j = 0; j < B->n && count < B->P; j++)
        for (int i = 0; i < B->n; i++) {
            ll d = B->v[j] - B->v[i];
            if (d < lo) continue;
            pairs++;
            ll r = ((d % B->P) + B->P) % B->P;
            if (!seen[r]) { seen[r] = 1; count++; }
        }
    printf("%s: %d words, max correction %lld (= %.4f D, %.4f P); residues mod 3^%d with difference >= %lld: %lld of %lld\n",
           name, B->n, B->vmax_seen, (double)B->vmax_seen / B->D, (double)B->vmax_seen / B->P,
           B->f, lo, count, B->P);
    if (count != B->P) fail("cover");
    free(seen);
}

static int covers(void) {
    Block U, Dn, F; get(&U, 'U'); get(&Dn, 'D'); get(&F, 'F');
    if (U.n != 34849 || Dn.n != 5670 || F.n != 17255) fail("word counts");
    if (U.vmax_seen > 13 * U.D || Dn.vmax_seen > 13 * Dn.D) fail("corrections above 13D");
    cover(&U, 3 * U.D, "up 19/12 cap 5");
    cover(&Dn, 3 * Dn.D / 2, "down 16/10 cap 4");
    cover(&F, -8 * F.D, "fast 18/12 cap 16, v <= 16P");
    printf("PASS covers\n");
    return 0;
}

static int bfs(const char *sched, ll K, const char *dump) {
    ll *cur = malloc(sizeof(ll)); ll ncur = 1; cur[0] = 9; ll G = 9;
    FILE *out = dump ? fopen(dump, "w") : NULL;
    for (int lev = 0; sched[lev]; lev++) {
        Block B; get(&B, sched[lev]);
        ll G2 = (B.P * G + B.vmax_seen) / B.D + 2;
        ll width = 2 * G2 + 1;
        char *mark = calloc((size_t)width, 1);
        ll *pa = out ? malloc(sizeof(ll) * width) : NULL, *py = out ? malloc(sizeof(ll) * width) : NULL;
        for (ll c = 0; c < ncur; c++) {
            ll a = cur[c];
            for (int i = 0; i < B.n; i++) {
                ll yu = ((B.y[i] + a) % B.D + B.D) % B.D;   /* residue of the upper input */
                int j = B.byres[yu];
                if (j < 0) continue;
                ll num = B.P * a + B.v[j] - B.v[i];
                if (num % B.D) fail("gap not integral");
                ll b = num / B.D;
                if (b < -G2 || b > G2) fail("gap bound");
                if (!mark[b + G2]) { mark[b + G2] = 1; if (out) { pa[b + G2] = a; py[b + G2] = B.y[i]; } }
            }
        }
        free(cur); ncur = 0; cur = malloc(sizeof(ll) * width); ll lo = LLONG_MAX, hi = LLONG_MIN;
        for (ll b = -G2; b <= G2; b++) if (mark[b + G2]) {
            cur[ncur++] = b; if (b < lo) lo = b; if (b > hi) hi = b;
            if (out) fprintf(out, "%d %lld %lld %lld\n", lev, b, pa[b + G2], py[b + G2]);
        }
        ll R = 0; if (mark[G2]) while (R + 1 <= G2 && mark[G2 + R + 1] && mark[G2 - R - 1]) R++;
        else R = -1;
        printf("block %d %c: %lld gaps in [%lld, %lld], radius %lld\n", lev + 1, sched[lev], ncur, lo, hi, R);
        G = (-lo > hi ? -lo : hi);
        free(mark); if (out) { free(pa); free(py); }
        if (!sched[lev + 1]) {
            if (R < K) fail("final radius below target");
            printf("PASS radius %lld >= %lld\n", R, K);
        }
    }
    if (out) fclose(out);
    return 0;
}

/* §7.1: for each length s, the largest correction of a word with every suffix slope <= 1 equals
   sum_{q=1}^{floor(alpha s)} 3^(q-1) 2^(s - ceil(q log2 3)); also the largest final gap |z|
   over admissible equal-weight pairs at input gaps 1..12. */
static int envelope(int smax) {
    for (int s = 1; s <= smax; s++) {
        ll D = 1LL << s, best = -1;
        int *wt = malloc(sizeof(int) * D); ll *cv = malloc(sizeof(ll) * D); char *adm = calloc(D, 1);
        for (ll y = 0; y < D; y++) {
            int bits[64], w = 0; ll x = y;
            for (int i = 0; i < s; i++) { bits[i] = (int)(x & 1); if (bits[i]) { x = (3 * x + 1) / 2; w++; } else x /= 2; }
            int ok = 1, t = 0;
            for (int i = s - 1; i >= 0 && ok; i--) { t += bits[i]; if (ipow(3, t) > (1LL << (s - i))) ok = 0; }
            wt[y] = w; cv[y] = D * x - ipow(3, w) * y; adm[y] = (char)ok;
            if (ok && cv[y] > best) best = cv[y];
        }
        int K = 0; while (ipow(3, K + 1) <= D) K++;          /* floor(alpha s) */
        ll formula = 0;
        for (int q = 1; q <= K; q++) { int l = 0; while ((1LL << l) < ipow(3, q)) l++; formula += ipow(3, q - 1) * (1LL << (s - l)); }
        if (best != formula) { printf("s=%d best %lld formula %lld\n", s, best, formula); fail("envelope"); }
        ll zmax = 0; int gat = 0;
        for (int g = 1; g <= 12; g++)
            for (ll y = 0; y < D; y++) {
                ll y2 = (y + g) % D;
                if (!adm[y] || !adm[y2] || wt[y] != wt[y2]) continue;
                ll num = ipow(3, wt[y]) * g + cv[y2] - cv[y];
                if (num % D) fail("pair gap");
                ll z = num / D; if (z < 0) z = -z;
                if (z > zmax) { zmax = z; gat = g; }
            }
        printf("s=%2d max correction/2^s %.5f = formula; s/(6 ln 3) %.5f; max |z| over input gaps 1..12: %lld (at g=%d)\n",
               s, (double)best / D, s / (6 * 1.0986122886681098), zmax, gat);
        free(wt); free(cv); free(adm);
    }
    printf("PASS envelope\n");
    return 0;
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "covers")) return covers();
    if (argc >= 4 && !strcmp(argv[1], "bfs")) return bfs(argv[2], atoll(argv[3]), argc >= 5 ? argv[4] : NULL);
    if (argc >= 3 && !strcmp(argv[1], "envelope")) return envelope(atoi(argv[2]));
    fprintf(stderr, "usage: check78 covers | bfs SCHED K [DUMP] | envelope SMAX\n");
    return 2;
}
