// Read triple.py --rows. Stop at the first return below G or on 150 high successors.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
using U=unsigned __int128;
using I=unsigned long long;
constexpr U G=(U(1)<<80)-1,N=U(28)*1000000000000000000ULL;
U power[81],maxfactor[81];
int tz(U x){
    assert(x);
    return I(x)?__builtin_ctzll(I(x)):64+__builtin_ctzll(I(x>>64));
}
U parse(const char *s){
    U u=0;
    for(;*s;s++){
        assert('0'<=*s && *s<='9' && u<G);
        u=10*u+(*s-'0');
    }
    assert(u<G);
    return u;
}
int main(){
    power[0]=1;
    for(int i=1;i<=80;i++){
        power[i]=power[i-1]*3;
        maxfactor[i]=~U(0)/power[i];
    }
    I rows[9]={},starts[9]={},longest[9]={},all[9]={};
    U first[9]={};
    int delta,h,a,b,c,d,ret;
    char orig[40],step[40];
    I count;
    while((ret=scanf("%d%d%d%d%d%d%39s%39s%llu",&delta,&h,&a,&b,&c,&d,orig,step,&count))==9){
        int k=3*delta+h;
        assert(0<=k && k<9 && count);
        U base=parse(orig),s=parse(step);
        assert(base>N && (base&1) && !(s&1) && (count==1 || (s && (count-1)<=(G-1-base)/s)));
        rows[k]++; starts[k]+=count;
        for(I i=0;i<count;i++){
            U x=base+s*i;
            for(I j=1;;j++){
                assert(x!=~U(0));
                int r=tz(x+1);
                U w=(x+1)>>r;
                assert(r>=1 && r<=80 && w<=maxfactor[r]);
                x=power[r]*w-1;
                x>>=tz(x);
                if(x<G || j==150){
                    if(j>longest[k]){ longest[k]=j; first[k]=base+s*i; }
                    if(x>=G) all[k]++;
                    break;
                }
            }
        }
    }
    assert(ret==EOF && feof(stdin) && !ferror(stdin));
    puts("delta h rows candidates latest_return witness_hex full");
    for(int k=0;k<9;k++){
        printf("%d %d %llu %llu %llu %llx%016llx %llu\n",k/3,k%3,rows[k],starts[k],
            longest[k],I(first[k]>>64),I(first[k]),all[k]);
        assert(rows[k] && !all[k]);
    }
}
