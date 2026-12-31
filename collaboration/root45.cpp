// Finite test of the root interval and uniform non-root floor at q45.
// For n = i*2^35-1 the first 35 shortcut steps end at 3^35*i-1.
// Record the first odd input below 2^100 immediately after an even input.
// An undecided candidate or exceeded horizon aborts the check.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <gmpxx.h>
using U = unsigned __int128;
static constexpr U limit = U(1) << 100;
static constexpr U safe = (U(-1)-1)/3;
static constexpr unsigned stop = 4096;
static constexpr U base = U(2505627)*1000000000*1000000000;
static constexpr U last = U(2505634374454258ULL)*1000000000+582968792;
static constexpr U scale = U(1)<<35;
static constexpr U cube = 50031545098999707ULL; // 3^35
static unsigned long slowcount;

static unsigned slow(U x,unsigned step) {
    ++slowcount;
    mpz_class v;
    mpz_import(v.get_mpz_t(),1,1,sizeof(x),0,0,&x);
    const mpz_class low = mpz_class(1)<<100;
    while(step < stop) {
        ++step;
        if(mpz_odd_p(v.get_mpz_t())) { v=3*v+1; v>>=1; }
        else {
            v>>=1;
            if(v<low && mpz_odd_p(v.get_mpz_t())) return step;
        }
    }
    return 0;
}
static unsigned hit(U x) {
    for(unsigned t=35; t<stop; ++t) {
        if(x&1) {
            if(x>safe) return slow(x,t);
            x=(3*x+1)>>1;
        } else {
            x>>=1;
            if((x&1) && x<limit) return t+1;
        }
    }
    return 0;
}
int main() {
    U c=1;
    for(int j=0;j<35;j++) c*=3;
    if(c!=cube) return 2;
    const auto lo=uint64_t(base/scale+1),hi=uint64_t((last+1)/scale);
    if(!(U(lo)*scale-1>=base && U(lo-1)*scale-1<base && U(hi)*scale-1<=last && U(hi+1)*scale-1>last)) return 3;
    uint64_t worst=0, sum=0;
    unsigned maxt=0;
    std::printf("indices %llu to %llu, %llu candidates\n",(unsigned long long)lo,(unsigned long long)hi,(unsigned long long)(hi-lo+1));
    std::fflush(stdout);
    for(auto i=lo;i<=hi;++i) {
        unsigned t=hit(cube*i-1);
        if(t==0) {std::printf("undecided i=%llu\n",(unsigned long long)i);return 1;}
        sum+=t;
        if(t>maxt) {maxt=t;worst=i;}
    }
    std::printf("all excluded, latest step %u at %llu, GMP fallbacks %lu, step sum %llu\n",
       maxt,(unsigned long long)worst,slowcount,(unsigned long long)sum);
}
