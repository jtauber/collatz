#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

/*
 * Standalone rigorous integer-bracketed verifier for COLLATZ_GEMINI.md (Lemma 3 & Tier A).
 * Compile: cc -O3 syracuse_lq_audit.c -lm -o /tmp/syracuse_lq_audit
 * Run:     /tmp/syracuse_lq_audit 15    (takes ~15 s single-threaded, ~1.2 GB RAM)
 *          /tmp/syracuse_lq_audit 14    (takes ~3 s single-threaded, ~400 MB RAM)
 *
 * Fixed-point scale S = 2^60: every probability p is rigorously bracketed by
 *   lo / 2^60 <= p <= hi / 2^60,  with 0 <= lo <= hi <= 2^60.
 * At p_0 = 1/2, the cyclic IIR recursion on (Z/3^{r+1}Z)* is exact integer shift:
 *   n_lo = (acc_lo + A_lo) >> 1          (exact floor)
 *   n_hi = (acc_hi + A_hi + 1) >> 1      (exact ceiling)
 * Wraparound is rigorously bounded pointwise for every e in [0, ord2).
 * Sums over u' in [0, M) use 65536-element block summation (worst-case Higham relative
 * error < 1e-11), padded by a 1e-7 safety factor for [lo, hi] reporting.
 */

#define SCALE_BITS 60
#define SCALE_ONE  ((uint64_t)1ULL << SCALE_BITS)
#define BLOCK_SZ   65536

static inline uint64_t wrap_lo(uint64_t acc_lo, int64_t ord2) {
    if (ord2 <= 62) {
        __uint128_t num = ((__uint128_t)acc_lo) << ord2;
        __uint128_t den = (((__uint128_t)1) << ord2) - 1;
        return (uint64_t)(num / den);
    }
    return acc_lo;
}

static inline uint64_t wrap_hi(uint64_t acc_hi, int64_t ord2) {
    if (acc_hi == 0) return 0;
    if (ord2 <= 62) {
        __uint128_t num = ((__uint128_t)acc_hi) << ord2;
        __uint128_t den = (((__uint128_t)1) << ord2) - 1;
        return (uint64_t)((num + den - 1) / den);
    }
    // ord2 >= 63 and acc_hi <= 2^60 => acc_hi / (2^{ord2} - 1) < 1
    return acc_hi + 1;
}

static inline double safe_pow_hi(double x, double a) {
    return (x <= 0.0) ? 0.0 : pow(x, a) * (1.0 + 1e-12);
}

static inline double safe_pow_lo(double x, double a) {
    if (x <= 0.0) return 0.0;
    double v = pow(x, a) * (1.0 - 1e-12);
    return (v > 0.0) ? v : 0.0;
}

int main(int argc, char **argv) {
    int rmax = 15;
    if (argc > 1) rmax = atoi(argv[1]);
    if (rmax < 1 || rmax > 16) {
        fprintf(stderr, "Usage: %s [rmax in 1..16]\n", argv[0]);
        return 1;
    }

    const double qs[8] = {1.0005, 1.001, 1.002, 1.005, 1.01, 1.02, 1.05, 1.50};
    const int nq = 8;

    // r = 1: M = 3^2 = 9, ord_prev = 2*3^1 = 6, inv2 = 5 mod 9
    int64_t M = 9, ord_prev = 6;
    uint64_t *prevE_lo = calloc(ord_prev, sizeof(uint64_t));
    uint64_t *prevE_hi = calloc(ord_prev, sizeof(uint64_t));
    uint64_t *prevO_lo = calloc(ord_prev, sizeof(uint64_t));
    uint64_t *prevO_hi = calloc(ord_prev, sizeof(uint64_t));
    int64_t *prevP = malloc(ord_prev * sizeof(int64_t));
    int64_t cur = 1, inv2 = 5;
    for (int64_t e = 0; e < ord_prev; e++) { prevP[e] = cur; cur = (cur * inv2) % M; }
    for (int a = 1; a <= 6; a++) {
        __uint128_t num = ((__uint128_t)1 << (6 - a + SCALE_BITS));
        uint64_t wlo = (uint64_t)(num / 63);
        uint64_t whi = (uint64_t)((num + 62) / 63);
        if (a % 2 == 0) { prevE_lo[a % 6] += wlo; prevE_hi[a % 6] += whi; }
        else            { prevO_lo[a % 6] += wlo; prevO_hi[a % 6] += whi; }
    }

    double L_lo[17][8], L_hi[17][8], Lt_lo[17][8], Lt_hi[17][8];
    double S1_hi[17][8], S2_hi[17][8], Mat_hi[17][8][2][2];

    printf("=== Rigorous Fixed-Point (2^60) Audit of Lemma 3 up to r=%d ===\n", rmax);
    for (int r = 1; r <= rmax; r++) {
        int64_t Mr = M / 3;
        __uint128_t sum_lo = 0, sum_hi = 0;
        uint64_t max_gap = 0;
        for (int64_t i = 0; i < ord_prev; i++) {
            sum_lo += prevE_lo[i] + prevO_lo[i];
            sum_hi += prevE_hi[i] + prevO_hi[i];
            uint64_t g1 = prevE_hi[i] - prevE_lo[i];
            uint64_t g2 = prevO_hi[i] - prevO_lo[i];
            if (g1 > max_gap) max_gap = g1;
            if (g2 > max_gap) max_gap = g2;
        }
        if (sum_lo > SCALE_ONE || sum_hi < SCALE_ONE) {
            fprintf(stderr, "FATAL: probability conservation failed at r=%d\n", r);
            return 2;
        }
        const double invS = 1.0 / (double)SCALE_ONE;

        // Exact L_r and (S_r^{(1)}, S_r^{(2)}) for self-test (r <= 12)
        if (r <= 12) {
            uint64_t *nu_lo = calloc(Mr, sizeof(uint64_t));
            uint64_t *nu_hi = calloc(Mr, sizeof(uint64_t));
            for (int64_t i = 0; i < ord_prev; i++) {
                int64_t u = prevP[i] % Mr;
                nu_lo[u] += prevE_lo[i] + prevO_lo[i];
                nu_hi[u] += prevE_hi[i] + prevO_hi[i];
            }
            for (int qi = 0; qi < nq; qi++) {
                double q = qs[qi];
                double slo = 0.0, shi = 0.0, s1 = 0.0, s2 = 0.0;
                for (int64_t u0 = 0; u0 < Mr; u0 += BLOCK_SZ) {
                    int64_t u1 = (u0 + BLOCK_SZ < Mr) ? u0 + BLOCK_SZ : Mr;
                    double blo = 0.0, bhi = 0.0, b1 = 0.0, b2 = 0.0;
                    for (int64_t u = u0; u < u1; u++) {
                        if (nu_hi[u] > 0) {
                            blo += safe_pow_lo((double)nu_lo[u] * invS, q);
                            double vhi = safe_pow_hi((double)nu_hi[u] * invS, q);
                            bhi += vhi;
                            if (u % 3 == 1) b1 += vhi;
                            else if (u % 3 == 2) b2 += vhi;
                        }
                    }
                    slo += blo; shi += bhi; s1 += b1; s2 += b2;
                }
                double mf_lo = safe_pow_lo((double)Mr, q - 1.0) * (1.0 - 1e-7);
                double mf_hi = safe_pow_hi((double)Mr, q - 1.0) * (1.0 + 1e-7);
                L_lo[r][qi] = mf_lo * slo;
                L_hi[r][qi] = mf_hi * shi;
                S1_hi[r][qi] = mf_hi * s1;
                S2_hi[r][qi] = mf_hi * s2;
            }
            free(nu_lo); free(nu_hi);
        }

        // Compute W_r^{(1)}, W_r^{(2)}, scalar \tilde{L}_r, and 2x2 matrix M^{(r)}
        if (r <= 12 || r >= rmax - 2) {
            uint64_t *W1_lo = calloc(M, sizeof(uint64_t));
            uint64_t *W1_hi = calloc(M, sizeof(uint64_t));
            uint64_t *W2_lo = calloc(M, sizeof(uint64_t));
            uint64_t *W2_hi = calloc(M, sizeof(uint64_t));
            for (int64_t i = 0; i < ord_prev; i++) {
                int64_t c = prevP[i];
                int64_t u1 = (c + Mr) % M, u2 = (c + 2 * Mr) % M;
                W1_lo[u1] += prevE_lo[i]; W1_hi[u1] += prevE_hi[i];
                W2_lo[u1] += prevO_lo[i]; W2_hi[u1] += prevO_hi[i];
                W2_lo[u2] += prevE_lo[i]; W2_hi[u2] += prevE_hi[i];
                W1_lo[u2] += prevO_lo[i]; W1_hi[u2] += prevO_hi[i];
            }
            double deriv1 = 0.0, deriv2 = 0.0;
            for (int64_t u0 = 0; u0 < M; u0 += BLOCK_SZ) {
                int64_t u1 = (u0 + BLOCK_SZ < M) ? u0 + BLOCK_SZ : M;
                double d1 = 0.0, d2 = 0.0;
                for (int64_t u = u0; u < u1; u++) {
                    uint64_t whi = W1_hi[u] + W2_hi[u];
                    if (whi > 0) {
                        double lw = log((double)whi * invS) / log(3.0);
                        d1 += ((double)W1_hi[u] * invS) * lw;
                        d2 += ((double)W2_hi[u] * invS) * lw;
                    }
                }
                deriv1 += d1; deriv2 += d2;
            }
            double b_q1 = 1.0 + ((deriv1 > deriv2) ? deriv1 : deriv2) / (double)r;
            double higham = (BLOCK_SZ + (double)M / BLOCK_SZ) * 1.12e-16;
            printf("r=%2d (sum_gap=%.2e, max_ulp=%llu, higham<%.1e, q->1+: %.6f)\n",
                   r, (double)(sum_hi - sum_lo) * invS, (unsigned long long)max_gap, higham, b_q1);

            for (int qi = 0; qi < nq; qi++) {
                double q = qs[qi];
                double m_lo[2][2] = {{0,0},{0,0}}, m_hi[2][2] = {{0,0},{0,0}};
                for (int64_t u0 = 0; u0 < M; u0 += BLOCK_SZ) {
                    int64_t u1 = (u0 + BLOCK_SZ < M) ? u0 + BLOCK_SZ : M;
                    double bl[2][2] = {{0,0},{0,0}}, bh[2][2] = {{0,0},{0,0}};
                    for (int64_t u = u0; u < u1; u++) {
                        uint64_t whi = W1_hi[u] + W2_hi[u];
                        if (whi > 0) {
                            int t = (u % 3 == 1) ? 0 : 1;
                            double wq1_hi = safe_pow_hi((double)whi * invS, q - 1.0);
                            bh[t][0] += wq1_hi * ((double)W1_hi[u] * invS);
                            bh[t][1] += wq1_hi * ((double)W2_hi[u] * invS);
                            uint64_t wlo = W1_lo[u] + W2_lo[u];
                            if (wlo > 0) {
                                double wq1_lo = safe_pow_lo((double)wlo * invS, q - 1.0);
                                bl[t][0] += wq1_lo * ((double)W1_lo[u] * invS);
                                bl[t][1] += wq1_lo * ((double)W2_lo[u] * invS);
                            }
                        }
                    }
                    for (int t = 0; t < 2; t++)
                        for (int s = 0; s < 2; s++) {
                            m_lo[t][s] += bl[t][s]; m_hi[t][s] += bh[t][s];
                        }
                }
                double mf_lo = safe_pow_lo((double)Mr, q - 1.0) * (1.0 - 1e-7);
                double mf_hi = safe_pow_hi((double)Mr, q - 1.0) * (1.0 + 1e-7);
                for (int t = 0; t < 2; t++)
                    for (int s = 0; s < 2; s++)
                        Mat_hi[r][qi][t][s] = mf_hi * m_hi[t][s];

                double col0_hi = Mat_hi[r][qi][0][0] + Mat_hi[r][qi][1][0];
                double col1_hi = Mat_hi[r][qi][0][1] + Mat_hi[r][qi][1][1];
                double col0_lo = mf_lo * (m_lo[0][0] + m_lo[1][0]);
                double col1_lo = mf_lo * (m_lo[0][1] + m_lo[1][1]);
                Lt_hi[r][qi] = (col0_hi > col1_hi) ? col0_hi : col1_hi;
                Lt_lo[r][qi] = (col0_lo > col1_lo) ? col0_lo : col1_lo;

                double tr = Mat_hi[r][qi][0][0] + Mat_hi[r][qi][1][1];
                double det = Mat_hi[r][qi][0][0]*Mat_hi[r][qi][1][1]
                           - Mat_hi[r][qi][0][1]*Mat_hi[r][qi][1][0];
                double rho_hi = 0.5 * (tr + sqrt(tr*tr - 4.0*det));

                if (r >= rmax - 2 || r == 10 || r == 12) {
                    double b_lo = log(Lt_lo[r][qi]) / log(3.0) / r / (q - 1.0);
                    double b_hi = log(Lt_hi[r][qi]) / log(3.0) / r / (q - 1.0);
                    double b_rho = log(rho_hi) / log(3.0) / r / (q - 1.0);
                    printf("   q=%.4f: scalar b/(q-1) in [%.6f, %.6f], 2x2 rho=%.6f (Lt_hi=%.8f)\n",
                           q, b_lo, b_hi, b_rho, Lt_hi[r][qi]);
                }
            }
            free(W1_lo); free(W1_hi); free(W2_lo); free(W2_hi);
        } else {
            printf("r=%2d (sum_gap=%.2e, max_ulp=%llu)\n",
                   r, (double)(sum_hi - sum_lo) * invS, (unsigned long long)max_gap);
        }

        if (r == rmax) break;

        // Advance r -> r + 1 in-place
        int64_t Mnext = 3 * M, ord2 = 2 * M, inv2n = (Mnext + 1) / 2;
        int64_t *pows = malloc(ord2 * sizeof(int64_t));
        int32_t *dlog = malloc(Mnext * sizeof(int32_t));
        int64_t c2 = 1;
        for (int64_t e = 0; e < ord2; e++) {
            pows[e] = c2; dlog[c2] = (int32_t)e; c2 = (c2 * inv2n) % Mnext;
        }
        uint64_t *CE_lo = calloc(ord2, sizeof(uint64_t));
        uint64_t *CE_hi = calloc(ord2, sizeof(uint64_t));
        uint64_t *CO_lo = calloc(ord2, sizeof(uint64_t));
        uint64_t *CO_hi = calloc(ord2, sizeof(uint64_t));
        for (int64_t i = 0; i < ord_prev; i++) {
            int32_t idx = dlog[(1 + 3 * prevP[i]) % Mnext];
            CE_lo[idx] += prevE_lo[i]; CE_hi[idx] += prevE_hi[i];
            CO_lo[idx] += prevO_lo[i]; CO_hi[idx] += prevO_hi[i];
        }
        free(prevE_lo); free(prevE_hi); free(prevO_lo); free(prevO_hi); free(prevP); free(dlog);

        uint64_t accE_lo = 0, accE_hi = 0, accO_lo = 0, accO_hi = 0;
        for (int64_t e = 0; e < ord2; e++) {
            uint64_t ae_lo = CE_lo[e], ae_hi = CE_hi[e];
            uint64_t ao_lo = CO_lo[e], ao_hi = CO_hi[e];
            CE_lo[e] = accE_lo; CE_hi[e] = accE_hi;
            CO_lo[e] = accO_lo; CO_hi[e] = accO_hi;
            uint64_t nE_lo = (accO_lo + ao_lo) >> 1;
            uint64_t nE_hi = (accO_hi + ao_hi + 1) >> 1;
            uint64_t nO_lo = (accE_lo + ae_lo) >> 1;
            uint64_t nO_hi = (accE_hi + ae_hi + 1) >> 1;
            accE_lo = nE_lo; accE_hi = nE_hi;
            accO_lo = nO_lo; accO_hi = nO_hi;
        }
        uint64_t wE_lo = wrap_lo(accE_lo, ord2), wE_hi = wrap_hi(accE_hi, ord2);
        uint64_t wO_lo = wrap_lo(accO_lo, ord2), wO_hi = wrap_hi(accO_hi, ord2);
        for (int64_t e = 0; e < ord2; e++) {
            uint64_t sE_lo = (e & 1) ? wO_lo : wE_lo, sE_hi = (e & 1) ? wO_hi : wE_hi;
            uint64_t sO_lo = (e & 1) ? wE_lo : wO_lo, sO_hi = (e & 1) ? wE_hi : wO_hi;
            if (e < 63) {
                uint64_t mask = (1ULL << e) - 1ULL;
                CE_lo[e] += sE_lo >> e; CE_hi[e] += (sE_hi + mask) >> e;
                CO_lo[e] += sO_lo >> e; CO_hi[e] += (sO_hi + mask) >> e;
            } else {
                if (sE_hi > 0) CE_hi[e] += 1ULL;
                if (sO_hi > 0) CO_hi[e] += 1ULL;
            }
        }
        prevE_lo = CE_lo; prevE_hi = CE_hi; prevO_lo = CO_lo; prevO_hi = CO_hi;
        prevP = pows; ord_prev = ord2; M = Mnext;
    }

    // Self-test all scalar and 2x2 matrix submultiplicativity inequalities for r+a <= 12
    int sc = 0, sf = 0, mc = 0, mf = 0;
    int rlim = (rmax < 12) ? rmax : 12;
    for (int r = 1; r < rlim; r++) {
        for (int a = 1; r + a <= rlim; a++) {
            for (int qi = 0; qi < nq; qi++) {
                sc++;
                if (L_lo[r + a][qi] > Lt_hi[r][qi] * L_hi[a][qi]) sf++;
                mc++;
                double r1 = Mat_hi[r][qi][0][0] * S1_hi[a][qi] + Mat_hi[r][qi][0][1] * S2_hi[a][qi];
                double r2 = Mat_hi[r][qi][1][0] * S1_hi[a][qi] + Mat_hi[r][qi][1][1] * S2_hi[a][qi];
                if (L_lo[r + a][qi] > r1 + r2) mf++;
            }
        }
    }
    printf("\nSubmultiplicativity check (r+a <= %d): %d/%d scalar passed (%d fails), %d/%d matrix passed (%d fails)\n",
           rlim, sc - sf, sc, sf, mc - mf, mc, mf);

    free(prevE_lo); free(prevE_hi); free(prevO_lo); free(prevO_hi); free(prevP);
    return (sf == 0 && mf == 0) ? 0 : 3;
}
