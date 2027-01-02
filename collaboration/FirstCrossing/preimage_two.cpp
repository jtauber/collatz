// Check returns for the progressions from preimage_two.py.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <ctime>
#include <cstdint>
using U = unsigned __int128;
using I = unsigned long long;
constexpr U one=1, G=(one<<80)-1, N=U(28)*1000000000000000000ULL;
constexpr int width=16, size=1<<width;
U powers[81], lim[81];
unsigned char cut[size];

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
        U peak=v*powers[a]-1;
        x=peak>>tz(peak);
        if(x<G) return j;
    }
    return 145;
}
U readnum(const char *s){
    U u=0;
    for(;*s;++s) {
        assert('0'<=*s && *s<='9' && u<G);
        u=10*u+(*s-'0');
    }
    assert(u<G); return u;
}

int main() {
    powers[0]=1;
    for(int a=1;a<=80;a++){powers[a]=3*powers[a-1];lim[a]=~U(0)/powers[a];}
    // At input V<=kG/8, k<=24, a hit means 3^h k < 8 * 2^j
    // for some j<=width. The affine numerator Q at j is <= 3^j.
    assert(8*powers[width]<G);
    for(int r=0;r<size;r++) {
        unsigned x=r;
        int h=0;
        cut[r]=0;
        for(int j=1;j<=width;j++){
            h+=x&1;
            x=(x&1)? (3*x+1)/2:x/2;
            cut[r]=std::max<unsigned>(cut[r], std::min<unsigned>(24, ((8u<<j)-1)/unsigned(powers[h])));
        }
    }
    I tested=0, rows=0, direct=0, progress=1000000000ULL;
    int longest=0; U witness=0;
    int a,b,c,d,e,ret;
    I count; char start[42];
    while((ret=scanf("%d%d%d%d%41s%d%llu",&a,&b,&c,&d,start,&e,&count))==7){
        assert(0<a && a<80 && b>0 && c>0 && d>0 && e>0 && e<=30);
        U y=readnum(start);
        assert(N<y && y<G && count && (y+1)% (one<<e)==0);
        U step=0;
        if(count>1) {
            assert(a+c<=50 && powers[a+c]<=((G-1-y)>>e));
            step=powers[a+c]<<e;
            assert(count-1 <= (G-1-y)/step);
        }
        U hi=y+(count-1)*step;
        U top=((hi+1)>>e)*powers[e]-1;
        assert(top<=3*G);
        unsigned k=unsigned((8*top+G-1)/G);
        unsigned r=unsigned(((y+1)>>e)*powers[e]-1);
        unsigned jump=unsigned((step>>e)*powers[e]);
        for(I i=0;i<count;++i,r+=jump) {
            if(cut[r&(size-1)]>=k) continue;
            ++direct;
            int j=run(y+i*step);
            if(j>longest) {longest=j; witness=y+i*step;}
        }
        assert(tested+count>tested); tested+=count; ++rows;
        if(tested>=progress) {
            fprintf(stderr,"%llu rows %llu starts latest %d cpu %.1f\n",
                    rows,tested,longest,double(clock())/CLOCKS_PER_SEC);
            progress+=1000000000ULL;
        }
    }
    assert(ret==EOF && feof(stdin) && !ferror(stdin));
    printf("rows %llu tested %llu direct %llu latest %d witness %llx%016llx\n",
           rows,tested,direct,longest,I(witness>>64),I(witness));
    assert(rows && longest>=width && longest<=144);
}
