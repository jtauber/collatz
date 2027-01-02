/* Replay the three NineRise.Split.Tests specialisations. This is a separate
   numerical cross-check, not an input trusted by the Lean kernel.
   Arguments 3, 5, 6 select test7, test53, test62. Argument 0 replays
   the larger seven-rise table from ClaudeRiseCheck for comparison. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
#include <time.h>

typedef unsigned __int128 wide;
typedef uint64_t word;
enum { MAX_HITS = 10000 };
static int B, cut, m, bucket_bits, drop, seven, pairs;
static word limit;
static wide vpow[73], mask;
static word *table, hits[MAX_HITS], direct_hits[MAX_HITS], join_hits[MAX_HITS];
static uint32_t *offsets;
static size_t size, cap, nh, called, joined, lefts, hit_direct;

static void check(int ok) {
    if (!ok) {
        fputs("invalid range or allocation failure\n", stderr);
        exit(1);
    }
}

static int trailing(wide x) {
    check(x != 0);
    return (word)x ? __builtin_ctzll((word)x) :
        64 + __builtin_ctzll((word)(x >> 64));
}

/* Through rise seven bail out as soon as the partial count exceeds 59.
   With this cap the eighth start is below 2^78. Even 78 odd steps
   from there fit in 128 bits. The ninth rise only needs its length. */
static int qualifies(word x) {
    if ((!seven && x < 1024) || !(x & 1)) return 0;
    int s = 0;
    wide y = x;
    for (int i = 1; i <= 8; ++i) {
        if (i == 8) check(y < ((wide)1 << 78));
        int a = trailing(y+1);
        s += a;
        if (i <= 7 && s > 59) return seven;
        if (seven && i == 7) return 0;
        wide odd = (y+1) >> a;
        for (int j = 0; j < a; ++j) odd *= 3;
        wide z = odd-1;
        y = z >> trailing(z);
        if (!seven && y < ((wide)1 << (i == 1 ? B : 46))) return 0;
    }
    return s + trailing(y+1) >= 69;
}

static void probe(wide q, int direct) {
    word x = (word)(q-1) & (limit-1);
    if (direct) ++called; else ++joined;
    if (qualifies(x)) {
        check(nh < MAX_HITS);
        if (direct) direct_hits[hit_direct] = x;
        else join_hits[nh-hit_direct] = x;
        hits[nh++] = x;
        if (direct) ++hit_direct;
    }
}

static void add(wide q) {
    check(!(q & (((wide)1 << drop)-1)));
    if (size == cap) {
        cap = cap ? 2*cap : 65536;
        table = realloc(table, cap * sizeof *table);
        check(table != NULL);
    }
    table[size++] = (word)((q & mask) >> drop);
}

static int compare(const void *p, const void *q) {
    word x = *(const word *)p, y = *(const word *)q;
    return (x > y) - (x < y);
}

static size_t distinct(word *xs, size_t n, int emit) {
    qsort(xs,n,sizeof *xs,compare);
    size_t count = 0;
    for (size_t j = 0; j < n; ++j) {
        if (j && xs[j] == xs[j-1]) continue;
        if (emit) printf("%" PRIu64 "\n",xs[j]);
        ++count;
    }
    return count;
}

static uint32_t bucket(wide q) {
    return (uint32_t)((q & mask) >> (m-bucket_bits));
}

/* The maximum interval width is 2^(B-cut), at most a bucket.
   Probe one or two buckets, including the wrap from last to first. */
static void join(wide left, int f) {
    ++lefts;
    wide width = (wide)1 << (B-f);
    wide lo = (-(left >> f)) & mask;
    uint32_t a = bucket(lo), b = bucket(lo+width-1);
    for (int pass = 0; pass <= (a != b); ++pass) {
        uint32_t id = pass ? b : a;
        for (uint32_t j = offsets[id]; j < offsets[id+1]; ++j) {
            wide r = (wide)table[j] << drop;
            if (((r-lo) & mask) < width) probe(left+(r << f), 0);
        }
    }
}

/* Enumerate Part, and Full at the left boundary. When adding an
   unmatched opening, require an admissible invisible closing. */
static void enumerate(int right, int i, int s, int f, wide q) {
    int bits = right ? m : B;
    if (!right && i == cut) {
        join(q, f);
        return;
    }
    if (right) add(q); else probe(q, 1);
    if (i == pairs) return;
    for (int t = s+1; t+f < bits && (seven || i >= 7 || t <= 59); ++t) {
        int budget = 179*t - (i == 0 ? 0 : 918);
        if (!seven && budget < 0) continue;
        int gmax = seven ? bits : budget/305 - (right ? cut : 0);
        if (gmax <= f) continue;
        wide open = q + (vpow[t] << f);
        if (t+gmax >= bits) {
            if (right) add(open); else probe(open, 1);
        }
        for (int g = f+1; g <= gmax && t+g < bits; ++g)
            enumerate(right,i+1,t,g,open-(vpow[t] << g));
    }
}

int main(int argc, char **argv) {
    if (argc != 2 || !argv[1][0] || argv[1][1]) return 2;
    int mode = argv[1][0]-'0';
    seven = mode == 0 || mode == 3;
    if (!seven && mode != 5 && mode != 6) return 2;
    clock_t start = clock();
    cut = seven ? 3 : mode;
    B = seven ? 46 : 43;
    limit = UINT64_C(1) << B;
    pairs = seven ? 6 : 8;
    m = seven ? 63 : 69 + (8-cut);
    bucket_bits = seven ? 20 : (cut == 5 ? 23 : 18);
    drop = seven ? 0 : 8;
    mask = ((wide)1 << m)-1;
    wide inv = 1;
    for (int i = 0; i < 7; ++i) inv *= 2 - 3*inv;
    check(3*inv == 1 && m-bucket_bits >= B-cut && m-drop <= 64);
    vpow[0] = 1;
    for (int i = 1; i <= m; ++i) vpow[i] = vpow[i-1]*(2*inv);
    enumerate(1,cut,seven ? mode : (cut == 5 ? 14 : 16),0,0);
    qsort(table,size,sizeof *table,compare);
    uint32_t slots = 1u << bucket_bits;
    offsets = calloc(slots+1,sizeof *offsets);
    check(offsets != NULL && size < UINT32_MAX);
    for (size_t j = 0; j < size; ++j) ++offsets[bucket((wide)table[j] << drop)+1];
    for (uint32_t j = 0; j < slots; ++j) offsets[j+1] += offsets[j];
    enumerate(0,0,0,0,0);
    size_t d = distinct(direct_hits,hit_direct,0);
    size_t j = distinct(join_hits,nh-hit_direct,0);
    size_t n = distinct(hits,nh,1);
    fprintf(stderr,"%d+%d direct=%zu left=%zu right=%zu joined=%zu distinct=%zu+%zu-%zu=%zu cpu=%.3fs\n",
            cut,pairs-cut,called,lefts,size,joined,d,j,d+j-n,n,
            (double)(clock()-start)/CLOCKS_PER_SEC);
    check(n == (seven ? 3185u : 21u));
    if (mode == 0) check(d == 336 && j == 2900 && joined == 4858179);
    free(table);
    free(offsets);
    return 0;
}
