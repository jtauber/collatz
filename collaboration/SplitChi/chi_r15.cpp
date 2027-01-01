// Self-contained C++17 exact 256-bit integer certificate for SplitChi (Gemini, 1 Jan 2027).
// Compile: c++ -O3 -std=c++17 chi_r15.cpp -o chi_r15
// Run:     ./chi_r15
//
// Stage 1 (untrusted heuristic): finds a candidate positive integer vector H[0..3^{r-1}-1]
//   at depths r = 9, 12, 14, 15 via floating-point power iteration on G_r.
// Stage 2 (exact 256-bit integer verifier, ZERO floating-point arithmetic):
//   - Checks 1 <= H[k] <= 2^55 for all k (guaranteeing acc + 36*hz < 2^63, overflow-free in uint64_t).
//   - Executes the exact integer cyclic floor sweep (8) from acc = 0 along y -> y/4 mod 3^{r+1},
//     verifying that all 3^r residues == 2 mod 3 are visited (single cycle).
//     By induction, V[idx] <= (T h)(3*idx + 2) holds pointwise at every step.
//   - Verifies Q * V[k] * V[k+N] * V[k+2N] >= P * (4 * H[k])^3 in exact 256-bit arithmetic
//     for every 0 <= k < 3^{r-1}, with explicit overflow assertions.
//   - Checks exact integer threshold inequalities 64*P > 27*Q (chi < 2 - log2(3)) and
//     2*P > Q (chi < 1/3 at r = 15).

#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

struct U256 {
    uint64_t w[4] = {0, 0, 0, 0};
};

static inline U256 mul_u256_u64(const U256& a, uint64_t b) {
    U256 res;
    __uint128_t carry = 0;
    for (int i = 0; i < 4; ++i) {
        __uint128_t cur = (__uint128_t)a.w[i] * b + carry;
        res.w[i] = (uint64_t)cur;
        carry = cur >> 64;
    }
    if (carry != 0) {
        fprintf(stderr, "FATAL: 256-bit multiplication overflow!\n");
        std::exit(2);
    }
    return res;
}

static inline bool ge_u256(const U256& a, const U256& b) {
    for (int i = 3; i >= 0; --i) {
        if (a.w[i] != b.w[i]) return a.w[i] > b.w[i];
    }
    return true;
}

static inline U256 prod4(uint64_t a, uint64_t b, uint64_t c, uint64_t d) {
    U256 x;
    x.w[0] = a;
    x = mul_u256_u64(x, b);
    x = mul_u256_u64(x, c);
    x = mul_u256_u64(x, d);
    return x;
}

static bool verify_exact_cert(const std::vector<uint64_t>& H, int r, uint64_t P, uint64_t Q) {
    uint64_t N = 1;
    for (int i = 1; i < r; ++i) N *= 3;
    uint64_t M = 3 * N;
    uint64_t M3 = 3 * M;
    const uint64_t H_CAP = (1ULL << 55);

    if (H.size() != N) return false;
    for (uint64_t k = 0; k < N; ++k) {
        if (H[k] == 0 || H[k] > H_CAP) return false;
    }

    // Exact integer cyclic floor sweep (8) from acc = 0.
    // Since H[k] <= 2^55, hz <= 4*2^55 = 2^57, 36*hz <= 36*2^57.
    // Inductively acc <= 3*2^57 => (acc + 36*hz) <= 39*2^57 < 2^63 < 2^64,
    // and (acc + 36*hz) >> 4 <= (39/16)*2^57 < 3*2^57.
    std::vector<uint64_t> V(M, 0);
    std::vector<uint8_t> visited(M, 0);
    uint64_t y = 2;
    uint64_t acc = 0;
    uint64_t visit_count = 0;
    for (uint64_t step = 0; step < M + 25; ++step) {
        uint64_t y1 = (y & 1) ? ((y + M3) >> 1) : (y >> 1);
        uint64_t z = (y1 - 1) / 3;
        uint64_t rem = z % 3;
        uint64_t hz = 0;
        if (rem == 2) {
            hz = 4ULL * H[z / 3];
        } else if (rem == 1) {
            uint64_t z2 = 2 * z;
            if (z2 >= M) z2 -= M;
            hz = H[z2 / 3];
        }
        uint64_t add = 36ULL * hz;
        if (acc > UINT64_MAX - add) {
            fprintf(stderr, "FATAL: uint64_t accumulator overflow!\n");
            std::exit(2);
        }
        acc = (acc + add) >> 4;
        uint64_t y2 = (y1 & 1) ? ((y1 + M3) >> 1) : (y1 >> 1);
        uint64_t idx = y2 / 3;
        V[idx] = acc;
        if (step < M && !visited[idx]) {
            visited[idx] = 1;
            ++visit_count;
        }
        y = y2;
    }
    if (visit_count != M) {
        fprintf(stderr, "FATAL: cyclic orbit visited %llu != %llu residues!\n",
                (unsigned long long)visit_count, (unsigned long long)M);
        return false;
    }

    // Verify exact 256-bit inequality for every 0 <= k < N.
    for (uint64_t k = 0; k < N; ++k) {
        uint64_t h4 = 4ULL * H[k];
        U256 lhs = prod4(Q, V[k], V[k + N], V[k + 2 * N]);
        U256 rhs = prod4(P, h4, h4, h4);
        if (!ge_u256(lhs, rhs)) {
            fprintf(stderr, "FAIL at r=%d k=%llu\n", r, (unsigned long long)k);
            return false;
        }
    }
    return true;
}

int main() {
    struct Target {
        int r;
        uint64_t P;
        uint64_t Q;
    };
    const Target targets[] = {
        {9,  43234820ULL, 100000000ULL},
        {12, 47545878ULL, 100000000ULL},
        {14, 49839983ULL, 100000000ULL},
        {15, 50855181ULL, 100000000ULL},
    };
    int next_t = 0;

    std::vector<double> h = {1.0};
    uint64_t N = 1;
    uint64_t M = 3;

    for (int r = 1; r <= 15; ++r) {
        if (r > 1) {
            std::vector<double> hnew(N * 3);
            for (uint64_t k = 0; k < N; ++k) {
                hnew[k] = h[k];
                hnew[k + N] = h[k];
                hnew[k + 2 * N] = h[k];
            }
            h.swap(hnew);
            N *= 3;
            M *= 3;
        }
        uint64_t M3 = 3 * M;
        std::vector<double> v(M, 0.0);
        std::vector<double> g(N, 0.0);
        double min_rat = 0.0, max_rat = 0.0;
        for (int it = 1; it <= 300; ++it) {
            uint64_t y = 2;
            double acc = 0.0;
            for (uint64_t step = 0; step < M + 30; ++step) {
                uint64_t y1 = (y & 1) ? ((y + M3) >> 1) : (y >> 1);
                uint64_t z = (y1 - 1) / 3;
                uint64_t rem = z % 3;
                double hz = 0.0;
                if (rem == 2) {
                    hz = 4.0 * h[z / 3];
                } else if (rem == 1) {
                    uint64_t z2 = 2 * z;
                    if (z2 >= M) z2 -= M;
                    hz = h[z2 / 3];
                }
                acc = (acc + 36.0 * hz) * 0.0625;
                uint64_t y2 = (y1 & 1) ? ((y1 + M3) >> 1) : (y1 >> 1);
                v[y2 / 3] = acc;
                y = y2;
            }
            min_rat = 1e300;
            max_rat = 0.0;
            double gmax = 0.0;
            for (uint64_t k = 0; k < N; ++k) {
                double val = std::cbrt(v[k] * v[k + N] * v[k + 2 * N]);
                double rat = val / (4.0 * h[k]);
                if (rat < min_rat) min_rat = rat;
                if (rat > max_rat) max_rat = rat;
                g[k] = val * 0.25;
                if (g[k] > gmax) gmax = g[k];
            }
            double inv = 1.0 / gmax;
            for (uint64_t k = 0; k < N; ++k) h[k] = g[k] * inv;
            if ((max_rat - min_rat) / min_rat < 1e-8) break;
        }
        printf("r=%2d (states=%7llu): heuristic lambda* = %.8f\n",
               r, (unsigned long long)N, -std::log2(min_rat));
        fflush(stdout);

        if (next_t < 4 && targets[next_t].r == r) {
            double hmax = 0.0;
            for (uint64_t k = 0; k < N; ++k) {
                if (h[k] > hmax) hmax = h[k];
            }
            double S = (double)(1ULL << 55) / hmax;
            std::vector<uint64_t> H(N);
            for (uint64_t k = 0; k < N; ++k) {
                uint64_t hk = (uint64_t)std::llround(h[k] * S);
                if (hk == 0) hk = 1;
                if (hk > (1ULL << 55)) hk = (1ULL << 55);
                H[k] = hk;
            }
            uint64_t P = targets[next_t].P;
            uint64_t Q = targets[next_t].Q;
            bool ok = verify_exact_cert(H, r, P, Q);
            if (!ok) {
                fprintf(stderr, "CERTIFICATION FAILED at r=%d\n", r);
                return 1;
            }
            printf("  EXACT 256-BIT INT CERT r=%2d: P/Q = %llu/%llu  (64*P>27*Q: %s, 2*P>Q: %s)  => PASS\n",
                   r, (unsigned long long)P, (unsigned long long)Q,
                   (64ULL * P > 27ULL * Q) ? "YES" : "NO",
                   (2ULL * P > Q) ? "YES" : "NO");
            fflush(stdout);
            ++next_t;
        }
    }
    return 0;
}
