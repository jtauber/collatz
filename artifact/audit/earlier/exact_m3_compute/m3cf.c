// m3cf.c -- exact M3(B) = max k0+k1+k2 over odd s < 2^B, by closed-form 2-adic
// evaluation of every parity prefix of length B with at most five blocks.
//
// u = 3^{-1} in Z_2, U[k] = u^k mod 2^R.  For the parity pattern 1^k0 0^l0 1^k1 0^l1 ...
//   S1(k0,l0)       = -1 + 2^k0 u^k0 (1 - 2^l0)        parity 1^k0 0^l0 1^inf
//   S2(k0,l0,k1)    = S1 + 2^Q u^h   (Q=k0+l0+k1, h=k0+k1)   parity ... 1^k1 0^inf
//   sig(k0,l0,k1,l1)= S2 - 2^P u^h   (P=Q+l1)                parity ... 0^l1 1^inf
// The unique s < 2^B with a given B-prefix is the matching 2-adic number mod 2^B.
//   5 blocks 1^k0 0^l0 1^k1 0^l1 1^e (P<B):  total = B-l0-l1+z, z = v2(sig >> B)
//   4 blocks 1^k0 0^l0 1^k1 0^e   (Q<B):     z' = v2(S2 >> B), l1 = B-Q+z',
//                                            k2 = v2((S2 >> (B+z')) - u^h), total = h+k2
//   <= 3 blocks: s computed, three runs simulated exactly (multi-precision).
// Every window computation is exact; if a window runs out of bits, s is simulated exactly.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>
#include <sys/resource.h>
#include <stdatomic.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static int B, NL, R, NB, NTH = 1, VERIFY = 0, ALLREC = 0, FORCE = 0;
static u64 *U;
#define UK(k) (U + (size_t)(k) * NL)
#define HMAX 8192
#ifndef GUARD
#define GUARD 128
#endif

typedef struct { int type, k0, l0, k1, l1, k2, tot; } rec_t;
typedef struct {
  u64 *S1, *S2, *T, *x;
  long long hist[HMAX];
  rec_t *recs; size_t nrec, caprec;
  long long n[6], slow_cmp, slow_z5, t4_exh, exact, verified, vitems;
  int best, vf;
} ctx_t;

static void die(const char *m) { fprintf(stderr, "FATAL: %s (B=%d)\n", m, B); exit(2); }

// ---------- 2-adic (mod 2^R) helpers ----------
static inline u64 win64(const u64 *a, int pos) { // bits [pos,pos+64); needs 0<=pos, pos+64<=R
  int i = pos >> 6, sh = pos & 63;
  if (!sh) return a[i];
  return (a[i] >> sh) | (a[i + 1] << (64 - sh));
}
static inline u64 win64t(const u64 *a, int pos) { // bits >= R read as 0
  int i = pos >> 6, sh = pos & 63;
  u64 lo = i < NL ? a[i] : 0, hi = (i + 1 < NL) ? a[i + 1] : 0;
  if (!sh) return lo;
  return (lo >> sh) | (hi << (64 - sh));
}
static void set_m1(u64 *a) { for (int i = 0; i < NL; i++) a[i] = ~0ULL; }
static void addshl(u64 *acc, const u64 *a, int sh) {
  int w = sh >> 6, b = sh & 63; u64 c = 0;
  for (int i = w; i < NL; i++) {
    u64 v = b ? ((a[i - w] << b) | (i - w - 1 >= 0 ? a[i - w - 1] >> (64 - b) : 0)) : a[i - w];
    u128 t = (u128)acc[i] + v + c; acc[i] = (u64)t; c = (u64)(t >> 64);
  }
}
static void subshl(u64 *acc, const u64 *a, int sh) {
  int w = sh >> 6, b = sh & 63; u64 br = 0;
  for (int i = w; i < NL; i++) {
    u64 v = b ? ((a[i - w] << b) | (i - w - 1 >= 0 ? a[i - w - 1] >> (64 - b) : 0)) : a[i - w];
    u128 t = (u128)acc[i] - v - br; acc[i] = (u64)t; br = (u64)(t >> 64) ? 1 : 0;
  }
}
static int ctz_from(const u64 *a, int pos) { // zeros from bit pos; returns R-pos if all zero
  int z = 0;
  while (pos + z < R) {
    int p = pos + z, avail = R - p;
    u64 w = win64t(a, p);
    if (avail < 64) w &= (1ULL << avail) - 1;
    if (w) return z + __builtin_ctzll(w);
    z += avail < 64 ? avail : 64;
  }
  return z;
}

// ---------- exact integers (NB limbs) ----------
static void big_shr(u64 *a, int k) {
  int w = k >> 6, b = k & 63;
  for (int i = 0; i < NB; i++) {
    u64 lo = (i + w < NB) ? a[i + w] : 0, hi = (i + w + 1 < NB) ? a[i + w + 1] : 0;
    a[i] = b ? (lo >> b) | (hi << (64 - b)) : lo;
  }
}
static void big_add1(u64 *a) { for (int i = 0; i < NB; i++) if (++a[i]) return; die("add1 overflow"); }
static void big_sub1(u64 *a) { for (int i = 0; i < NB; i++) if (a[i]--) return; die("sub1 underflow"); }
static int big_ctz(const u64 *a) { for (int i = 0; i < NB; i++) if (a[i]) return 64 * i + __builtin_ctzll(a[i]); die("ctz of zero"); return -1; }
static void big_mulw(u64 *a, u64 m) {
  u64 c = 0;
  for (int i = 0; i < NB; i++) { u128 t = (u128)a[i] * m + c; a[i] = (u64)t; c = (u64)(t >> 64); }
  if (c) die("mul overflow");
}
static u64 P3S[41];
static void big_mul3k(u64 *a, int k) { while (k >= 40) { big_mulw(a, P3S[40]); k -= 40; } if (k) big_mulw(a, P3S[k]); }
// one run from odd x: returns k (odd steps) and l (even steps), x <- next odd start
static void big_run(u64 *x, int *k, int *l) {
  big_add1(x); *k = big_ctz(x); big_shr(x, *k); big_mul3k(x, *k); big_sub1(x);
  *l = big_ctz(x); big_shr(x, *l);
}
// exact three runs of s = a mod 2^B (a in 2-adic limbs)
static void sim3(ctx_t *C, const u64 *a, int t[5]) {
  u64 *x = C->x;
  memset(x, 0, NB * 8);
  for (int i = 0; i < NL && 64 * i < B; i++) x[i] = a[i];
  if (B % 64) x[B / 64] &= (1ULL << (B % 64)) - 1;
  for (int i = B / 64 + 1; i < NB; i++) x[i] = 0;
  if (!(x[0] & 1)) die("sim3: even s");
  int k, l;
  big_run(x, &k, &l); t[0] = k; t[1] = l;
  big_run(x, &k, &l); t[2] = k; t[3] = l;
  big_add1(x); t[4] = big_ctz(x);
  C->exact++;
}

// ---------- recording ----------
static void record(ctx_t *C, int type, int k0, int l0, int k1, int l1, int k2) {
  int tot = k0 + k1 + k2;
  if (tot <= B) return;
  if (tot >= HMAX) die("hist overflow");
  C->hist[tot]++;
  if (tot > C->best) C->best = tot;
  if (!ALLREC && tot < C->best - 2) return;
  if (C->nrec == C->caprec) {
    C->caprec = C->caprec ? 2 * C->caprec : 1024;
    C->recs = realloc(C->recs, C->caprec * sizeof(rec_t));
    if (!C->recs) die("oom");
  }
  C->recs[C->nrec++] = (rec_t){type, k0, l0, k1, l1, k2, tot};
}
static void eval_exact(ctx_t *C, int type, const u64 *a) {
  int t[5]; sim3(C, a, t); record(C, type, t[0], t[1], t[2], t[3], t[4]);
}

// ---------- type 4 ----------
static void type4(ctx_t *C, const u64 *S2, int k0, int l0, int k1) {
  int h = k0 + k1, Q = k0 + l0 + k1;
  const u64 *Uh = UK(h);
  int zp = ctz_from(S2, B), k2 = -1;
  if (zp < R - B) {
    int L = R - B - zp, base = B + zp; u64 br = 0;
    for (int i = 0; 64 * i < L; i++) {
      u64 xw = win64t(S2, base + 64 * i), uw = Uh[i];
      u128 tt = (u128)xw - uw - br; u64 d = (u64)tt; br = (u64)(tt >> 64) ? 1 : 0;
      int avail = L - 64 * i;
      if (avail < 64) d &= (1ULL << avail) - 1;
      if (d) { k2 = 64 * i + __builtin_ctzll(d); break; }
    }
  }
  if (k2 < 0 || (FORCE & 2)) { C->t4_exh++; int t[5]; sim3(C, S2, t);
    if (t[0] != k0 || t[1] != l0 || t[2] != k1) die("type4 exact mismatch");
    record(C, 4, t[0], t[1], t[2], t[3], t[4]); return; }
  int l1 = B - Q + zp;
  if (C->vf) { int t[5]; sim3(C, S2, t);
    if (t[0] != k0 || t[1] != l0 || t[2] != k1 || t[3] != l1 || t[4] != k2) {
      fprintf(stderr, "t4 %d %d %d: fast %d %d exact %d %d %d %d %d\n", k0, l0, k1, l1, k2, t[0], t[1], t[2], t[3], t[4]);
      die("type4 verify mismatch"); }
    C->verified++; }
  record(C, 4, k0, l0, k1, l1, k2);
}

// ---------- type 5 ----------
static int slow_cmp(const u64 *S2, const u64 *Uh, int P, int o) { // [S2 bits P..B) < [Uh bits 0..o)
  int top = o;
  while (top > 0) {
    int len = top >= 64 ? 64 : top, lo = top - len;
    u64 a = win64(S2, P + lo), c = win64(Uh, lo);
    if (len < 64) { u64 m = (1ULL << len) - 1; a &= m; c &= m; }
    if (a != c) return a < c;
    top = lo;
  }
  return 0;
}
// exact evaluation of one 5-block prefix via the full sigma (and exact simulation if needed)
static void type5_full(ctx_t *C, const u64 *S2, int k0, int l0, int k1, int l1, int fast_tot) {
  int h = k0 + k1, Q = k0 + l0 + k1, P = Q + l1;
  u64 *T = C->T; memcpy(T, S2, NL * 8); subshl(T, UK(h), P);
  int z = ctz_from(T, B), tot;
  if (z >= R - B || C->vf || (FORCE & 4)) {
    int t[5]; sim3(C, T, t);
    if (t[0] != k0 || t[1] != l0 || t[2] != k1 || t[3] != l1) die("type5 exact prefix mismatch");
    if (z < R - B && t[4] != B - P + z) die("type5 window vs exact mismatch");
    tot = t[0] + t[2] + t[4];
    if (C->vf) { if (fast_tot >= 0 && fast_tot != tot) die("type5 fast vs exact mismatch");
      if (fast_tot == -1 && tot > B) die("type5 fast missed a total > B"); C->verified++; }
    record(C, 5, t[0], t[1], t[2], t[3], t[4]);
    return;
  }
  tot = B - l0 - l1 + z;
  record(C, 5, k0, l0, k1, l1, tot - h);
}
static void type5(ctx_t *C, const u64 *S2, int k0, int l0, int k1) {
  int h = k0 + k1, Q = k0 + l0 + k1, lmax = B - Q - 1;
  const u64 *Uh = UK(h);
  u64 Sw = win64(S2, B), hiA = B >= 64 ? win64(S2, B - 64) : 0;
  int tau0 = l0 + 2; // tau = l0 + l1 + 1 at l1 = 1; total > B  <=>  z >= tau
  u64 mask = tau0 >= 64 ? ~0ULL : ((1ULL << tau0) - 1);
  for (int l1 = 1; l1 <= lmax; l1++, mask = (mask << 1) | 1) {
    int o = B - Q - l1;
    u64 d0 = Sw - win64(Uh, o);
    if ((d0 & mask) > 1) { if (C->vf) type5_full(C, S2, k0, l0, k1, l1, -1); continue; }
    int beta;
    if (o >= 64) {
      u64 hiC = win64(Uh, o - 64);
      if (hiA != hiC) beta = hiA < hiC; else { C->slow_cmp++; beta = slow_cmp(S2, Uh, Q + l1, o); }
    } else {
      u64 m = (1ULL << o) - 1, a = win64(S2, B - o) & m, c = Uh[0] & m; beta = a < c;
    }
    u64 d = d0 - (u64)beta;
    if (d & mask) { if (C->vf) type5_full(C, S2, k0, l0, k1, l1, -1); continue; }
    if (!d || (FORCE & 1)) { C->slow_z5++; type5_full(C, S2, k0, l0, k1, l1, -2); continue; }
    int z = __builtin_ctzll(d), tot = B - l0 - l1 + z;
    if (C->vf) type5_full(C, S2, k0, l0, k1, l1, tot);
    else record(C, 5, k0, l0, k1, l1, tot - h);
  }
}

// ---------- driver ----------
typedef struct { int k0, l0; } item_t;
static item_t *items; static size_t nitems; static atomic_size_t next_item;

static void work_item(ctx_t *C, int k0, int l0) {
  u64 *S1 = C->S1, *S2 = C->S2;
  C->vf = VERIFY == 1 || (VERIFY > 1 && ((unsigned)(k0 * 1000003u + l0 * 7919u) % (unsigned)VERIFY) == 0);
  C->vitems += C->vf;
  set_m1(S1); addshl(S1, UK(k0), k0); subshl(S1, UK(k0), k0 + l0);
  C->n[3]++; eval_exact(C, 3, S1);                         // 1^k0 0^l0 1^e
  for (int k1 = 1; k0 + l0 + k1 <= B - 1; k1++) {
    int h = k0 + k1, Q = k0 + l0 + k1;
    memcpy(S2, S1, NL * 8); addshl(S2, UK(h), Q);
    C->n[4]++; type4(C, S2, k0, l0, k1);                   // 1^k0 0^l0 1^k1 0^e
    C->n[5] += B - Q - 1; type5(C, S2, k0, l0, k1);       // 1^k0 0^l0 1^k1 0^l1 1^e
  }
}
static void *worker(void *arg) {
  ctx_t *C = arg;
  for (;;) {
    size_t i = atomic_fetch_add(&next_item, 1);
    if (i >= nitems) break;
    work_item(C, items[i].k0, items[i].l0);
  }
  return NULL;
}
static ctx_t *new_ctx(void) {
  ctx_t *C = calloc(1, sizeof(ctx_t));
  C->S1 = calloc(NL, 8); C->S2 = calloc(NL, 8); C->T = calloc(NL, 8); C->x = calloc(NB, 8);
  C->best = -1; return C;
}
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static int cmp_item(const void *a, const void *b) {
  const item_t *x = a, *y = b; int sx = x->k0 + x->l0, sy = y->k0 + y->l0;
  if (sx != sy) return sx - sy; return x->k0 - y->k0;
}
static int cmp_rec(const void *a, const void *b) {
  const rec_t *x = a, *y = b;
  if (x->tot != y->tot) return y->tot - x->tot;
  if (x->k0 != y->k0) return x->k0 - y->k0; if (x->l0 != y->l0) return x->l0 - y->l0;
  if (x->k1 != y->k1) return x->k1 - y->k1; if (x->l1 != y->l1) return x->l1 - y->l1;
  return x->k2 - y->k2;
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: m3cf B [threads] [verify] [allrec]\n"); return 1; }
  B = atoi(argv[1]); if (argc > 2) NTH = atoi(argv[2]); if (argc > 3) VERIFY = atoi(argv[3]);
  if (argc > 4) ALLREC = atoi(argv[4]);
  if (argc > 5) FORCE = atoi(argv[5]);
  if (B < 2 || B > 4000) die("B out of range");
  double t0 = now();
  NL = (B + GUARD + 63) / 64; R = 64 * NL;        // >= GUARD guard bits above B
  NB = (3 * B + 128 + 63) / 64 + 2;               // exact values < 2^(2.52 B + 1)
  P3S[0] = 1; for (int i = 1; i <= 40; i++) P3S[i] = P3S[i - 1] * 3;
  U = calloc((size_t)(B + 1) * NL, 8);
  // inv3 mod 2^R = 0xAA..AAB
  u64 *inv3 = calloc(NL, 8); for (int i = 0; i < NL; i++) inv3[i] = 0xAAAAAAAAAAAAAAAAULL; inv3[0] |= 1;
  UK(0)[0] = 1;
  for (int k = 1; k <= B; k++) {               // U[k] = U[k-1] * inv3 mod 2^R
    u64 *dst = UK(k); const u64 *src = UK(k - 1);
    for (int i = 0; i < NL; i++) { u64 c = 0;
      for (int j = 0; i + j < NL; j++) { u128 t = (u128)src[i] * inv3[j] + dst[i + j] + c; dst[i + j] = (u64)t; c = (u64)(t >> 64); } }
    // check 3*U[k] == U[k-1]
    u64 c = 0; for (int i = 0; i < NL; i++) { u128 t = (u128)dst[i] * 3 + c; if ((u64)t != src[i]) die("inverse check"); c = (u64)(t >> 64); }
  }
  ctx_t *C0 = new_ctx();
  // type 1: 1^B
  { u64 *a = C0->S1; set_m1(a); C0->n[1]++; eval_exact(C0, 1, a); }
  // type 2: 1^k0 0^e
  for (int k0 = 1; k0 <= B - 1; k0++) { u64 *a = C0->S1; set_m1(a); addshl(a, UK(k0), k0); C0->n[2]++; eval_exact(C0, 2, a); }
  // types 3..5 over items (k0,l0)
  nitems = 0; items = malloc(sizeof(item_t) * (size_t)B * B);
  for (int k0 = 1; k0 <= B - 2; k0++) for (int l0 = 1; k0 + l0 <= B - 1; l0++) items[nitems++] = (item_t){k0, l0};
  qsort(items, nitems, sizeof(item_t), cmp_item);
  atomic_store(&next_item, 0);
  ctx_t **Cs = malloc(sizeof(ctx_t *) * NTH); pthread_t *th = malloc(sizeof(pthread_t) * NTH);
  for (int t = 0; t < NTH; t++) { Cs[t] = new_ctx(); pthread_create(&th[t], NULL, worker, Cs[t]); }
  for (int t = 0; t < NTH; t++) pthread_join(th[t], NULL);
  // merge
  for (int t = 0; t < NTH; t++) { ctx_t *C = Cs[t];
    for (int i = 0; i < HMAX; i++) C0->hist[i] += C->hist[i];
    for (int i = 0; i < 6; i++) C0->n[i] += C->n[i];
    C0->slow_cmp += C->slow_cmp; C0->slow_z5 += C->slow_z5; C0->t4_exh += C->t4_exh; C0->exact += C->exact; C0->verified += C->verified; C0->vitems += C->vitems;
    for (size_t i = 0; i < C->nrec; i++) { if (C0->nrec == C0->caprec) { C0->caprec = C0->caprec ? 2 * C0->caprec : 1024; C0->recs = realloc(C0->recs, C0->caprec * sizeof(rec_t)); } C0->recs[C0->nrec++] = C->recs[i]; }
  }
  int M = -1; for (int i = 0; i < HMAX; i++) if (C0->hist[i]) M = i;
  double t1 = now();
  struct rusage ru; getrusage(RUSAGE_SELF, &ru);
  long long np = 0; for (int i = 1; i <= 5; i++) np += C0->n[i];
  printf("B %d R %d NB %d threads %d verify %d force %d\n", B, R, NB, NTH, VERIFY, FORCE);
  printf("prefixes %lld type1 %lld type2 %lld type3 %lld type4 %lld type5 %lld\n", np, C0->n[1], C0->n[2], C0->n[3], C0->n[4], C0->n[5]);
  printf("slow cmp %lld z5 %lld t4exh %lld exact_sims %lld verified %lld verified_items %lld of %zu guard %d\n", C0->slow_cmp, C0->slow_z5, C0->t4_exh, C0->exact, C0->verified, C0->vitems, nitems, R - B);
  printf("max %d\n", M);
  printf("count %d:%lld %d:%lld %d:%lld\n", M, C0->hist[M], M - 1, C0->hist[M - 1], M - 2, C0->hist[M - 2]);
  printf("hist"); for (int i = B + 1; i < HMAX; i++) if (C0->hist[i]) printf(" %d:%lld", i, C0->hist[i]); printf("\n");
  qsort(C0->recs, C0->nrec, sizeof(rec_t), cmp_rec);
  for (size_t i = 0; i < C0->nrec; i++) { rec_t *r = &C0->recs[i];
    if (ALLREC || r->tot >= M - 2) printf("rec %d %d %d %d %d %d %d\n", r->tot, r->type, r->k0, r->l0, r->k1, r->l1, r->k2); }
  printf("time wall %.3f user %.3f sys %.3f maxrss %ld\n", t1 - t0, ru.ru_utime.tv_sec + 1e-6 * ru.ru_utime.tv_usec,
         ru.ru_stime.tv_sec + 1e-6 * ru.ru_stime.tv_usec, (long)ru.ru_maxrss);
  return 0;
}
