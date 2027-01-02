// Claude's separate exact optimiser for section 9 of first-visits.md: the largest number of starts 1..N whose
// first visit to one set B falls on the rewarded dates. Written from the paper's description of the problem,
// not from the supplement's code. A vertex's label is its distance to the first target ahead, capped at t+1.
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;
int main(int argc, char** argv) {
    int m = atoi(argv[1]); long long N = 1LL << m; int t = 2 * m, W = t + 2;
    unordered_map<uint64_t, int> id; vector<int> succ; vector<char> start;
    auto get = [&](uint64_t v) { auto it = id.find(v); if (it != id.end()) return it->second;
        int k = (int)succ.size(); id.emplace(v, k); succ.push_back(-1); start.push_back(0); return k; };
    for (long long x = 1; x <= N; x++) { uint64_t v = x; int a = get(v); start[a] = 1;
        for (int i = 0; i < t; i++) { uint64_t nv = (v & 1) ? (3 * v + 1) / 2 : v / 2; int b = get(nv); succ[a] = b; a = b; v = nv; } }
    int V = (int)succ.size(); vector<int> indeg(V, 0); for (int v = 0; v < V; v++) if (succ[v] >= 0) indeg[succ[v]]++;
    vector<int> order; order.reserve(V); { vector<int> d = indeg; for (int v = 0; v < V; v++) if (!d[v]) order.push_back(v);
        for (size_t h = 0; h < order.size(); h++) { int p = succ[order[h]]; if (p >= 0 && --d[p] == 0) order.push_back(p); }
        indeg = d; }
    printf("N = 2^%d, t = %d: %d vertices, %d on cycles\n", m, t, V, V - (int)order.size());
    for (int mode = 0; mode < 3; mode++) {           // 0: date t-1 only, 1: date t only, 2: either date
        vector<int> w(W, 0); if (mode != 1) w[t - 1] = 1; if (mode != 0) w[t] = 1;
        vector<int32_t> F((size_t)V * W, 0); long long total = 0;
        auto done = [&](int v) { if (start[v]) for (int l = 0; l < W; l++) F[(size_t)v * W + l] += w[l]; };
        for (int v : order) { done(v); int32_t* f = &F[(size_t)v * W]; int p = succ[v];
            if (p < 0) { total += max(f[0], f[t + 1]); continue; }               // a sink: target or never
            int32_t* g = &F[(size_t)p * W]; for (int l = 0; l < W; l++) g[l] += max(f[0], f[min(l + 1, t + 1)]); }
        for (int v = 0; v < V; v++) if (indeg[v] > 0) { int u = succ[v];          // what is left lies on cycles
            if (succ[u] != v) { printf("a cycle longer than two\n"); return 1; }
            if (v > u) continue; done(v); done(u); int32_t *a = &F[(size_t)v * W], *b = &F[(size_t)u * W];
            total += max(max(a[0] + b[0], a[0] + b[1]), max(a[1] + b[0], a[t + 1] + b[t + 1])); }
        printf("  %s: optimum %lld\n", mode == 0 ? "date t-1" : mode == 1 ? "date t  " : "either  ", total);
    }
}
