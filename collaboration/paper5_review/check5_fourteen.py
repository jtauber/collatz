"""Claude's independent check of Astra's 14->8 prefix (first-drop/paper5/fourteen.hex) and the conditional
reduction of Paper 5 §6 with the (H, F) shifts, 31 Dec 2026. Logic written afresh; only the residue U is read.

  F1  every U + j, 0 <= j <= 1508, walked step by step: exactly the 14 claimed offsets are positive through
      H = 55818 (3^(A_t) > 2^t at every t <= H); each has F = 35218 odd steps; their outputs are
      T^H(U) - 84 + J[R_i] with J of eight.md and R = (3,5,4,7,2,0,6,0,2,1,7,3,5,4); 3^F > 2^H;
  F2  the shifted construction at every tie n <= NMAX: A = m-H-t', C = i+4-F-f', r from the shifted class,
      9p = 8C-5A, 9q = 118A-187C integral; report the last tie with p < 315 or q < 8 (the onset of this route),
      and check the linear forms 9p = ... - (8F-5H), 9q = ... - (118H-187F) at every tie;
  F3  end to end at real ties past that onset (both phases): back-solve X = U + 2^H z so the 14 starts land on
      the eight-row construction (all-U copies, §4 ending); walk all 14 through m = n-2: positive at every step,
      weight k-1; record their marks mod 32; the 1495 other starts in [X, X+1508] fail by H (F1);
      then run my sign certificate on the ACTUAL 14 marks, stages 0..14, at sigma = 3^k w mod 8 for w = 1,3,5,7.
Usage: python3 -B check5_fourteen.py [NMAX] [ties-per-phase]
"""
import sys
import time
from pathlib import Path

from p5data import END, P5, c8
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper4_review" / "pair"))
from check_pair_signs import certificate  # noqa: E402

H, F = 55818, 35218
OFFS = (0, 100, 292, 356, 740, 896, 1060, 1092, 1172, 1252, 1284, 1380, 1492, 1508)
R = (3, 5, 4, 7, 2, 0, 6, 0, 2, 1, 7, 3, 5, 4)
J8 = c8.J
U = int((P5 / "fourteen.hex").read_text().split()[0], 16)


def thresholds(n):
    """cbar[t] = least A with 3^A > 2^t, t = 0..n"""
    out, A, pw = [0], 0, 1
    for t in range(1, n + 1):
        while pw <= (1 << t):
            pw *= 3
            A += 1
        out.append(A)
    return out


CB = None


def survive(x, steps, cb):
    A = 0
    for t in range(1, steps + 1):
        if x & 1:
            A += 1
            x = (3 * x + 1) >> 1
        else:
            x >>= 1
        if A < cb[t]:
            return None
    return x, A


def f1():
    t0 = time.time()
    assert 3 ** F > 1 << H
    cb = thresholds(H)
    live = {}
    for j in range(0, 1509):
        r = survive(U + j, H, cb)
        if r is not None:
            live[j] = r
    assert tuple(sorted(live)) == OFFS, sorted(live)
    base = live[0][0]
    for i, j in enumerate(OFFS):
        y, A = live[j]
        assert A == F and y == base - 84 + J8[R[i]], (j, A)
    print(f"F1 ok: of U+j, 0 <= j <= 1508, exactly {len(live)} are positive through H = {H}: {OFFS};"
          f" each has F = {F} odd steps and ends at T^H(U) - 84 + J[R_i] ({time.time() - t0:.0f} s)", flush=True)
    return base


def ties(lo, hi):
    out, k, p3 = [], 1, 3
    for n in range(2, hi + 1):
        while p3.bit_length() <= n:
            p3 *= 3
            k += 1
        if n >= lo and p3.bit_length() >= n + 2 and (3 * p3).bit_length() <= n + 3:
            out.append((n, k))
    return out


def shifted(n, k):
    m, i = n - 2, k - 2
    r = (118 * (m - H) - 187 * (i + 4 - F)) % 9
    t, f, V = END[r]
    A, C = m - H - t, i + 4 - F - f
    assert (8 * C - 5 * A) % 9 == 0 and (118 * A - 187 * C) % 9 == 0
    p, q = (8 * C - 5 * A) // 9, (118 * A - 187 * C) // 9
    assert 9 * p == 8 * k - 5 * n + 26 - (8 * f - 5 * t) - (8 * F - 5 * H)
    assert 9 * q == 118 * m - 187 * i - 748 - (118 * t - 187 * f) - (118 * H - 187 * F)
    return r, p, q, V


def f2(nmax):
    bad = None
    T = ties(60231, nmax)
    for n, k in T:
        _, p, q, _ = shifted(n, k)
        if p < 315 or q < 8:
            bad = (n, k, p, q)
    onset = next(n for n, _ in T if n > bad[0])
    print(f"F2 ok: {len(T)} ties in [60231, {nmax}]; 8F-5H = {8 * F - 5 * H}, 118H-187F = {118 * H - 187 * F};"
          f" last tie with p < 315 or q < 8: n={bad[0]} (p={bad[2]}, q={bad[3]}); every tie n >= {onset} up to {nmax}"
          f" has p >= 315 and q >= 8", flush=True)
    return onset, [(n, k) for n, k in T if n >= onset]


def f3(base, picks):
    for n, k in picks:
        t0 = time.time()
        m = n - 2
        r, p, q, V = shifted(n, k)
        N8 = 1 << (m - H + 5)
        inv = lambda v: pow(v, -1, N8)
        X8 = (196675 * inv(1053) + pow(2, 8 * q, N8) * inv(pow(3, 5 * q - 3, N8)) * (V - 203 * inv(13))) % N8
        O = c8.run(c8.U, 187)[0]
        step = ((1 << 187) * inv(3 ** 118)) % N8
        for _ in range(p):
            X8 = (c8.U + step * (X8 - O)) % N8
        z = (inv(3 ** F) * (X8 - (base - 84))) % N8
        X = U + (z << H)
        cb = thresholds(m)
        marks = []
        for j in OFFS:
            res = survive(X + j, m, cb)
            assert res is not None, ("positivity", n, j)
            y, A = res
            assert A == k - 1, ("weight", n, j, A)
            marks.append(y % 32)
        certs = []
        for w in (1, 3, 5, 7):
            sigma = (pow(3, k, 8) * w) % 8
            cert = certificate(tuple(marks), sigma, stages=range(15))
            assert cert is not None, ("no certificate", n, w)
            certs.append((w, sigma))
        phase = "lower" if 3 ** (k - 2) < 1 << m else "upper"
        print(f"F3 ok: n={n} k={k} ({phase} phase, k {'odd' if k % 2 else 'even'}) r={r} p={p} q={q} (q mod 3 = {q % 3}):"
              f" 14 starts positive through m, weight k-1, marks {marks}; forced-win certificate at (w, sigma) = {certs}"
              f" ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    base = f1()
    onset, later = f2(nmax)
    picks, seen = [], {}
    for n, k in later:
        key = (3 ** (k - 2) < 1 << (n - 2), k % 2)
        if seen.get(key, 0) < per:
            seen[key] = seen.get(key, 0) + 1
            picks.append((n, k))
    f3(base, picks)
    print("ALL FOURTEEN CHECKS PASSED")
