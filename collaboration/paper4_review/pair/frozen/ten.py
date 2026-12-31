"""A sharp ten-mark minimum for the local mixed-vote test, shift +/-3.

The lower bound concerns a relaxation of the trajectory problem. The
ten-mark witness is a sufficient ordered pattern, not a recurrence proof.
"""
from itertools import combinations_with_replacement, permutations, product
from math import factorial

from pair import certify, branch, changes, check

TEN = (7, 10, 0, 8, 9, 18, 20, 19, 17, 27)


# One successful order in each of the six possible translation classes.
ORDERS = (
    (0, 7, 2, 11, 16, 3, 25, 4, 1, 26),
    (1, 2, 3, 0, 10, 11, 20, 25, 4, 13),
    (1, 2, 3, 0, 10, 11, 20, 25, 4, 29),
    (0, 16, 23, 2, 3, 11, 25, 4, 1, 26),
    (0, 1, 2, 3, 10, 11, 12, 25, 13, 20),
    (0, 1, 2, 9, 24, 19, 8, 23, 10, 18),
)


def canonical(marks):
    return min(tuple(sorted((y-c) % 32 for y in marks)) for c in marks)


def temporal_cuts(jumps, pairs):
    # On a far pair an opposite-sign split is possible unless BOTH
    # orientations have at least one stage with simultaneous strictness
    # after normalising one site at its min and the other at its max.
    constraints = []
    for a in pairs:
        b = (a+1) % 32
        ids = tuple(sorted(set(jumps[a]) | set(jumps[b])))
        allowed = set()
        for order in permutations(ids):
            p, q = [0], [0]
            for i in order:
                p.append(p[-1]+jumps[a].get(i, 0))
                q.append(q[-1]+jumps[b].get(i, 0))
            if (any(x > min(p) and y < max(q) for x, y in zip(p, q)) and
                    any(x < max(p) and y > min(q) for x, y in zip(p, q))):
                allowed.add(order)
        if not allowed:
            return True
        if len(allowed) < factorial(len(ids)):
            constraints.append((set(ids), allowed))

    # Join local permutation constraints by inserting one relevant
    # mark at a time, retaining all orders still allowed on that subset.
    used, pool = set(), {()}
    while any(ids-used for ids, _ in constraints):
        items = set.union(*(ids for ids, _ in constraints))-used
        i = max(sorted(items), key=lambda k: sum(10**len(used & ids)
                for ids, _ in constraints if k in ids))
        used.add(i)
        pool = {seq[:h]+(i,)+seq[h:] for seq in pool for h in range(len(seq)+1)}
        for ids, allowed in constraints:
            partial = {tuple(j for j in w if j in used) for w in allowed}
            pool = {w for w in pool if tuple(j for j in w if j in ids) in partial}
        if not pool:
            return True
    return False


def classify():
    good = {canonical(order) for order in ORDERS}
    check(len(good) == 6, "six different shapes")
    for order in ORDERS:
        for sigma in (3, 5):
            check(certify(changes(order, sigma), range(11)), "witness order")
    patterns = geometry(10)
    check(good <= set(patterns), "candidate list")
    live = []
    for marks in patterns:
        jumps = [{} for _ in range(32)]
        for i, y in enumerate(marks):
            for j, sign in ((0, -1), (1, 1), (4, -1), (7, 1)):
                jumps[(3*y+1-4*j) % 32][i] = sign
        holes = [i for i in range(32) if not jumps[i]]
        pairs = [a for a in range(32)
                 if any(min(distance(a, h), distance(a+1, h)) >= 5 for h in holes)]
        if any(len(jumps[a]) == 1 and
               list(jumps[a].values()) == list(jumps[(a+1) % 32].values()) for a in pairs):
            continue
        live.append(marks)
        if marks not in good:
            check(temporal_cuts(jumps, pairs), "unclassified order")
    check(len(patterns) == 7039 and len(live) == 18 and good <= set(live), "counts")
    print("ten-mark shapes with 27-run, after singleton cuts, successful",
          len(patterns), len(live), len(good))


def geometry(n):
    # Align a run of 27 affected sites to 0,...,26. Every class modulo
    # four needs at least two marks, so only n-8 extra marks remain.
    result = set()
    for extra in combinations_with_replacement(range(4), n-8):
        choices = []
        for a in range(4):
            group = [y for y in range(32) if (3*y+1) % 4 == a]
            need = set(range(a, 27, 4))
            options = []
            for block in combinations_with_replacement(group, 2+extra.count(a)):
                covered = {(3*y+1-4*j) % 32 for y in block for j in (0, 1, 4, 7)}
                if need <= covered:
                    options.append(block)
            choices.append(options)
        for parts in product(*choices):
            marks = sum(parts, ())
            result.add(canonical(marks))
    return result


def distance(i, j):
    return min((i-j) % 32, (j-i) % 32)


def obstructions():
    for n in (8, 9):
        patterns = geometry(n)
        check(len(patterns) == (2 if n == 8 else 188), "multiset count")
        for marks in patterns:
            rows = changes(marks, 3)
            jumps = [[u[t]-v[t] for u, v in zip(rows[1:], rows) if u[t] != v[t]]
                     for t in range(32)]
            holes = [i for i in range(32) if not jumps[i]]
            pairs = [j for j in range(32) if len(jumps[j]) == 1
                     and jumps[j] == jumps[(j+1) % 32]]
            check(any(min(distance(i, j), distance(i, j+1)) >= 12
                      for i in holes for j in pairs), "two separated cuts")
        print("marks, rotation classes with a 27-run", n, len(patterns))


def projections():
    # Kernel for complete m-block histograms. A shift by p moves the first
    # block representative of a prefix forward by M. Summing over 4w such
    # blocks gives that prefix's total contribution to the mixed vote.
    labels = [1, -1, 1, -1, 1, 1, -1, -1]
    cases = 0
    sizes = set()
    for p in sorted({pow(3, k, 32) for k in range(8)}):
        for w in (1, 3, 5, 7):
            if p*w % 8 not in (3, 5):
                continue
            g = [sum(labels[((x+p*l)//4) % 8] for l in range(4*w) if (x+p*l) % 4 == 0)
                 for x in range(32)]
            check(set(g) == {-1, 1}, "each prefix contributes one net label")
            for j in range(32):
                z = j % 32
                change = labels[(z//4+p*w) % 8]-labels[z//4] if z % 4 == 0 else 0
                check(g[(z+p) % 32]-g[z] == change, "histogram update")
            for j in range(1, 31):
                corners = {(g[x], g[x-j], g[x-j-1]) for x in range(32)}
                check(len(corners) >= 5, "projection")
                sizes.add(len(corners))
                cases += 1
    print("triple projections, sizes", cases, sorted(sizes))


def witness():
    for sigma, j in ((3, 0), (5, 1)):
        rows = changes(TEN, sigma)
        stages = range(11)
        left = branch(rows, stages, j, 1, 0)
        right = branch(rows, stages, j, -1, 1)
        check(left and right, "ten-mark certificate")
        print("shift pivot and bounds", sigma, j, left, right)


def actual(lo, hi, n=67, k=43):
    m = n-2
    check((1 << (n+1)) < 3**k and 3**(k+1) < 1 << (n+3) and k % 2, "odd tie")
    check(hi-lo+2 < 1 << m, "disjoint translates")
    counts, power = 1, 1
    threshold = [0]
    for s in range(1, m+1):
        a = threshold[-1]
        if power < 1 << s:
            power *= 3
            a += 1
        counts = (counts ^ (counts << 1)) & (-1 << a)
        threshold.append(a)
    check((counts >> (k-2)) & 7 == 0, "all even")
    marks, offsets = [], []
    for x in range(lo, hi+1):
        y, a = x, 0
        for minimum in threshold[1:]:
            a += y % 2
            y = (3*y+1)//2 if y % 2 else y//2
            if a < minimum:
                break
        else:
            if a == k-1:
                marks.append(y % 32)
                offsets.append(x-lo)
    check(len(marks) == 11, "eleven departures")
    print("actual n k marks offsets", n, k, marks, offsets)
    gaps = [offsets[0]+1]+[y-x for x, y in zip(offsets, offsets[1:])]+[hi-lo+1-offsets[-1]]
    check(min(gaps) >= 384, "multiplicity")
    for sigma in (1, 3, 5, 7):
        rows = changes(marks, sigma)
        cert = certify(rows, range(12))
        check(cert, "actual certificate")
        print("actual shift, pivot, threshold and bounds", sigma, cert)


if __name__ == "__main__":
    obstructions()
    projections()
    witness()
    classify()
    actual(3036330031-2023, 3036357119+2591)
    print("PASS. Nine-mark obstruction and ten-mark sufficient pattern.")
