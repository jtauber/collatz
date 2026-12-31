// Optional discovery only. No floating point arithmetic enters the certificate.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <cstdint>
#include <unistd.h>
#include <vector>
using namespace std;

using I = long long;
constexpr int K=12;
int seeds[K]={27};
constexpr double G=1.584962500721156;
I pw[18];
uint32_t state;
double noise(){state=1664525*state+1013904223;return state/4294967296.;}
struct Record { I c; int last, bit, rise; };
struct Node {
    I v[K]{};
    int a[K]{};
    int low=0, history=-1;
    double score=0;
    Record step{};
};
vector<Record> trail;
int counts[K+1]{},hits=0;
bool span(vector<int> const &u){
    uint64_t a=0;
    for(int y:u)for(int d:{0,8,32,56}){
        int z=(d-3*y)&63;
        a|=(uint64_t(7)<<z)|(uint64_t(7)>>((64-z)&63));
    }
    using wide=__uint128_t;
    wide w=wide(a)<<64|a;
    wide x=w&(w>>1),y=x&(x>>2),z=y&(y>>4),p=z&(z>>8),q=p&(p>>16);
    return q&(p>>32)&(y>>48)&(w>>52);
}
bool prove(vector<int> const &u){
    counts[u.size()]++;
    if(u.size()<8||!span(u))return false;
    hits++;
    int m=int(u.size());
    int delta[64][K+1]{};
    vector<pair<int,int>> changes;
    for(int i=0;i<m;i++)for(int d:{0,8,32,56}){
        int z=(d-3*u[i])&63, c=(d==0||d==32)?-1:1;
        changes.emplace_back(z,i);
        for(int t=i+1;t<=m;t++)delta[z][t]+=c;
    }
    auto contradiction=[&](int a,int t,int sign){
        int bound[64];
        fill(bound,bound+64,-100);
        bound[a]=1-sign*delta[a][t];
        vector<int> q{a};
        while(!q.empty()){
            int v=q.back();q.pop_back();
            for(int j=0;j<=m;j++)if(bound[v]+sign*delta[v][j]>0)
                for(int d=-3;d<=3;d++){
                    int b=(v+d)&63,lo=-sign*delta[b][j];
                    if(bound[b]<lo){bound[b]=lo;q.push_back(b);}
                }
        }
        for(int r=0;r<8;r++)for(int j=0;j<=m;j++){
            int low=100,high=-100;
            for(int b=r;b<64;b+=8){
                int y=bound[b]+sign*delta[b][j];
                low=min(low,y);high=max(high,y);
            }
            if(low>=0&&high>0)return true;
        }
        return false;
    };
    for(auto [a,i]:changes){
        int s=delta[a][i+1]-delta[a][i];
        if(contradiction(a,i,-s)&&contradiction(a,i+1,s))return true;
    }
    return false;
}
int main(int argc,char **argv){
    if(argc!=5)return 1;
    int n=atoi(argv[1]),m=n-3,k=ceil(n/G),width=atoi(argv[2]),big=atoi(argv[3]);
    state=atoi(argv[4]);
    if(n<256||k%2==0||k*G-n<=1||k*G-n>=3-G)return 1;
    pw[0]=1;for(int j=1;j<18;j++)pw[j]=pw[j-1]*3;
    for(int count=1;count<K;){
        int j=3+4*int(noise()*16384);
        I v=j;int a=0;
        for(int i=1;i<=42;i++){
            a+=v&1;
            v=(v&1)?(3*v+1)/2:v/2;
            if(a*G<i){a=0;break;}
        }
        bool ok=a>=30&&a<=34;
        for(int s=0;s<count;s++)if(abs(j-seeds[s])<250)ok=false;
        if(ok)seeds[count++]=j;
    }
    sort(seeds,seeds+K);
    Node init;init.low=30;
    for(int j=0;j<K;j++){
        I v=seeds[j];int a=0;
        for(int i=1;i<=42;i++){a+=v&1;v=(v&1)?(3*v+1)/2:v/2;}
        init.v[j]=v-pw[a-30]*1367;
        init.a[j]=a;
    }
    vector<Node> base{init},pool;
    trail.reserve(m*width+65*big);
    auto phase=[&](vector<Node> &beam,int start,int end,int cap,double rate){
        for(int t=start;t<=end;t++){
            pool.clear();
            int low=ceil(t/G);
            double target=min(double(low+9),k-1-rate*(m-t));
            for(auto &parent:beam)for(int b=0;b<=1;b++){
                Node y;
                int at=0,hi=0;
                y.low=k+100;
                for(int j=0;j<K;j++){
                    I v=parent.v[j]+b*pw[parent.a[j]-parent.low];
                    y.v[j]=(v&1)?(3*v+1)/2:v/2;
                    int a=y.a[j]=parent.a[j]+(v&1);
                    if(a<y.low){y.low=a;at=j;}
                    hi=max(a,hi);
                    y.score+=(a-target)*(a-target);
                }
                if(y.low<low||hi-y.low>15)continue;
                I c=y.v[at];
                y.step={c,parent.history,b,y.low-parent.low};
                bool good=true;
                for(int j=0;j<K;j++){
                    __int128 z=y.v[j]-__int128(c)*pw[y.a[j]-y.low];
                    if(z>500000000000000LL||z< -500000000000000LL){good=false;break;}
                    y.v[j]=I(z);
                }
                if(!good)continue;
                if(t==m){
                    vector<int> u;
                    for(int j=0;j<K;j++)if(y.a[j]==k-1)u.push_back(y.v[j]&63);
                    if(!prove(u))continue;
                    fprintf(stderr,"solution n=%d, marks",n);
                    for(int z:u)fprintf(stderr," %d",z);
                    fprintf(stderr,"\n");
                    auto s=y.step;
                    while(true){
                        printf("%lld %d %d\n",s.c,s.bit,s.rise);
                        if(s.last<0)break;
                        s=trail[s.last];
                    }
                    exit(0);
                }
                y.score+=noise()*2.2;
                pool.push_back(y);
            }
            if(pool.empty())return false;
            if(int(pool.size())>cap){
                nth_element(pool.begin(),pool.begin()+cap,pool.end(),
                    [](const Node&a,const Node&b){return a.score<b.score;});
                pool.resize(cap);
            }
            for(auto &y:pool){y.history=int(trail.size());trail.push_back(y.step);}
            beam.swap(pool);
            if(t%500==0||cap>5000)usleep(500);
        }
        return true;
    };
    if(!phase(base,43,m-65,width,.52)){fprintf(stderr,"prefix lost\n");return 2;}
    auto checkpoint=trail.size();
    for(int rep=0;rep<4;rep++){
        trail.resize(checkpoint);
        auto beam=base;
        phase(beam,m-64,m,big,.50+.008*(rep%7));
        if(rep%10==0)fprintf(stderr,"attempt %d, counts %d %d %d %d %d, long spans %d\n",
            rep+1,counts[8],counts[9],counts[10],counts[11],counts[12],hits);
    }
    return 3;
}
