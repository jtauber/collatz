/* Cyclic histograms of positive prefixes, classified by number of zeros.
 * Inputs: r, grid bits, max zeros, first and last m, barrier-valid shifts.
 * Prefix sums and differences are exact signed 128-bit integers.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
typedef uint64_t U;
typedef __int128 W;
static U *v[16];
static U size[16];
static int G,T;
static void print128(W x){
    if(x>=10)print128(x/10);
    putchar('0'+(int)(x%10));
}
static void add(U *restrict dst, const U *restrict src, int h){
    int i;
    for(i=0;i<h;i++) dst[i]+=src[i+G-h];
    for(i=h;i<G;i++) dst[i]+=src[i-h];
}
static W small(W a,W b){return a<b?a:b;}
static W big(W a,W b){return a>b?a:b;}
static void measure(int m,int z,int r,int bits){
    /* Block ranges of the empirical discrepancy on the grid.
       For a width >=1/2^q the local bound uses adjacent blocks
       of length 4G/2^q, or the whole cycle if that is smaller. */
    W lo[65536],hi[65536];
    int qmax=r-T;
    if(qmax>16 || qmax<1 || bits<qmax+3) exit(4);
    int parts=1<<(qmax>2?qmax-2:0);
    int width=G/parts;
    W y=0;
    for(int k=0;k<parts;k++){
        W a=y,b=y;
        for(int i=k*width;i<(k+1)*width;i++){
            y+=(W)v[z][i]*G-size[z];
            a=small(a,y);
            b=big(b,y);
        }
        lo[k]=a; hi[k]=b;
    }
    if(y!=0)exit(5);
    printf("%d %d %d %d %"PRIu64,r,m,z,bits,size[z]);
    for(int q=qmax;q>=1;q--){
        W range=0;
        for(int k=0;k<parts;k++){
            int t=(k+1)%parts;
            range=big(range,big(hi[k],hi[t])-small(lo[k],lo[t]));
        }
        putchar(' '); print128(range);
        if(parts>1){
            parts/=2;
            for(int k=0;k<parts;k++){
                lo[k]=small(lo[2*k],lo[2*k+1]);
                hi[k]=big(hi[2*k],hi[2*k+1]);
            }
        }
    }
    putchar('\n');
}
int main(void){
    int r,bits,Z,start,end,first;
    if(scanf("%d%d%d%d%d%d%d",&r,&bits,&Z,&start,&end,&first,&T)!=7) return 1;
    if(bits>23||bits<10||Z<1||Z>9||end>350||end<start||first<1||first>Z) return 2;
    G=1<<bits;
    for(int z=1;z<=Z;z++){
        v[z]=calloc(G,sizeof(U));
        if(!v[z])return 3;
    }
    size[0]=1;
    for(int m=1;m<=end;m++){
        for(int z=Z;z>=1;z--){
            int h;
            if(scanf("%d",&h)!=1 || h>=G || h< -1) return 6;
            if(h<0)continue;
            if(z==1) v[z][h]++;
            else add(v[z],v[z-1],h);
            size[z]+=size[z-1];
        }
        if(m>=start)
            for(int z=first;z<=Z;z++) measure(m,z,r,bits);
    }
    return 0;
}
