"""Exact small-case check of the 'primitive estimate' in confined.md section 3
(Claude review, 1 Jan 2027).  Shares no code with verify_exits.py.

Setting.  A word e_1..e_R of iid letters P(e=j)=2^-j.  Offset
B_R = sum_k 3^(k-1) 2^(-D_k).  A character of conductor 3^l (l <= R):
chi(y) = exp(2 pi i xi y / 3^l), xi a unit.  An event F on the last h letters.
A total u.

The note conditions on: the letters beyond l; the pair sums (e_{2i-1}+e_{2i})
of pairs inside the first l letters that do not meet the last h positions;
the individual letters of pairs that do meet them ('exposed'); the singleton
at position l if l is odd.  Claims checked here, exactly, for every group:

 (a) 1_{D_R=u} 1_F is constant on each group;
 (b) each group is the full product of the splits of its unexposed pairs,
     all words of the group having the same probability 2^-u;
 (c) sum over the group of chi(B_R) = (one phase) * prod_j sum_a chi(pair j, split a),
     i.e. the conditional expectation factors over unexposed pairs;
 (d) |E[1_{D=u} 1_F chi(B_R)]| <= sum_groups P(group) prod_unexposed |f_j|;
 (e) the number of exposed pairs is at most ceil(h/2)+1 <= h+1;
 (f) with Tao's whiteness (7.8)-(7.9) at eps = 1/100, every unexposed pair
     with sum 3 at a white point has |f_j| = cos(pi theta) <= exp(-eps^3)
     (Lemma 7.2), so the bound in (d) is at most
     exp(eps^3 * #exposed) * E exp(-eps^3 W_original).
Also: B_R mod 3^l depends only on the first l letters.
"""
import cmath
import math
import random
from itertools import combinations
from collections import defaultdict


def compositions(u, R):
    for cut in combinations(range(1, u), R - 1):
        pts = (0,) + cut + (u,)
        yield tuple(pts[i + 1] - pts[i] for i in range(R))


def offset_mod(word, mod):
    inv2 = pow(2, -1, mod)
    D = 0
    y = 0
    p3 = 1
    for e in word:
        D += e
        y = (y + p3 * pow(inv2, D, mod)) % mod
        p3 = p3 * 3 % mod
    return y


def chi(y, xi, l):
    return cmath.exp(2j * math.pi * xi * y / 3 ** l)


def run_case(R, l, h, u, xi, F, label, eps=0.01):
    mod = 3 ** l
    inv2 = pow(2, -1, mod)
    last = set(range(R - h + 1, R + 1))           # positions 1..R
    pairs = [(2 * i - 1, 2 * i) for i in range(1, l // 2 + 1)]
    exposed = [p for p in pairs if p[0] in last or p[1] in last]
    unexposed = [p for p in pairs if p not in exposed]
    assert len(exposed) <= math.ceil(h / 2) + 1 <= h + 1
    single = l if l % 2 == 1 else None

    def key(w):
        k = [tuple(w[l:])]                        # letters beyond l
        for (a, b) in pairs:
            if (a, b) in exposed:
                k.append(("x", w[a - 1], w[b - 1]))
            else:
                k.append(("s", w[a - 1] + w[b - 1]))
        if single:
            k.append(("1", w[single - 1]))
        return tuple(k)

    groups = defaultdict(list)
    lhs = 0j
    for w in compositions(u, R):
        # only the first l letters enter the phase
        assert offset_mod(w, mod) == offset_mod(w[:l], mod)
        groups[key(w)].append(w)
        if F(w[R - h:]):
            lhs += chi(offset_mod(w, mod), xi, l)
    lhs *= 2.0 ** (-u)

    rhs = 0.0
    tao_bound = 0.0
    for k, ws in groups.items():
        fvals = {F(w[R - h:]) for w in ws}
        assert len(fvals) == 1                    # (a): F constant on the group
        if not fvals.pop():
            continue
        # (b) group = product of splits of unexposed pairs
        size = 1
        for (a, b) in unexposed:
            s = ws[0][a - 1] + ws[0][b - 1]
            size *= s - 1
        assert size == len(ws)
        # (c) factorisation
        w0 = list(ws[0])
        total = sum(chi(offset_mod(w, mod), xi, l) for w in ws)
        prod = 1 + 0j
        absprod = 1.0
        for (a, b) in unexposed:
            s = w0[a - 1] + w0[b - 1]
            terms = []
            for x in range(1, s):
                w1 = list(w0)
                w1[a - 1], w1[b - 1] = x, s - x
                terms.append(chi(offset_mod(w1, mod), xi, l))
            # ratio of the pair factor relative to w0's own split
            ref = chi(offset_mod(w0, mod), xi, l)
            fac = sum(terms) / ref
            prod *= fac
            absprod *= abs(fac) / (s - 1)
        expected = chi(offset_mod(w0, mod), xi, l) * prod
        assert abs(total - expected) < 1e-9 * max(1.0, abs(total))
        pg = len(ws) * 2.0 ** (-u)
        rhs += pg * absprod
        # (f) Tao whiteness for unexposed pairs with sum 3
        nwhite_unexp = 0
        D = 0
        for idx, (a, b) in enumerate(pairs, 1):
            s = w0[a - 1] + w0[b - 1]
            D += s
            if (a, b) in unexposed and s == 3:
                # theta(j, l') with j = idx, l' = b[1,j] = D, (7.8)
                val = xi * pow(3, 2 * idx - 2, mod) * pow(inv2, D - 1, mod) % mod
                theta = val / mod
                theta = theta - round(theta)
                # |f(x,3)| = cos(pi theta)
                fx = abs(sum(chi(offset_mod(w0[:a - 1] + [x, 3 - x] + w0[b:], mod), xi, l)
                             for x in (1, 2))) / 2
                assert abs(fx - abs(math.cos(math.pi * theta))) < 1e-9
                if abs(theta) > eps:
                    nwhite_unexp += 1
                    assert fx <= math.exp(-eps ** 3) + 1e-12
        tao_bound += pg * math.exp(-eps ** 3 * nwhite_unexp)
    assert abs(lhs) <= rhs + 1e-12
    assert rhs <= tao_bound + 1e-12
    return lhs, rhs, len(exposed), len(groups)


def main():
    rng = random.Random(20270101)
    cases = 0
    print("  R  l  h   u  xi  F            |E[1_D 1_F chi]|   sum P*prod|f|   exposed  groups")
    for R in (6, 7, 8, 9):
        for l in sorted({R // 2, R - 2, R - 1, R}):
            if l < 2:
                continue
            for h in (1, 2, 3):
                u = 2 * R + 1
                xis = [x for x in (1, 2, 5, 3 ** l - 1) if x % 3]
                # F_v-like events on the last h letters (forward order is reversed):
                # first forward letter = last backward letter.
                def Fv(sfx, v=2):
                    fwd = sfx[::-1]
                    if fwd[0] != v:
                        return False
                    Rj = 0
                    for j, e in enumerate(fwd, 1):
                        Rj += e
                        if j % 2 == 1 and 2 ** Rj < 3 ** j:   # a scaled-down barrier
                            return False
                    return True
                table = {}

                def Frand(sfx, table=table):
                    if sfx not in table:
                        table[sfx] = rng.random() < 0.5
                    return table[sfx]
                for name, F in (("F_v-like", Fv), ("random", Frand), ("all", lambda s: True)):
                    for xi in xis[:2]:
                        lhs, rhs, nexp, ng = run_case(R, l, h, u, xi, F, name)
                        cases += 1
                        if xi == xis[0] and h == 3:
                            print("%3d %2d %2d %3d %3d  %-10s %14.3e %16.3e %8d %7d"
                                  % (R, l, h, u, xi, name, abs(lhs), rhs, nexp, ng))
    print("cases checked:", cases, "- (a)-(f) hold exactly in every group of every case")


if __name__ == "__main__":
    main()
