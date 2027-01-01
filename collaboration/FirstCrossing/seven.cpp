// Forward parity sieve for 152 rises. Compile with assertions enabled.
// clang++ -O3 -std=c++17 seven.cpp -o /tmp/seven
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using U = unsigned __int128;
using I = unsigned long long;
constexpr U one=1, N=U(28)*1000000000000000000ULL, high=(one<<80)-1;
constexpr int scale=100000;
constexpr I unit=I(1)<<35, numer=I((N+unit-1)/unit);
int factor[130], h, delta;
I nodes[7], exits, maxrise, tested, last;
U w[7], step[7];
int a[7];

// Charge upper bound in units of 10^-5. A cap on the denominator is safe.
inline int charge(U x, int length) {
    I den=I(std::min(x>>35,U(1)<<60));
    return int(numer*factor[length]/den)+1;
}
inline U oddstep(U x) {
    assert(x < (one<<127));
    return 3*(x>>1)+2;
}
inline int tz(U x) {
    assert(x);
    return I(x) ? __builtin_ctzll(I(x)) : 64+__builtin_ctzll(I(x>>64));
}

// After the six short transitions w6 must start a run of 146 rises.
// Keep only first rises high enough after at least one halving.
void finish(U x,U s,U count) {
    U top=x+(count-1)*s;
    assert(top<high);
    int needed=1;
    top=oddstep(top);
    while (top<2*high) {
        top=oddstep(top|1); // round up
        ++needed;
    }
    assert(needed<=30);
    U jump=one<<(needed-1), first=0;
    if(count>1) {
        assert((s&3)==2);
        // Newton inverse modulo 2^32, unsigned wrap intentional.
        uint32_t v=1, p=uint32_t(s>>1);
        for(int i=0;i<5;i++) v*=2-p*v;
        first=(-uint32_t((x+1)>>1)*v)&(jump-1);
    }
    for(U t=first;t<count;t+=jump) {
        U y=x+t*s;
        int b=tz(y+1);
        if(b<needed) { assert(count==1); continue; }
        ++tested;
#ifdef WITNESSES
        printf("case %d %d",delta,h);
        for(int i=0;i<=6;i++) {
            U u=w[i]+t*step[i];
            printf(" %llx%016llx",I(u>>64),I(u));
        }
        puts("");
#endif
        U n=w[h]+t*step[h];
        int score=0;
        for(int i=0;i<=6;i++) {
            U u=w[i]+t*step[i];
            if(u<n) {score=-1000000;break;}
            if(i!=h) score+=charge(u,i==6 ? b : a[i]);
        }
        if(score<=424000) continue;
        ++last;
        for(int j=1;j<=146;j++) {
            maxrise=std::max(maxrise,I(j));
            while(y&1) y=oddstep(y);
            if(j==146) {++exits; break;}
            y>>=tz(y);
            if(y<high) break;
        }
    }
}

void rise(int j,U count);

// Even run following a rise. The index among the previous starts is i+M*k.
void fall(int j,U x,U s,U count,U i,U M) {
    int diff=(h==j+1 ? delta : 0);
    U upper=h==j+1 ? 3*N/2 : j==5 ? high-1 : one<<110;
    while(true) {
        if(x+(count-1)*s < 2*(N+1+diff)) return;
        // Halve and retain each of the two parity classes in turn.
        x>>=1;
        U move=(x^U(1+diff))&1;
        if(move<count) {
            // If quotient 1 precedes a seam of size 2, discard that term.
            if(x+move*(s>>1)<U(diff)) move+=2;
        }
        if(move<count) {
            U base=x+move*(s>>1)-diff;
            U size=(count+1-move)>>1;
            if(base<=upper && base+(size-1)*s>N) {
                U left=base<=N ? 1+(N-base)/s : 0;
                if(base+(size-1)*s>upper) size=1+(upper-base)/s;
                if(left<size) {
                    U k=i+M*(move+2*left), m=2*M;
                    size-=left;
                    U y=base+left*s;
                    // Re-index all prior starts on the new interval.
                    U save[7], stride[7];
                    int score=0;
                    for(int l=0;l<=j;l++) {
                        save[l]=w[l]; stride[l]=step[l];
                        w[l]+=step[l]*k;
                        step[l]=size>1 ? step[l]*m : 0;
                        if(l!=h) score+=charge(w[l],a[l]);
                    }
                    w[j+1]=y; step[j+1]=size>1 ? s : 0;
                    if(j+1!=h) score+=charge(y,129);
                    int leftcharges=5-j-(h>j+1);
                    score+=leftcharges*(h<=j+1 ? charge(w[h],129) : scale);
                    // Every endpoint charge loses at least 0.66*(delta-1+(2/3)^a_h)
                    // against the final logarithm, since n+2 < N/0.66.
                    int debit=(delta-1)*scale+(h<=j ? scale-factor[a[h]] : 0);
                    if(score>424000+66*debit/100) rise(j+1,size);
                    for(int l=0;l<=j;l++) { w[l]=save[l]; step[l]=stride[l]; }
                }
            }
        }
        // At an even endpoint the halving run can also continue.
        U parity=x&1;
        if(parity>=count) return;
        x+=parity*(s>>1);
        i+=M*parity;
        count=(count+1-parity)>>1;
        M=count>1 ? M*2 : 0;
        if(count==1) s=0;
    }
}

void rise(int j,U count) {
    ++nodes[j];
    U x=w[j],s=step[j],i=0,M=1;
    if(j==6) {finish(x,s,count); return;}
    for(int r=1;;r++) {
        assert(r<129 && x+(count-1)*s<(one<<127));
        x=oddstep(x);
        assert(s < (one<<126));
        s*=3;
        U parity=x&1;
        if(parity<count) {
            U size=(count+1-parity)>>1;
            a[j]=r;
            fall(j,x+parity*(s>>1),size>1 ? s : 0,size,i+parity*M,size>1 ? M*2 : 0);
        }
        U move=1-parity;
        if(move>=count) return;
        x+=move*(s>>1);
        i+=M*move;
        count=(count+1-move)>>1;
        M=count>1 ? M*2 : 0;
        if(count==1) s=0;
    }
}

int main(int argc,char **argv) {
    U p=1,q=1;
    for(int i=0;i<130;i++) {
        if(i<40) {factor[i]=scale-int(scale*q/p);p*=3;q*=2;}
        else factor[i]=scale;
    }
    puts("delta h nodes[0:7] tested score longest full");
    for(delta=1;delta<=2;delta++) for(h=0;h<=6;h++) {
        if(argc>1 && atoi(argv[1])!=7*(delta-1)+h) continue;
        for(auto& n:nodes)n=0;
        exits=maxrise=tested=last=0;
        w[0]=N+1;step[0]=2;
        rise(0,1+((h==0 ? 3*N/2 : high-1)-w[0])/2);
        printf("%d %d",delta,h);
        for(auto n:nodes)printf(" %llu",n);
        printf(" %llu %llu %llu %llu\n",tested,last,maxrise,exits);
        fflush(stdout);
        assert(exits==0);
    }
}
