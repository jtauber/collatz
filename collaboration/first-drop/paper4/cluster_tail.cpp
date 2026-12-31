// Search only. The proof checker does not use this program.
#include <algorithm>
#include <cinttypes>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
using namespace std;
using u64=uint64_t;
using u32=uint32_t;
constexpr int MAX=15, F=15, W=1<<F;
int K,S,L,lim[65],cap,forbid;
u64 pow3[65];
u32 masks[32];
struct Node {
    u64 y[MAX],x;
    int8_t a[MAX];
    int score;
};
struct Cell {
    unsigned short plus, wt;
    int low;
} tab[W];
u64 key[65][W/32+1]{}, neg[65][W/32+1]{}, invert[65]{};
int edge_count(u32 mask) {
    u32 t=mask;
    for(int i=1;i<27 && t;i++) t &= (mask>>i)|(mask<<(32-i));
    return t!=0;
}
// Optional exact-pattern filter. A set of eight marks may be shifted
// by any common residue. Keep the original search when no mode is given.
bool match(u32 marks,int mode){
    for(int p=1;p<=2;p++){
        if(mode!=3 && p!=mode)continue;
        static constexpr int sets[2][8]={{1,12,23,2,9,20,31,10},{2,3,5,6,13,16,24,27}};
        u32 possible=~u32(0);
        for(int z:sets[p-1])
            possible &= (marks>>z)|(marks<<(32-z));
        if(possible)return true;
    }
    return false;
}
int main(int argc, char **argv) {
    const int mode=argc>1 ? atoi(argv[1]):0;
    if(scanf("%d%d%d%d",&K,&S,&L,&cap)!=4) return 1;
    if(scanf("%d",&forbid)!=1)return 1;
    if(S<8 || S>MAX || L+5>64 || L<=F || cap<=0) return 2;
    for(int t=0;t<=L;t++) if(scanf("%d",lim+t)!=1)return 3;
    for(auto &v:pow3) if(scanf("%" SCNu64,&v)!=1)return 4;
    for(auto &v:masks) if(scanf("%" SCNu32,&v)!=1)return 5;
    int rows;
    if(scanf("%d",&rows)!=1 || rows<=0 || u64(rows) > (u64(1)<<(64-L)))return 6;
    vector<Node> nodes(rows);
    for(int j=0;j<rows;j++){
        nodes[j].x=u64(j)<<L;
        for(int i=0;i<S;i++){
            int a;
            if(scanf("%d%" SCNu64,&a,&nodes[j].y[i])!=2 || a<0 || a>L)return 7;
            nodes[j].a[i]=a;
        }
    }
    // An entry stores the net odd count and the maximum initial
    // shortfall compatible with every barrier through the last F steps.
    for(int ix=0;ix<W;ix++){
        int y=ix,wt=0,low=64;
        for(int t=F-1;t>=0;t--){
            if(y&1){y=(3*y+1)/2;wt++;}else y/=2;
            low=min(low,lim[t]+wt);
        }
        tab[ix]={(unsigned short)(y&31),(unsigned short)wt,low};
    }
    // The change from adding q to the high bits of the source is
    // q*3^current_count. Precompute masks for a zero starting residue,
    // duplicated so any cyclic rotation is just a bit slice.
    for(int a=0;a<=F+2;a++){
        u64 iv=1;
        for(int i=0;i<6;i++) iv *= 2-pow3[a]*iv;
        invert[a]=iv;
        for(int j=0;j<2*W;j++){
            auto h=tab[(pow3[a]*j)&(W-1)];
            if(a>h.low)continue;
            if(a==h.wt) key[a][j/64] |= u64(1)<<(j%64);
            if(a==h.wt+forbid) neg[a][j/64] |= u64(1)<<(j%64);
        }
    }
    // Retain a beam close to needing one odd move per two remaining
    // steps. Unsigned arithmetic is sufficient since L+5 <= 64.
    mt19937 gen(16);
    for(int r=L-1;r>=F;--r){
        vector<Node> nxt;
        nxt.reserve(nodes.size()*2);
        for(auto &v:nodes)for(int bit=0;bit<=1;bit++){
            Node w{};
            int score=0,over=0;
            w.x=v.x+(u64(bit)<<(L-r-1));
            for(int i=0;i<S;i++){
                int a=v.a[i];
                u64 y=v.y[i]+bit*pow3[a];
                a-=int(y&1);
                if(a<0 || a>lim[r]) {over=1;break;}
                w.a[i]=a;
                w.y[i]= (y&1)? (3*y+1)>>1:y>>1;
                int dev=a*10-5*r;
                score+=dev*dev;
            }
            if(over)continue;
            w.score=score+int(gen()%200);
            nxt.push_back(w);
        }
        if(nxt.size()>size_t(cap)){
            nth_element(nxt.begin(),nxt.begin()+cap,nxt.end(),
                [](const Node& a,const Node& b){return a.score<b.score;});
            nxt.resize(cap);
        }
        nodes.swap(nxt);
    }
    fprintf(stderr,"prefixes %zu\n",nodes.size());
    u64 tested=0;
    int best=0, stats[17]{};
    for(auto &v:nodes){
        u64 ok[MAX][W/64]{}, bad[W/64]{};
        // Count successes in parallel using four bit planes.
        u64 bits[4][W/64]{};
        for(int i=0;i<S;i++){
            int a=v.a[i];
            if(a>F+2)continue;
            int shift=(v.y[i]*invert[a])&(W-1);
            int off=shift/64, rot=shift%64;
            for(int j=0;j<W/64;j++){
                ok[i][j]=(key[a][j+off]>>rot);
                bad[j]|=(neg[a][j+off]>>rot);
                if(rot){
                    ok[i][j]|=key[a][j+off+1]<<(64-rot);
                    bad[j]|=neg[a][j+off+1]<<(64-rot);
                }
                u64 carry=ok[i][j];
                for(int l=0;l<4;l++){
                    u64 temp=bits[l][j]&carry;
                    bits[l][j]^=carry;
                    carry=temp;
                }
            }
        }
        for(int j=0;j<W/64;j++){
            u64 cand=bits[3][j]&~bad[j];
            while(cand){
                int q=j*64+__builtin_ctzll(cand);
                cand &= cand-1;
                u32 mask=0,marks=0;
                for(int i=0;i<S;i++){
                    if(!(ok[i][j]>>(q&63)&1))continue;
                    int a=v.a[i];
                    u64 y=v.y[i]+pow3[a]*q;
                    u64 mul=1;
                    for(int h=0;h<a;h++)mul*=3;
                    int z=(tab[y&(W-1)].plus+(y>>F)*mul)&31;
                    mask |= masks[z];
                    marks |= u32(1)<<z;
                }
                int pop=0;
                for(int l=0;l<4;l++)pop+=((bits[l][j]>>(q&63))&1)<<l;
                stats[pop]++;
                tested++;
                best=max(best,__builtin_popcount(mask));
                if(edge_count(mask) && (!mode || ((mode<4 || pop==8) && match(marks,(mode-1)%3+1)))){
                    fprintf(stderr,"tested %" PRIu64 ", coverage %" PRIu32 "\n",tested,mask);
                    printf("%" PRIu64 "\n",v.x+(u64(q)<<(L-F)));
                    return 0;
                }
            }
        }
    }
    for(int l=8;l<=S;l++)fprintf(stderr,"%d:%d ",l,stats[l]);
    fprintf(stderr,"tried %" PRIu64 ", best %d\n",tested,best);
    return 0;
}
