/*
 * Re-evaluate the reported partial matches by direct modular powers.
 * Input rows have the fields m i b c leading_bits. No stream code.
 */
#include <assert.h>
#include <stdio.h>
#include <gmp.h>
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif

static void digit(mpz_t out,unsigned m,long exponent) {
    mpz_t den,base,e,a;
    mpz_inits(den,base,e,a,NULL);
    mpz_ui_pow_ui(den,3,661800+m);
    mpz_set_ui(base,2);
    mpz_set_si(e,exponent);
    mpz_powm(out,base,e,den);
    if(m){
        mpz_ui_pow_ui(a,3,m);
        mpz_ui_pow_ui(e,2,m);
        mpz_sub(a,a,e);
        mpz_mul(out,out,a);
        mpz_mod(out,out,den);
    }
    mpz_mul_2exp(out,out,96);
    mpz_fdiv_q(out,out,den);
    mpz_clears(den,base,e,a,NULL);
}
int main(void){
    mpz_t x,y;
    mpz_inits(x,y,NULL);
    unsigned m,b,c,n,total=0;
    long i;
    int parsed;
    while((parsed=scanf("%u %ld %u %u %u",&m,&i,&b,&c,&n))==5) {
        assert(1<=m && m<=50 && 1<=i && i<3853516780L);
        assert(18<=b && b<=3674 && c<=1 && n>=40 && n<=96);
        digit(x,m,i-3674L*1048576);
        digit(y,0,-(long)b*1048576);
        mpz_add_ui(y,y,c);
        mpz_mod_2exp(y,y,96);
        mpz_xor(x,x,y);
        unsigned got=mpz_sgn(x)?96-mpz_sizeinbase(x,2):96;
        if(got!=n){
            fprintf(stderr,"m=%u i=%ld b=%u c=%u: got %u, expected %u\n",m,i,b,c,got,n);
            return 1;
        }
        total++;
    }
    assert(parsed==EOF && total>0);
    printf("Confirmed %u partial matches by direct exponentiation.\n",total);
    mpz_clears(x,y,NULL);
    return 0;
}
