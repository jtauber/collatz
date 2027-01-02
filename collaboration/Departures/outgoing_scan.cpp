// Integer enclosures for consecutive periodic density tables.
// Build with c++ -std=c++17 -O3 outgoing_scan.cpp -o /tmp/outgoing_scan
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using std::int64_t;
using wide = __int128;
constexpr int64_t D = int64_t(1) << 42;
constexpr int64_t PRINT = 1000000000;
int main() {
    // At depth n each stored value v represents [v,v+4(2^n-1)] / D.
    std::vector<int64_t> old(1,D);
    int q=1;
    std::puts("n peak_at S^n(41) gap_lower_ppb loss_lower_ppb loss_upper_ppb");
    int site=41;
    for(int n=0;n<=15;++n) {
        const int M=3*q;
        std::vector<int64_t> next(M);
        const int64_t E=4*((int64_t(1)<<n)-1), F=2*E+4;
        int z=1;
        int64_t v=0;
        // Walk against doubling. At least 64 prior updates for every stored site.
        for(int i=0;i<2*q+64;++i) {
            z=(z+M*(z&1))/2;
            v=(v+(z%3==2 ? 3*old[((2*z-1)/3)%q] : 0))/2;
            next[z]=v;
        }
        wide lo=0, hi=0;
        // Extra fixed point scale makes each rounding cost at most 2^-82.
        const wide extra=wide(1)<<40;
        for(int a=1;a<2*q;a+=2) {
            const wide den=wide(a)*(3*a+1);
            lo+=wide(old[a%q])*extra/den;
            hi+=wide(old[a%q]+E)*extra/den+1;
        }
        // Each later block of q odd integers has exact mass q.
        hi+=wide(D)*extra/(6*q)+1;
        int best=1;
        auto diff=[&](int a){return next[a%M]-old[a%q];};
        for(int a=3;a<2*M;a+=2)
            if(wide(diff(a))*best>wide(diff(best))*a) best=a;
        const int64_t lb=diff(best)-E;
        assert(lb>0);
        // Certify the winning representative. Later copies have smaller
        // positive quotient and the same numerator.
        int competitor=1;
        if(best==1) competitor=3;
        for(int a=1;a<2*M;a+=2) if(a!=best) {
            assert(wide(lb)*a>wide(diff(a)+F)*best);
            if(wide(diff(a)+F)*competitor>wide(diff(competitor)+F)*a)
                competitor=a;
        }
        wide gap=wide(lb)*competitor-wide(diff(competitor)+F)*best;
        std::printf("%d %d %d %lld %lld %lld\n",n,best,site,
            (long long)(gap*PRINT/(wide(D)*competitor*best)),
            (long long)(lo*PRINT/(extra*D)),(long long)(hi*PRINT/(extra*D)+1));
        site=3*site+1;
        while(site%2==0) site/=2;
        old.swap(next);
        q=M;
    }
}
