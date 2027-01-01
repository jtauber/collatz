// Cost counts and first-letter overlaps for SplitConverse. One core.
// c++ -std=c++17 -O3 counts.cpp -o counts
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
using bins=array<long long,100>;

int main(){
    vector<uint8_t> v(1,0);
    bins old{}; old[0]=1;
    int m=1;
    puts("n s cells_at_s first_options_through_s pair_min_at_s");
    for(int n=1;n<=16;++n){
        m*=3;
        vector<uint8_t> w(m,255);
        bins counts{}, both{};
        // For x unit, C_n(x) = 1+min(C_n(2x), C_{n-1}((2x-1)/3)).
        // An unavailable second option is omitted. Traverse backwards
        // around the unit cycle twice. Any optimal first letter is <=2m/3.
        int x=1,a=999;
        for(int pass=0;pass<2;++pass){
            for(int j=0;j<2*m/3;++j){
                a=1+min(a,(x%3==1?int(v[x/3]):999));
                x=(x+(x%2)*m)/2;
                if(pass){
                    assert(0<a && a<=4*n && w[x]==255);
                    w[x]=a;
                    ++counts[a];
                }
            }
            assert(x==1);
        }
        // T(z)=4z+1 cycles the first trit. The minimum ignores the nonunit.
        for(int z=0;z<m;++z){
            int b=(4*z+1)%m, c=(4*b+1)%m;
            int lo=min({w[z],w[b],w[c]});
            assert(lo<=4*n);
            ++both[lo];
        }
        // Small cases from the original definition, even without the cycle proof.
        if(n<=8) for(int y=1;y<m;++y) if(y%3){
            int u=y, best=999;
            for(int e=1;e<=4*n;++e){
                u=(2*u)%m;
                if(u%3==1) best=min(best,e+v[u/3]);
            }
            assert(best==w[y]);
        }
        long long branch=0, below=0, cumulative=0;
        for(int s=1;s<=4*n;++s){
            below+=old[s-1]; branch+=below; cumulative+=counts[s];
            assert(branch>=cumulative);
            if(s>=n)
                printf("%d %d %lld %lld %lld\n",n,s,counts[s],branch,both[s]);
        }
        assert(cumulative==2*m/3);
        v.swap(w); old=counts;
    }
}
