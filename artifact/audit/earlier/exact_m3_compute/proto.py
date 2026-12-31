"""Prototype: closed-form 2-adic evaluation of every <=5-block parity prefix of length B.

u = 3^{-1} in Z_2.  For pattern 1^k0 0^l0 1^k1 0^l1 1^...:
  S1(k0,l0)      = -1 + 2^k0 u^k0 (1 - 2^l0)          (parity 1^k0 0^l0 1^inf)
  S2(k0,l0,k1)   = S1 + 2^Q u^h,  Q=k0+l0+k1, h=k0+k1  (parity 1^k0 0^l0 1^k1 0^inf)
  sig(k0,l0,k1,l1)= S2 - 2^P u^h, P=Q+l1               (parity ... 0^l1 1^inf)
The unique s<2^B with a given B-prefix is the 2-adic limit reduced mod 2^B.
"""
import sys, json
from collections import Counter

def v2(x):
    return (x & -x).bit_length() - 1

def run(s):
    k = v2(s + 1)
    x = 3**k * ((s + 1) >> k) - 1
    l = v2(x)
    return k, l, x >> l

def three(s):
    k, l, t = run(s); m, d, v = run(t); n, e, _ = run(v)
    return k, l, m, d, n

def closed(B, check=False):
    R = 3 * B + 64
    M = 1 << R
    MB = (1 << B) - 1
    inv3 = pow(3, -1, M)
    U = [pow(inv3, k, M) for k in range(B + 1)]
    hist = Counter(); best = -1; arg = []
    nleaf = 0
    def rec(tot, s, tup):
        nonlocal best, arg
        if check:
            t3 = three(s)
            assert t3 == tup, (B, s, t3, tup)
        hist[tot] += 1
        if tot > best: best, arg = tot, [s]
        elif tot == best: arg.append(s)
    # type 1
    s = MB; t = three(s); nleaf += 1; rec(t[0] + t[2] + t[4], s, t)
    for k0 in range(1, B):
        # type 2: 1^k0 0^e
        s = (-1 + (U[k0] << k0)) & MB
        t = three(s); nleaf += 1; rec(t[0] + t[2] + t[4], s, t)
        for l0 in range(1, B - k0):
            S1 = (-1 + (U[k0] << k0) - (U[k0] << (k0 + l0))) % M
            # type 3: 1^k0 0^l0 1^e
            s = S1 & MB
            t = three(s); nleaf += 1; rec(t[0] + t[2] + t[4], s, t)
            for k1 in range(1, B - k0 - l0):
                h = k0 + k1; Q = k0 + l0 + k1
                S2 = (S1 + (U[h] << Q)) % M
                # type 4: 1^k0 0^l0 1^k1 0^e
                hi = S2 >> B
                zp = v2(hi)
                X = S2 >> (B + zp)
                k2 = v2((X - U[h]) % (1 << (R - B - zp)))
                assert k2 < R - B - zp - 1
                l1 = B - Q + zp
                nleaf += 1
                rec(h + k2, S2 & MB, (k0, l0, k1, l1, k2))
                for l1 in range(1, B - Q):
                    P = Q + l1
                    sig = (S2 - (U[h] << P)) % M
                    z = v2(sig >> B)
                    assert z < R - B - 1
                    tot = B - l0 - l1 + z
                    nleaf += 1
                    rec(tot, sig & MB, (k0, l0, k1, l1, B - P + z))
    return best, sorted(arg), hist, nleaf

if __name__ == "__main__":
    ref = json.load(open('/private/tmp/claude-501/s/794034561327/scratchpad/break_triples/M3exact.json'))
    for B in map(int, sys.argv[1:]):
        best, arg, hist, nleaf = closed(B, check=(B <= 22))
        h = {t: c for t, c in hist.items() if t > B}
        r = ref[str(B)]
        rh = {int(a): b for a, b in r['hist'].items()}
        ok = best == r['max'] and arg == sorted(r['argmax']) and h == rh
        print(B, best, arg[:3], nleaf, 'OK' if ok else 'MISMATCH', flush=True)
        if not ok:
            print('  ref', r['max'], sorted(r['argmax'])[:5]); print('  hist', sorted(h.items())); print('  rhist', sorted(rh.items()))
