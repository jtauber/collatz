// Candidate weights only. check_bellman.py verifies every row independently.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 4) return 1;
    const int paper = std::atoi(argv[1]), p = std::atoi(argv[2]);
    const int mod = std::atoi(argv[3]), n = mod/3;
    const double s = p/100.0, d = std::exp2(-s);
    const bool mask = paper == 358;
    const bool lower = paper == 342 || (mask && p == 29);
    const double tilt = paper == 349 ? 0.45 : 1.0;
    std::vector<int> order;
    int a = 1;
    do {
        order.push_back(a);
        a = 2*a % mod;
    } while (a != 1);
    std::vector<double> x(mod), y(mod), child(mod);
    for (int u : order) x[u] = 1;
    const int rounds = mask ? 255 : (lower ? 75 : 170);
    for (int it=0; it<rounds; ++it) {
        for (int j=0; j<n; ++j) {
            const double b=x[j], c=x[j+n], e=x[j+2*n];
            child[3*j+1] = lower ? std::min({b,c,e}) : std::max({b,c,e});
        }
        // Warm start for the infinite geometric sum in reverse doubling order.
        double acc = 0, top = 0;
        for (int j=127; j>=0; --j) acc = d*(acc+child[order[j]]);
        for (auto i=order.rbegin(); i!=order.rend(); ++i) {
            const int u = *i, b = 2*u % mod;
            double v = acc - (1-tilt)*d*child[b];
            if (mask) {
                v = d*x[b] + std::pow(1.5,s)*child[b];
                if (!lower) v += 1e-10;
                if (u%27 == 20 || u%27 == 26 || v<1e-13) v=0;
            } else if (lower) {
                v = 0;
                for (int t=8; t>=1; --t) v = d*(v+child[(u<<t)%mod]);
            }
            acc = d*(acc+child[u]);
            y[u] = v;
            top = std::max(top,v);
        }
        for (int u : order) x[u]=y[u]/top;
    }
    for (double v : x) std::cout << std::llround(1e15*v) << '\n';
}
