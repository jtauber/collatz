"""Independent brute-force check of the collision split law (Claude, review).

Shares no code with split_recovery.py. Works straight from the definition:
two independent histories with letters e>=1 of probability 2^-e, first map
F_e(z) = (3z+1)/2^e outermost, conditioned on equal residue mod 3^n;
K = number of equal initial letters, capped at n.

Letter i (1 = outermost) affects the residue mod 3^n only through its class
mod P_i = 2*3^(n-i). Enumerate all class words. Within one class, two
independent letters are literally equal with probability
s_i = (2^P_i - 1)/(2^P_i + 1). So given two class words that agree in
exactly their first m classes, the law of K depends only on m.
All arithmetic is exact (Python integers and Fractions).

Two enumerations are used: an explicit list of class words (depth <= 4)
and a depth-first search (any depth; depth 5 has 1.9 million class words).
Run: python3 -B pairs_bruteforce.py [maxdepth]   (default 5)
"""
import sys
from fractions import Fraction as Fr


def periods_of(n):
    return [2 * 3 ** (n - i) for i in range(1, n + 1)]


def B_explicit(n):
    """B[m][x] = sum over class prefixes u of length m of
    (sum of weight numerators of class words extending u with residue x)^2.
    Word weight = prod_i 2^(P_i - c_i) / prod_i (2^P_i - 1)."""
    mod = 3 ** n
    inv2 = pow(2, -1, mod)
    words = [((), 1, 0, 1)]  # (classes, slope, offset, weight numerator)
    for P in periods_of(n):
        new = []
        for cls, a, b, wt in words:
            for c in range(1, P + 1):
                t = pow(inv2, c, mod)
                new.append((cls + (c,), a * 3 * t % mod, (a * t + b) % mod,
                            wt * 2 ** (P - c)))
        words = new
    assert all(a % mod == 0 for _, a, _, _ in words)  # residue = offset
    B = []
    for m in range(n + 1):
        groups = {}
        for cls, a, b, wt in words:
            groups[(cls[:m], b)] = groups.get((cls[:m], b), 0) + wt
        Bm = {}
        for (u, x), v in groups.items():
            Bm[x] = Bm.get(x, 0) + v * v
        B.append(Bm)
    return B


def B_dfs(n):
    """Same B by depth-first search, with low memory."""
    mod = 3 ** n
    inv2 = pow(2, -1, mod)
    periods = periods_of(n)
    B = [dict() for _ in range(n + 1)]

    def node(i, a, b, w):
        if i == n:
            out = {b: w}
        else:
            out = {}
            P = periods[i]
            t = 1
            for c in range(1, P + 1):
                t = t * inv2 % mod
                sub = node(i + 1, a * 3 * t % mod, (a * t + b) % mod,
                           w << (P - c))
                for x, v in sub.items():
                    out[x] = out.get(x, 0) + v
        Bi = B[i]
        for x, v in out.items():
            Bi[x] = Bi.get(x, 0) + v * v
        return out

    node(0, 1, 0, 1)
    return B


def joint_law(n, B):
    """Exact joint law P(K=j, residue x) under the collision experiment."""
    periods = periods_of(n)
    den = 1
    for P in periods:
        den *= 2 ** P - 1
    s = [Fr(2 ** P - 1, 2 ** P + 1) for P in periods]

    def pi(m):  # law of K given exact class agreement length m
        out = [Fr(0)] * (n + 1)
        prod = Fr(1)
        for j in range(m):
            out[j] = prod * (1 - s[j])
            prod *= s[j]
        out[m] = prod
        return out

    joint = {x: [Fr(0)] * (n + 1) for x in B[0]}
    for m in range(n + 1):
        law = pi(m)
        for x in joint:
            Am = B[m].get(x, 0) - (B[m + 1].get(x, 0) if m < n else 0)
            assert Am >= 0
            if Am:
                for j in range(m + 1):
                    joint[x][j] += Am * law[j]
    total = sum(B[0].values())          # = (den^2) * sum_x mu_n(x)^2
    for x in joint:
        joint[x] = [v / total for v in joint[x]]
    E = Fr(total, den * den) * 3 ** n   # E_n = int f_n^2 dm
    return joint, E


def success(joint, n, h):
    cells = {}
    for x, row in joint.items():
        acc = cells.setdefault(x % 3 ** h, [Fr(0)] * (n + 1))
        for j in range(n + 1):
            acc[j] += row[j]
    return sum(max(r) for r in cells.values())


if __name__ == "__main__":
    maxdepth = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    print("Brute force over class words; exact rationals.")
    for n in range(1, maxdepth + 1):
        B = B_dfs(n)
        if n <= 4:
            assert B == B_explicit(n)
        joint, E = joint_law(n, B)
        assert sum(sum(r) for r in joint.values()) == 1
        marg = [sum(joint[x][j] for x in joint) for j in range(n + 1)]
        assert marg[n] == 1 / E                       # 434 (13), last atom
        S = [success(joint, n, h) for h in range(n + 1)]
        assert all(S[h] <= S[h + 1] for h in range(n))
        assert S[1] == S[0]                           # 434 end of section 4
        assert S[n] < 1
        print(f"n={n}  E_n={float(E):.9f}"
              + (f" = {E}" if n <= 3 else ""))
        print("   P(K=k), k=0..n:", [f"{float(v):.9f}" for v in marg])
        print("   S_(n,h), h=0..n:", [f"{float(v):.10f}" for v in S])
        if n <= 3:
            print(f"   S_(n,n) = {S[n]}")
