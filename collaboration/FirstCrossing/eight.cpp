// Forward parity sieve for 153 rises. Compile with assertions enabled.
// clang++ -O3 -std=c++17 eight.cpp -o /tmp/eight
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
I nodes[8], exits, maxrise, tested, last;
U w[8], step[8];
int a[8];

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

// After the seven short transitions w7 must start a run of 146 rises.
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
        for(int i=0;i<=7;i++) {
            U u=w[i]+t*step[i];
            printf(" %llx%016llx",I(u>>64),I(u));
        }
        puts("");
#endif
        U n=w[h]+t*step[h];
        int score=0;
        for(int i=0;i<=7;i++) {
            U u=w[i]+t*step[i];
            if(u<n) {score=-1000000;break;}
            if(i!=h) score+=charge(u,i==7 ? b : a[i]);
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

// A very tall prefix has only one index left. Finish it with Python integers.
I wide;
void defer(int j,U index){
    ++wide;
    printf("wide %d %d",delta,h);
    for(int l=0;l<=j;l++){
        U z=w[l]+index*step[l];
        printf(" %llx%016llx",I(z>>64),I(z));
    }
    puts("");
}
void rise(int j,U count);

// A single survivor has only one actual orbit up to the open endpoint.
// At that endpoint try every possible halting place.
void single(int j,int score) {
    U x=w[j];
    if(j==7) {
        ++nodes[j];
        finish(x,0,1);
        return;
    }
    int r=tz(x+1);
    a[j]=r;
    assert(r>=1 && r<=128);
    if(j!=h) score+=charge(x,r);
    int debit=(delta-1)*scale+(h<=j ? scale-factor[a[h]] : 0);
    int need=424000+60*debit/100;
    int remain=7-j-(h>j);
    U floor=h<=j ? w[h] : N;
    int val=h<=j ? charge(floor,129) : scale;
    if(score+remain*val<=need) return;
    for(int i=0;i<r;i++){
        if(x>=(one<<127)){defer(j,0);return;}
        x=oddstep(x);
    }
    int diff=h==j+1 ? delta : 0;
    do{
        x>>=1;
        if(x<floor+diff || x<=N+diff) return;
        U y=x-diff;
        if((y&1) && (j!=6 || y<high) && (j+1!=h || y<=5*N/3)){
            bool ok=true;
            if(j+1==h) for(int l=0;l<=j;l++) if(w[l]<y) ok=false;
            if(ok) {
                w[j+1]=y;
                step[j+1]=0;
                single(j+1,score);
            }
        }
    }while(!(x&1));
}

// Even run following a rise. The index among the previous starts is i+M*k.
void fall(int j,U x,U s,U count,U i,U M) {
    int diff=(h==j+1 ? delta : 0);
    U upper=h==j+1 ? 5*N/3 : j==6 ? high-1 : (one<<127)-1;
    int used=0;
    for(int l=0;l<=j;l++) if(l!=h) used+=charge(w[l],a[l]);
    int debit0=(delta-1)*scale+(h<=j ? scale-factor[a[h]] : 0);
    int val=h<=j ? charge(w[h],129) : scale;
    if(used+(7-j-(h>j))*val<=424000+60*debit0/100) return;
    while(true) {
        if(x+(count-1)*s < 2*(N+1+diff)) return;
        // Halve and retain each of the two parity classes in turn.
        x>>=1;
        U move=(x^U(1+diff))&1;
        if(move<count) {
            // If quotient 1 precedes a seam of size 2 or 3, discard that term.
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
                    U save[8], stride[8];
                    int score=0;
                    for(int l=0;l<=j;l++) {
                        save[l]=w[l]; stride[l]=step[l];
                        w[l]+=step[l]*k;
                        step[l]=size>1 ? step[l]*m : 0;
                        if(l!=h) score+=charge(w[l],a[l]);
                    }
                    w[j+1]=y; step[j+1]=size>1 ? s : 0;
                    if(j+1!=h) score+=charge(y,129);
                    int leftcharges=6-j-(h>j+1);
                    score+=leftcharges*(h<=j+1 ? charge(w[h],129) : scale);
                    // Every endpoint charge loses at least 0.60*(delta-1+(2/3)^a_h)
                    // against the final logarithm, since n+3 < N/0.60.
                    int debit=(delta-1)*scale+(h<=j ? scale-factor[a[h]] : 0);
                    if(score>424000+60*debit/100) {
                        bool ok=true;
                        if(h==j+1) {
                            for(int l=0;l<=j;l++)
                                if(w[l]<y && w[l]+(size-1)*step[l]<y+(size-1)*step[j+1])
                                    ok=false;
                        } else if(h<=j && y<w[h] && y+(size-1)*step[j+1]<w[h]+(size-1)*step[h]) ok=false;
                        if(ok && size==1) {
                            int fixed=score-leftcharges*(h<=j+1 ? charge(w[h],129) : scale);
                            if(j+1!=h) fixed-=charge(y,129);
                            single(j+1,fixed);
                        } else if(ok) rise(j+1,size);
                    }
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
    if(j==7) {finish(x,s,count); return;}
    for(int r=1;;r++) {
        if(x+(count-1)*s>=(one<<127)){
            assert(count==1);
            defer(j,i);return;
        }
        assert(r<129);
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
    puts("delta h nodes[0:8] wide tested score longest full");
    for(delta=1;delta<=3;delta++) for(h=0;h<=7;h++) {
        if(argc>1 && atoi(argv[1])!=8*(delta-1)+h) continue;
        for(auto& n:nodes)n=0;
        wide=exits=maxrise=tested=last=0;
        w[0]=N+1;step[0]=2;
        rise(0,1+((h==0 ? 5*N/3 : high-1)-w[0])/2);
        printf("%d %d",delta,h);
        for(auto n:nodes)printf(" %llu",n);
        printf(" %llu %llu %llu %llu %llu\n",wide,tested,last,maxrise,exits);
        fflush(stdout);
        assert(exits==0);
    }
}
