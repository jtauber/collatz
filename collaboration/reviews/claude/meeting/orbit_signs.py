"""Check the sign statements at the end of meeting.md Section 1 on every
placement x in Z/2^(n+3), for n = 10 and 13, widths 1 and 3.

Reviewer code (Claude). Votes come from literal histories (literal_expansion.py).

For a common vertex (i, a), 2 <= i <= n-2, and tails s (ending in one) and t
(ending in zero) from it, strictly ordered at i+1..n-1 with s lower, let
g_s(x) be the window vote of all histories whose last n-i bits are s.  This is
F_{i,a}(x - X(s)).  Checks:
  * g_t(x) = g_s(x + h) for all x, where h = X(pi s) - X(pi t) from literal
    source lifts with a common prefix pi; v_2(h) = i;
  * g_s sums to zero over the eight lifts x + cB;
  * if P_{i,a} is odd: g_s never vanishes, and on every orbit of x -> x + h
    (length 2^(n+3-i)) the term g_s(x) g_t(x) is negative at >= 2 sites.
"""
from literal_expansion import ceil_count, is_tie, histories, LAB
from pair_level import source_lift, v2


def vote_table(n, hist, w):
    """vote[h][x] for every history h and every x in [0, Q)."""
    B, Q, k = 2**n, 2**(n+3), ceil_count(n)
    m3 = pow(3, k, 8)
    tab = []
    for r, bits, y in hist:
        row = [0]*Q
        for x in range(Q):
            z0 = x + ((r - x) % B)
            t0 = (z0 - r)//B
            row[x] = sum(LAB[(y + m3*(t0+d)) % 8] for d in range(w))
        tab.append(row)
    return tab


def main():
    for n in (10, 13):
        assert is_tie(n)
        k, B, Q = ceil_count(n), 2**n, 2**(n+3)
        hist = histories(n)
        index = {bits: i for i, (r, bits, y) in enumerate(hist)}
        lift = [source_lift(n, r, y) for r, bits, y in hist]
        Pia = {}
        for r, bits, y in hist:
            for i in range(n+1):
                Pia.setdefault((i, sum(bits[:i])), set()).add(bits[:i])
        for w in (1, 3):
            tab = vote_table(n, hist, w)
            stats = dict(pairs=0, odd=0, min_neg=None, even_zero=0)
            for i in range(2, n-1):
                suf = {}
                for h, (r, bits, y) in enumerate(hist):
                    suf.setdefault(bits[i:], []).append(h)
                g = {s: [sum(col) for col in zip(*(tab[h] for h in hs))]
                     for s, hs in suf.items()}
                for s in g:
                    for x in range(B):
                        assert sum(g[s][x + c*B] for c in range(8)) == 0
                ones = [s for s in suf if s[-1] == 1]
                zeros = [s for s in suf if s[-1] == 0]
                for s in ones:
                    a = k - sum(s)
                    for t in zeros:
                        if k - sum(t) != a:
                            continue
                        cs, ct, ok = a, a, True
                        for e in range(n-1-i):
                            cs += s[e]
                            ct += t[e]
                            if not cs < ct:
                                ok = False
                                break
                        if not ok:
                            continue
                        stats['pairs'] += 1
                        pi = hist[suf[s][0]][1][:i]
                        hshift = (lift[index[pi + s]] - lift[index[pi + t]]) % Q
                        assert v2(hshift) == i
                        gs, gt = g[s], g[t]
                        assert all(gt[x] == gs[(x + hshift) % Q] for x in range(Q))
                        P = len(Pia[(i, a)])
                        if P % 2 == 1:
                            stats['odd'] += 1
                            assert all(gs)
                            seen = bytearray(Q)
                            for x0 in range(Q):
                                if seen[x0]:
                                    continue
                                x, length, neg = x0, 0, 0
                                while not seen[x]:
                                    seen[x] = 1
                                    length += 1
                                    if gs[x]*gt[x] < 0:
                                        neg += 1
                                    x = (x + hshift) % Q
                                assert length == 2**(n+3-i)
                                assert neg >= 2
                                mn = stats['min_neg']
                                stats['min_neg'] = neg if mn is None else min(mn, neg)
                        else:
                            if not all(gs):
                                stats['even_zero'] += 1
            print(f"n={n} w={w}: tail pairs {stats['pairs']}, with P_(i,a) odd "
                  f"{stats['odd']}; all shifts have v2 = i and g_t = g_s(.+h); "
                  f"eight-lift sums zero; odd P: no zero, every orbit has length "
                  f"2^(n+3-i) and >= {stats['min_neg']} negative sites (claim: 2); "
                  f"even P with a zero somewhere: {stats['even_zero']}")
    print("PASS")


if __name__ == "__main__":
    main()
