// Guarded split 3+2 for the 75-bit search. One core. See ten.md.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using u64=uint64_t;
using wide=__uint128_t;
constexpr wide bit(int i){return wide(1)<<i;}
// A second pass lowers precision by two bits, removes the right
// guard, expands the left to F <= 35 and keeps all unmatched openings.
#ifdef RELAX
constexpr int B=75, M=91, K=3;
int bound(int, bool right){ return right ? 96 : 35; }
#else
constexpr int B=75, M=93, K=3;
int bound(int s, bool){return (179*s+1224)/305;}
#endif
constexpr wide mask=bit(M)-1;
constexpr int shift=72; // max interval length 2^(B-K)

void print(wide x){
    if(x>=10) print(x/10);
    cout<<int(x%10);
}
struct Six {
    wide ip[96];
    vector<uint32_t> head, link;
    vector<wide> keys, results;
    u64 direct=0, left=0, joined=0;
    Six(){
        head.resize(1u<<(M-shift));
        keys.push_back(0); link.push_back(0);
        wide third=1;
        for(int i=0;i<7;++i) third*=2-3*third;
        assert(3*third==1);
        ip[0]=1; for(int i=1;i<96;++i) ip[i]=ip[i-1]*third;
    }
    void check(wide x){
        if(x<bit(71)) return;
        assert((x&1) && x<bit(75));
        wide y=x;
        int s=0;
        for(int i=1;i<=6;++i){
            if(y<bit(71)) return;
            do {
                if(++s==91){results.push_back(x);return;}
                // At most 90 rises. 2^75 (3/2)^90 < 2^128.
                y=3*((y+1)>>1)-1;
            } while(y&1);
            if(i==6) return;
            while(!(y&1)) y>>=1;
        }
    }
    void save(wide r){
        r&=mask;
        assert(keys.size()<UINT32_MAX);
        unsigned slot=r>>shift;
        keys.push_back(r); link.push_back(head[slot]);
        head[slot]=keys.size()-1;
    }
    void right(int i,int s,int f,wide r){
        save(r);
        if(i>5) return;
        for(int a=s+1; a+f<M+K; ++a){
            int last=bound(a,true);
            if(last<=f) continue;
            wide u=r+(ip[a]<<(a+f-K));
            if(a+last>=M+K) save(u);
            for(int t=f+1;t<=last && a+t<M+K;++t)
                right(i+1,a,t,u-(ip[a]<<(a+t-K)));
        }
    }
    void merge(int f,wide L){
        ++left;
        assert(f>=K && f+M<=128);
        wide off=(-(L>>f))&mask, len=bit(B-f);
        unsigned first=off>>shift, last=((off+len-1)&mask)>>shift;
        for(unsigned slot=first;;slot=last){
            for(auto j=head[slot];j;j=link[j]){
                wide d=(keys[j]-off)&mask;
                if(d<len){
                    ++joined;
                    wide y=(d<<f)|(L&(bit(f)-1));
                    check((y-1)&(bit(B)-1));
                }
            }
            if(slot==last) break;
        }
    }
    void walk(int i,int s,int f,wide L){
        if(i>K) {merge(f,L);return;}
        ++direct; check((L-1)&(bit(B)-1));
        for(int a=s+1;a+f<B;++a){
            int last=bound(a,false);
            wide u=L+(ip[a]<<(a+f));
#ifndef RELAX
            if(last<=f) continue;
            if(a+last>=B)
#endif
            {
                ++direct; check((u-1)&(bit(B)-1));
            }
            for(int t=f+1;t<=last && a+t<B;++t)
                walk(i+1,a,t,u-(ip[a]<<(a+t)));
        }
    }
    void run(){
        right(4,3,3,0);
        walk(1,0,0,0);
        sort(results.begin(),results.end());
        results.erase(unique(results.begin(),results.end()),results.end());
        cout<<"# bits 75 target 91 split 3 direct "<<direct<<" full "<<left
            <<" right "<<keys.size()-1<<" joined "<<joined<<" possible "<<results.size()<<"\n";
        for(auto x:results){print(x); cout<<"\n";}
    }
};
int main(){ Six().run(); }
