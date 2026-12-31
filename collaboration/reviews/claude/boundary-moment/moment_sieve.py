"""Small-size checks of MomentTransfer (M3) and of its section 4 sample bound.

Claude review, 31 December 2026.
Run: nice -n 10 uv run --offline --with numpy python -B moment_sieve.py

For every class of words with fixed (l, q, e, v), and for its subclass ending
in a one (the pieces stop at a one), with S(y) = sum_w e(F_w y):
  * E12 = int |S|^12 (number of 6-against-6 collisions), from an FFT on
    L > 6(maxF - minF) points, so the average is exact up to rounding;
  * the (M3) quantity W int |B|^12 = W P^12 E12, compared with 64;
  * MomentTransfer 4 on the densest 1/W-separated sets (W equally spaced
    points, several offsets):
        sum_j |S(y_j)|^12 <= W ||D||^2 + 2 ||D|| ||D'|| <= (1 + 24 pi l) W ||D||^2,
    with D = S^6 (the bound is homogeneous, so the weight P drops out);
  * the trivial bound W int |B|^12 <= W P m^11 (m the class mass) for l <= 18,
    which shows that (M3) has no content at these sizes.
"""
import math
import time
import numpy as np

T0 = time.time()
p = math.log(2) / math.log(3)
rng = np.random.default_rng(20261231)


def numerator(bits):
    q, a, F = sum(bits), 0, 0
    for i, b in enumerate(bits):
        if b:
            a += 1
            F += 2**i * 3**(q - a)
    return F


def cut(bits):
    q, a, best = sum(bits), 0, None
    for i, b in enumerate(bits):
        if b:
            c = (2**i * 3**(q - a), i, q - a)
            if best is None or c[0] > best[0]:
                best = c
        a += b
    c = (2**len(bits), len(bits), 0)
    if best is None or c[0] > best[0]:
        best = c
    return best


def classes(l):
    out = {}
    for x in range(2**l):
        bits = [(x >> i) & 1 for i in range(l)]
        W, e, v = cut(bits)
        out.setdefault((sum(bits), e, v, W), []).append((numerator(bits), bits[-1]))
    return out


def moments(Fs):
    Fs = np.array(sorted(Fs), dtype=np.int64)
    lo, span = int(Fs[0]), int(Fs[-1] - Fs[0])
    L = 1 << max(4, (6 * span + 1).bit_length())
    a0 = np.zeros(L)
    a1 = np.zeros(L)
    a0[Fs - lo] = 1.0
    a1[Fs - lo] = (Fs - lo).astype(float)
    S0 = np.fft.fft(a0)
    S1 = np.fft.fft(a1)
    absS = np.abs(S0)
    E12 = float(np.mean(absS**12))
    Sp = 2 * math.pi * np.abs(lo * S0 + S1)              # |S'|
    Dp2 = float(np.mean(36 * absS**10 * Sp**2))          # ||D'||^2
    return E12, Dp2


def grid_sum(Fs, W, phi):
    y = (np.arange(W) + phi) / W
    F = np.array(Fs, dtype=float)
    vals = np.zeros(W)
    for chunk in range(0, W, 4096):
        yy = y[chunk:chunk + 4096]
        # reduce F*y mod 1 exactly enough: F < 1e6, y has 1/W resolution
        ph = np.outer(yy, F) % 1.0
        vals[chunk:chunk + 4096] = np.abs(np.exp(2j * np.pi * ph).sum(axis=1))**12
    return float(vals.sum())


print("Exact twelfth moments and the section 4 sample bound, l <= 9")
worst_M3, worst_r1, worst_r2, worst_int, ntest = 0.0, 0.0, 0.0, 0.0, 0
for l in range(1, 10):
    t1 = time.time()
    cl = classes(l)
    for (q, e, v, W), items in sorted(cl.items()):
        for restricted in (False, True):
            Fs = [F for F, last in items if (last == 1 or not restricted)]
            if not Fs:
                continue
            P = p**q * (1 - p)**(l - q)
            E12, Dp2 = moments(Fs)
            worst_int = max(worst_int, abs(E12 - round(E12)) / max(1.0, E12))
            m3 = W * P**12 * E12
            worst_M3 = max(worst_M3, m3)
            mid = W * E12 + 2 * math.sqrt(E12 * Dp2)
            top = (1 + 24 * math.pi * l) * W * E12
            assert mid <= top * (1 + 1e-9), (l, q, e, v)
            for phi in (0.0, 0.5, *rng.random(3)):
                lhs = grid_sum(Fs, W, phi)
                ntest += 1
                assert lhs <= mid * (1 + 1e-9), (l, q, e, v, phi, lhs, mid)
                worst_r1 = max(worst_r1, lhs / mid)
                worst_r2 = max(worst_r2, lhs / top)
    print(f"  l={l}: {len(cl)} classes, {time.time() - t1:.1f} s")
print(f"max W int|B|^12 over all classes and subclasses, l <= 9: {worst_M3:.3e} (bound 64)")
print(f"max relative distance of E12 from an integer: {worst_int:.2e}")
print(f"{ntest} grid tests; max sum/(W||D||^2 + 2||D|| ||D'||) = {worst_r1:.4f}; "
      f"max sum/((1+24 pi l) W ||D||^2) = {worst_r2:.4f}")

print("\nTrivial bound W P m^11 >= W int|B|^12, worst class for each l <= 18")
for l in range(1, 19):
    counts = {}
    for x in range(2**l):
        bits = [(x >> i) & 1 for i in range(l)]
        W, e, v = cut(bits)
        key = (sum(bits), W)
        counts[key] = counts.get(key, 0) + 1
    worst = 0.0
    for (q, W), c in counts.items():
        P = p**q * (1 - p)**(l - q)
        worst = max(worst, W * P * (c * P)**11)
    print(f"  l={l:2d}: max W P m^11 = {worst:.3e}")
print(f"\nAll assertions passed in {time.time() - T0:.1f} s.")
