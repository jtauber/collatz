/* Independent check of SharpLanding: for k = 50 and 51, list every d in [1, D) with
   (-2^-d mod 3^k) < 2^48, by walking r_d = r_{d-1}/2 mod 3^k from r_0 = 3^k - 1.
   No words or windows: one 128-bit halving per d. */
#include <stdio.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(void){
  const uint64_t D = 10439860591ULL;            /* d < D */
  u128 M50 = 1, M51; for (int i=0;i<50;i++) M50 *= 3; M51 = M50*3;
  const u128 LIM = ((u128)1) << 48;
  u128 r50 = M50 - 1, r51 = M51 - 1;
  long hits50 = 0, hits51 = 0;
  for (uint64_t d = 1; d < D; d++) {
    r50 = (r50 & 1) ? (r50 + M50) >> 1 : r50 >> 1;
    r51 = (r51 & 1) ? (r51 + M51) >> 1 : r51 >> 1;
    if (r50 < LIM) { hits50++; printf("k=50 d=%llu t=%llu %s\n", (unsigned long long)d, (unsigned long long)r50, (r50&1)?"odd":"even"); }
    if (r51 < LIM) { hits51++; printf("k=51 d=%llu t=%llu %s\n", (unsigned long long)d, (unsigned long long)r51, (r51&1)?"odd":"even"); }
  }
  /* sanity: r_D-1 must equal -2^-(D-1) mod 3^50; print low bits for cross-check in Python */
  printf("hits50=%ld hits51=%ld final50=%llu:%llu\n", hits50, hits51, (unsigned long long)(r50>>64), (unsigned long long)r50);
  return 0;
}
