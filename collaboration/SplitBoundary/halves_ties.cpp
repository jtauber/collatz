// Check the extreme depth-nine threshold by the direct candidate recurrence.
// All lexicographic ties are enumerated, one first-half cell at a time.
// Build using c++ -std=c++17 -O3 halves_ties.cpp -o /tmp/astra-halves-ties
#include "halves_minima.hpp"

int main() {
    build();
    int n=M[9];
    vector<int> all,high;
    for (int r=1;r<n;++r) if (r%3) {
        all.push_back(r);
        if (cost(9,r)>=22) high.push_back(r);
    }
    assert(high.size()==48);
    i64 words=0,distinct=0,events=0,computed=0;
    array<i64,5> least{},greatest{},first{},last{};
    vector<int> word;
    for (int x:all) {
        int a=cost(9,x),stride=divide2(1,a,n);
        vector<int> values;
        visit(9,x,word,values);
        assert(!values.empty());
        const auto& channels=(a>=22 ? all : high);
        events+=3*channels.size();
        words+=values.size();
        vector<uint8_t> cache(n,0),seen(n,0);
        array<int,5> low{},top{},f{},l{};
        low.fill(100000000);
        for (int start:values) {
            assert(start%n==x);
            if (seen[start/n] && start!=values.back()) continue;
            distinct+=!seen[start/n];
            seen[start/n]=1;
            array<int,5> count{};
            for (int y:channels) {
                int b=cost(9,y);
                int r=y;
                for (int j=0;j<=2;++j) {
                    int lift=(start/n+stride*r)%n;
                    int cell=x+n*lift;
                    if (!cache[lift]) {
                        cache[lift]=solve(18,cell);
                        ++computed;
                    }
                    int d=a+b-cache[lift];
                    assert(d+2*j>=0);
                    // b_9 lies in (2,3). W<=K iff a+b-C_18<=2+K.
                    for (int k=0;k<=4;++k) count[k]+=d<=2+k;
                    r=divide2((r+n-1)%n,2,n);
                }
            }
            if (start==values.front()) f=count;
            if (start==values.back()) l=count;
            for (int k=0;k<=4;++k) {
                low[k]=min(low[k],count[k]);
                top[k]=max(top[k],count[k]);
            }
        }
        for (int k=0;k<=4;++k) {
            first[k]+=f[k]; last[k]+=l[k];
            least[k]+=low[k]; greatest[k]+=top[k];
        }
    }
    cout<<"words distinct_offsets trials deep_costs_evaluated\n"
        <<words<<" "<<distinct<<" "<<events<<" "<<computed<<"\n";
    cout<<"K least first last greatest\n";
    for (int k=0;k<=4;++k)
        cout<<k<<" "<<least[k]<<" "<<first[k]<<" "<<last[k]<<" "<<greatest[k]<<"\n";
}
