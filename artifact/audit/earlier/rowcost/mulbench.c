// time one n-bit x n-bit multiplication with GMP (CPU seconds), n from argv
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double cpu(void){struct timespec t;clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
int main(int argc,char**argv){
  for(int i=1;i<argc;i++){
    unsigned long k=(unsigned long)(atof(argv[i])/1.5849625007);
    mpz_t a,b,c; mpz_inits(a,b,c,NULL);
    mpz_ui_pow_ui(a,3,k); mpz_add_ui(b,a,12345);
    int reps=1; double t;
    for(;;){ double t0=cpu(); for(int r=0;r<reps;r++) mpz_mul(c,a,b); t=cpu()-t0; if(t>0.5||reps>=1<<20) break; reps*=4; }
    printf("{\"impl\": \"gmp\", \"nbits\": %zu, \"mul_s\": %.6g, \"reps\": %d}\n", mpz_sizeinbase(a,2), t/reps, reps);
    mpz_clears(a,b,c,NULL);
  }
}
