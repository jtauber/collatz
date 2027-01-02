// Stationary crossing frequencies at four nearby geometric means.
// Standalone variant of rate_535.cpp. The far tail uses the 3/4 moment.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using I = std::int64_t;
struct Bound { I lo, hi; };
struct Addresses { int low, high, twice; };
constexpr I Q = I(1) << 46;
constexpr int S = 1 << 17, J = 40, end_index = (J + 1) * S;

// x = a(i)/(3*S), from 0 to 2^J/3. Every doubling is on the mesh.
I a(int i) {
    return i < S ? i : I(S + i%S) << (i/S-1);
}

int main() {
    std::vector<Addresses> mesh(end_index);
    int l = 0;
    for (int i = 1; i < end_index; ++i) {
        I target = std::max<I>(0, 2*a(i) - 3*S);
        while (3*a(l+1) <= target) ++l;
        int u = l + (3*a(l) < target);
        int d = i < S ? 2*i : std::min(end_index, i+S);
        assert(a(i-1) < a(i) && 3*a(l) <= target && target <= 3*a(u));
        assert(a(d) == std::min(2*a(i), a(end_index)));
        mesh[i] = {l, u, d};
    }
    const int one = 2*S + S/2;
    assert(a(S) == S && a(one) == 3*S && a(end_index) == I(S)<<J);
    for (int j : {-2,-1,1,2}) {
        // Mean = 2 + j/512. The odd affine map has weight 512/(1024+j).
        std::vector<Bound> f(end_index+1, {0, Q});
        f[0] = {0, 0};
        f[end_index].lo = Q - 48*(Q >> 30);
        I den = 1024+j, even = den-512;
        for (int sweep = 1; sweep <= 420; ++sweep) {
            for (int i = end_index-1; i >= 1; --i) {
                auto [low, high, twice] = mesh[i];
                I lo = 512*f[low].lo + even*f[twice].lo;
                I hi = 512*f[high].hi + even*f[twice].hi;
                f[i].lo = std::max(f[i].lo, lo/den);
                f[i].hi = std::min(f[i].hi, (hi+den-1)/den);
                assert(f[i].lo <= f[i].hi);
            }
        }
        // Columns: tilt index, denominator, brackets at 1/3 and 1.
        std::cout << j << ' ' << Q << ' ' << f[S].lo << ' ' << f[S].hi
                  << ' ' << f[one].lo << ' ' << f[one].hi << std::endl;
    }
}
