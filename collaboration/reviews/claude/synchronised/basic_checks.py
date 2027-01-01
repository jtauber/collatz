"""Independent elementary checks for synchronised.md (Claude review, 1 Jan 2027).

Shares no code with Astra's scripts. Standard library only.
Run: python3 -I -B collaboration/reviews/claude/synchronised/basic_checks.py
Covers: classes in section 1, constants, the section 4 affine table, the
finite example in the Verification section, identity (3), the simple-segment
constant in (2) on actual orbits, the climb bound of section 3, and the
exceptional-set exponent used in sections 5, 6 and 9.
"""
from fractions import Fraction as F
from math import log, log2, sqrt, comb, ceil, floor

ALPHA = log2(3)
MU = 2 - ALPHA


def oddstep(x):
    """Odd map: returns (S(x), valuation)."""
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def section(title):
    print()
    print("==", title)


# ---------------------------------------------------------------- section 1
section("Classes and constants (section 1, section 3, section 5)")
for v, (r, m) in {4: (5, 32), 6: (21, 128)}.items():
    hits = [x for x in range(1, 2 * m, 2) if oddstep(x)[1] == v]
    assert hits == [r, r + m], (v, hits)
    print(f"  v={v}: odd x below {2*m} with v2(3x+1)={v}: {hits}  -> class {r} mod {m}")
gamma = 1 / MU + 1 / (ALPHA - 1)
print(f"  1/mu = {1/MU:.10f}, 1/(alpha-1) = {1/(ALPHA-1):.10f}, gamma = {gamma:.10f}")
assert abs(gamma - 4.11893213) < 1e-8
print(f"  check (2/mu - 1)/alpha == 1/mu: {(2/MU - 1)/ALPHA:.12f} vs {1/MU:.12f}")
print(f"  (3-alpha)/10 = {(3-ALPHA)/10:.5f}  so z >= Y^(1-{(3-ALPHA)/10:.4f})/2 >= Y^0.8 eventually")
print(f"  alpha/10 = {ALPHA/10:.5f} (< 0.159 claimed bound on log_Y 3^t for t <= L/10)")
H = lambda p: -p * log2(p) - (1 - p) * log2(1 - p)
print(f"  H2(0.6) = {H(0.6):.5f}, 0.6*alpha = {0.6*ALPHA:.5f}, log2(3/2) = {log2(1.5):.5f}  (all < 1)")
# negative-binomial maximum: sup_u P(s_n = u) * sqrt(n)
for n in (10, 30, 100, 300, 1000):
    best = max(comb(u - 1, n - 1) * F(1, 2 ** u) for u in range(n, 4 * n))
    print(f"  sup_u pi_{n}(u) * sqrt(n) = {float(best)*sqrt(n):.6f}   (1/sqrt(4 pi) = {1/sqrt(4*3.141592653589793):.6f})")

# ---------------------------------------------------------------- section 4
section("Affine table of section 4, symbolic in j")
paths = {4: ((8037, 8192), (4, 1, 7)), 6: ((7957, 8192), (6, 5, 1))}
for v, ((a, b), word) in paths.items():
    rows = [(a, b)]
    for e in word:
        # 3(a + b j) + 1 = 2^e (a' + b' j) with a' odd, b' even: valuation exactly e for all j
        A, B = 3 * a + 1, 3 * b
        assert A % (1 << e) == 0 and B % (1 << e) == 0
        a, b = A >> e, B >> e
        assert a % 2 == 1 and b % 2 == 0, "image must be odd for every j"
        rows.append((a, b))
    print(f"  class {v}: start {rows[0]} -> {rows[1:]}, word {word}, total {sum(word)}")
    assert rows[-1] == (53, 54) and len(word) == 3 and sum(word) == 12
# start class membership for every j
assert 8037 % 32 == 5 and 8192 % 32 == 0 and 7957 % 128 == 21 and 8192 % 128 == 0
# brute-force the identities on the first 2000 indices
for j in range(2000):
    for v, ((a, b), word) in paths.items():
        x = a + b * j
        vals = []
        for e in word:
            x, got = oddstep(x)
            assert got == e
            vals.append(x)
        assert x == 53 + 54 * j
print("  brute force j < 2000: all valuations and endpoints agree")
# ranges: z in [Y/250, Y/160] -> both starts in (Y/2, Y], intermediates below cap
slope = F(8192, 54)
for (a, b) in [(8037, 8192), (7957, 8192)]:
    off = F(a) - slope * 53   # x = slope*z + off
    lo, hi = slope / 250, slope / 160
    print(f"  start = {float(slope):.6f} z + ({float(off):.3f}); z/Y in [1/250,1/160] gives x/Y in [{float(lo):.5f}, {float(hi):.5f}]")
    assert F(1, 2) < lo and hi < 1
inter = [F(1536, 54), F(2304, 54), F(384, 54), F(36, 54)]
print("  intermediate slopes / 54:", [round(float(s), 3) for s in inter], "(all below the start slope 151.7)")
c1 = (F(1, 160) - F(1, 250)) / 54
print(f"  index density c1 = (1/160 - 1/250)/54 = {float(c1):.6e} per unit of Y")

# ---------------------------------------------------------------- example
section("Finite example in the Verification section")
Y = 2178917


def first_exit(x, Y):
    seen, k, s = set(), 0, 0
    while x <= Y:
        if x in seen:
            return None
        seen.add(x)
        x, e = oddstep(x)
        k += 1
        s += e
    return x, k, s


for x in (2178917, 2178837):
    print(f"  x={x}: x mod 32={x%32}, x mod 128={x%128}, index j={(x-(8037 if x%32==5 else 7957))/8192}, label {first_exit(x, Y)}")
j = (2178917 - 8037) // 8192
z = 53 + 54 * j
print(f"  common z = {z}, z/Y = {z/Y:.6f}; window [1/250,1/160] = [{1/250:.6f}, {1/160:.6f}] -> inside: {Y/250 <= z <= Y/160}")
L = log2(Y)
print(f"  L = {L:.4f}, 4L = {4*L:.2f}, k = 36 -> late cutoff fails: {36 < 4*L}")

# ---------------------------------------------------------------- (2), (3)
section("Identity (3) and the simple-segment sum (2) on actual orbits")
worst = (0.0, None)
maxdev = 0.0
for x in range(3, 400001, 2):
    # shortcut orbit from x to its first hit of 1; record Omega over odd inputs
    t = g = 0
    omega = 0.0
    u = x
    while u != 1:
        if u % 2:
            omega += log2(1 + 1 / (3 * u))
            u = (3 * u + 1) // 2
            g += 1
        else:
            u //= 2
        t += 1
    # (3) with a = 1:  alpha g = t + log2(1/x) - Omega
    maxdev = max(maxdev, abs(ALPHA * g - (t + log2(1 / x) - omega)))
    if omega > worst[0]:
        worst = (omega, x)
print(f"  max |alpha g - (t + log2(a/z) - Omega)| over odd x <= 400001, a = 1: {maxdev:.2e}")
print(f"  max Omega on these simple segments: {worst[0]:.6f} at x = {worst[1]}")

# climb bound: from odd a, odd steps to exceed Y >= log_{3/2}((Y+1)/(a+1))
viol = 0
for a in range(1, 20001, 2):
    for Yc in (10**4, 10**5, 10**6):
        if a > Yc:
            continue
        u, k, seen = a, 0, set()
        while u <= Yc and u not in seen:
            seen.add(u)
            u, _ = oddstep(u)
            k += 1
        if u > Yc and k < log((Yc + 1) / (a + 1)) / log(1.5) - 1e-12:
            viol += 1
print(f"  climb bound violations (odd a <= 20001, three caps): {viol}")
assert viol == 0
# S(u)+1 <= (3/2)(u+1): (3u+1)/2^e + 1 <= (3u+1)/2 + 1 = 3(u+1)/2, equality iff e = 1
print("  S(u)+1 <= (3/2)(u+1): (3u+1)/2^e + 1 <= (3u+3)/2, equality iff e = 1")

# ---------------------------------------------------------------- exceptional set
section("Exceptional set of sections 5, 6, 9: total of first t odd steps exceeds 3t")
# Event {s_t > 3t} = {at most t odd parities among positions 0..3t}; first parity is odd.
# Exact probability with the remaining 3t parities fair: P(Bin(3t,1/2) <= t-1).
D2 = (1/3) * log2(2/3) + (2/3) * log2(4/3)
for t in (10, 20, 40, 80, 160):
    p = sum(comb(3 * t, i) for i in range(t)) / 2 ** (3 * t)
    print(f"  t={t:4d}: P = {p:.3e}, -log2 P / t = {-log2(p)/t:.4f}  (Chernoff rate 3*KL(1/3||1/2) = {3*D2:.4f} bits)")
# brute-force check that the parity event equals the valuation event on all residues mod 2^(3t+1)
for t in (1, 2, 3, 4):
    mod = 1 << (3 * t + 1)
    agree = 0
    for r in range(1, mod, 2):
        x = r + mod * 7  # a lift; parities of the first 3t+1 positions depend only on r
        # valuation total of the first t odd steps
        u, s = x, 0
        for _ in range(t):
            u, e = oddstep(u)
            s += e
        # count odd parities among shortcut positions 0..3t
        w, odd = x, 0
        for _ in range(3 * t + 1):
            if w % 2:
                odd += 1
                w = (3 * w + 1) // 2
            else:
                w //= 2
        agree += ((s > 3 * t) == (odd <= t))
    assert agree == mod // 2
print("  event {s_t > 3t} == {<= t odd parities in positions 0..3t}: verified on all odd residues, t <= 4")
print(f"  worst date t = L/20 gives exponent {3*D2/20:.5f} in Y, so c is about 0.012 (before the union over O(L) dates)")

# ---------------------------------------------------------------- constants in section 8
section("Section 8 truncation constants")
r = sqrt(3) / (2 * sqrt(2) - 1)
print(f"  sqrt3/(2sqrt2-1) = {r:.8f} (< 0.948: {r < 0.948})")
for tag, hi, h in (("b0", F(1, 160), 12), ("b4", F(3, 16), 2), ("b6", F(3, 64), 4)):
    ok = hi * h * h <= 1
    print(f"  {tag}: sqrt(max U) = {sqrt(hi):.5f} <= 1/{h} = {1/h:.5f}: {ok};  0.948^320/{h} = {0.948**320/h:.3e}")
    assert ok
lo4, hi4 = 0.883422856683, 0.883422875635
lo6, hi6 = 0.970739673941, 0.970739683417
print(f"  b4*b6 from the note's table: [{lo4*lo6:.10f}, {hi4*hi6:.10f}] vs claim (0.85757361, 0.85757365)")
lo0, hi0 = 0.995736411854, 0.995736415013
print(f"  1-b0 from the table: [{1-hi0:.12f}, {1-lo0:.12f}] vs (10) claim [0.004263584987, 0.004263588146]")
print(f"  nonnegative-martingale bound b0 >= 1 - 1/160 = {1-1/160:.6f}")

# ---------------------------------------------------------------- margin of the 4L cutoff
section("Margin of the cutoff 4L against the spread of the incoming clock (heuristic, CLT scale)")
# Fair shortcut walk: log2 gain per step is log2(3/2) or -1, drift -mu/2, variance alpha^2/4.
# First-passage time to fall L: mean 2L/mu, sd sqrt(2L/mu) * (alpha/2)/(mu/2).
# Odd count g = (t - L + O(1))/alpha, so sd_g = sd_t/alpha.
sd_t = sqrt(2 / MU) * ALPHA / MU
sd_g = sd_t / ALPHA
margin = gamma - 4
print(f"  sd of first-hit shortcut time = {sd_t:.3f} sqrt(L); sd of incoming odd count = {sd_g:.3f} sqrt(L)")
print(f"  mean final odd clock is at least gamma L = 4L + {margin:.4f} L")
for z in (1, 2):
    print(f"  margin equals {z} sd when L = {(z*sd_g/margin)**2:.0f}")
from math import erf
for Lv in (64, 128, 1024, 8192):
    zs = margin * sqrt(Lv) / sd_g
    print(f"  L = {Lv:5d}: margin/sd = {zs:.3f}, normal mass below the cutoff about {0.5*(1-erf(zs/sqrt(2))):.3f}")
print("\nAll assertions passed.")
