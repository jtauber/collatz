// Astra, 1 Jan 2027: independent finite-depth recheck of SplitChi.
// C++17 and Boost.Multiprecision. No data from chi.py or chi_r15.cpp.
#include <boost/multiprecision/cpp_int.hpp>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using boost::multiprecision::uint512_t;
using wide = __uint128_t;

// Direct positive partial sum over e <= 32. Denominator 4^32.
// Only one parity contributes. Advancing e by 2 sends x to 4*x+1.
static wide truncated(const vector<uint64_t>& h, int y) {
    int M = h.size(), e = y%3 == 2 ? 1 : 2;
    int x = (((1<<e)*y - 1)/3)%M;
    wide result = 0;
    for (; e <= 32; e+=2) {
        result += wide(9*h[x]) << (2*(32-e));
        x = (4*x+1)%M;
    }
    return result;
}
static void certify(const vector<double>& candidate, int r, int P) {
    int M = candidate.size();
    vector<uint64_t> h(M);
    for (int z=0;z<M;++z) {
        assert(isfinite(candidate[z]) && candidate[z]>=0 && candidate[z]<=1.00001);
        h[z]=llround(ldexp(candidate[z],56));
        assert(h[z]<(1ULL<<57) && (z%3==0 ? h[z]==0 : h[z]>0));
    }
    int tested=0;
    for(int z=0;z<M;++z) if(z%3) {
        uint512_t lhs = 100000000, rhs = uint512_t(P)<<192;
        for(int a=0;a<3;++a) {
            wide x=truncated(h,z+a*M);
            lhs *= (uint512_t(uint64_t(x>>64))<<64)+uint64_t(x);
            rhs *= h[z];
        }
        if(lhs<=rhs) {
            cerr<<"rejected at depth "<<r<<" on "<<z<<endl;
            exit(1);
        }
        ++tested;
    }
    cout<<"r="<<r<<" p="<<P<<"/100000000 units="<<tested<<" all strict"<<endl;
}

int main() {
    // Candidate only. Work on both classes at once, y_j=2^j mod 3M.
    // The value at j equals 1/4 the next value plus the e=1 term.
    vector<double> h={0,0.25,1};
    for(int r=1;r<=15;++r) {
        int M=h.size();
        vector<int> powers(2*M);
        int y=1;
        for(auto& a:powers) {a=y;y=(2*y)%(3*M);}
        assert(y==1);
        vector<double> next(M);
        for(int pass=0;pass<150;++pass) {
            fill(next.begin(),next.end(),1.0);
            double t=0.;
            for(int j=2*M+39;j>=0;--j) {
                int z=powers[j<2*M?j:j%(2*M)];
                t *= 0.25;
                if(z%3==2) t += 2.25*h[(2*z-1)/3 % M];
                if(j<2*M) next[z%M]*=t;
            }
            double mx=0, hi=0, lo=1e50;
            for(int j=0;j<M;++j) {
                if(j%3==0){next[j]=0;continue;}
                next[j]=cbrt(next[j]);
                double ratio=next[j]/h[j];
                hi=max(hi,ratio); lo=min(lo,ratio); mx=max(mx,next[j]);
            }
            for(double& x:next) x/=mx;
            h.swap(next);
            if(hi-lo<3e-9*lo) break;
        }
        if(r==9 || r==12 || r==14 || r==15)
            certify(h,r,r==9?43234820:r==12?47545878:r==14?49839983:50855181);
        if(r<15) {
            h.resize(3*M);
            for(int j=M;j<3*M;++j) h[j]=h[j%M];
        }
    }
}
