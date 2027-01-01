// Enumerate a superset for the ten-rise test. One core. See ten.md.
// c++ -O3 -std=c++17 search.cpp -o search
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using u64=uint64_t;
using wide=__uint128_t;
inline wide bit(int j){assert(0<=j && j<128); return wide(1)<<j;}
struct Search {
    int b, target, k, m, prefix, drop, bucketbits, shift, minimum;
    u64 lo, cut, hi;
    wide mod, mask, ip[128], p3[75];
    int bound[10][100]{};
    u64 direct=0, left=0, joined=0;
    vector<uint32_t> head, link;
    vector<u64> keys, results;
    Search(int bits,int goal,int split,int first) :
        b(bits),target(goal),k(split),m(goal+9-k),prefix(first){
        // T=3*2^(b-2), H=4*2^b, N=2^(b-6). The b=44 search is the target.
        assert(b>=17 && b<=44 && goal>=b && goal<=70 && k>=5 && k<=7 && prefix<=goal);
        lo=bit(b-6); cut=3*bit(b-2); hi=bit(b+2);
        minimum=(305*k+739+178)/179;
        mod=bit(m); mask=mod-1;
        drop=max(0,m-64); assert(minimum+1>=drop);
        bucketbits=min(24,m-b+k-1);
        shift=m-bucketbits;
        head.resize(1u<<bucketbits);
        keys.push_back(0); link.push_back(0);
        wide third=1;
        for(int i=0;i<7;++i) third*=2-3*third;
        assert(3*third==1);
        ip[0]=1; for(int i=1;i<128;++i) ip[i]=ip[i-1]*third;
        p3[0]=1; for(int i=1;i<=70;++i) p3[i]=p3[i-1]*3;
        for(int i=1;i<=9;++i) for(int s=1;s<100;++s)
            bound[i][s]=(179*s-(i>=3?739:0))/305;
    }
    // Stop exactly at the target, if reached before ten rises finish.
    // Python rechecks all later restrictions using unbounded integers.
    void check(u64 x){
        if(x<lo || x>=cut) return;
        assert(x&1);
        wide y=x;
        int s=0;
        for(int i=1;i<=10;++i){
            if(i>1 && y<(i<=3 ? cut : hi)) return;
            wide u=y+1;
            int a=u64(u)?__builtin_ctzll(u64(u)):64+__builtin_ctzll(u64(u>>64));
            s+=a;
            if(i<=7 && s>prefix) return;
            if(s>=target){results.push_back(x);return;}
            if(i==10) return;
            wide v=(u>>a)*p3[a]-1;
            int f=u64(v)?__builtin_ctzll(u64(v)):64+__builtin_ctzll(u64(v>>64));
            y=v>>f;
        }
    }
    void save(wide r){
        r&=mask;
        assert((r & (bit(drop)-1))==0);
        assert(keys.size()<UINT32_MAX);
        unsigned slot=r>>shift;
        keys.push_back(u64(r>>drop));
        link.push_back(head[slot]);
        head[slot]=keys.size()-1;
    }
    void right(int i,int s,int f,wide r){
        save(r);
        if(i>9) return;
        for(int a=s+1; a+f<m+k && (i>7 || a<=prefix); ++a){
            int last=bound[i][a];
            if(last<=f) continue;
            wide u=r+(ip[a]<<(a+f-k));
            save(u);
            for(int t=f+1;t<=last && a+t<m+k;++t)
                right(i+1,a,t,u-(ip[a]<<(a+t-k)));
        }
    }
    void merge(int f,wide L){
        ++left;
        wide off=(-(L>>f))&mask, len=bit(b-f);
        assert(len<=bit(shift));
        unsigned first=off>>shift, last=((off+len-1)&mask)>>shift;
        for(unsigned slot=first;;slot=last){
            for(auto j=head[slot];j;j=link[j]){
                wide d=((wide(keys[j])<<drop)-off)&mask;
                if(d<len){
                    ++joined;
                    u64 y=u64((d<<f)|(L&(bit(f)-1)));
                    if(y) check(y-1);
                }
            }
            if(slot==last) break;
        }
    }
    void walk(int i,int s,int f,wide L){
        if(i>k) {merge(f,L);return;}
        ++direct; check(u64(L-1)&((u64(1)<<b)-1));
        for(int a=s+1;a+f<b && a<=prefix;++a){
            int last=bound[i][a];
            if(last<=f) continue;
            wide u=L+(ip[a]<<(a+f));
            if(a+last>=b){
                ++direct; check(u64(u-1)&((u64(1)<<b)-1));
            }
            for(int t=f+1;t<=last && a+t<b;++t)
                walk(i+1,a,t,u-(ip[a]<<(a+t)));
        }
    }
    void run(){
        right(k+1,minimum,k,0);
        walk(1,0,0,0);
        sort(results.begin(),results.end());
        results.erase(unique(results.begin(),results.end()),results.end());
        cout<<"# bits "<<b<<" target "<<target<<" split "<<k<<" cap "<<prefix
            <<" direct "<<direct<<" full "<<left<<" right "<<keys.size()-1
            <<" joined "<<joined<<" possible "<<results.size()<<"\n";
        for(auto x:results) cout<<x<<"\n";
    }
};
int main(int argc,char **argv){
    if(argc==1) Search(44,70,6,59).run();
    else if(argc==5) Search(atoi(argv[1]),atoi(argv[2]),atoi(argv[3]),atoi(argv[4])).run();
    else return 1;
}
