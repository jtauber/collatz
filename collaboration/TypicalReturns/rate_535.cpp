// Bracket F(1/3) and F(1) using the stationary CDF equation in typical-535.md.
// Compile with c++ -O3 -std=c++17 rate_535.cpp -o /tmp/rate_535
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
struct Bound { Integer lo, hi; };
constexpr Integer Q = 1LL << 46;
constexpr int S = 1 << 18, J = 24, n = (J + 1) * S;

int main() {
    // x_i = a[i] / (3 S). The last point is X = 2^J / 3.
    std::vector<Integer> a(n + 1);
    for (int i = 0; i < S; ++i) a[i] = i;
    for (int i = S; i <= n; ++i) a[i] = Integer(S + i % S) << (i / S - 1);
    assert(a[n] == Integer(S) << J && a[S] == S);
    std::vector<Bound> F(n + 1, {0, Q});
    F[0] = {0, 0};
    // For every x >= X use 1 - 4/(X + 2) <= F(x) <= 1.
    const Integer denom = (1LL << J) + 6;
    F[n].lo = Q - (12 * Q + denom - 1) / denom;
    std::vector<int> left(n), right(n), twice(n);
    int l = 0;
    for (int i = 0; i < n; ++i) {
        assert(a[i] < a[i+1]);
        const Integer u = std::max<Integer>(0, 2 * a[i] - 3 * S);
        while (3 * a[l+1] <= u) ++l;
        left[i] = l;
        right[i] = l + (3 * a[l] < u);
        twice[i] = i < S ? 2 * i : std::min(n, i + S);
        assert(a[twice[i]] == std::min(a[n], 2 * a[i]));
        assert(3 * a[left[i]] <= u && 3 * a[right[i]] >= u);
    }
    const int j = std::lower_bound(a.begin(), a.end(), 3 * S) - a.begin();
    assert(a[j] == 3 * S);
    for (int step = 1; step <= 400; ++step) {
        for (int i = n - 1; i > 0; --i) {
            F[i].lo = std::max(F[i].lo, (F[left[i]].lo + F[twice[i]].lo) / 2);
            F[i].hi = std::min(F[i].hi, (F[right[i]].hi + F[twice[i]].hi + 1) / 2);
            assert(F[i].lo <= F[i].hi);
        }
        if (step % 100 == 0) {
            std::cout << step << ' ' << Q << ' ' << F[S].lo << ' ' << F[S].hi
                      << ' ' << F[j].lo << ' ' << F[j].hi << '\n';
        }
    }
}
