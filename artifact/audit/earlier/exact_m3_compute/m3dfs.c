// m3dfs.c -- independent reference: bit-by-bit DFS over parity prefixes of length B with
// at most five blocks (the enumc.c method), multi-precision.
// State: r = s mod 2^j (exact), Y = T^j(r) mod 2^RY (low RY-j bits valid), h = #odd steps.
// Extending by parity bit p: bit j of r is t = (Y xor p)&1; if t: r += 2^j, Y += 3^h;
// then Y = (3Y+1)/2 (p=1) or Y/2 (p=0).  At depth B, Y = T^B(s) mod 2^G, G = RY-B >= 128.
// Leaf: 5 blocks: k2 = e + v2(Y+1); 4 blocks: l1 = e + v2(Y), k2 = v2(Y/2^v2(Y) + 1);
// <= 3 blocks or window exhausted: exact simulation of s = r.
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
#define MAXL 48
#define HMAX 8192
static int B, NLR, NLY, RY, G, NB, NTH = 1;
static u64 *P3;  // 3^h mod 2^RY
#define P3K(k) (P3 + (size_t)(k) * NLY)

typedef struct { int tot, nb, k0, l0, k1, l1, k2; } rec_t;
typedef struct {
  long long hist[HMAX], leaves, nodes, exact;
  rec_t *recs; size_t nrec, caprec; int best;
  u64 x[4 * MAXL];
} ctx_t;
static void die(const char *m) { fprintf(stderr, "FATAL: %s (B=%d)\n", m, B); exit(2); }

// exact integers
static void big_shr(u64 *a, int k) { int w = k >> 6, b = k & 63;
  for (int i = 0; i < NB; i++) { u64 lo = (i + w < NB) ? a[i + w] : 0, hi = (i + w + 1 < NB) ? a[i + w + 1] : 0; a[i] = b ? (lo >> b) | (hi << (64 - b)) : lo; } }
static void big_add1(u64 *a) { for (int i = 0; i < NB; i++) if (++a[i]) return; die("add1"); }
static void big_sub1(u64 *a) { for (int i = 0; i < NB; i++) if (a[i]--) return; die("sub1"); }
static int big_ctz(const u64 *a) { for (int i = 0; i < NB; i++) if (a[i]) return 64 * i + __builtin_ctzll(a[i]); die("ctz0"); return -1; }
static void big_mul3(u64 *a) { u64 c = 0; for (int i = 0; i < NB; i++) { u128 t = (u128)a[i] * 3 + c; a[i] = (u64)t; c = (u64)(t >> 64); } if (c) die("mul"); }
// one run, multiplying by 3 one step at a time (deliberately different from m3cf)
static void big_run(u64 *x, int *k, int *l) {
  big_add1(x); *k = big_ctz(x); big_shr(x, *k); for (int i = 0; i < *k; i++) big_mul3(x); big_sub1(x);
  *l = big_ctz(x); big_shr(x, *l);
}
static void sim3(ctx_t *C, const u64 *r, int t[5]) {
  u64 *x = C->x; memset(x, 0, NB * 8); memcpy(x, r, NLR * 8);
  int k, l; big_run(x, &k, &l); t[0] = k; t[1] = l; big_run(x, &k, &l); t[2] = k; t[3] = l;
  big_add1(x); t[4] = big_ctz(x); C->exact++;
}
static void record(ctx_t *C, int nb, int t[5]) {
  int tot = t[0] + t[2] + t[4];
  if (tot <= B) return;
  if (tot >= HMAX) die("hist");
  C->hist[tot]++; if (tot > C->best) C->best = tot;
  if (tot < C->best - 2) return;
  if (C->nrec == C->caprec) { C->caprec = C->caprec ? 2 * C->caprec : 1024; C->recs = realloc(C->recs, C->caprec * sizeof(rec_t)); }
  C->recs[C->nrec++] = (rec_t){tot, nb, t[0], t[1], t[2], t[3], t[4]};
}
// ctz of the low `avail` bits of a (G-bit window starting at bit 0); returns avail if all zero
static int ctz_low(const u64 *a, int avail) {
  for (int i = 0; 64 * i < avail; i++) { u64 w = a[i]; int rem = avail - 64 * i; if (rem < 64) w &= (1ULL << rem) - 1; if (w) return 64 * i + __builtin_ctzll(w); }
  return avail;
}
static void leaf(ctx_t *C, const u64 *r, const u64 *Y, int nb, const int *bl) {
  C->leaves++;
  int t[5];
  if (nb == 5 || nb == 4) {
    u64 w[MAXL]; memcpy(w, Y, NLY * 8);
    if (nb == 5) { // Y odd or even; k2 = e + v2(Y+1)
      for (int i = 0; i < NLY; i++) if (++w[i]) break;
      int z = ctz_low(w, G);
      if (z < G) { t[0] = bl[0]; t[1] = bl[1]; t[2] = bl[2]; t[3] = bl[3]; t[4] = bl[4] + z; record(C, nb, t); return; }
    } else {
      int z = ctz_low(w, G);
      if (z < G) {
        // v = Y >> z, valid G - z bits; k2 = v2(v+1)
        int wsh = z >> 6, bsh = z & 63; u64 v[MAXL];
        for (int i = 0; i < NLY; i++) { u64 lo = (i + wsh < NLY) ? w[i + wsh] : 0, hi = (i + wsh + 1 < NLY) ? w[i + wsh + 1] : 0; v[i] = bsh ? (lo >> bsh) | (hi << (64 - bsh)) : lo; }
        for (int i = 0; i < NLY; i++) if (++v[i]) break;
        int k2 = ctz_low(v, G - z);
        if (k2 < G - z) { t[0] = bl[0]; t[1] = bl[1]; t[2] = bl[2]; t[3] = bl[3] + z; t[4] = k2; record(C, nb, t); return; }
      }
    }
  }
  sim3(C, r, t);
  if (t[0] < bl[0] || (nb >= 2 && (t[0] != bl[0] || t[1] < bl[1]))) die("leaf prefix mismatch");
  record(C, nb, t);
}
static void dfs(ctx_t *C, int j, const u64 *r, const u64 *Y, int h, int nb, int last, int *bl) {
  C->nodes++;
  if (j == B) { leaf(C, r, Y, nb, bl); return; }
  u64 r2[MAXL], Y2[MAXL];
  for (int p = 0; p < 2; p++) {
    int nr = nb + (p != last); if (nr > 5) continue;
    memcpy(r2, r, NLR * 8); memcpy(Y2, Y, NLY * 8);
    if ((Y2[0] ^ (u64)p) & 1) {
      r2[j >> 6] |= 1ULL << (j & 63);
      const u64 *q = P3K(h); u64 c = 0;
      for (int i = 0; i < NLY; i++) { u128 tt = (u128)Y2[i] + q[i] + c; Y2[i] = (u64)tt; c = (u64)(tt >> 64); }
    }
    if (p) { u64 c = 1; for (int i = 0; i < NLY; i++) { u128 tt = (u128)Y2[i] * 3 + c; Y2[i] = (u64)tt; c = (u64)(tt >> 64); } }
    for (int i = 0; i < NLY; i++) Y2[i] = (Y2[i] >> 1) | (i + 1 < NLY ? Y2[i + 1] << 63 : 0);
    int save = nr <= 5 ? bl[nr - 1] : 0;
    if (nr != nb) bl[nr - 1] = 1; else bl[nr - 1]++;
    dfs(C, j + 1, r2, Y2, h + p, nr, p, bl);
    bl[nr - 1] = save;
  }
}
// work items: states at depth D
typedef struct { u64 r[MAXL], Y[MAXL]; int h, nb, last, bl[5]; } st_t;
static st_t *items; static size_t nitems, capitems; static atomic_size_t nexti; static int D;
static void gen(int j, const u64 *r, const u64 *Y, int h, int nb, int last, int *bl) {
  if (j == D) {
    if (nitems == capitems) { capitems = capitems ? 2 * capitems : 4096; items = realloc(items, capitems * sizeof(st_t)); }
    st_t *s = &items[nitems++]; memcpy(s->r, r, NLR * 8); memcpy(s->Y, Y, NLY * 8); s->h = h; s->nb = nb; s->last = last; memcpy(s->bl, bl, sizeof s->bl);
    return;
  }
  u64 r2[MAXL], Y2[MAXL];
  for (int p = 0; p < 2; p++) {
    int nr = nb + (p != last); if (nr > 5) continue;
    memcpy(r2, r, NLR * 8); memcpy(Y2, Y, NLY * 8);
    if ((Y2[0] ^ (u64)p) & 1) { r2[j >> 6] |= 1ULL << (j & 63); const u64 *q = P3K(h); u64 c = 0;
      for (int i = 0; i < NLY; i++) { u128 tt = (u128)Y2[i] + q[i] + c; Y2[i] = (u64)tt; c = (u64)(tt >> 64); } }
    if (p) { u64 c = 1; for (int i = 0; i < NLY; i++) { u128 tt = (u128)Y2[i] * 3 + c; Y2[i] = (u64)tt; c = (u64)(tt >> 64); } }
    for (int i = 0; i < NLY; i++) Y2[i] = (Y2[i] >> 1) | (i + 1 < NLY ? Y2[i + 1] << 63 : 0);
    int save = bl[nr - 1];
    if (nr != nb) bl[nr - 1] = 1; else bl[nr - 1]++;
    gen(j + 1, r2, Y2, h + p, nr, p, bl);
    bl[nr - 1] = save;
  }
}
static void *worker(void *arg) {
  ctx_t *C = arg;
  for (;;) { size_t i = atomic_fetch_add(&nexti, 1); if (i >= nitems) break;
    st_t *s = &items[i]; int bl[5]; memcpy(bl, s->bl, sizeof bl);
    dfs(C, D, s->r, s->Y, s->h, s->nb, s->last, bl); }
  return NULL;
}
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static int cmp_rec(const void *a, const void *b) { const rec_t *x = a, *y = b;
  if (x->tot != y->tot) return y->tot - x->tot; if (x->k0 != y->k0) return x->k0 - y->k0; if (x->l0 != y->l0) return x->l0 - y->l0;
  if (x->k1 != y->k1) return x->k1 - y->k1; if (x->l1 != y->l1) return x->l1 - y->l1; return x->k2 - y->k2; }

int main(int argc, char **argv) {
  B = atoi(argv[1]); if (argc > 2) NTH = atoi(argv[2]);
  double t0 = now();
  NLR = (B + 63) / 64 + 1; NLY = (B + 128 + 63) / 64; RY = 64 * NLY; G = RY - B;
  NB = (3 * B + 128 + 63) / 64 + 2;
  if (NB > 4 * MAXL || NLY > MAXL) die("MAXL");
  P3 = calloc((size_t)(B + 2) * NLY, 8); P3K(0)[0] = 1;
  for (int k = 1; k <= B + 1; k++) { u64 c = 0; for (int i = 0; i < NLY; i++) { u128 tt = (u128)P3K(k - 1)[i] * 3 + c; P3K(k)[i] = (u64)tt; c = (u64)(tt >> 64); } }
  D = B < 26 ? 1 : 22;
  u64 r[MAXL] = {0}, Y[MAXL] = {0}; r[0] = 1; Y[0] = 2;   // after first parity bit 1: r=1, T(1)=2
  int bl[5] = {1, 0, 0, 0, 0};
  gen(1, r, Y, 1, 1, 1, bl);
  ctx_t **Cs = calloc(NTH, sizeof(ctx_t *)); pthread_t *th = calloc(NTH, sizeof(pthread_t));
  for (int t = 0; t < NTH; t++) { Cs[t] = calloc(1, sizeof(ctx_t)); Cs[t]->best = -1; pthread_create(&th[t], NULL, worker, Cs[t]); }
  for (int t = 0; t < NTH; t++) pthread_join(th[t], NULL);
  ctx_t *C0 = Cs[0];
  for (int t = 1; t < NTH; t++) { ctx_t *C = Cs[t];
    for (int i = 0; i < HMAX; i++) C0->hist[i] += C->hist[i];
    C0->leaves += C->leaves; C0->nodes += C->nodes; C0->exact += C->exact;
    for (size_t i = 0; i < C->nrec; i++) { if (C0->nrec == C0->caprec) { C0->caprec = C0->caprec ? 2 * C0->caprec : 1024; C0->recs = realloc(C0->recs, C0->caprec * sizeof(rec_t)); } C0->recs[C0->nrec++] = C->recs[i]; } }
  int M = -1; for (int i = 0; i < HMAX; i++) if (C0->hist[i]) M = i;
  double t1 = now(); struct rusage ru; getrusage(RUSAGE_SELF, &ru);
  printf("B %d RY %d NB %d threads %d dfs\n", B, RY, NB, NTH);
  printf("prefixes %lld\nnodes %lld\nslow exact_sims %lld\n", C0->leaves, C0->nodes + (long long)nitems, C0->exact);
  printf("max %d\ncount %d:%lld %d:%lld %d:%lld\n", M, M, C0->hist[M], M - 1, C0->hist[M - 1], M - 2, C0->hist[M - 2]);
  printf("hist"); for (int i = B + 1; i < HMAX; i++) if (C0->hist[i]) printf(" %d:%lld", i, C0->hist[i]); printf("\n");
  qsort(C0->recs, C0->nrec, sizeof(rec_t), cmp_rec);
  for (size_t i = 0; i < C0->nrec; i++) { rec_t *q = &C0->recs[i]; if (q->tot >= M - 2) printf("rec %d %d %d %d %d %d %d\n", q->tot, q->nb, q->k0, q->l0, q->k1, q->l1, q->k2); }
  printf("time wall %.3f user %.3f sys %.3f maxrss %ld\n", t1 - t0, ru.ru_utime.tv_sec + 1e-6 * ru.ru_utime.tv_usec, ru.ru_stime.tv_sec + 1e-6 * ru.ru_stime.tv_usec, (long)ru.ru_maxrss);
  return 0;
}
