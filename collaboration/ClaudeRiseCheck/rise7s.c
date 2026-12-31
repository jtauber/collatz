/* Claude's independent search for shorter.md / cycles.md §1 (31 Dec 2026).
   All odd x < 2^B whose first r rises of the shortcut map contain >= T0 odd steps.
   Meet in the middle on x+1 = sum_i 3^{-S_i}(2^{S_i+F_{i-1}} - 2^{S_i+F_i}) (mod 2^...),
   left = first three rise/fall pairs (6 transitions below B), right = later pairs
   after dividing by 2^f, sorted array + binary search (not buckets).
   Every candidate is checked forward; a brute-force mode compares small sizes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;
static int B, R, T0, M;          /* M = T0 + R - 4 : right modulus exponent */
static u128 inv3pow[200];
static u64 *rv; static size_t nrv, caprv;
static u64 *hits; static size_t nhits, caphits;

static int ctz128(u128 v){ u64 lo=(u64)v; if(lo) return __builtin_ctzll(lo); return 64+__builtin_ctzll((u64)(v>>64)); }
/* forward: odd-step count of the first r rises (capped), using exact steps */
static int rise_sum(u64 x0, int r){
  u128 x=x0; int s=0;
  for(int i=0;i<r;i++){
    int a=0; while(x&1){ x=(3*x+1)/2; a++; s++; if(s>200) return s; }
    if(a==0) return -1;               /* cannot happen at a rise start */
    while(!(x&1)) x/=2;
  }
  return s;
}
static void add_hit(u64 x){ if(nhits==caphits){caphits=caphits?2*caphits:1024; hits=realloc(hits,caphits*8);} hits[nhits++]=x; }
static void test(u64 x){ if(x>=((u64)1<<B) || !(x&1)) return; if(rise_sum(x,R)>=T0) add_hit(x); }

/* ---------- direct case: at most 5 transitions among the first B parities ---------- */
static int tr[16];
static void direct(int j, int lo){
  /* evaluate current transition set tr[0..j-1] */
  u128 L=0; int S=0,F=0;
  for(int k=0;k<j;k+=2){
    int open=tr[k]; int Si=open-F; S=Si;
    L += inv3pow[Si]*((u128)1<<open);
    if(k+1<j){ int cl=tr[k+1]; L -= inv3pow[Si]*((u128)1<<cl); F += cl-open; }
  }
  u128 mask=((u128)1<<B)-1; u128 y=L&mask; if(y==0) y=(u128)1<<B;
  test((u64)(y-1));
  if(j==5) return;
  for(int t=lo;t<B;t++){ tr[j]=t; direct(j+1,t+1); }
}

/* ---------- right side: exponents after removing 2^f, below M ---------- */
static int re[16];
static void right(int j, int lo, int Fh, u64 Rv){
  /* record current segment */
  if(nrv==caprv){ caprv=caprv?2*caprv:(1<<20); rv=realloc(rv,caprv*8); if(!rv){fprintf(stderr,"oom\n");exit(1);} }
  u64 mm = (M==64)?~(u64)0:(((u64)1<<M)-1);
  rv[nrv++]=Rv&mm;
  if(j==2*(R-4)) return;
  for(int e=lo;e<M;e++){
    re[j]=e;
    if(j%2==0){ /* opening of a pair: S_i = e - Fh */
      int Si=e-Fh; if(Si<1) continue;
      u64 c=(u64)inv3pow[Si];
      u64 nR=Rv + c*((u64)1<<e);
      /* the closing may be invisible: the segment ending here is recorded by the recursion */
      right(j+1,e+1,Fh,nR);
    } else {      /* closing: the same coefficient as the opening */
      int open=re[j-1]; int Si=open-Fh; u64 c=(u64)inv3pow[Si];
      u64 nR=Rv - c*((u64)1<<e);
      right(j+1,e+1,Fh+(e-open),nR);
    }
  }
}
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}

static size_t nleft, ncand, nd;
static void left(int j, int lo){
  if(j==6){
    int S1=tr[0], F1=tr[1]-tr[0], S2=tr[2]-F1, F2=F1+tr[3]-tr[2], S3=tr[4]-F2, f=F2+tr[5]-tr[4];
    u128 L = inv3pow[S1]*(((u128)1<<tr[0])-((u128)1<<tr[1]))
           + inv3pow[S2]*(((u128)1<<tr[2])-((u128)1<<tr[3]))
           + inv3pow[S3]*(((u128)1<<tr[4])-((u128)1<<tr[5]));
    nleft++;
    u64 ell = (u64)(L & (((u128)1<<f)-1));
    u64 mm = (M==64)?~(u64)0:(((u64)1<<M)-1);
    u64 Lp = (u64)(L>>f) & mm;
    u64 lo2 = (0-Lp)&mm, width = (u64)1<<(B-f);
    /* R in [lo2, lo2+width) modulo 2^M */
    u64 a=lo2, b=lo2+width;  /* b may exceed mm+1 */
    for(int pass=0;pass<2;pass++){
      u64 A,Bv; if(pass==0){A=a; Bv=(b>mm)?mm+1:b; if(M==64&&b<a) Bv=~(u64)0;} else { if(b<=mm+1 || M==64) break; A=0; Bv=b-(mm+1); }
      size_t l=0,h=nrv; while(l<h){size_t md=(l+h)/2; if(rv[md]<A) l=md+1; else h=md;}
      for(size_t k=l;k<nrv && rv[k]<Bv;k++){
        u64 w=(Lp+rv[k])&mm; u128 y=(u128)ell+((u128)w<<f);
        if(y==0 || y>((u128)1<<B)) continue;
        ncand++; test((u64)(y-1));
      }
    }
    return;
  }
  for(int t=lo;t<B;t++){ tr[j]=t; left(j+1,t+1); }
}

int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage: rise7 B r T0 [brute]\n");return 1;}
  B=atoi(argv[1]); R=atoi(argv[2]); T0=atoi(argv[3]); M=T0+R-4;
  if(M>64||B>62){fprintf(stderr,"size\n");return 1;}
  u128 inv3=1; for(int i=0;i<7;i++) inv3*=2-3*inv3;     /* Newton: 3*inv3 = 1 mod 2^128 */
  if((u128)3*inv3!=1){fprintf(stderr,"inv\n");return 1;}
  inv3pow[0]=1; for(int i=1;i<200;i++) inv3pow[i]=inv3pow[i-1]*inv3;
  if(argc>4){ /* brute force */
    for(u64 x=1;x<((u64)1<<B);x+=2) if(rise_sum(x,R)>=T0) add_hit(x);
  } else {
    direct(0,1); nd=nhits;
    right(0,1,0,0);
    qsort(rv,nrv,8,cmpu);
    left(0,1);
    fprintf(stderr,"left %zu right %zu candidates %zu\n",nleft,nrv,ncand);
  }

  { /* split: distinct direct hits, distinct join hits, intersection */
    u64 *a=malloc(nd*8+8), *b=malloc((nhits-nd)*8+8); memcpy(a,hits,nd*8); memcpy(b,hits+nd,(nhits-nd)*8);
    qsort(a,nd,8,cmpu); qsort(b,nhits-nd,8,cmpu);
    size_t na=0; for(size_t i=0;i<nd;i++) if(i==0||a[i]!=a[i-1]) a[na++]=a[i];
    size_t nb=0; for(size_t i=0;i<nhits-nd;i++) if(i==0||b[i]!=b[i-1]) b[nb++]=b[i];
    size_t c=0,i=0,j=0; while(i<na&&j<nb){ if(a[i]<b[j]) i++; else if(a[i]>b[j]) j++; else {c++;i++;j++;} }
    fprintf(stderr,"direct distinct %zu, join distinct %zu, both %zu, union %zu\n",na,nb,c,na+nb-c);
  }
  qsort(hits,nhits,8,cmpu);
  size_t n=0; for(size_t i=0;i<nhits;i++) if(i==0||hits[i]!=hits[i-1]) hits[n++]=hits[i];
  unsigned __int128 sum=0; int mx=0; int hist[64]={0};
  for(size_t i=0;i<n;i++){ sum+=hits[i]; int s=rise_sum(hits[i],R); if(s>mx)mx=s; if(s-T0<64) hist[s-T0]++; }
  printf("B=%d r=%d T0=%d: %zu starts, max %d, sum %llu%019llu, hist",B,R,T0,n,mx,
    (unsigned long long)(sum/10000000000000000000ULL),(unsigned long long)(sum%10000000000000000000ULL));
  for(int i=0;i<=mx-T0;i++) printf(" %d",hist[i]); printf("\n");
  if(getenv("DUMP")) for(size_t i=0;i<n;i++) printf("%llu\n",(unsigned long long)hits[i]);
  return 0;
}
