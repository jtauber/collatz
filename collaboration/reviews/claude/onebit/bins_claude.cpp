// Claude's independent recomputation of the last-bit histograms behind onebit.md §1
// (copy ac7f9936b506836a...).  Shares no code with split.cpp, check.py or mask.py.
//
// For a tied date n with k = c_n, every positive parity word of length n and weight k has a
// unique source residue X mod 2^(n+3) with T^n(X) = 0 mod 8, namely
//     X = - sum_a 2^(i_a) 3^(-a)   (ones at positions i_1 < ... < i_k),
// which follows from 2^n T^n(x) = 3^k x + sum_a 3^(k-a) 2^(i_a).  We output, for each last bit,
// the histogram of floor(X / 2^(n-1)), i.e. the top four of the n+3 bits.  That is enough for
// every placement on the grid of multiples of B/2 used in split.txt.
//
// Two methods:
//   dfs  n        enumerate every positive weight-k word (feasible to n = 40 or so)
//   mitm n m      split at date m: prefixes of length m and weight u, suffixes from (m,u) to
//                 (n,k); the high bits of a sum are found from the high parts and one carry.
// The date m is chosen by the caller, deliberately different from split.cpp's cut.
//
// Output: "hist n k method m h0_0..h0_15 h1_0..h1_15"
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
typedef unsigned __int128 u128;
typedef uint64_t u64;

static int n, k, m, s;
static int cbar[200];
static u128 invpow[200];   // 3^(-a) mod 2^128
static u128 MASK;           // 2^(n+3) - 1
static unsigned long long H[2][16];

static void die(const char* msg){ fprintf(stderr, "FAIL: %s\n", msg); exit(1); }

// c_j: least a with 3^a >= 2^j (equality only at j = 0; cbar[0] is not used)
static int least_a(int j){ u128 p = 1, t = (u128)1 << j; int a = 0; while (p < t){ p *= 3; ++a; } return a; }

// ---------- dfs over complete words ----------
static void dfs(int i, int a, u128 val, int last){
    if (i == n){
        if (a != k) return;
        u128 X = val & MASK;
        int top = (int)(X >> (n - 1));      // 0..15
        H[last][top]++;
        return;
    }
    // next bit 0
    if (a >= cbar[i+1] && a + (n - i - 1) >= k) dfs(i+1, a, val, 0);
    // next bit 1
    if (a + 1 <= k && a + 1 >= cbar[i+1]) dfs(i+1, a+1, val - (((u128)1 << i) * invpow[a+1]), 1);
}

// ---------- meet in the middle ----------
// Prefixes (length m, weight U) and suffixes (from (m,U) to (n,k)) are packed as
//   prefix: (low << 4) | top             suffix: (low << 5) | (top << 1) | lastbit
// where value/2^m mod 2^(s+3) = top * 2^(s-1) + low.  The suffix list for one weight is held
// whole; prefixes are generated in chunks of at most CHUNK entries to bound memory.
// Peak memory is about 8 * (largest suffix list + CHUNK) bytes.
static std::vector<u64> pre, suf;
static u64 lowmask;
static int U;
static size_t CHUNK = 120000000;
static unsigned long long npre = 0, nsuf = 0;

static void join_chunk();
static void gen_prefix(int i, int a, u128 val){
    if (i == m){
        if (a != U) return;
        u64 v = (u64)((val & MASK) >> m);
        pre.push_back(((v & lowmask) << 4) | (v >> (s - 1)));
        if (pre.size() == CHUNK) join_chunk();
        return;
    }
    if (a >= cbar[i+1] && a + (m - i - 1) >= U) gen_prefix(i+1, a, val);
    if (a + 1 <= U && a + 1 >= cbar[i+1]) gen_prefix(i+1, a+1, val - (((u128)1 << i) * invpow[a+1]));
}
static void gen_suffix(int i, int a, u128 val, int last){
    if (i == n){
        if (a != k) return;
        u128 x = val & MASK;
        if ((x & (((u128)1 << m) - 1)) != 0) die("suffix value not divisible by 2^m");
        u64 v = (u64)(x >> m);
        suf.push_back(((v & lowmask) << 5) | ((v >> (s - 1)) << 1) | (u64)last);
        return;
    }
    if (a >= cbar[i+1] && a + (n - i - 1) >= k) gen_suffix(i+1, a, val, 0);
    if (a + 1 <= k && a + 1 >= cbar[i+1]) gen_suffix(i+1, a+1, val - (((u128)1 << i) * invpow[a+1]), 1);
}

// For every (p, q) pair, top((p + q) mod 2^(s+3)) = (pt + qt + [pl + ql >= 2^(s-1)]) & 15.
// Both lists are sorted by their low parts; a pointer sweep counts the carrying partners.
static void join_chunk(){
    if (pre.empty()) return;
    std::sort(pre.begin(), pre.end());
    npre += pre.size();
    const u64 half = (u64)1 << (s - 1);
    if (suf.size() <= pre.size()){
        unsigned long long tot[16] = {0}, car[16] = {0};
        for (u64 p : pre) tot[p & 15]++;
        size_t ptr = pre.size();
        for (u64 q : suf){
            u64 ql = q >> 5; int qt = (int)((q >> 1) & 15), lb = (int)(q & 1);
            u64 thr = half - ql;
            while (ptr > 0 && (pre[ptr-1] >> 4) >= thr){ --ptr; car[pre[ptr] & 15]++; }
            for (int t = 0; t < 16; ++t){
                H[lb][(t + qt) & 15] += tot[t] - car[t];
                H[lb][(t + qt + 1) & 15] += car[t];
            }
        }
    } else {
        unsigned long long tot[32] = {0}, car[32] = {0};
        for (u64 q : suf) tot[q & 31]++;
        size_t ptr = suf.size();
        for (u64 p : pre){
            u64 pl = p >> 4; int pt = (int)(p & 15);
            u64 thr = half - pl;
            while (ptr > 0 && (suf[ptr-1] >> 5) >= thr){ --ptr; car[suf[ptr] & 31]++; }
            for (int key = 0; key < 32; ++key){
                int qt = key >> 1, lb = key & 1;
                H[lb][(pt + qt) & 15] += tot[key] - car[key];
                H[lb][(pt + qt + 1) & 15] += car[key];
            }
        }
    }
    pre.clear();
}

int main(int argc, char** argv){
    if (argc < 3) die("usage: bins_claude dfs n | mitm n m");
    std::string mode = argv[1];
    n = atoi(argv[2]);
    if (n + 3 > 120) die("n too large");
    for (int j = 0; j <= n + 1; ++j) cbar[j] = least_a(j);
    k = cbar[n];
    u128 p3 = 1; for (int i = 0; i < k; ++i) p3 *= 3;
    if (!(((u128)1 << (n+1)) < p3 && 3*p3 < ((u128)1 << (n+3)))) die("not tied");
    // 3^(-1) mod 2^128 by Newton's iteration
    u128 inv = 1; for (int t = 0; t < 8; ++t) inv *= (u128)2 - (u128)3 * inv;
    if ((u128)3 * inv != 1) die("inverse");
    invpow[0] = 1; for (int a = 1; a <= k + 1; ++a) invpow[a] = invpow[a-1] * inv;
    MASK = (((u128)1) << (n + 3)) - 1;
    memset(H, 0, sizeof H);
    if (mode == "dfs"){
        m = 0;
        dfs(0, 0, 0, 0);
    } else if (mode == "mitm"){
        m = atoi(argv[3]); s = n - m;
        if (s < 2 || s + 3 > 60 || m < 2) die("bad split");
        lowmask = ((u64)1 << (s - 1)) - 1;
        if (argc > 4) CHUNK = (size_t)atoll(argv[4]);
        // path counts for exact reservations (all below 2^59 for n <= 70)
        static long long F[130][130], G[130][130];
        memset(F, 0, sizeof F); memset(G, 0, sizeof G);
        F[0][0] = 1;
        for (int i = 1; i <= m; ++i) for (int a = cbar[i]; a <= i; ++a) F[i][a] = F[i-1][a] + (a ? F[i-1][a-1] : 0);
        G[n][k] = 1;
        for (int i = n - 1; i >= m; --i) for (int a = cbar[i]; a <= std::min(i, k); ++a) G[i][a] = G[i+1][a] + (a + 1 <= k ? G[i+1][a+1] : 0);
        // allocate both buffers once, at their largest sizes, and never free them: repeated
        // large frees and allocations otherwise inflate the process footprint on macOS
        long long maxG = 0, maxP = 0;
        for (U = cbar[m]; U <= std::min(m, k); ++U){
            if (U + s < k || !F[m][U] || !G[m][U]) continue;
            maxG = std::max(maxG, G[m][U]);
            maxP = std::max(maxP, std::min<long long>(F[m][U], (long long)CHUNK));
        }
        suf.reserve((size_t)maxG); pre.reserve((size_t)maxP);
        fprintf(stderr, "buffers: suffixes %lld prefixes %lld entries\n", maxG, maxP);
        for (U = cbar[m]; U <= std::min(m, k); ++U){
            if (U + s < k || !F[m][U] || !G[m][U]) continue;
            suf.clear();
            gen_suffix(m, U, 0, 0);
            if ((long long)suf.size() != G[m][U]) die("suffix count");
            std::sort(suf.begin(), suf.end());
            nsuf += suf.size();
            pre.clear();
            unsigned long long before = npre;
            gen_prefix(0, 0, 0);
            join_chunk();
            if ((long long)(npre - before) != F[m][U]) die("prefix count");
            fprintf(stderr, "n=%d m=%d u=%d prefixes=%lld suffixes=%lld\n", n, m, U, F[m][U], G[m][U]);
        }
        std::vector<u64>().swap(pre); std::vector<u64>().swap(suf);
        fprintf(stderr, "entries: prefixes %llu suffixes %llu\n", npre, nsuf);
    } else die("mode");
    printf("hist %d %d %s %d", n, k, mode.c_str(), m);
    for (int b = 0; b < 2; ++b) for (int t = 0; t < 16; ++t) printf(" %llu", H[b][t]);
    printf("\n");
    return 0;
}
