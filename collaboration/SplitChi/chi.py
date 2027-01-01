"""Exact integer certificates and finite checks for SplitChi (Gemini, 1 Jan 2027).

Runs with Python 3.11+ standard library only.
1. Verifies exact rational equivalence of the cyclic recurrence (7) with direct geometric
   summation of (T h)(y) at depths r = 1, 2, 3, and verifies the conditional inequality (3)
   on every depth-(k+r) unit cell for k = 0, 1, 2 at r = 1, 2.
2. Computes and certifies an exact integer depth-9 geometric-mean subharmonic witness
   (6,561 states, zero floating-point arithmetic in the verifier) proving:
       P/Q = 432348/1000000 > 27/64  ==>  chi < 0.40325 < 2 - log2(3)
   unconditionally, with zero dependence on rStation 48 v2.
3. Verifies exact integer-power enclosures for the depth-15 ratio P/Q = 50855181/100000000
   certified by chi_r15.cpp:
       P/Q > 1/2  ==>  chi < 0.32518 < 1/3,  1/chi > 3.0752,  chi/2 < 0.16259,  1/(2*chi) > 1.5376.
4. Prints the depth r = 1..9 comparison table of lambda*(r) vs SplitRates's a_r/r, and
   illustrates monotonicity of the power-mean bounds lambda*(r, u) for u = 0.25, 0.5, u_*.
"""
from fractions import Fraction
import math


def direct_Th_exact(h_map: dict[int, Fraction], r: int) -> dict[int, Fraction]:
    """Compute (T h)(y) on (Z/3^{r+1}Z)^x directly by exact geometric-series grouping mod 2*3^r."""
    M = 3**r
    M3 = 3 * M
    period = 2 * M  # ord_{3^{r+1}}(2) = 2 * 3^r
    denom = Fraction(4**period - 1, 1)
    out: dict[int, Fraction] = {}
    for y in range(1, M3):
        if y % 3 == 0:
            continue
        # Admissible e >= 1 satisfy 2^e * y == 1 (mod 3).
        start_e = 1 if (y % 3 == 2) else 2
        total = Fraction(0, 1)
        for e in range(start_e, period + 1, 2):
            # All e + k*period (k >= 0) give the same residue (2^e * y - 1)/3 mod 3^r
            # because 2^period == 1 (mod 3^{r+1}).
            z = ((pow(2, e, M3) * y) % M3 - 1) // 3
            hz = h_map.get(z, Fraction(0, 1))
            if hz:
                # sum_{k>=0} 9 / 4^{e + k*period} = 9 * 4^{period - e} / (4^period - 1)
                total += Fraction(9 * (4 ** (period - e)), 1) * hz / denom
        out[y] = total
    return out


def cyclic_Th_exact(H: list[Fraction], r: int) -> dict[int, Fraction]:
    """Compute (T h)(y) via the exact linear system for recurrence (7) on y == 2 mod 3."""
    M = 3**r
    M3 = 3 * M

    def h_val(z: int) -> Fraction:
        rem = z % 3
        if rem == 2:
            return 4 * H[z // 3]
        if rem == 1:
            return H[((2 * z) % M) // 3]
        return Fraction(0, 1)

    # Walk the single orbit y -> y/4 mod M3 starting at y = 2 of length M.
    # v(y_k) = (v(y_{k-1}) + 36 * h(z_k)) / 16  =>  v(2) = (sum_{j=1}^M 16^{M-j} * 36 * h(z_j)) / (16^M - 1).
    orbit_y: list[int] = []
    forcing: list[Fraction] = []
    y = 2
    for _ in range(M):
        y1 = (y + M3) // 2 if (y & 1) else (y // 2)
        z = (y1 - 1) // 3
        y2 = (y1 + M3) // 2 if (y1 & 1) else (y1 // 2)
        orbit_y.append(y2)
        forcing.append(36 * h_val(z))
        y = y2
    assert y == 2, "Orbit did not close at length M"
    assert len(set(orbit_y)) == M, "Orbit did not visit all M residues == 2 mod 3"

    acc = Fraction(0, 1)
    for fval in reversed(forcing):
        acc = acc * 16 + fval
    v_cur = acc / Fraction(16**M - 1, 1)

    out: dict[int, Fraction] = {}
    for y2, fval in zip(orbit_y, forcing):
        v_cur = (v_cur + fval) / 16
        out[y2] = v_cur
        y1 = (y2 + M3) // 2 if (y2 & 1) else (y2 // 2)
        out[y1] = v_cur / 4
    return out


def verify_exact_identities() -> None:
    """Check direct vs cyclic T h, symmetry (6), and conditional inequality (3) in exact rationals."""
    checked_cells = 0
    for r in (1, 2, 3):
        N = 3 ** (r - 1)
        M = 3**r
        H = [Fraction(3 * k + 5, 7) for k in range(N)]
        h_map: dict[int, Fraction] = {}
        for z in range(1, M):
            if z % 3 == 2:
                h_map[z] = 4 * H[z // 3]
            elif z % 3 == 1:
                h_map[z] = H[((2 * z) % M) // 3]
        d_out = direct_Th_exact(h_map, r)
        c_out = cyclic_Th_exact(H, r)
        assert d_out == c_out, f"Mismatch between direct and cyclic T h at r={r}"
        # Check exact symmetry v(y/2) = v(y)/4 on y == 2 mod 3
        M3 = 3 * M
        for y in range(2, M3, 3):
            y1 = (y + M3) // 2 if (y & 1) else (y // 2)
            assert c_out[y1] * 4 == c_out[y]
            checked_cells += 1

    # Check exact conditional inequality (3) for k = 0, 1, 2 at r = 1, 2:
    # For any h > 0 with c = min_z (prod_{a=0}^2 Th(z+a*3^r)) / h(z)^3,
    # check that at every depth-(k+r) unit cell y0,
    #   prod_{b=0}^2 (T^{k+1} h)(y0 + b*3^{k+r}) >= c * (T^k h)(y0)^3.
    cond_checks = 0
    for r in (1, 2):
        N = 3 ** (r - 1)
        M = 3**r
        H = [Fraction(2 * k + 3, 1) for k in range(N)]
        # Build T^0 h, T^1 h, T^2 h, T^3 h exactly
        cur = {}
        for z in range(1, M):
            if z % 3 == 0:
                continue
            cur[z] = (4 * H[z // 3]) if (z % 3 == 2) else H[((2 * z) % M) // 3]
        chain = [cur]
        for step in range(3):
            chain.append(direct_Th_exact(chain[-1], r + step))
        # Exact minimum ratio c = min_z prod_{a=0}^2 (Th)(z + a*3^r) / h(z)^3
        c_min = min(
            (chain[1][z] * chain[1][z + M] * chain[1][z + 2 * M]) / (chain[0][z] ** 3)
            for z in range(1, M) if z % 3 != 0
        )
        for k in (0, 1, 2):
            Mk = 3 ** (r + k)
            for y0 in range(1, Mk):
                if y0 % 3 == 0:
                    continue
                lhs = chain[k + 1][y0] * chain[k + 1][y0 + Mk] * chain[k + 1][y0 + 2 * Mk]
                rhs = c_min * (chain[k][y0] ** 3)
                assert lhs >= rhs, f"Conditional inequality failed at r={r}, k={k}, y0={y0}"
                cond_checks += 1
    print(f"Exact rational identity checks: {checked_cells} symmetry/cyclic cells, {cond_checks} conditional cells PASS")


def compute_T_float(h: list[float], r: int) -> list[float]:
    """Float evaluation of (T h_full)(3k+2) on y == 2 mod 3 in [0, 3^{r+1}) (search heuristic only)."""
    M = 3**r
    M3 = 3 * M
    v = [0.0] * M
    y = 2
    acc = 0.0
    for _ in range(M + 30):
        y1 = (y + M3) >> 1 if (y & 1) else (y >> 1)
        z = (y1 - 1) // 3
        rem = z % 3
        if rem == 2:
            hz = 4.0 * h[z // 3]
        elif rem == 1:
            z2 = 2 * z
            if z2 >= M:
                z2 -= M
            hz = h[z2 // 3]
        else:
            hz = 0.0
        acc = (acc + 36.0 * hz) * 0.0625
        y2 = (y1 + M3) >> 1 if (y1 & 1) else (y1 >> 1)
        v[y2 // 3] = acc
        y = y2
    return v


def find_candidate_H(max_r: int, u: float = 0.0) -> tuple[list[float], list[tuple[int, float]]]:
    """Heuristic power iteration for G_{r, u} through depth max_r (untrusted; certified below)."""
    h = [1.0]
    table: list[tuple[int, float]] = []
    N = 1
    for r in range(1, max_r + 1):
        if r > 1:
            h = h + h + h
            N *= 3
        for _ in range(80):
            v = compute_T_float(h, r)
            g = [0.0] * N
            min_rat = 1e300
            max_rat = 0.0
            gmax = 0.0
            for k in range(N):
                a0, a1, a2 = v[k], v[k + N], v[k + 2 * N]
                if u == 0.0:
                    val = (a0 * a1 * a2) ** (1.0 / 3.0)
                else:
                    val = ((a0**u + a1**u + a2**u) / 3.0) ** (1.0 / u)
                rat = val / (4.0 * h[k])
                if rat < min_rat:
                    min_rat = rat
                if rat > max_rat:
                    max_rat = rat
                gk = 0.25 * val
                g[k] = gk
                if gk > gmax:
                    gmax = gk
            inv = 1.0 / gmax
            h = [x * inv for x in g]
            if (max_rat - min_rat) / min_rat < 1e-8:
                break
        table.append((r, -math.log2(min_rat)))
    return h, table


def verify_exact_integer_certificate(H: list[int], r: int, P: int, Q: int) -> None:
    """100% self-contained exact integer verifier for (9) — ZERO floating-point arithmetic."""
    N = 3 ** (r - 1)
    M = 3**r
    M3 = 3 * M
    assert len(H) == N
    assert all(isinstance(x, int) and x > 0 for x in H)
    assert isinstance(P, int) and isinstance(Q, int) and P > 0 and Q > 0

    # Exact integer cyclic floor sweep (8) starting from V = 0 <= v.
    # By induction, V[k] <= (T h)(3k+2) holds pointwise at every step.
    V = [0] * M
    visited = bytearray(M)
    y = 2
    acc = 0
    for step in range(M + 25):
        y1 = (y + M3) >> 1 if (y & 1) else (y >> 1)
        z = (y1 - 1) // 3
        rem = z % 3
        if rem == 2:
            hz = 4 * H[z // 3]
        elif rem == 1:
            z2 = 2 * z
            if z2 >= M:
                z2 -= M
            hz = H[z2 // 3]
        else:
            hz = 0
        acc = (acc + 36 * hz) >> 4
        y2 = (y1 + M3) >> 1 if (y1 & 1) else (y1 >> 1)
        idx = y2 // 3
        V[idx] = acc
        if step < M:
            visited[idx] = 1
        y = y2
    assert sum(visited) == M, "Cyclic orbit failed to visit all M residues == 2 mod 3"

    # Verify Q * V[k] * V[k+N] * V[k+2N] >= P * (4 * H[k])^3 for every 0 <= k < N.
    for k in range(N):
        lhs = Q * V[k] * V[k + N] * V[k + 2 * N]
        h4 = 4 * H[k]
        rhs = P * h4 * h4 * h4
        assert lhs >= rhs, f"Certificate failed at r={r}, k={k}"


def main() -> None:
    verify_exact_identities()

    # Compute candidate depth-9 witness and certify strictly in exact integer arithmetic.
    h9, tab0 = find_candidate_H(9, u=0.0)
    scale = 1 << 50
    H9 = [max(1, int(round(x * scale))) for x in h9]
    P9, Q9 = 432348, 1000000
    verify_exact_integer_certificate(H9, 9, P9, Q9)

    # Pure integer proofs of strict upper bounds from P9/Q9:
    # (a) -log2(P9/Q9)/3 < 2 - log2(3)  <==>  P9/Q9 > 27/64  <==>  64*P9 > 27*Q9
    assert 64 * P9 > 27 * Q9
    # (b) -log2(P9/Q9)/3 < 1613/4000 = 0.40325  <==>  2^{3*1613} * P9^{4000} > Q9^{4000}
    assert (1 << (3 * 1613)) * (P9**4000) > (Q9**4000)
    print(f"Depth-9 exact integer certificate (6,561 states): P/Q = {P9}/{Q9} PASS")
    print("  Exact integer check 64*P > 27*Q     ==> chi < 2 - log2(3) = 0.4150375... PASS")
    print("  Exact integer power (1613/4000)     ==> chi < 0.40325 PASS")

    # Pure integer proofs of strict upper bounds from depth-15 ratio certified by chi_r15.cpp:
    P15, Q15 = 50855181, 100000000
    # (a) -log2(P15/Q15)/3 < 1/3  <==>  P15/Q15 > 1/2  <==>  2*P15 > Q15
    assert 2 * P15 > Q15
    # (b) -log2(P15/Q15)/3 < 16259/50000 = 0.32518  <==>  2^{3*16259} * P15^{50000} > Q15^{50000}
    assert (1 << (3 * 16259)) * (P15**50000) > (Q15**50000)
    # Consequent SplitRates Theorem 2 rational bounds from chi < 16259/50000:
    assert 50000 * 10000 > 30752 * 16259  # 1/chi > 3.0752 > 3
    assert 16259 * 6 < 2 * 50000          # chi/2 < 0.16259 < 1/6
    assert 25000 * 10000 > 15376 * 16259  # 1/(2*chi) > 1.5376 > 3/2
    print(f"Depth-15 ratio integer enclosures (P/Q = {P15}/{Q15}):")
    print("  Exact integer check 2*P > Q         ==> chi < 1/3 PASS")
    print("  Exact integer power (16259/50000)   ==> chi < 0.32518 (1/chi > 3.0752, chi/2 < 0.16259, 1/(2*chi) > 1.5376) PASS")

    # Illustrative comparison table for r = 1..9: lambda*(r) vs SplitRates's a_r/r
    t2 = [12.0 / 5.0]
    print("Depth comparison (illustrative float): r | a_r/r (SplitRates) | lambda*(r) (G_r)")
    for r, lam in tab0:
        M = 3**r
        M3 = 3 * M
        v = [0.0] * M
        y = 2
        acc = 0.0
        for _ in range(M + 30):
            y1 = (y + M3) >> 1 if (y & 1) else (y >> 1)
            z = (y1 - 1) // 3
            rem = z % 3
            if rem == 2:
                hz = t2[z // 3]
            elif rem == 1:
                z2 = 2 * z
                if z2 >= M:
                    z2 -= M
                hz = 0.25 * t2[z2 // 3]
            else:
                hz = 0.0
            acc = (acc + 36.0 * hz) * 0.0625
            y2 = (y1 + M3) >> 1 if (y1 & 1) else (y1 >> 1)
            v[y2 // 3] = acc
            y = y2
        a_r = math.log2(12.0 / 5.0) - sum(math.log2(x) for x in v) / M
        print(f"  r={r:2d}:  a_r/r = {a_r / r:.7f}   lambda*(r) = {lam:.7f}")
        t2 = v

    # Illustrative power-mean monotonicity check for u = 0.25, 0.5, u_* = q_*/2 at r = 1..5
    u_star = 0.6775453736
    print("Power-mean monotonicity check (illustrative float, r = 1..5):")
    for u in (0.25, 0.5, u_star):
        _, tab_u = find_candidate_H(5, u=u)
        vals = [v for _, v in tab_u]
        assert all(vals[i + 1] <= vals[i] + 1e-7 for i in range(len(vals) - 1))
        print(f"  u={u:.4f}: " + " -> ".join(f"{v:.5f}" for v in vals))


if __name__ == "__main__":
    main()
