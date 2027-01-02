// Independent check of Root45.Search by jumping between odd run starts.
// Every state and power is an arbitrary-precision GMP integer.
#include <gmpxx.h>
#include <cstdio>

int main() {
    const mpz_class lo("2505627000000000000000000"), hi("2505634374454258582968792");
    const mpz_class step = mpz_class(1) << 35;
    const mpz_class floor = mpz_class(1) << 100;
    mpz_class x = (lo/step+1)*step-1;
    if (x < lo || x-step >= lo) return 1;
    mpz_class state, power, worst;
    unsigned long count=0, maximum=0, sum=0;
    for (;x<=hi;x+=step) {
        ++count;
        state=x;
        unsigned long t=0;
        do {
            state+=1;
            const auto k=mpz_scan1(state.get_mpz_t(),0);
            if(k==0 || k>458) return 2;
            state>>=k;
            mpz_ui_pow_ui(power.get_mpz_t(),3,k);
            state*=power;
            state-=1;
            const auto l=mpz_scan1(state.get_mpz_t(),0);
            if(l==0 || l>458) return 3;
            state>>=l;
            t+=k+l;
            if(t>458) return 4;
        } while (state>=floor);
        if(t<=35 || mpz_even_p(state.get_mpz_t())) return 5;
        sum+=t;
        if(t>maximum) {maximum=t;worst=(x+1)/step;}
    }
    gmp_printf("count %lu, latest %lu at %Zd, step sum %lu\n",count,maximum,worst.get_mpz_t(),sum);
    return 0;
}
