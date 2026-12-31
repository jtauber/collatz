/* Claude's numerical check of walks.md (A4) and (A5): two independent walks 0 < X < Y,
   killed at zero or on collision, steps +b_plus (prob pi) / -b_minus, both directions.
   Reports sup_t U_t (1+t)^2 / W and sup_t V_t (1+t)^1.5 / W for each start (uniformity),
   and the interior mass of (A5) times t^2 / W for starts with u, v-u >= d, v <= D sqrt(t). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define T 400
static double m[T + 2][T + 2], w[T + 2][T + 2];
int main(void) {
  double kap = log2(3), beta = kap - 1, p = 1 / kap, q = 1 - p;
  double us[] = {0.05, 0.5, 2, 8, 30, 120}; int gs[] = {1, 2, 5, 20, 80};
  double gA4u = 0, gA4v = 0, minA5 = 1e9;
  for (int dir = 0; dir < 2; dir++) {
    double bp = dir ? 1 : beta, bm = dir ? beta : 1, pip = dir ? q : p;  /* positive jump bp w.p. pip */
    printf("%s walk: +%.4f w.p. %.4f, -%.4f\n", dir ? "reversed" : "forward", bp, pip, bm);
    for (int iu = 0; iu < 6; iu++) for (int ig = 0; ig < 5; ig++) {
      double u = us[iu]; int g = gs[ig]; double v = u + g * kap;
      double W = (1 + u) * (1 + v) * (v - u) * (2 + u + v), sA4u = 0, sA4v = 0, a5 = -1;
      for (int i = 0; i <= T; i++) for (int j = 0; j <= T; j++) m[i][j] = 0;
      m[0][0] = 1;
      for (int k = 1; k <= T; k++) {
        for (int i = 0; i <= k; i++) for (int j = 0; j <= k; j++) w[i][j] = 0;
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) { double z = m[i][j]; if (z == 0) continue;
          for (int di = 0; di < 2; di++) for (int dj = 0; dj < 2; dj++) {
            int ni = i + di, nj = j + dj;
            double X = u + ni * kap - k * bm, Y = v + nj * kap - k * bm;
            if (X <= 0 || g + nj - ni <= 0) continue;            /* killed at zero or collision */
            w[ni][nj] += z * (di ? pip : 1 - pip) * (dj ? pip : 1 - pip); } }
        double U = 0, V = 0, I = 0, rt = sqrt((double)k);
        for (int i = 0; i <= k; i++) for (int j = 0; j <= k; j++) { m[i][j] = w[i][j]; if (w[i][j] == 0) continue;
          double X = u + i * kap - k * bm, Y = v + j * kap - k * bm;
          U += w[i][j]; V += w[i][j] * (1 + Y);
          if (X >= 0.15 * rt && Y - X >= 0.15 * rt && Y <= 4 * rt) I += w[i][j]; }
        double su = U * pow(1 + k, 2) / W, sv = V * pow(1 + k, 1.5) / W;
        if (su > sA4u) sA4u = su; if (sv > sA4v) sA4v = sv;
        if (k == T && u >= 0.5 && v - u >= 0.5 && v <= 3 * rt) a5 = I * (double)k * k / W;
      }
      if (sA4u > gA4u) gA4u = sA4u; if (sA4v > gA4v) gA4v = sA4v; if (a5 >= 0 && a5 < minA5) minA5 = a5;
      printf("  u=%6.2f gap=%3d*kappa  W=%.3e  sup U(1+t)^2/W %.4f  sup V(1+t)^1.5/W %.4f", u, g, W, sA4u, sA4v);
      if (a5 >= 0) printf("  (A5) interior*t^2/W at t=%d: %.4f", T, a5);
      printf("\n");
    }
  }
  printf("\nOVERALL (t <= %d, all starts, both directions): sup U(1+t)^2/W = %.4f, sup V(1+t)^1.5/W = %.4f, min (A5) interior*t^2/W = %.4f\n", T, gA4u, gA4v, minA5);
  return 0;
}
