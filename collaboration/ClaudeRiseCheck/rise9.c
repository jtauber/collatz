/* Claude's independent search for nine.md §1 (31 Dec 2026).
   Odd x, 1024 <= x < 2^43, x_1 >= 2^43, x_2..x_8 >= 2^46, S_7 <= 59.  Find all with S_9 >= 69.
   Split differs from nine.py: LEFT = first SIX rise/fall pairs (12 transitions below 43),
   RIGHT = pairs 7 and 8 with NO pruning; fewer than 12 visible transitions -> direct test.
   Pruning (complete pairs only), derived from the hypotheses: evens in falls 1..8 are
   >= 2^44, so x_i+1 <= 2^43 (3/2)^S_i 2^-F_i (1+2^-44)^F_i, giving
   F_1 <= floor(S_1 log2(3/2)) and F_i <= floor(S_i log2(3/2) - 3) for i >= 2.
   SMALL mode: replaces 43/46/1024/69/59 by small parameters and compares with brute force. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static int B, G, TGT, S7MAX, MR; static u64 XMIN;   /* x < 2^B, x_i >= 2^(B+G) for i>=2 */
static u128 ip[256]; static int fmax1[256], fmax2[256];
static u128 *rv; static size_t nrv, caprv; static u64 *hits; static size_t nh, ch;
static size_t ndirect, nleft, ncand, njoinhits; static int injoin;
static void addhit(u64 x){ if(nh==ch){ch=ch?2*ch:256;hits=realloc(hits,ch*8);} hits[nh++]=x; }
/* forward check of every hypothesis and the target */
static int fwd(u64 x0, int *s9out){
  if(x0<XMIN || x0>=((u64)1<<B) || !(x0&1)) return 0;
  u128 x=x0; int S=0;
  for(int i=1;i<=9;i++){
    while(x&1){ x=(3*x+1)/2; S++; if(S>400) return 0; }
    while(!(x&1)) x/=2;
    if(i==1 && x < ((u128)1<<B)) return 0;
    if(i>=2 && i<=8 && x < ((u128)1<<(B+G))) return 0;
    if(i==7 && S>S7MAX) return 0;
  }
  *s9out=S; return S>=TGT;
}
static void test(u64 x){ int s; ncand++; if(fwd(x,&s)){ addhit(x); if(injoin) njoinhits++; } }
static int tr[32];
static int pair_ok(int i, int S, int F){ return F <= (i==1 ? fmax1[S] : fmax2[S]); }
/* enumerate transition sets below B; pairs checked when complete */
static void dfs(int j, int lo, int S, int F, u128 L){
  /* j transitions so far; state after them */
  if(j<12){ /* direct case: the first B parities have exactly j transitions */
    u128 y=L & (((u128)1<<B)-1); if(y==0) y=(u128)1<<B; ndirect++; test((u64)(y-1));
  } else { /* join */
    nleft++; int f=F;
    u128 mask=((u128)1<<MR)-1;
    u128 ell=L & (((u128)1<<f)-1), Lp=(L>>f)&mask;
    u128 a=(0-Lp)&mask, w=(u128)1<<(B-f), b=a+w;
    for(int pass=0;pass<2;pass++){
      u128 A,Bv; if(pass==0){A=a; Bv=b>mask?mask+1:b;} else { if(b<=mask+1) break; A=0; Bv=b-(mask+1); }
      size_t l=0,h=nrv; while(l<h){size_t md=(l+h)/2; if(rv[md]<A) l=md+1; else h=md;}
      for(size_t k=l;k<nrv&&rv[k]<Bv;k++){ u128 ww=(Lp+rv[k])&mask; u128 y=ell+(ww<<f);
        if(y==0||y>((u128)1<<B)) continue; injoin=1; test((u64)(y-1)); injoin=0; }
    }
    return;
  }
  for(int t=lo;t<B;t++){
    if(j%2==0){ int Si=t-F; /* opening at S_i + F_{i-1} */
      dfs(j+1,t+1,Si,F,L+ip[Si]*((u128)1<<t));
    } else { int open=tr[j-1]; (void)open; int Fi=F+(t-tr[j-1]); int i=j/2+1;
      if(!pair_ok(i,S,Fi)) continue;   /* larger t only makes F_i larger */
      dfs(j+1,t+1,S,Fi,L-ip[S]*((u128)1<<t));
      continue;
    }
  }
}
/* wrapper so tr[] records positions */
static void dfs2(int j,int lo,int S,int F,u128 L);
static void dfs2(int j,int lo,int S,int F,u128 L){
  if(j<12){ u128 y=L&(((u128)1<<B)-1); if(y==0) y=(u128)1<<B; ndirect++; test((u64)(y-1)); }
  else { dfs(12,lo,S,F,L); return; }
  for(int t=lo;t<B;t++){
    tr[j]=t;
    if(j%2==0){ int Si=t-F; dfs2(j+1,t+1,Si,F,L+ip[Si]*((u128)1<<t)); }
    else { int Fi=F+(t-tr[j-1]); int i=j/2+1; if(!pair_ok(i,S,Fi)) break;
      dfs2(j+1,t+1,S,Fi,L-ip[S]*((u128)1<<t)); }
  }
}
/* right: pairs 7,8 after dividing by 2^f; exponents in [1,MR); no pruning */
static int re[8];
static void right(int j,int lo,int Fh,u128 Rv){
  if(nrv==caprv){caprv=caprv?2*caprv:(1<<16); rv=realloc(rv,caprv*16);} rv[nrv++]=Rv&(((u128)1<<MR)-1);
  if(j==4) return;
  for(int e=lo;e<MR;e++){ re[j]=e;
    if(j%2==0){ int Si=e-Fh; if(Si<1) continue; right(j+1,e+1,Fh,Rv+ip[Si]*((u128)1<<e)); }
    else { int Si=re[j-1]-Fh; right(j+1,e+1,Fh+(e-re[j-1]),Rv-ip[Si]*((u128)1<<e)); }
  }
}
static int cmp128(const void*a,const void*b){u128 x=*(u128*)a,y=*(u128*)b;return x<y?-1:x>y;}
static int cmp64(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  /* full: B=43 G=3 XMIN=1024 TGT=69 S7MAX=59 */
  B=43;G=3;XMIN=1024;TGT=69;S7MAX=59; int brute=0;
  if(argc>=6){B=atoi(argv[1]);G=atoi(argv[2]);XMIN=atoll(argv[3]);TGT=atoi(argv[4]);S7MAX=atoi(argv[5]); brute=argc>6;}
  MR=TGT+2;  /* S_9 + F_8 >= TGT + f + 2 */
  if(MR>100){fprintf(stderr,"MR\n");return 1;}
  u128 inv3=1; for(int i=0;i<7;i++) inv3*=2-3*inv3; if((u128)3*inv3!=1) return 2;
  ip[0]=1; for(int i=1;i<256;i++) ip[i]=ip[i-1]*inv3;
  long double l15=log2l(1.5L);
  for(int S=0;S<256;S++){ long double v1=S*l15, v2=S*l15-G;
    if(fabsl(v1-roundl(v1))<1e-9L && S>0) return 3;
    fmax1[S]=(int)floorl(v1); fmax2[S]=v2<0?-1:(int)floorl(v2); }
  if(brute){ for(u64 x=1;x<((u64)1<<B);x+=2){ int s; if(fwd(x,&s)) addhit(x);} }
  else {
    right(0,1,0,0); qsort(rv,nrv,16,cmp128);
    dfs2(0,1,0,0,0);
    fprintf(stderr,"right %zu, direct %zu, left %zu, candidates %zu, hits via join %zu\n",nrv,ndirect,nleft,ncand,njoinhits);
  }
  qsort(hits,nh,8,cmp64); size_t n=0; for(size_t i=0;i<nh;i++) if(!i||hits[i]!=hits[i-1]) hits[n++]=hits[i];
  unsigned long long sum=0; long tsum=0; int mx=0; u64 amx=0;
  for(size_t i=0;i<n;i++){ int s; fwd(hits[i],&s); sum+=hits[i]; if(s>mx){mx=s;amx=hits[i];}
    u128 x=hits[i]; long t=0; while(x!=1){ x=(x&1)?(3*x+1)/2:x/2; t++; if(t>100000) break; } tsum+=t;
    if(getenv("DUMP")) printf("%llu S9=%d hit1=%ld\n",(unsigned long long)hits[i],s,t); }
  printf("B=%d G=%d xmin=%llu tgt=%d s7max=%d: %zu starts, sum %llu, first-hit sum %ld, max S9 %d at %llu\n",
    B,G,(unsigned long long)XMIN,TGT,S7MAX,n,sum,tsum,mx,(unsigned long long)amx);
  return 0;
}
