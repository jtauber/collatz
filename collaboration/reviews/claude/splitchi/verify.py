"""SplitChi: independent exact verification of the witness vectors (Claude, 1 Jan 2027).
Input: H_r{r}.bin, the little-endian uint64 vectors that SplitChi/chi_r15.cpp builds (dumped from an unmodified
copy plus one fwrite; the program's own output was byte-identical to chi_r15.txt).
For each depth r and ratio P/Q it checks condition (2),  prod_a (T h)(z + a 3^r) >= (P/Q) h(z)^3  on every unit z mod 3^r,
in two independent ways, both in exact integers:
  (A) a cyclic floor sweep written here from (7)-(8), with the product test (9) on z = 2 mod 3 and the
      symmetry argument for z = 1 mod 3;
  (B) for r <= 12, straight from the definition of T: (T h)(x) >= sum over admissible e <= 64 of 9 4^-e h((2^e x - 1)/3),
      a truncated (hence lower) bound, tested at every unit z of both classes, no symmetry or recurrence used.
Then the thresholds: -1/3 log2(P/Q) < a/b  iff  2^(3a) P^b > Q^b."""
import sys, array, time
from fractions import Fraction
TARGETS = {9: (43234820, 10**8), 12: (47545878, 10**8), 14: (49839983, 10**8), 15: (50855181, 10**8)}
DIR = sys.argv[1]
def load(r):
    a = array.array('Q'); a.frombytes(open(f"{DIR}/H_r{r}.bin", "rb").read())
    assert a.itemsize == 8 and len(a) == 3**(r - 1) and sys.byteorder == 'little'
    return a
def h_of(H, r):
    M = 3**r
    def h(z):
        z %= M
        if z % 3 == 2: return 4 * H[(z - 2) // 3]
        if z % 3 == 1: return H[((2 * z) % M - 2) // 3]
        return 0
    return h
def sweep(H, r, P, Q):
    N = 3**(r - 1); M = 3 * N; M3 = 3 * M; h = h_of(H, r)
    inv2 = (M3 + 1) // 2
    V = [0] * M; seen = bytearray(M); count = 0; y = 2; acc = 0
    for step in range(M + 30):
        y1 = y * inv2 % M3; y2 = y1 * inv2 % M3
        acc = (acc + 36 * h((y1 - 1) // 3)) // 16
        i = y2 // 3; V[i] = acc
        if not seen[i]: seen[i] = 1; count += 1
        y = y2
    assert count == M, "orbit is not one cycle"
    worst = None
    for k in range(N):
        lhs = Q * V[k] * V[k + N] * V[k + 2 * N]; rhs = P * (4 * H[k])**3
        if lhs < rhs: return False, k
        ratio = Fraction(lhs, Q * (4 * H[k])**3) if worst is None or k % 97 == 0 else None
    return True, None
def direct(H, r, P, Q, E=64):
    M = 3**r; M3 = 3 * M; h = h_of(H, r)
    bad = 0; tested = 0
    for z in range(M):
        if z % 3 == 0: continue
        prod = 1
        for a in range(3):
            x = z + a * M; W = 0
            for e in range(1, E + 1):
                if pow(2, e, 3) * x % 3 == 1:
                    W += 9 * 4**(E - e) * h((pow(2, e, M3) * x % M3 - 1) // 3)
            prod *= W
        tested += 1
        if Q * prod < P * h(z)**3 * 4**(3 * E): bad += 1
    return tested, bad
for r in (9, 12, 14, 15):
    P, Q = TARGETS[r]; H = load(r); t0 = time.time()
    assert all(1 <= x <= 2**55 for x in H)
    ok, k = sweep(H, r, P, Q)
    print(f"r={r:2d}  P/Q = {P}/{Q}  (A) cyclic sweep + (9): {'PASS' if ok else 'FAIL at k=%d' % k}  ({time.time() - t0:.0f} s)", flush=True)
    if r <= 12:
        t0 = time.time(); tested, bad = direct(H, r, P, Q)
        print(f"       (B) direct definition on all {tested} units: {bad} failures  ({time.time() - t0:.0f} s)", flush=True)
for (P, Q, a, b, name) in ((43234820, 10**8, 1613, 4000, "0.40325"), (50855181, 10**8, 16259, 50000, "0.32518"),
                           (43234820, 10**8, None, None, "2 - log2 3"), (50855181, 10**8, None, None, "1/3")):
    if a:   print(f"-1/3 log2({P}/{Q}) < {name}: {2**(3 * a) * P**b > Q**b}")
    elif name == "1/3": print(f"-1/3 log2({P}/{Q}) < 1/3 (2P > Q): {2 * P > Q}")
    else:   print(f"-1/3 log2({P}/{Q}) < 2 - log2 3 (64P > 27Q): {64 * P > 27 * Q}")
