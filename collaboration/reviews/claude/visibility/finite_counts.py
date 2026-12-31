"""Independent recount of the finite-depth counts quoted in §9 of
collision/visibility/manuscript.md: 729 cells at depth six, 41 nested cases
over six caps, 82 multiple counts over the tested thresholds.
Definitions (from §9 and the supplement README): caps B in {1, 9/8, 5/4, 3/2, 2, 9/4};
stopped words = first index with A_i > B, of length k <= 6; the depth-6 branch
density of w is (L_w rho_{6-k})(v) = A_w rho_{6-k}(F_w^{-1} v) on I_w.
Nested: a (cap, cell) with positive branch density from >= 2 lengths.
Multiple: a (cap, threshold t, cell) with >= 2 branches above t, t in {1/3,1,2,3,4}.
Also checks the finite analogue of the decomposition (7) and the defect identity
used in Lemma 4.  rho_j computed by direct periodic summation (density_check.py)."""
from fractions import Fraction as Q
N = 6

def build(N):
    ps = [[Q(1)]]
    for n in range(1, N+1):
        mod = 3**n; per = 2*3**(n-1); inv2 = pow(2, -1, mod)
        out = [Q(0)]*mod; g = 1
        norm = Q(1, 2**per - 1)
        for r in range(1, per+1):
            g = g*inv2 % mod
            wt = Q(2**(per-r))*norm
            for z, a in enumerate(ps[-1]):
                if a:
                    out[(3*z+1)*g % mod] += wt*a
        ps.append(out)
    return [[3**n*x for x in p] for n, p in enumerate(ps)]

rho = build(N)
M = 3**N

def Fw(w, y, depth):
    mod = 3**depth
    for e in reversed(w):
        y = (3*y+1)*pow(2, -e, mod) % mod
    return y

def stopped(B):
    out = []
    def rec(w, A):
        if len(w) == N:
            return
        e = 1
        while True:
            A2 = A*Q(3, 2**e)
            # any word that could still cross by depth N must have A2*(3/2)^(N-len-1) > B
            if A2*Q(3, 2)**(N-len(w)-1) <= B:
                break
            if A2 > B:
                out.append((w+(e,), A2))
            else:
                rec(w+(e,), A2)
            e += 1
    rec((), Q(1))
    return out

nested = multiple = 0
for B in (Q(1), Q(9, 8), Q(5, 4), Q(3, 2), Q(2), Q(9, 4)):
    br = []
    for w, A in stopped(B):
        k = len(w); g = {}
        for y in range(3**(N-k)):
            g[Fw(w, y, N)] = A*rho[N-k][y]
        br.append((k, A, g))
    # finite version of (7): rho_N minus the branches is a nonnegative 'cap' part
    cap = list(rho[N])
    for k, A, g in br:
        for v, x in g.items():
            cap[v] -= x
    assert min(cap) >= 0
    # tilted masses: sum over branches of 3^-k A^2 = P_*(tau <= N)
    for v in range(M):
        if len({k for k, A, g in br if g.get(v, 0) > 0}) >= 2:
            nested += 1
    for t in (Q(1, 3), Q(1), Q(2), Q(3), Q(4)):
        for v in range(M):
            vals = [g[v] for k, A, g in br if g.get(v, 0) > t]
            # defect identity on {N_t >= 1} (Lemma 4 proof)
            dft = max(rho[N][v]-t, 0) - sum(x-t for x in vals)
            assert dft >= 0
            if vals:
                assert dft == rho[N][v] - sum(vals) + (len(vals)-1)*t
            multiple += len(vals) >= 2
print('cells', M, 'nested', nested, 'multiple', multiple)
assert (M, nested, multiple) == (729, 41, 82)
print('finite_counts PASS')
