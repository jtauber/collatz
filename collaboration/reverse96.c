/*
 * Independent reverse scan for the 76-run search. Work from a known
 * final remainder, solving for low digits first. No forward division.
 * This program emits summary rows to compare against search96.c.
 */
#include <gmp.h>
#include <stdio.h>
#include <stdint.h>
#include <assert.h>
#include <string.h>
#include <stdlib.h>
#include <pthread.h>
#include <stdatomic.h>
#include <inttypes.h>
#if __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__ || defined(NDEBUG)
#error "This checker needs a little-endian host with assertions enabled"
#endif

typedef __uint128_t bits;
#ifdef EXTEND77
enum { first_key=18 };
#else
enum { first_key=391 };
#endif
static const bits mask=(((bits)1)<<96)-1;
enum { stride=1<<20, steps=3675, endbit=96, chunk=1<<20 };
#define LAST ((uint64_t)steps*stride-21)
#define HORIZON ((uint64_t)steps*stride+endbit)
typedef struct { bits word; int b,c,shift,next; } item;
static item table[60000];
static int buckets[1<<19], filled;
typedef struct { uint64_t count,hits,i; int longest,b,c; } row;
static row rows[51];
static atomic_int task;
static int maxm;
static void insert(bits w,int b,int c) {
    for(int s=0;s<8;s++){
        uint32_t key=(uint32_t)(w>>(64-s));
        int bucket=(key*UINT32_C(2654435761))>>13;
        assert(++filled<60000);
        table[filled]=(item){w,b,c,s,buckets[bucket]};
        buckets[bucket]=filled;
    }
}
// Given the remainder r at position k, reconstruct n preceding bits z.
// Require 0 <= z < 2^n and 2^n*r' = M*z+r. M is odd, so z is unique.
static void backwards(mpz_t r,const mpz_t M,const mpz_t neginv,
                      unsigned n,unsigned char *dest,mpz_t z) {
    mpz_mul(z,r,neginv);
    mpz_fdiv_r_2exp(z,z,n);
    mpz_addmul(r,z,M);
    assert(mpz_divisible_2exp_p(r,n));
    mpz_fdiv_q_2exp(r,r,n);
    assert(mpz_cmp(r,M)<0);
    size_t written;
    mpz_export(dest,&written,-1,1,0,0,z);
    assert(written<=n/8);
    memset(dest+written,0,n/8-written);
}
static void check(const unsigned char *src,uint64_t base,int m) {
    row *res=rows+m;
    for(unsigned u=0;u<chunk/8;u++) {
        uint32_t tag;
        memcpy(&tag,src+u+8,4);
        int bucket=(tag*UINT32_C(2654435761))>>13;
        for(int k=buckets[bucket];k;k=table[k].next) {
            item e=table[k];
            if((uint32_t)(e.word>>(64-e.shift))!=tag) continue;
            uint64_t j=base+u*8+e.shift;
            if(j>=HORIZON-96) continue;
            uint64_t i=HORIZON-96-j;
            if(i>LAST) continue;
            bits actual;
            memcpy(&actual,src+u,16);
            actual=(actual>>e.shift)&mask;
            bits diff=actual^e.word;
            if(diff>>56) continue;
            res->count++;
            int n=96;
            while(diff) { diff>>=1; n--; }
            if(n==96) {
                res->hits++;
                fprintf(stderr,"HIT %d %"PRIu64" %d %d\n",m,i,e.b,e.c);
            }
            if(n>res->longest){
                res->longest=n; res->i=i; res->b=e.b; res->c=e.c;
            }
        }
    }
}

static void generate(int m) {
    mpz_t M,inv,r,z,P,initial;
    mpz_inits(M,inv,r,z,P,initial,NULL);
    mpz_ui_pow_ui(M,3,661800+m);
    mpz_set_ui(P,1); mpz_mul_2exp(P,P,chunk);
    assert(mpz_invert(inv,M,P));
    mpz_sub(inv,P,inv);
    // HORIZON minus L is one stride plus 96 bits.
    if(!m) mpz_set_ui(initial,1);
    else {
        mpz_ui_pow_ui(initial,3,m);
        mpz_set_ui(z,1); mpz_mul_2exp(z,z,m);
        mpz_sub(initial,initial,z);
    }
    mpz_mul_2exp(r,initial,stride+endbit);
    mpz_mod(r,r,M);
    unsigned char *src=calloc(chunk/8+16,1);
    assert(src);
    backwards(r,M,inv,endbit,src,z);
    for(unsigned k=0;k<steps;k++){
        backwards(r,M,inv,chunk,src+endbit/8,z);
        if(k==0) assert(mpz_cmp(initial,r)==0); // remainder at L
        if(m) check(src,(uint64_t)k*chunk,m);
        else if(k>=first_key && k<=3674) {
            // Here i=L-kR. Its word starts R bits into this array.
            bits val=0;
            memcpy(&val,src+chunk/8,12);
            insert(val,k,0);
            insert((val+1)&mask,k,1);
        }
        memcpy(src,src+chunk/8,endbit/8);
    }
    free(src);
    mpz_clears(M,inv,r,z,P,initial,NULL);
    if(m) fprintf(stderr,"reverse m=%02d prefix40=%"PRIu64" best=%d\n",
                  m,rows[m].count,rows[m].longest);
    else assert(filled==(3675-first_key)*2*8);
}
static void *job(void *p) {
    (void)p;
    for(;;) {
        int m=atomic_fetch_add(&task,1);
        if(m>maxm) return NULL;
        generate(m);
    }
}
int main(int argc,char **argv){
    assert(argc==4);
    int start=atoi(argv[1]), n=atoi(argv[3]);
    maxm=atoi(argv[2]);
    assert(1<=start && start<=maxm && maxm<=50 && n>=1 && n<=16);
    atomic_init(&task,start);
    assert(HORIZON-96-(uint64_t)steps*chunk==0);
    generate(0);
    pthread_t pool[16];
    for(int i=0;i<n;i++) assert(!pthread_create(&pool[i],NULL,job,NULL));
    for(int i=0;i<n;i++) assert(!pthread_join(pool[i],NULL));
    puts("m,matching40,matching96,longest,i,b,c");
    int found=0;
    for(int m=start;m<=maxm;m++){
        row r=rows[m];
        printf("%d,%"PRIu64",%"PRIu64",%d,%"PRIu64",%d,%d\n",
               m,r.count,r.hits,r.longest,r.i,r.b,r.c);
        found|=r.hits!=0;
    }
    return found;
}
