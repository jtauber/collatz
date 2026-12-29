/*
 * Exhaust LandingFilter.match76 with GMP. No floating-point arithmetic
 * participates in the search. Compile without NDEBUG. See Search96.md.
 */
#include <assert.h>
#include <gmp.h>
#include <inttypes.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#ifdef NDEBUG
#error "Assertions are part of the checks"
#endif

typedef __uint128_t U;
#ifdef EXTEND77
enum { LO=18, MINQ=19144854 };
#else
enum { LO=391, MINQ=410278193 };
#endif
enum { D=661800, R=1048576, HI=3674, N=HI-LO+1, BATCH=16*R };
static const uint64_t L=(uint64_t)HI*R, END=(uint64_t)(HI+1)*R-20;
static const U MASK=((U)1<<96)-1;
typedef struct { U value; uint32_t next; uint16_t b; uint8_t c,h; } Entry;
static Entry dict[2*N*16+1];
static uint32_t heads[1<<18];
static unsigned char tags[1<<21];
static unsigned size;
typedef struct { uint64_t tested, count40, hits, at; unsigned best,b,c; } Result;
static Result results[51];
static atomic_uint next_m;
static unsigned last_m;

static double now(void) {
    struct timespec t;
    assert(clock_gettime(CLOCK_MONOTONIC,&t)==0);
    return t.tv_sec+1e-9*t.tv_nsec;
}
static U read96(const unsigned char *p, unsigned off) {
    U v=0;
    for(unsigned a=0;a<13;a++) v=(v<<8)|p[a];
    return (v>>(8-off))&MASK;
}
static unsigned common(U v) {
    uint64_t hi=(uint64_t)(v>>32);
    if(hi) return (unsigned)__builtin_clzll(hi);
    return v ? 64+(unsigned)__builtin_clz((uint32_t)v) : 96;
}
// Every i has a unique next strictly larger multiple j of 16.
// The 24 bits at j are in the first 40 bits at i, even if j-i=16.
static void add(U word,unsigned b,unsigned c) {
    for(unsigned h=1;h<=16;h++) {
        unsigned tag=(word>>(72-h))&0xffffff, slot=tag>>6;
        tags[tag>>3]|=1u<<(tag&7);
        assert(++size<=2*N*16);
        dict[size]=(Entry){word,heads[slot],b,c,h};
        heads[slot]=size;
    }
}
// p includes 128 bits beyond the chunk. start and len are multiples of 16.
static void scan(const unsigned char *p,uint64_t start,unsigned len,
                 uint64_t limit,unsigned m,Result *res) {
    assert(!(len%16) && !(start%16) && start<limit);
    uint64_t end=start+len<limit?start+len:limit;
    res->tested+=end-start-(start==0);
    for(unsigned j=16;j<=len;j+=16) {
        const unsigned char *s=p+(j>>3);
        unsigned tag=(unsigned)s[0]<<16 | (unsigned)s[1]<<8 | s[2];
        if(!(tags[tag>>3]&(1u<<(tag&7)))) continue;
        for(uint32_t n=heads[tag>>6];n;n=dict[n].next) {
            const Entry *e=&dict[n];
            unsigned a=j-e->h;
            uint64_t i=start+a;
            if(!i || i>=end) continue;
            U x=read96(p+(a>>3),a&7);
            unsigned best=common(x^e->value);
            if(best<40) continue;
            res->count40++;
            if(best>res->best) {
                res->best=best; res->at=i; res->b=e->b; res->c=e->c;
            }
            if(best==96) {
                res->hits++;
                if(m) fprintf(stderr,"HIT m=%u i=%"PRIu64" b=%u c=%u\n",m,i,e->b,e->c);
            }
        }
    }
}
static void reset(void) {
    memset(tags,0,sizeof(tags)); memset(heads,0,sizeof(heads)); size=0;
}
// Shift by bits and produce exactly bits/8 big-endian bytes, leading zeros included.
static void emit(unsigned char *dst, unsigned bits, mpz_t r,const mpz_t M,
                 mpz_t tmp,mpz_t q) {
    assert(!(bits%8));
    mpz_mul_2exp(tmp,r,bits);
    mpz_tdiv_qr(q,r,tmp,M);
    size_t n=(mpz_sizeinbase(q,2)+7)/8, wrote;
    assert(n<=bits/8);
    if(!mpz_sgn(q)) n=0;
    memset(dst,0,bits/8-n);
    mpz_export(dst+bits/8-n,&wrote,1,1,1,0,q);
    assert(n==wrote);
}
static void test(void) {
    unsigned char p[144];
    for(unsigned k=0;k<sizeof(p);k++) p[k]=(k*k*23+43*k+83)^(k*31);
    // Compare every planted offset to a bit-at-a-time oracle, including
    // both endpoints, a duplicate, successor wrap and a crossing of bit 512.
    for(unsigned trial=0;trial<4;trial++){
        Result got={0}, ref={0};
        if(trial==1) memset(p,0,sizeof(p));
        if(trial==2) memset(p,255,sizeof(p));
        if(trial==3) for(unsigned a=0;a<sizeof(p);a++) p[a]=a*137+113;
        for(unsigned j=0;j<20;j++){
            unsigned i=j<16?504+j:(j==16?0:j==17?1020:j==18?1019:513);
            U w=read96(p+i/8,i%8);
            add(w,j,0); add((w+1)&MASK,j,1);
        }
        if(trial==1) add((MASK+1)&MASK,20,1);
        scan(p,0,512,1020,0,&got); scan(p+64,512,512,1020,0,&got);
        for(unsigned i=1;i<1020;i++) {
            U x=0;
            for(unsigned a=i;a<i+96;a++) x=2*x+((p[a/8]>>(7-a%8))&1);
            for(unsigned k=1;k<=size;k+=16) {
                ref.hits+=x==dict[k].value;
                ref.count40+=(x>>56)==(dict[k].value>>56);
            }
        }
        assert(got.tested==1019 && got.hits>=18 && got.hits==ref.hits &&
               got.count40==ref.count40 && got.best==96);
        reset();
    }
    mpz_t r,M,tmp,q;
    mpz_inits(r,M,tmp,q,NULL); mpz_set_ui(M,1000000007); mpz_set_ui(r,1);
    emit(p,128,r,M,tmp,q); emit(p+16,1024,r,M,tmp,q);
    uint64_t x=1;
    for(unsigned i=0;i<sizeof(p)*8;i++){
        x*=2;
        assert(((p[i/8]>>(7-i%8))&1)==(x>=1000000007));
        x%=1000000007;
    }
    assert(x==mpz_get_ui(r));
    mpz_clears(r,M,tmp,q,NULL);
    fprintf(stderr,"Planted words, endpoints, wrap, chunk boundary and division passed.\n");
}
static void inverse_power(mpz_t x,const mpz_t M) {
    mpz_set_ui(x,2); mpz_powm_ui(x,x,L,M);
    assert(mpz_invert(x,x,M));
}
// m=0 builds the dictionary. For m>0 the initial numerator is
// (3^m-2^m) * 2^(-L) mod 3^(D+m). Carry 128 bits between chunks.
static void run(unsigned m) {
    double t=now();
    mpz_t M,r,q,tmp;
    mpz_inits(M,r,q,tmp,NULL);
    mpz_ui_pow_ui(M,3,D+m);
    inverse_power(r,M);
    if(m){
        mpz_ui_pow_ui(q,3,m); mpz_set_ui(tmp,1); mpz_mul_2exp(tmp,tmp,m);
        mpz_sub(q,q,tmp); mpz_mul(r,r,q); mpz_mod(r,r,M);
    }
    unsigned char *p=malloc(BATCH/8+16);
    assert(p);
    emit(p,128,r,M,tmp,q);
    Result res={0};
    uint64_t stop=m?END:(uint64_t)N*R;
    for(uint64_t a=0;a<stop;a+=BATCH){
        emit(p+16,BATCH,r,M,tmp,q);
        if(m) scan(p,a,BATCH,stop,m,&res);
        else for(unsigned k=0;k<BATCH && a+k<stop;k+=R){
            unsigned b=HI-(unsigned)((a+k)/R);
            U y=read96(p+k/8,0);
            add(y,b,0); add((y+1)&MASK,b,1);
        }
        memcpy(p,p+BATCH/8,16);
    }
    free(p);
    mpz_clears(M,r,q,tmp,NULL);
    if(!m){
        assert(size==2*N*16);
        fprintf(stderr,"%u keys in %.2fs\n",N,now()-t);
        return;
    }
    assert(res.tested==END-1);
    results[m]=res;
    fprintf(stderr,"m=%02u windows=%"PRIu64" hits=%"PRIu64" longest=%u %.2fs\n",
            m,res.tested,res.hits,res.best,now()-t);
}
static void *worker(void *unused) {
    (void)unused;
    for(;;) {
        unsigned m=atomic_fetch_add(&next_m,1);
        if(m>last_m) return NULL;
        run(m);
    }
}
int main(int argc,char **argv) {
    test();
    if(argc==2 && !strcmp(argv[1],"--test")) return 0;
    if(argc!=4) {fprintf(stderr,"Usage: search96 first_m last_m workers\n");return 2;}
    unsigned first=atoi(argv[1]), threads=atoi(argv[3]);
    last_m=atoi(argv[2]);
    assert(first>=1 && first<=last_m && last_m<=50 && threads>=1 && threads<=16);
    assert((uint64_t)LO==MINQ/R && (uint64_t)HI==3853041847ULL/R);
    atomic_init(&next_m,first);
    run(0);
    pthread_t pool[16];
    for(unsigned i=0;i<threads;i++) assert(!pthread_create(&pool[i],NULL,worker,NULL));
    for(unsigned i=0;i<threads;i++) assert(!pthread_join(pool[i],NULL));
    puts("m,windows,matching40,matching96,longest,i,b,c");
    unsigned found=0;
    for(unsigned m=first;m<=last_m;m++) {
        Result r=results[m];
        assert(r.tested==END-1);
        printf("%u,%"PRIu64",%"PRIu64",%"PRIu64",%u,%"PRIu64",%u,%u\n",
                m,r.tested,r.count40,r.hits,r.best,r.at,r.b,r.c);
        found|=r.hits!=0;
    }
    return found?1:0;
}
