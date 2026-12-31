// GMP checks of the proposed rows for 94/137 and, with --jump, 96/139.
// Read 44-bit windows directly from consecutive limbs, including zero padding.
// In jump mode check each row's initial inverse and propagate by multiplication.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using W = unsigned long;
static_assert(GMP_NUMB_BITS == 64 && sizeof(W) == 8);
using Big = mpz_class;
static void check(bool b) { if(!b) throw std::runtime_error("check failed"); }
static Big low(Big v, W d) {
    mpz_fdiv_r_2exp(v.get_mpz_t(),v.get_mpz_t(),d);
    return v;
}
static Big inverse(const Big& z, W D) {
    Big u=1;
    for(W i=1;i<D;i*=2) {
        const W r=std::min(D-i,i);
        Big q=(low(z,i+r)*u)>>i;
        u+=low(-low(q,r)*low(u,r),r)<<i;
    }
    check(low(z*u,D)==1);
    return u;
}
static void screen(const Big& u, W D, W w) {
    check(w>=44 && w<D && mpz_sizeinbase(u.get_mpz_t(),2)<=D);
    Big x=u>>(D-w);
    check(x>1);
    constexpr W mask=(1UL<<44)-1;
    const W a=x.get_ui()&mask,b=(a-1)&mask;
    // At mask position k, compare bits of u starting at offset k-w.
    // Offsets below -43 give the all-zero word.
    check(a && b);
    auto reject=[&](W v) { check((v&mask)!=a && (v&mask)!=b); };
    for(W i=1;i<=43;++i) reject(u.get_ui()<<i);
    for(W i=0;i*64<D-w;++i) {
        const auto z=u.get_mpz_t();
        const auto pair=(static_cast<unsigned __int128>(mpz_getlimbn(z,i+1))<<64)
            | mpz_getlimbn(z,i);
        const W n=std::min(64UL,D-w-i*64);
        for(W k=0;k<n;++k) reject(static_cast<W>(pair>>k));
    }
}
static void row(W t, W H, W G, const Big& base, Big u, bool all_products=true) {
    W B=G*t;
    check(485*t<=306*(H-1-B));
    const W guess=static_cast<W>((static_cast<unsigned __int128>(t-1)
          *1584962500721156UL)/1000000000000000UL)+1;
    Big z=base*3;
    Big smaller=base/3;
    check(mpz_sizeinbase(smaller.get_mpz_t(),2)<=guess);
    Big delta=3*u;
    for(W j=1;j<G;++j) {
        const W D=H-(j+1)*t;
        if(all_products || j==1) check(low(z*u,D)==1);
        screen(u,D,H-B-guess);
        std::cout<<"G="<<G<<" j="<<j<<" D="<<D<<" w="<<H-B-guess<<" passed"<<std::endl;
        if(j+1<G) {
            if(all_products) {
                u=low(u*delta,D-t);
                z=low(z*base,D-t);
            } else {
                delta=low(delta,D-t);
                u=low(low(u,D-t)*delta,D-t);
            }
        }
    }
}
static void joint(W t,W A,W G,W B,W F) {
    const W a=A-2*t,b=B-4*t;
    Big base;
    mpz_ui_pow_ui(base.get_mpz_t(),3,t);
    Big u=inverse(3*base,std::max(a,b));
    row(t,A,G,base,low(u,a),false);
    row(2*t,B,F,base*base,low(3*u*u,b),false);
}
int main(int argc, char** argv) {
    if(argc==2 && std::string(argv[1])=="--jump") {
        joint(4092505,215204302,51,348558444,41);
        joint(16370020,566156667,33,935873034,27);
        joint(65480080,1544345607,22,2564850514UL,18);
        return 0;
    }
    check(argc==1);
    constexpr W t=227803023, A=1500075522, B=3133408308UL;
    const W D=B-6*t;
    Big base;
    mpz_ui_pow_ui(base.get_mpz_t(),3,t);
    Big u=inverse(3*base,D);
    row(t,A,5,base,low(u,A-2*t));
    Big cube=base*base*base;
    row(3*t,B,3,cube,low(low(9*u*u,D)*u,D));
}
