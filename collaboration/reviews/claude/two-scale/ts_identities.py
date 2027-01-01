#!/usr/bin/env python3
"""Claude's independent brute-force checks for two-scale.md sections 1-3.

Shares no code with Astra's verify_exits.py.  Everything is exact (Fractions
and integers).  For each cap pair (Y, 2Y) it computes the first-exit lists by
forward iteration from every odd start, then checks

  D1  e_X = max(a_X, d_X) at both caps, with the COMMON depth n = floor(log_3 Y)
      and the enlarged eligible set (gain > 1 through max(0, floor(log2 x)-1)
      shortcut steps);
  D2  every winning path has all odd-step and shortcut prefix gains > 1;
  D3  every first-exit path with k > n has x < 2^(s+2) at cap 2Y (2^(s+1) at Y);
  D4  every positive exit also has the one-step arrival of weight 3/(2y);
  U   ||e^dn - (a u d)^dn||_1 == sum_y min(a, d) exactly (sorted union);
  M   per-root monotonicity w_2Y(x) <= w_Y(x), and
      D_2Y <= D_Y + sum_{x in K, Y < x <= 2Y} 1/x  (equation (4));
  T   Delta_Y <= D_Y + D_2Y + ||a_2Y^dn - P a_Y^dn||_1  (route to (5));
  S   max a_X <= (3/2)^n / Y;
  A   the alignment chain behind equality in (1): whenever the top J eligible
      entries beat every short entry at both caps,
      |Delta_Y - ||(d_2Y[1..J],0^J) - P d_Y[1..J]|| - ||a_2Y - P a_Y|| |
        <= overlaps + eligible tails after J + 2 * sum of top J short entries at 2Y.
It also records how often the decomposition at cap 2Y would FAIL with the
unenlarged set of exits.md, to show the enlargement is needed.

Run from the repository root:
  python3 -I -B collaboration/reviews/claude/two-scale/ts_identities.py
"""
from fractions import Fraction as Fr
from itertools import zip_longest


def S(x):
    t = 3 * x + 1
    v = 0
    while t % 2 == 0:
        t //= 2
        v += 1
    return t, v


def first_exit(x, X):
    """Return (y, k, s, vals) for the first odd iterate > X, or None on a repeat.
    vals is the list of valuations along the path."""
    seen = set()
    vals = []
    z = x
    while z <= X:
        if z in seen:
            return None
        seen.add(z)
        z, v = S(z)
        vals.append(v)
    return z, len(vals), sum(vals), vals


def shortcut_ok(x, steps):
    """Gain 3^k/2^j > 1 at every shortcut time j = 1..steps (T(x)=(3x+1)/2 or x/2)."""
    k = 0
    z = x
    for j in range(1, steps + 1):
        if z % 2:
            z = (3 * z + 1) // 2
            k += 1
        else:
            z //= 2
        if not 3 ** k > 2 ** j:
            return False
    return True


def in_K_enlarged(x):
    return shortcut_ok(x, max(0, x.bit_length() - 2))   # floor(log2 x) - 1


def in_K_exits(x):
    return shortcut_ok(x, x.bit_length() - 1)            # floor(log2 x)


def prefix_gains_ok(vals):
    """Odd-step prefix gains G_j = 3^j/2^{s_j} > 1 for j=1..k, and the
    shortcut prefix gains inside each block too."""
    s = 0
    for j, v in enumerate(vals, 1):
        # shortcut times inside block j: gain 3^j / 2^(s+1+i) for i=0..v-1
        for i in range(v):
            if not 3 ** j > 2 ** (s + 1 + i):
                return False
        s += v
    return True


def l1_sorted(p, q):
    a = sorted(p, reverse=True)
    b = sorted(q, reverse=True)
    return sum((abs(u - w) for u, w in zip_longest(a, b, fillvalue=Fr(0))), Fr(0))


def split(w):
    out = []
    for t in sorted(w, reverse=True):
        out += [t / 2, t / 2]
    return out


def tables(X, n):
    e, a, d, dex = {}, {}, {}, {}
    win = {}          # y -> list of (x, vals) achieving e
    roots = {}        # x -> weight at cap X (None if no exit)
    for x in range(1, X + 1, 2):
        r = first_exit(x, X)
        if r is None:
            roots[x] = None
            continue
        y, k, s, vals = r
        w = Fr(3 ** k, 2 ** s * y)
        roots[x] = (w, k, s)
        if w > e.get(y, 0):
            e[y] = w
            win[y] = [(x, vals)]
        elif w == e.get(y, 0):
            win[y].append((x, vals))
        if k <= n and w > a.get(y, 0):
            a[y] = w
        if in_K_enlarged(x) and w > d.get(y, 0):
            d[y] = w
        if in_K_exits(x) and w > dex.get(y, 0):
            dex[y] = w
    return e, a, d, dex, win, roots


def depth(Y):
    n = 0
    while 3 ** (n + 1) <= Y:
        n += 1
    return n


ALIGN = [0]


def check_pair(Y, record):
    n = depth(Y)
    out = {}
    T = {}
    for X in (Y, 2 * Y):
        e, a, d, dex, win, roots = tables(X, n)
        # D1
        for y in e:
            assert e[y] == max(a.get(y, 0), d.get(y, 0)), (Y, X, y)
        fails_exitsK = sum(1 for y in e if e[y] != max(a.get(y, 0), dex.get(y, 0)))
        # D2 and D3 (all paths with k>n, not only winners)
        for y, lst in win.items():
            for x, vals in lst:
                assert prefix_gains_ok(vals), (Y, X, y, x)
        lim = 2 if X == 2 * Y else 1
        for x, r in roots.items():
            if r is None:
                continue
            w, k, s = r
            if k > n:
                assert x < 2 ** (s + lim), (Y, X, x)
        # D4
        for y in e:
            assert y % 6 == 5 and (2 * y - 1) // 3 <= X
            assert a.get(y, 0) >= Fr(3, 2 * y)
        # U
        lhs = l1_sorted(list(e.values()), list(a.values()) + list(d.values()))
        rhs = sum((min(a.get(y, 0), d.get(y, 0)) for y in e), Fr(0))
        assert lhs == rhs, (Y, X)
        # S
        if a:
            assert max(a.values()) <= Fr(3 ** n, 2 ** n * Y)
        T[X] = dict(e=e, a=a, d=d, roots=roots, fails=fails_exitsK, overlap=rhs)
    tY, t2 = T[Y], T[2 * Y]
    # M
    for x, r in tY['roots'].items():
        r2 = t2['roots'][x]
        if r is None:
            assert r2 is None, (Y, x)
        elif r2 is not None:
            assert r2[0] <= r[0], (Y, x)
    DY = sum(tY['d'].values(), Fr(0))
    D2 = sum(t2['d'].values(), Fr(0))
    newK = sum((Fr(1, x) for x in range(Y + 1, 2 * Y + 1)
                if x % 2 and in_K_enlarged(x)), Fr(0))
    assert D2 <= DY + newK, Y
    # T
    Delta = l1_sorted(list(t2['e'].values()), split(tY['e'].values()))
    short = l1_sorted(list(t2['a'].values()), split(tY['a'].values()))
    assert Delta <= DY + D2 + short, Y
    # A: the alignment chain behind equality in (1), checked exactly whenever
    #    the top J eligible entries exceed every short entry at both caps
    for J in range(1, 7):
        ddY = sorted(tY['d'].values(), reverse=True)
        dd2 = sorted(t2['d'].values(), reverse=True)
        aaY = sorted(tY['a'].values(), reverse=True)
        aa2 = sorted(t2['a'].values(), reverse=True)
        if len(ddY) < J or len(dd2) < J or not aaY or not aa2:
            break
        if not (ddY[J - 1] > aaY[0] and dd2[J - 1] > aa2[0]):
            break
        main = (l1_sorted(dd2[:J], split(ddY[:J]))      # zeros pad automatically
                + l1_sorted(aa2, split(aaY)))
        err = (tY['overlap'] + t2['overlap'] + sum(ddY[J:], Fr(0)) + sum(dd2[J:], Fr(0))
               + 2 * sum(aa2[:J], Fr(0)))
        assert abs(Delta - main) <= err, (Y, J)
        ALIGN[0] += 1
    if record:
        print(f"{Y:7d} {n:2d} {float(Delta):.6f} {float(DY):.6f} {float(D2):.6f} "
              f"{float(short):.6f} {float(tY['overlap']):.2e} {float(t2['overlap']):.2e} "
              f"{tY['fails']:4d} {t2['fails']:4d}")
    return tY['fails'], t2['fails']


def main():
    print("python3 -I -B collaboration/reviews/claude/two-scale/ts_identities.py")
    caps = list(range(3, 801))
    extra = [242, 243, 244, 728, 729, 730, 1000, 2186, 2187, 2188, 4096,
             6560, 6561, 6562, 19682, 19683, 19684, 32768, 59048, 59049, 59050]
    print("Y range 3..800 (all integers), then selected larger caps")
    print("      Y  n  Delta_Y    D_Y      D_2Y     short_dist  ovlp_Y   ovlp_2Y "
          "failY fail2Y (exits.md K)")
    f1 = f2 = 0
    first_fail = None
    for Y in caps:
        a, b = check_pair(Y, Y in (3, 9, 27, 81, 243, 729) or Y % 100 == 0)
        f1 += a
        f2 += b
        if b and first_fail is None:
            first_fail = Y
    for Y in extra:
        a, b = check_pair(Y, True)
        f1 += a
        f2 += b
    print(f"caps checked {len(caps) + len(extra)}; all of D1-D4, U, M, (4), T, S hold")
    print(f"A: alignment chain |Delta - (large part + short part)| <= costs checked "
          f"exactly in {ALIGN[0]} (cap, J) cases")
    print(f"with the unenlarged K of exits.md: failures of e=max(a,d) at cap Y: {f1}, "
          f"at cap 2Y: {f2}; first Y with a failure at 2Y: {first_fail}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    main()
