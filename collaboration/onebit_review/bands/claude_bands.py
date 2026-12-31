"""Claude's independent check of bands.md (Astra, 9ce62183d5d6f358), stdlib only.

For beta = log2 3 - 1 and several (j, r), build M (columns: law of the time-j level given survival and
terminal level), then for random strictly positive targets and for interior targets placed on a diagonal
(a non-band pair, where only the facet argument rules out fewer bands):
  (a) some representation on ceil(d/2) bands exists, of the stated pattern (pairs from the top end,
      singleton at the lowest index when d is odd... any pattern is accepted, but we record it);
  (b) no representation on ceil(d/2) - 1 bands exists;
  (c) the smallest upper end over band representations equals the smallest upper end over all
      representations (Caratheodory: d-subsets of columns).
Representations are found by exhaustive search over supports of size <= d with a nonnegative exact solve
(least squares residual < 1e-11)."""
import itertools
import math
import random

BETA = math.log2(3) - 1
P = 1 / (1 + BETA)
Q = 1 - P


def d(i):
    return 1 + math.floor(i * BETA)


def step(i):
    c = math.floor((i + 1) * BETA) - math.floor(i * BETA)
    return [[P * Q ** (u + c - v) if v <= u + c else 0.0 for v in range(d(i + 1))] for u in range(d(i))]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def build(j, r):
    surv = [[1.0]]
    for i in range(j):
        surv = matmul(surv, step(i))
    prod = [[1.0 if a == b else 0.0 for b in range(d(j))] for a in range(d(j))]
    for i in range(j, r):
        prod = matmul(prod, step(i))
    sr = matmul(surv, prod)[0]
    return [[surv[0][h] * prod[h][z] / sr[z] for z in range(d(r))] for h in range(d(j))]


def solve_nonneg(cols, y):
    """Least squares on the given columns plus the sum-to-one row; returns weights if exact and >= 0."""
    n = len(cols)
    A = [[c[i] for c in cols] for i in range(len(y))] + [[1.0] * n]
    b = list(y) + [1.0]
    # normal equations
    N = [[sum(A[k][a] * A[k][c] for k in range(len(A))) for c in range(n)] + [sum(A[k][a] * b[k] for k in range(len(A)))] for a in range(n)]
    for a in range(n):
        piv = max(range(a, n), key=lambda k: abs(N[k][a]))
        if abs(N[piv][a]) < 1e-14:
            return None
        N[a], N[piv] = N[piv], N[a]
        for k in range(n):
            if k != a:
                f = N[k][a] / N[a][a]
                N[k] = [x - f * yv for x, yv in zip(N[k], N[a])]
    w = [N[a][n] / N[a][a] for a in range(n)]
    res = max(abs(sum(A[k][a] * w[a] for a in range(n)) - b[k]) for k in range(len(A)))
    if res > 1e-11 or min(w) < -1e-11:
        return None
    return w


def band_sets(m, b):
    """All unions of at most b bands (singletons or adjacent pairs) of indices 0..m-1, as sorted tuples."""
    bands = [(i,) for i in range(m)] + [(i, i + 1) for i in range(m - 1)]
    seen = set()
    for k in range(1, b + 1):
        for choice in itertools.combinations(bands, k):
            seen.add(tuple(sorted(set(itertools.chain(*choice)))))
    return seen


def representable(M, y, support, dmax):
    cols = [[M[h][z] for h in range(len(M))] for z in support]
    for size in range(1, min(len(support), dmax) + 1):
        for sub in itertools.combinations(range(len(support)), size):
            if solve_nonneg([cols[s] for s in sub], y) is not None:
                return tuple(support[s] for s in sub)
    return None


def check(j, r, y, label):
    M = build(j, r)
    dd, m = len(M), len(M[0])
    need = (dd + 1) // 2
    # (b) fewer bands fail
    for S in band_sets(m, need - 1):
        if representable(M, y, list(S), dd):
            return f"FAIL {label}: j={j} r={r} represented on {need - 1} bands by {S}"
    # (a) and (c)
    best_band = None
    for S in band_sets(m, need):
        rep = representable(M, y, list(S), dd)
        if rep and (best_band is None or max(rep) < best_band):
            best_band = max(rep)
    best_any = None
    for sub in itertools.combinations(range(m), dd):
        if solve_nonneg([[M[h][z] for h in range(dd)] for z in sub], y) is not None:
            if best_any is None or max(sub) < best_any:
                best_any = max(sub)
    if best_band is None:
        return f"FAIL {label}: j={j} r={r} no representation on {need} bands"
    if best_band != best_any:
        return f"FAIL {label}: j={j} r={r} band upper end {best_band} vs any {best_any}"
    return None


def main():
    rng = random.Random(20261231)
    cases = runs = 0
    fails = []
    for j in range(0, 9):
        for r in range(j, min(j + 7, 13)):
            M = build(j, r)
            dd, m = len(M), len(M[0])
            if m > 9 and dd > 3:
                continue
            assert all(abs(sum(M[h][z] for h in range(dd)) - 1) < 1e-12 for z in range(m))
            targets = []
            for _ in range(4):
                w = [rng.uniform(0.05, 1) for _ in range(m)]
                s = sum(w)
                targets.append(("random", [sum(M[h][z] * w[z] for z in range(m)) / s for h in range(dd)]))
            # interior points on a diagonal: midpoint of two non-adjacent columns, pulled slightly inward
            if m >= 3 and dd >= 2:
                cen = [sum(M[h][z] for z in range(m)) / m for h in range(dd)]
                for a, b in [(0, 2), (0, m - 1), (1, m - 1)]:
                    if b - a >= 2 and b < m:
                        mid = [(M[h][a] + M[h][b]) / 2 for h in range(dd)]
                        # the midpoint itself if it is interior (strictly positive mixture exists), checked via centroid blend
                        for t in (1e-3,):
                            targets.append((f"diag{a},{b}+{t}", [(1 - t) * mid[h] + t * cen[h] for h in range(dd)]))
            for label, y in targets:
                out = check(j, r, y, label)
                runs += 1
                if out:
                    fails.append(out)
            cases += 1
    # (d) the facet claim directly: for every union U of fewer than ceil(d/2) bands, the centroid of U lies on the
    # boundary: a point just beyond it, moved away from the centroid of all columns, is outside the hull.
    facet_sets = boundary_ok = 0
    for j in range(0, 9):
        for r in range(j, min(j + 7, 13)):
            M = build(j, r)
            dd, m = len(M), len(M[0])
            if (m > 9 and dd > 3) or dd < 2:
                continue
            cols = [[M[h][z] for h in range(dd)] for z in range(m)]
            cen = [sum(c[h] for c in cols) / m for h in range(dd)]
            for U in band_sets(m, (dd + 1) // 2 - 1):
                cu = [sum(cols[z][h] for z in U) / len(U) for h in range(dd)]
                x = [cu[h] + 1e-6 * (cu[h] - cen[h]) for h in range(dd)]
                inside = any(solve_nonneg([cols[z] for z in sub], x) is not None
                             for sub in itertools.combinations(range(m), dd))
                facet_sets += 1
                if inside:
                    fails.append(f"FAIL facet: j={j} r={r} band set {U} has an interior centroid")
                else:
                    boundary_ok += 1
    print(f"(d) band sets with fewer than ceil(d/2) bands: {facet_sets}; centroid on the boundary: {boundary_ok}")
    print(f"(j, r) cases: {cases}; targets checked: {runs}")
    for f in fails:
        print(f)
    print("PASS" if not fails else f"{len(fails)} failures")


if __name__ == "__main__":
    main()
