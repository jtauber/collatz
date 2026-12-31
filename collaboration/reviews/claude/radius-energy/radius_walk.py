"""Large-horizon floating-point checks for radius.md (Claude review).

Run from this folder:  nice -n 10 uv run --offline --with numpy python -B radius_walk.py

Binary-walk recursion as in radius_exact.py (validated there against brute-force
enumeration), vectorised over the number of ones.  State (t, k): t bits, k ones,
height k*kappa - t, alive iff t == 0 or 3^k > 2^t (exact integers).  Valuation
prefix event K_j = K: j ones at time K followed by a one.  Terminal: exactly r
ones at binary length m, weight w(m), z = r*kappa - m, Z = z/(sigma sqrt r).

Prints, for terminal laws T, comparisons of the prefix laws at horizons r and 2r:
  fixed j:     c_T(K) = 2r(pi_r(K)/pi_2r(K) - 1) and the ratio c_T/c_lowest  -> d_T
  growing j:   (2r/j) TV(pi_r, pi_2r)                          -> |d_T| * 0.462541
               (2r/j) signed mass of pi_r - pi_2r on a^2 <= 3 sigma^2 j -> d_T * 0.462541
               slope of y = (2r/j)(pi_r/pi_2r - 1) on x = (3 - a^2/(sigma^2 j))/2 under pi_2r -> d_T
  endpoint:    E Z^2 under free, tail Z>=1 and band Z<=1 weights -> 2, 3, 0.4585
"""
import math
import numpy as np

KAPPA = math.log(3) / math.log(2)
BETA = KAPPA - 1
SIGMA2 = KAPPA * BETA
Q = 1 - 1 / KAPPA
P = 1 - Q
CONST = 3 * math.sqrt(3) / math.sqrt(2 * math.pi) * math.exp(-1.5)
DBAND = 0.84716469417893276138  # from radius_constants.py

NAMES = ["exp", "lowest", "free", "sqrt3", "sqrt6", "Z>=1", "Z<=1", "free*Z2", "Z>=1*Z2", "Z<=1*Z2"]
LAWS = ["exp", "lowest", "free", "sqrt3", "sqrt6", "mix", "Z>=1", "Z<=1"]
DPRED = {"exp": 1, "lowest": 1, "free": 1 / 3, "sqrt3": 0, "sqrt6": -1, "mix": 0, "Z>=1": 0, "Z<=1": DBAND}


def tmax(r):
    return (3**r).bit_length() - 1  # largest m with 2^m < 3^r


def kmin_table(T):
    out, k, p3, p2 = [0], 0, 1, 1
    for t in range(1, T + 1):
        p2 *= 2
        while p3 <= p2:
            p3 *= 3
            k += 1
        out.append(k)
    return out


def weights(r):
    T = tmax(r)
    m = np.arange(T + 1, dtype=float)
    z = r * KAPPA - m
    Z = z / math.sqrt(SIGMA2 * r)
    valid = m >= r
    crit = int(np.argmin(np.where(valid, np.abs(z - math.sqrt(3 * SIGMA2 * r)), np.inf)))
    high = int(np.argmin(np.where(valid, np.abs(z - math.sqrt(6 * SIGMA2 * r)), np.inf)))
    lam = -math.log(2 * Q)
    W = np.zeros((len(NAMES), T + 1))
    W[0] = np.exp(-lam * np.maximum(z, 0))
    W[1, T] = 1
    W[2] = 1
    W[3, crit] = 1
    W[4, high] = 1
    W[5] = Z >= 1
    W[6] = Z <= 1
    W[7] = Z**2
    W[8] = (Z >= 1) * Z**2
    W[9] = (Z <= 1) * Z**2
    W[:, ~valid] = 0
    return W, Z[crit], Z[high]


def backward(r, kmin, jmax_keep, tkeep):
    """Return total masses G_0(0) and rows G_t(k) for t <= tkeep, k <= jmax_keep+1."""
    T = tmax(r)
    W, zc, zh = weights(r)
    C = len(NAMES)
    G = np.zeros((C, r + 2))
    keep = {}
    for t in range(T, -1, -1):
        lo = kmin[t] if t > 0 else 0
        hi = min(r, t)
        new = Q * G[:, lo:hi + 1] + P * G[:, lo + 1:hi + 2]
        G[:, hi + 1:] = 0
        G[:, lo:hi + 1] = new
        if hi == r:
            G[:, r] += W[:, t]
        if t <= tkeep:
            keep[t] = G[:, :jmax_keep + 2].copy()
    return G[:, 0].copy(), keep, zc, zh


def forward_rows(j, kmin):
    """F_t(j) for t = 0..tmax(j): probability alive at t with j ones."""
    T = tmax(j)
    F = np.zeros(j + 2)
    F[0] = 1
    out = {0: F[j]}
    for t in range(1, T + 1):
        nf = Q * F
        nf[1:] += P * F[:-1]
        nf[:kmin[t]] = 0
        nf[min(j, t) + 1:] = 0
        F = nf
        out[t] = F[j]
    return out


def prefix_laws(total, keep, j, Frow):
    Ks = [K for K in range(j, tmax(j) + 1) if Frow[K] > 0]
    law = np.array([[Frow[K] * P * keep[K + 1][c, j + 1] for K in Ks] for c in range(len(NAMES))])
    law /= total[:, None]
    out = {n: law[i] for i, n in enumerate(NAMES)}
    out["mix"] = (out["lowest"] + out["sqrt6"]) / 2
    a = np.array([j * KAPPA - K for K in Ks])
    return Ks, a, out


def main():
    fixed = [2, 3, 4]
    growing = [(512, 16), (2048, 32), (8192, 64), (16384, 128)]
    js = sorted(set(fixed + [j for _, j in growing]))
    horizons = sorted({r for r in (256, 1024, 4096, 16384)} | {2 * r for r in (256, 1024, 4096, 16384)}
                      | {r for r, _ in growing} | {2 * r for r, _ in growing})
    Tall = tmax(max(horizons)) + 2
    kmin = kmin_table(Tall)
    tkeep = tmax(max(js)) + 1
    F = {j: forward_rows(j, kmin) for j in js}
    res = {}
    for R in horizons:
        total, keep, zc, zh = backward(R, kmin, max(js), tkeep)
        res[R] = {j: prefix_laws(total, keep, j, F[j]) for j in js}
        ez = {n: total[NAMES.index(n + "*Z2")] / total[NAMES.index(n)] for n in ("free", "Z>=1", "Z<=1")}
        print(f"horizon {R:6d}: pinned Z^2 = {zc**2:.4f} (sqrt3 law), {zh**2:.4f} (sqrt6 law); "
              f"E Z^2: free {ez['free']:.4f} (->2), Z>=1 {ez['Z>=1']:.4f} (->3), Z<=1 {ez['Z<=1']:.4f} (->0.4585)")
        for j in js:
            for n in LAWS:
                assert abs(res[R][j][2][n].sum() - 1) < 1e-9

    print()
    print("Fixed j: ratio c_T(K)/c_lowest(K), c_T(K) = 2r(pi_r(K)/pi_2r(K) - 1)")
    print("   predicted d: " + "  ".join(f"{n}={DPRED[n]:+.3f}" for n in LAWS))
    for j in fixed:
        for r in (256, 1024, 4096, 16384):
            Ks, a, A = res[r][j]
            _, _, B = res[2 * r][j]
            c = {n: 2 * r * (A[n] / B[n] - 1) for n in LAWS}
            for i, K in enumerate(Ks):
                print(f"   j={j} r={r:5d} a={a[i]:.3f} c_lowest={c['lowest'][i]:+.4f}  "
                      + " ".join(f"{n}={c[n][i] / c['lowest'][i]:+.3f}" for n in LAWS if n != "lowest"))

    print()
    print(f"Growing j: (2r/j)TV -> |d|*{CONST:.6f}; signed -> d*{CONST:.6f}; slope -> d")
    for r, j in growing:
        Ks, a, A = res[r][j]
        _, _, B = res[2 * r][j]
        x = 0.5 * (3 - a**2 / (SIGMA2 * j))
        ev = a**2 <= 3 * SIGMA2 * j
        print(f"   r={r} j={j}")
        for n in LAWS:
            diff = (2 * r / j) * (A[n] - B[n])
            tv = 0.5 * np.abs(diff).sum()
            sig = diff[ev].sum()
            y = (2 * r / j) * (A[n] / B[n] - 1)
            w = B[n]
            mx, my = (w * x).sum(), (w * y).sum()
            slope = (w * (x - mx) * (y - my)).sum() / (w * (x - mx) ** 2).sum()
            print(f"      {n:7s} d={DPRED[n]:+.3f}  TV={tv:.5f} (pred {abs(DPRED[n]) * CONST:.5f})"
                  f"  signed={sig:+.5f} (pred {DPRED[n] * CONST:+.5f})  slope={slope:+.4f}")
    print("DONE")


if __name__ == "__main__":
    main()
