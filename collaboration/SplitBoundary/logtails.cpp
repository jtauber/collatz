// Double upper tails through n=9 with all minimum first words.
// Compile with c++ -std=c++17 -O3, keep assertions enabled.
#include "halves_minima.hpp"

constexpr int K=13;
using Row=array<i64,K>;
using Table=array<Row,38>;
const int minimum_cost[]={0,3,6,8,10,12,13,15,17,19};
const int correction[]={0,0,0,1,1,1,2,2,2,2};

void test(int n) {
    const int m=M[n], lower=minimum_cost[n];
    vector<int> tail;
    array<int,38> sizes{};
    for (int x=1;x<m;++x) if (x%3 && cost(n,x)>=lower) {
        tail.push_back(x);
        for (int s=lower;s<=cost(n,x);++s) ++sizes[s];
    }
    Table least[2]{},first[2]{},last[2]{},greatest[2]{};
    for (int x:tail) {
        int a=cost(n,x),stride=divide2(1,a,m);
        vector<int> word,values;
        visit(n,x,word,values);
        assert(!values.empty());
        vector<uint8_t> cache(m,0);
        Table low[2]{},top[2]{};
        for (auto& table:low) for (auto& row:table) row.fill(100000000);
        for (size_t z=0;z<values.size();++z) {
            assert(values[z]%m==x);
            int start=values[z]/m%m;
            Table count[2]{};
            for (int y:tail) {
                int b=cost(n,y), r=y;
                for (int j=0;j<=2;++j) {
                    int lift=(start+stride*r)%m;
                    if (!cache[lift]) cache[lift]=solve(2*n,x+m*lift);
                    int c=cache[lift];
                    assert(c<=a+b+2*j);
                    for (int s=lower;s<=min(a,b);++s) {
                        // Only the first successful K is counted here.
                        int k=max(0,a+b-c-correction[n]);
                        int relaxed=max(0,2*s-c-correction[n]);
                        if (k<K) ++count[0][s][k];
                        if (relaxed<K) ++count[1][s][relaxed];
                    }
                    r=divide2((r+m-1)%m,2,m);
                }
            }
            for (int t=0;t<2;++t) for (int s=lower;s<=a;++s)
                for (int k=0;k<K;++k) {
                    i64& q=count[t][s][k];
                    if (k) q+=count[t][s][k-1];
                    assert(q<=3*sizes[s]);
                    low[t][s][k]=min(low[t][s][k],q);
                    top[t][s][k]=max(top[t][s][k],q);
                    if (z==0) first[t][s][k]+=q;
                    if (z+1==values.size()) last[t][s][k]+=q;
                }
        }
        for (int t=0;t<2;++t) for (int s=lower;s<=a;++s)
            for (int k=0;k<K;++k) {
                least[t][s][k]+=low[t][s][k];
                greatest[t][s][k]+=top[t][s][k];
            }
    }
    for (int s=lower;sizes[s]>0;++s) for (int t=0;t<2;++t) {
        for (int k=0;k<K;++k) {
            cout<<n<<" "<<s<<" "<<lower<<" "<<correction[n]<<" "<<3LL*sizes[s]*sizes[s]
                <<" "<<t<<" "<<k<<" "<<least[t][s][k]<<" "<<first[t][s][k]
                <<" "<<last[t][s][k]<<" "<<greatest[t][s][k]<<"\n";
        }
    }
}

int main() {
    build();
    cout<<"n s ceil_d floor_b triples relaxed K least first last greatest\n";
    for (int n=1;n<=9;++n) test(n);
}
