// Return below G after a long rise. Compile with assertions.
#ifdef NDEBUG
#error Assertions required
#endif
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
using U = unsigned __int128;
using I = unsigned long long;
constexpr U one=1, G=(one<<80)-1, N=U(28)*1000000000000000000ULL;
U p[81], lim[81];
int tz(U x){
    assert(x);
    return I(x) ? __builtin_ctzll(I(x)) : 64+__builtin_ctzll(I(x>>64));
}
int run(U x) {
    for(int j=1;j<=144;++j) {
        assert((x&1) && x!=~U(0));
        int a=tz(x+1);
        U v=(x+1)>>a;
        assert(1<=a && a<=80 && v<=lim[a]);
        U peak=v*p[a]-1;
        x=peak>>tz(peak);
        if(x<G) return j;
    }
    return 145;
}
void batch(U y,U step,I count,I& tested,int& longest,U& witness) {
    assert(count && N<y && y<G && (y&1) && !(step&1));
    assert(count==1 || (step && count-1 <= (G-1-y)/step));
    assert(tested+count>tested); tested+=count;
    for(I i=0;i<count;++i,y+=step) {
        int j=run(y);
        if(j>longest) {longest=j; witness=y;}
    }
}
U readnum(const char *s){
    U u=0;
    for(;*s;++s) {
        assert('0'<=*s && *s<='9' && u<G);
        u=10*u+(*s-'0');
    }
    assert(u<G); return u;
}
int main(int argc,char **){
    p[0]=1;
    for(int a=1;a<=80;a++){p[a]=3*p[a-1];lim[a]=~U(0)/p[a];}
    I tested=0, rows=0; int longest=0; U witness=0;
    if(argc==1) {
        constexpr U step=one<<28;
        constexpr U lo=N*100000/75514+1, hi=(N*10000-1)/7516;
        constexpr U first=((lo+step)/step)*step-1;
        static_assert(lo<=first && first<lo+step && hi<G);
        batch(first,step,I(1+(hi-first)/step),tested,longest,witness);
        ++rows;
    } else {
        I count; char start[42],step[42]; int ret;
        while((ret=scanf("%41s%41s%llu",start,step,&count))==3){
            batch(readnum(start),readnum(step),count,tested,longest,witness);
            ++rows;
        }
        assert(ret==EOF && feof(stdin) && !ferror(stdin));
    }
    printf("rows %llu tested %llu latest %d witness %llx%016llx\n",
           rows,tested,longest,I(witness>>64),I(witness));
    assert(rows && longest<=144);
}
