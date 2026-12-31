/* Integer-only positive-word transform using the odd-position formula.
 * Each worker takes one range (1..D/4, etc). Arithmetic right shifts.
 */
#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <stdlib.h>
#if (-1 >> 1) != -1
#error arithmetic signed shift required
#endif
typedef int64_t I;
typedef __int128 W;
typedef unsigned __int128 U;
enum { F=60,B=256,M=334,Z=124,D=4194304 };
#define UNIT ((I)1<<F)
typedef struct { I x,y; } pair;
typedef struct { pair delta, block, anchor; I beta; } term;
static term factors[M+1][Z];
static int lim[M+1];
static pair row[Z+1][B];
static U sums[Z][16];
static inline pair mul(pair a, pair b){
    return (pair){(I)(((W)a.x*b.x-(W)a.y*b.y)>>F),
                  (I)(((W)a.x*b.y+(W)a.y*b.x)>>F)};
}
static inline pair update(pair a,pair b,pair w,I beta){
    return (pair){(I)(((W)a.x*w.x-(W)a.y*w.y+(W)b.x*beta)>>F),
                  (I)(((W)a.x*w.y+(W)a.y*w.x+(W)b.y*beta)>>F)};
}
static inline void combine(pair *restrict a, const pair *restrict b, term *p){
    pair w=p->anchor, delta=p->delta;
    I beta=p->beta;
    p->anchor=mul(w,p->block);
    for(int q=0;q<B;q++){
        a[q]=update(a[q],b[q],w,beta);
        w=mul(w,delta);
    }
}
static uint64_t ceil_length(pair p){
    U a=(U)((W)p.x*p.x+(W)p.y*p.y);
    if(!a) return 0;
    uint64_t high=(uint64_t)(a>>64);
    int l=high ? 128-__builtin_clzll(high) : 64-__builtin_clzll((uint64_t)a);
    uint64_t x=(uint64_t)1 << ((l+1)/2);
    for(;;){
        uint64_t y=(x+(uint64_t)(a/x))>>1;
        if(y>=x) return x+((U)x*x < a);
        x=y;
    }
}
static pair read_pair(void){
    pair v;
    if(scanf("%"SCNd64" %"SCNd64,&v.x,&v.y)!=2) exit(4);
    return v;
}
int main(int argc, char **argv){
    if(argc!=3) return 2;
    int start=atoi(argv[1]), stop=atoi(argv[2]);
    if(start<0 || start>=stop || start%B || stop%B || stop>D || stop-start>D/4) return 3;
    for(int i=1;i<=M;i++){
        if(scanf("%d",&lim[i])!=1 || lim[i]<lim[i-1] || lim[i]>=Z || lim[i]>lim[i-1]+1) return 5;
        for(int z=0;z<=lim[i-1];z++){
            term *p=&factors[i][z];
            if(scanf("%"SCNd64,&p->beta)!=1) return 6;
            p->delta=read_pair();
            p->block=read_pair();
            p->anchor=read_pair();
        }
    }
    for(int u=start;u<stop;u+=B){
        for(int q=0;q<B;q++) row[1][q]=(pair){UNIT,0};
        for(int i=1;i<=M;i++){
            int old=lim[i-1];
            if(lim[i]>old)
                for(int q=0;q<B;q++) row[old+2][q]=row[old+1][q];
            for(int z=old;z>=0;z--)
                combine(row[z+1],row[z],&factors[i][z]);
        }
        for(int q=0;q<B;q++){
            int h=u+q+1;
            if(h==D) continue;
            int k=__builtin_ctz((unsigned)h);
            if(k>15) k=15;
            uint64_t v=(((uint64_t)1<<49)+(3*h-1))/(3*h);
#ifdef EXTRA
            v=v>((uint64_t)1<<33) ? v-((uint64_t)1<<33) : 0;
#else
            if(v>((uint64_t)1<<33)) v=((uint64_t)1<<33);
            v+=((uint64_t)1<<27);
#endif
            for(int z=0;z<Z;z++) sums[z][k]+=(U)ceil_length(row[z+1][q])*v;
        }
        if((u+B-start)%262144==0) fprintf(stderr,"%d..%d/%d\n",start,u+B,stop);
    }
    printf("%d %d\n",start,stop);
    for(int z=0;z<Z;z++){
        printf("%d",z);
        for(int j=0;j<16;j++)
            printf(" %016" PRIx64 "%016" PRIx64,(uint64_t)(sums[z][j]>>64),(uint64_t)sums[z][j]);
        puts("");
    }
    return 0;
}
