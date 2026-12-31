/* Fourier sums for strict-positive words of length 334, ordered by zero count.
 * Build with -O3 -std=c11 -ffp-contract=off, never with fast-math.
 * Independent frequency ranges can be split on multiples of B.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <float.h>
#include <fenv.h>
#include <inttypes.h>
#if defined(__FAST_MATH__) || FLT_RADIX != 2 || DBL_MANT_DIG != 53 || FLT_EVAL_METHOD != 0
#error binary64 with strict arithmetic required
#endif
enum { M=334, Z=124, B=128, L=8, D=4194304, R=8192, S=16 };
typedef struct { double x,y; } complex_pair;
typedef struct { uint64_t angle; double x[L], y[L]; } step;
static complex_pair tab[4][R];
static int limit[M+1];
static step rotation[M+1][Z];
static double totals[Z][S];
static double x[Z][B], y[Z][B];

static inline complex_pair mult(complex_pair a, complex_pair b){
    return (complex_pair){a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x};
}
static inline complex_pair phase(uint64_t u){
    complex_pair a=mult(tab[0][u>>51], tab[1][(u>>38)&8191]);
    complex_pair b=mult(tab[2][(u>>25)&8191], tab[3][(u>>12)&8191]);
    return mult(a,b);
}
static void read_input(void){
    for(int j=0;j<4;j++)for(int k=0;k<R;k++){
        int64_t u,v;
        if(scanf("%"SCNd64" %"SCNd64,&u,&v)!=2) exit(3);
        tab[j][k]=(complex_pair){u*0x1p-60, v*0x1p-60};
    }
    for(int i=1;i<=M;i++){
        if(scanf("%d",&limit[i])!=1 || limit[i]<limit[i-1] ||
             limit[i]>limit[i-1]+1 || limit[i]>=Z) exit(4);
        for(int z=1;z<=limit[i];z++){
            step *a=&rotation[i][z];
            if(scanf("%"SCNu64,&a->angle)!=1) exit(5);
            for(int j=0;j<L;j++){
                complex_pair w=phase(a->angle*(uint64_t)(j+1));
                a->x[j]=w.x; a->y[j]=w.y;
            }
        }
    }
    if(limit[M]!=Z-1) exit(6);
}
static inline void advance(double *restrict dx, double *restrict dy,
                           const double *restrict px, const double *restrict py,
                           const step *restrict a, uint64_t base){
    complex_pair root=phase(a->angle*base);
    double rx[L],ry[L], sx=a->x[L-1],sy=a->y[L-1];
    for(int j=0;j<L;j++){
        rx[j]=root.x*a->x[j]-root.y*a->y[j];
        ry[j]=root.x*a->y[j]+root.y*a->x[j];
    }
    for(int t=0;t<B;t+=L){
        for(int j=0;j<L;j++){
            int b=t+j;
            double re=rx[j],im=ry[j];
            dx[b]+=px[b]*re-py[b]*im;
            dy[b]+=px[b]*im+py[b]*re;
            rx[j]=re*sx-im*sy;
            ry[j]=re*sy+im*sx;
        }
    }
}
int main(int argc, char **argv){
    if(argc!=3 || fegetround()!=FE_TONEAREST) return 1;
    int start=atoi(argv[1]), stop=atoi(argv[2]);
    if(start<0 || start>=stop || stop>D || start%B || stop%B) return 2;
    read_input();
    for(int h0=start;h0<stop;h0+=B){
        for(int z=0;z<Z;z++)for(int b=0;b<B;b++){ x[z][b]=(z==0); y[z][b]=0; }
        for(int i=1;i<=M;i++)for(int z=limit[i];z>=1;z--)
            advance(x[z],y[z],x[z-1],y[z-1],&rotation[i][z],(uint64_t)h0);
        for(int b=0;b<B;b++){
            int h=h0+b+1;
            if(h==D) continue;
            int k=__builtin_ctz((unsigned)h);
            if(k>=S) k=S-1;
            uint64_t c=((1ULL<<49)-1)/(3*h)+1;
            if(c>(1ULL<<33)) c=1ULL<<33;
            double weight=(double)(c+(1ULL<<27))*0x1p-48;
            for(int z=0;z<Z;z++){
                double mag=sqrt(x[z][b]*x[z][b]+y[z][b]*y[z][b]);
                totals[z][k]+=weight*mag;
            }
        }
        if((h0+B-start)%262144==0)
            fprintf(stderr,"range %d : %d / %d\n",start,h0+B,stop);
    }
    printf("%d %d\n",start,stop);
    for(int z=0;z<Z;z++){
        printf("%d",z);
        for(int j=0;j<S;j++) printf(" %a",totals[z][j]);
        puts("");
    }
    return 0;
}
