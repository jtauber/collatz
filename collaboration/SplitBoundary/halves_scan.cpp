// Equal cuts with both lexicographic conventions. Single core.
// Build using c++ -std=c++17 -O3 halves_scan.cpp -o /tmp/astra-halves
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using i64 = int64_t;
using Costs = vector<uint8_t>;
using Bins = array<i64, 70>;
static array<int,19> N;
static array<Costs,19> C;

int remainder_at(int x, int n, bool last) {
    i64 y=x;
    for (int i=n;i>=1;--i) {
        i64 next=-1;
        int target=C[i][y%N[i]];
        for (int e=3-y%3;e<=target-i+1;e+=2) {
            i64 z=((y<<e)-1)/3;
            if (e+C[i-1][z%N[i-1]]==target) {
                next=z;
                if (!last) break;
            }
        }
        assert(next>=0);
        y=next;
    }
    return y%N[n];
}

struct Half {
    int n,m;
    bool last;
    Bins marg{};
    i64 triples=0,mean=0;
    array<array<i64,150>,70> H{};
    vector<int> origin,step;

    Half(int n,bool last) : n(n),m(N[n]),last(last),origin(m),step(m) {
        for (int x=1;x<m;++x) if (x%3) {
            int a=C[n][x];
            ++marg[a];
            origin[x]=remainder_at(x,n,last);
            step[x]=(i64(1)<<a)%m;
        }
    }

    void add(int cell,int z) {
        int x=cell%m;
        int a=C[n][x];
        int p=(origin[x]+(cell/m)*step[x])%m;
        for (int j=0;j<=2;++j) {
            if (p%3) {
                int b=C[n][p], excess=a+b-z;
                assert(excess>=-2*j && excess<=8*n);
                ++H[max(a,b)][excess+70];
                mean+=excess+2*j;
                ++triples;
            }
            p=(4*p+1)%m;
        }
    }

    void report() const {
        i64 units=2*m/3;
        assert(triples==3*units*units);
        cout<<"summary "<<n<<" "<<last<<" "<<triples<<" "<<mean<<"\n";
        i64 u=0,events=0;
        array<i64,150> sum{};
        for (int s=4*n;s>=n;--s) {
            u+=marg[s];
            for (int j=0;j<150;++j) {
                sum[j]+=H[s][j];
                events+=H[s][j];
            }
            assert(events==3*u*(2*units-u));
            if (!events) continue;
            cout<<"tail "<<n<<" "<<last<<" "<<s<<" "<<events;
            for (int b=-4;b<=8*n;++b) cout<<" "<<sum[b+70];
            cout<<"\n";
        }
    }
};

// Compute C by the doubling cycle, as in SplitConverse/counts.cpp.
// Never materialize the depth-18 array. Sample in doubling order.
int main() {
    N[0]=1; C[0]={0};
    for (int i=1;i<=18;++i) {
        int m=N[i]=3*N[i-1];
        if (i<18) C[i].assign(m,255);
        Half first(i/2,false),last(i/2,true);
        int x=1,a=999;
        for (int pass=0; pass<2; ++pass) {
            for (int j=0; j<2*m/3; ++j) {
                a=1+min(a,(x%3==1 ? int(C[i-1][x/3]) : 999));
                x=(x+(x%2)*m)/2;
                if (pass) {
                    assert(0<a && a<=4*i);
                    if (i<18) {
                        assert(C[i][x]==255);
                        C[i][x]=a;
                    }
                    if (i%2==0) {first.add(x,a); last.add(x,a);}
                }
            }
            assert(x==1);
        }
        if (i%2==0) {first.report(); last.report();}
    }
}
