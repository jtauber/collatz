/* Claude's brute-force check of onebit.md (copy ac7f9936b506836a...), sharing no code with
   check.py, mask.py or split.cpp.

   Ground truth from actual integers.  For a tied date n with k = c_n, every start
   x = 2^60 + r with 0 <= r < 2Q (Q = 2^(n+3)) is iterated with the exact shortcut map
   T(y) = y/2 or (3y+1)/2 in 128-bit arithmetic.  A start is eligible when it has not dropped
   below x at any step 1..n (tau > n) and exactly k of its first n steps are odd.  Its label is
   +1 if it drops below x within the next three steps and -1 otherwise; the four-step label is
   computed too and must agree.  Nothing about positivity, source residues or label tables is
   assumed: those are asserted afterwards against the integer results.

   From the per-start contributions, the two last-bit votes D_0, D_1 are formed for windows of
   wB consecutive starts at EVERY integer left endpoint 0 <= x < Q, for w = 1,3,5,7 (and w = 9
   on [0,7B) to test the period 8 in w).  Queries read from stdin compare particular endpoints
   with the transcript rows:
       win   w x D0 D1          votes at x must equal (D0,D1) and D0*D1 < 0
       block w len x D0 D1      every endpoint in [x-R, x+3+R], R=(len-4)/2, must win
       vote  w x                print the two votes at x
   Usage: bf_claude n < queries
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
static int n, k;
static long long B, Q;
static int8_t *lab;    /* label of start r: +1, -1, or 0 if not eligible */
static int8_t *bit;    /* last parity b_{n-1} of start r */
static int8_t *zrun;   /* for last bit 1: zeros immediately before the final one */
static int8_t *st8;    /* T^n(x) mod 8 for eligible starts */

static void die(const char *m){ fprintf(stderr, "FAIL: %s\n", m); exit(1); }

static int ceil_alpha(int j){          /* least a with 3^a >= 2^j, exact */
    u128 p = 1; int a = 0;
    u128 t = (u128)1 << j;
    while (p < t){ p *= 3; a++; }
    return a;
}

/* votes for width w at every endpoint 0<=x<Q (and further if span allows) */
static void votes(int w, long long count, int32_t *d0, int32_t *d1){
    long long len = (long long)w * B;
    int32_t a = 0, b = 0;
    for (long long r = 0; r < len; r++){ if (bit[r]) b += lab[r]; else a += lab[r]; }
    for (long long x = 0; x < count; x++){
        d0[x] = a; d1[x] = b;
        long long out = x, in = x + len;
        if (bit[out]) b -= lab[out]; else a -= lab[out];
        if (bit[in]) b += lab[in]; else a += lab[in];
    }
}

int main(int argc, char **argv){
    if (argc < 2) die("usage");
    n = atoi(argv[1]);
    k = ceil_alpha(n);
    u128 p3 = 1; for (int i = 0; i < k; i++) p3 *= 3;
    int tied = ((u128)1 << (n+1)) < p3 && 3*p3 < ((u128)1 << (n+3));
    if (!tied) die("not a tie");
    B = 1LL << n; Q = 8*B;
    long long span = 2*Q + 2*B;  /* room for w = 9 windows */
    lab = calloc(span, 1); bit = calloc(span, 1); zrun = calloc(span, 1); st8 = calloc(span, 1);
    if (!lab || !bit || !zrun || !st8) die("memory");
    int c[200]; for (int j = 0; j <= n+4; j++) c[j] = ceil_alpha(j);
    long long pop[2] = {0,0};
    const u128 base = (u128)1 << 60;
    for (long long r = 0; r < span; r++){
        u128 x = base + (u128)r, y = x;
        int A = 0, last = 0, dropped = 0, pos = 1;
        int word[200];
        for (int j = 1; j <= n; j++){
            int b = (int)(y & 1); word[j-1] = b; A += b; last = b;
            y = b ? (3*y + 1)/2 : y/2;
            if (y < x){ dropped = 1; break; }
            if (A < c[j]) pos = 0;
        }
        if (dropped){ continue; }
        /* survival above the cutoff must equal positivity of the parity word */
        if (!pos) die("survivor whose word is not positive");
        if (A != k) continue;
        /* forecast: drop within 3 (and within 4) further steps */
        u128 z = y; int d3 = 0, d4 = 0, mod8 = (int)(y & 7);
        for (int i = 1; i <= 4; i++){
            int b = (int)(z & 1); z = b ? (3*z + 1)/2 : z/2;
            if (z < x){ if (i <= 3) d3 = 1; d4 = 1; }
        }
        if (d3 != d4) die("three- and four-step horizons differ");
        /* label from the state mod 8: fewer than two odd steps among the next three */
        { int s = mod8, ones = 0; for (int i = 0; i < 3; i++){ int b = s & 1; ones += b; s = b ? (3*s+1)/2 : s/2; }
          if ((ones < 2) != d3) die("label is not a function of the state mod 8 as stated"); }
        lab[r] = d3 ? 1 : -1; bit[r] = (int8_t)last; st8[r] = (int8_t)mod8;
        if (last){ int zr = 0; for (int j = n-2; j >= 0 && word[j] == 0; j--) zr++; zrun[r] = (int8_t)zr; }
        if (r < B) pop[last]++;
    }
    /* history class: start r and r+B must have the same eligibility and last bit, state + 3^k */
    for (long long r = 0; r < span - B; r++)
        if ((lab[r] != 0) != (lab[r+B] != 0) || (lab[r] && bit[r] != bit[r+B])) die("B-periodicity of histories");
    { int g = (int)(p3 % 8);
      for (long long r = 0; r < span - B; r++)
        if (lab[r] && st8[r+B] != (st8[r] + g) % 8) die("adding B does not add 3^k to the state mod 8"); }
    /* eligible starts are 3 mod 4 (positive words begin 11) */
    for (long long r = 0; r < span; r++) if (lab[r] && (r & 3) != 3) die("eligible start not 3 mod 4");
    printf("n=%d k=%d B=2^%d populations per block: last0=%lld last1=%lld\n", n, k, n, pop[0], pop[1]);

    int32_t *d0[10], *d1[10];
    int ws[5] = {1,3,5,7,9};
    for (int t = 0; t < 5; t++){
        int w = ws[t]; long long cnt = (w == 9) ? 7*B : Q;
        d0[w] = malloc(sizeof(int32_t)*cnt); d1[w] = malloc(sizeof(int32_t)*cnt);
        votes(w, cnt, d0[w], d1[w]);
    }
    /* period 8 in w on [0,7B) */
    for (long long x = 0; x < 7*B; x++) if (d0[9][x] != d0[1][x] || d1[9][x] != d1[1][x]) die("w -> w+8");
    for (int t = 0; t < 4; t++){
        int w = ws[t];
        long long wins = 0, first = -1, zero_both = 0;
        long long dis_pos = 0, dis_neg = 0;   /* opposite adjusted signs at eps>0 and eps<0 */
        for (long long x = 0; x < Q; x++){
            int a = d0[w][x], b = d1[w][x];
            /* means and block constancy */
            if ((x & 3) != 0 && (a != d0[w][x-1] || b != d1[w][x-1])) die("votes not constant on 4-blocks");
            /* complement */
            long long y = (x + (long long)w*B) % Q;
            if (d0[8-w][y] != -a || d1[8-w][y] != -b) die("complement");
            if ((long long)a*b < 0){ wins++; if (first < 0) first = x; }
            if (a == 0 && b == 0) zero_both++;
            /* small positive eps: zero votes become negative; small negative eps: positive */
            int sa = a ? (a > 0 ? 1 : -1) : -1, sb = b ? (b > 0 ? 1 : -1) : -1;
            if (sa != sb) dis_pos++;
            sa = a ? (a > 0 ? 1 : -1) : 1; sb = b ? (b > 0 ? 1 : -1) : 1;
            if (sa != sb) dis_neg++;
        }
        long long s0 = 0, s1 = 0; for (long long x = 0; x < Q; x++){ s0 += d0[w][x]; s1 += d1[w][x]; }
        if (s0 || s1) die("votes do not have mean zero over a period");
        if (dis_pos < 8 || dis_neg < 8) die("fewer than eight perturbed wins");
        printf("w=%d winning endpoints per period %lld of %lld (first at %lld); "
               "perturbed wins eps>0 %lld, eps<0 %lld; both votes zero at %lld\n",
               w, wins, Q, first, dis_pos, dis_neg, zero_both);
        if (wins == 0) die("no win");
    }
    /* transport identity (1): D_0(x) = sum_{r=1}^{n-k} J_r(x - Delta_r), all x, w = 1, 3 */
    {
        long long inv3 = 1; /* 3^{-k} mod Q by brute search on the odd residues is slow; use Newton */
        uint64_t t = 3, invt = 1; for (int i = 0; i < 7; i++) invt *= 2 - t*invt;  /* 3^{-1} mod 2^64 */
        uint64_t ik = 1; for (int i = 0; i < k; i++) ik *= invt;
        inv3 = (long long)(ik & (uint64_t)(Q-1));
        int32_t *acc = malloc(sizeof(int32_t)*Q), *J = malloc(sizeof(int32_t)*Q);
        for (int wi = 0; wi < 2; wi++){
            int w = wi ? 3 : 1; long long len = (long long)w*B;
            memset(acc, 0, sizeof(int32_t)*Q);
            for (int r = 1; r <= n-k; r++){
                int32_t v = 0;
                for (long long q = 0; q < len; q++) if (bit[q] && zrun[q] >= r) v += lab[q];
                for (long long y = 0; y < Q; y++){
                    J[y] = v;
                    if (bit[y] && zrun[y] >= r) v -= lab[y];
                    if (bit[y+len] && zrun[y+len] >= r) v += lab[y+len];
                }
                u128 delta = ((u128)((1LL << (n-1)) - (1LL << (n-1-r))) * (u128)inv3) % (u128)Q;
                for (long long x = 0; x < Q; x++){
                    long long src = (x - (long long)delta) % Q; if (src < 0) src += Q;
                    acc[x] += J[src];
                }
            }
            for (long long x = 0; x < Q; x++) if (acc[x] != d0[w][x]) die("transport identity (1)");
            printf("identity (1) holds at all %lld endpoints for w=%d\n", Q, w);
        }
        free(acc); free(J);
    }
    /* queries */
    char kind[16]; int nq = 0;
    while (scanf("%15s", kind) == 1){
        if (!strcmp(kind, "win")){
            int w; long long x, a, b;
            if (scanf("%d %lld %lld %lld", &w, &x, &a, &b) != 4) die("query");
            long long xm = x % Q;
            if (d0[w][xm] != a || d1[w][xm] != b || a*b >= 0) die("transcript win row");
            printf("win row w=%d x=%lld: votes %lld %lld confirmed\n", w, x, a, b); nq++;
        } else if (!strcmp(kind, "vote")){
            int w; long long x;
            if (scanf("%d %lld", &w, &x) != 2) die("query");
            long long xm = x % Q;
            printf("vote w=%d x=%lld %d %d\n", w, x, d0[w][xm], d1[w][xm]); nq++;
        } else if (!strcmp(kind, "block")){
            int w; long long len, x, a, b;
            if (scanf("%d %lld %lld %lld %lld", &w, &len, &x, &a, &b) != 5) die("query");
            long long R = (len - 4)/2, xm = x % Q;
            if (d0[w][xm] != a || d1[w][xm] != b) die("block centre votes");
            long long run = 0;
            for (long long z = xm - R; z <= xm + 3 + R; z++){
                long long zz = ((z % Q) + Q) % Q;
                if ((long long)d0[w][zz]*d1[w][zz] >= 0) die("certified block contains a non-win");
                run++;
            }
            /* actual maximal run of wins containing the centre */
            long long lo = xm, hi = xm;
            while (hi - lo < Q && (long long)d0[w][((lo-1)%Q+Q)%Q]*d1[w][((lo-1)%Q+Q)%Q] < 0) lo--;
            while (hi - lo < Q && (long long)d0[w][(hi+1)%Q]*d1[w][(hi+1)%Q] < 0) hi++;
            printf("block w=%d centre %lld: all %lld certified endpoints win; actual run %lld\n",
                   w, x, run, hi - lo + 1); nq++;
        } else die("unknown query");
    }
    printf("queries answered: %d\nPASS n=%d\n", nq, n);
    return 0;
}
