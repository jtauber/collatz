// Histogram of all-depth maxima. Saturate at cost 64, above any positive record.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <utility>
using namespace std;
using B=uint8_t;
using I=int64_t;
constexpr I a=1641794120772480LL,D=1000000000000000LL;
constexpr int depth=19, cap=64;

int main(){
    vector<pair<I,pair<int,int>>> list;
    for(int j=0;j<=depth;j++) for(int u=j;D*u<=a*j;u++)
        list.push_back({a*j-D*u,{j,u}});
    sort(list.begin(),list.end());
    assert(list.size()<256 && a*depth<D*cap);
    B rank[depth+1][cap+1]={};
    for(size_t i=0;i<list.size();i++){
        auto [n,u]=list[i].second;
        rank[n][u]=i;
    }
    vector<B> costs(1,0),records(1,0);
    puts("depth record_level_counts_in_ascending_order");
    for(int n=1;n<=depth;n++){
        const int base=costs.size(),size=3*base,len=2*base;
        vector<B> newer(n==depth?0:size,cap),highest(n==depth?0:size,0);
        vector<int> counts(list.size(),0);
        counts[0]=base; // nonunits
        int y=1,v=cap;
        for(int i=0;i<cap;i++) y=2LL*y%size;
        // The last cap predecessors fix any cost below cap, including at the seam.
        for(int i=-cap;i<len;i++){
            if(y%3==1) v=min(v,int(costs[y/3]));
            v=min(v+1,cap);
            y=(y>>1)+(y&1 ? (size+1)/2 : 0);
            if(i<0) continue;
            int k=y<base? y : y<2*base? y-base : y-2*base;
            B r=max(records[k],rank[n][v]);
            counts[r]++;
            if(n!=depth){newer[y]=v;highest[y]=r;}
        }
        assert(y==1);
        costs.swap(newer);
        records.swap(highest);
        printf("%d",n);
        for(int c:counts) printf(" %d",c);
        puts("");
        fflush(stdout);
    }
}
