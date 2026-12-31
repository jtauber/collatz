/* Independent finite checks for leading.md and radius.md.
   C11, one core, full triangular rows. No height cut, no estimated Doob law.
   Each bit pair of choices below is a geometric valuation kernel evaluated
   once forwards and once backwards. The terminal tests use the same path set. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

enum { EXP, LOW, FREE, CRIT, HIGH, TESTS };
typedef struct { double v[TESTS]; } Row;
static const char *names[] = {"Sharma", "lowest", "free", "sqrt(3)", "sqrt(6)"};
static double beta, p, q, variance;
static int top(int n) { return (int)floor(n*beta); }
static void require(int ok) { if (!ok) { fputs("check failed\n",stderr); exit(1); } }

/* At step n write height as frac(n*beta)+i. The geometric step to step
   n+1 sends i to i+carry-l with l>=0 of mass p*q^l. */
static void marginal(int r, int j, Row *out) {
    double *mass = calloc((size_t)top(j)+2, sizeof *mass);
    Row *b = calloc((size_t)top(r)+2, sizeof *b);
    require(mass && b);
    mass[0]=1;
    for (int n=1;n<=j;n++) {
        const int carry=top(n)-top(n-1);
        double sum=0;
        for (int i=top(n); i>=0; i--) {
            sum=q*sum+(i>=carry?p*mass[i-carry]:0);
            mass[i]=sum;
        }
    }
    const double frac=r*beta-top(r);
    const int mid=(int)lround(sqrt(3*variance*r)-frac);
    const int high=(int)lround(sqrt(6*variance*r)-frac);
    require(mid>0 && high<=top(r));
    for (int i=0;i<=top(r);i++)
        b[i]=(Row){{pow(2*q,frac+i), i==0, 1, i==mid, i==high}};
    Row total={{0}};
    for (int n=r;n>0;n--) {
        const int carry=top(n)-top(n-1);
        Row sum={{0}};
        for (int i=0;i<=top(n);i++) {
            for (int t=0;t<TESTS;t++) sum.v[t]=q*sum.v[t]+p*b[i].v[t];
            if (i>=carry) b[i-carry]=sum;
        }
        if (n-1==j) for (int i=0;i<=top(j);i++) for (int t=0;t<TESTS;t++) {
            out[i].v[t]=mass[i]*b[i].v[t];
            total.v[t]+=out[i].v[t];
        }
    }
    for (int t=0;t<TESTS;t++) {
        require(b[0].v[t]>0 && fabs(total.v[t]/b[0].v[t]-1)<1e-10);
        for (int i=0;i<=top(j);i++) out[i].v[t]/=total.v[t];
    }
    free(mass); free(b);
}

static void trial(int r,int j) {
    Row* a=calloc((size_t)top(j)+1,sizeof *a);
    Row* b=calloc((size_t)top(j)+1,sizeof *b);
    require(a && b);
    marginal(r,j,a); marginal(2*r,j,b);
    double event[TESTS]={0}, tv[TESTS]={0};
    for (int i=0;i<=top(j);i++) for (int t=0;t<TESTS;t++) {
        const double diff=(a[i].v[t]-b[i].v[t])*(2.0*r/j);
        tv[t]+=fabs(diff)/2;
        if (i+j*beta-top(j) <= sqrt(3*variance*j)) event[t]+=diff;
    }
    printf("%6d %4d",r,j);
    for (int t=0;t<TESTS;t++) printf("  %8.5f %+.5f",tv[t],event[t]);
    puts("");
    if (r>=4096 && j>2) {
        require(event[EXP]>0 && event[HIGH]<0 && event[FREE]>0);
        require(tv[CRIT]<tv[FREE] && tv[FREE]<tv[LOW]);
    }
    free(a); free(b);
}
int main(void) {
    beta=log2(3.0)-1; p=1/(1+beta); q=1-p; variance=beta*(1+beta);
    puts("Differences of prefix laws at r and 2r, scaled by 2r/j.");
    puts("First column per terminal law is TV. Second is signed mass on a^2 <= 3 variance j.");
    printf("     r    j");
    for (int t=0;t<TESTS;t++) printf("  %17s",names[t]);
    puts("");
    trial(512,2); trial(2048,2); trial(8192,2);
    trial(1024,32); trial(4096,64); trial(16384,128);
    puts("PASS");
    return 0;
}
