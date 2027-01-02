// P_n via inverse doubling in a single sweep. Store only the input for n=18.
// c++ -std=c++17 -O3 doubling_scan.cpp -o /tmp/departures_doubling_scan
#include <cstdint>
#include <cstdio>
#include <vector>
using std::int64_t;
using wide = __int128;
constexpr int64_t D = int64_t(1) << 41;
constexpr wide X = wide(1) << 32;
constexpr int last = 18;

int main() {
    std::vector<int64_t> old(1,D);
    int q=1;
    std::puts("n P_lower_ppb P_upper_ppb");
    for(int n=1;n<=last;++n) {
        const int M=3*q;
        std::vector<int64_t> next(n==last ? 0 : M);
        const int64_t err=4*((int64_t(1)<<n)-1);
        int z=1;
        int64_t v=0, prev=0;
        wide sum=0;
        // First 66 steps warm all three values. A cycle then covers the units.
        for(int i=0;i<2*q+66;++i) {
            z=(z+(z&1)*M)/2;
            const int64_t twice=v, four=prev;
            prev=v;
            v=(v+(z%3==2 ? 3*old[((2*z-1)/3)%q] : 0))/2;
            if(i<66) continue;
            if(n!=last) next[z]=v;
            const int a=z+(1-(z&1))*M;
            sum+=X*(3*wide(v)-2*wide(twice)-four)/(4LL*a);
        }
        // 2q rounded divisions. Sum of 1/a is < 22 for 1 <= a < 2*3^18.
        const wide radius=2*q+3*wide(err)*22*X/4;
        std::printf("%d %lld %lld\n",n,
            (long long)((sum-radius)*1000000000/(D*X))-1,
            (long long)((sum+radius)*1000000000/(D*X))+1);
        old.swap(next);
        q=M;
    }
}
