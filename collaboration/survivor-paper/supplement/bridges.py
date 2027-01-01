"""Conditional bridge columns by path counting. Standard library only.

At a fixed terminal height all surviving words have equal mass. Write the
height at step n as {n*beta}+i. The next index is at most i plus the carry.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import fsum, log2, sqrt

beta = log2(3)-1
var = beta*(1+beta)
q = beta/(1+beta)


def top(n):
    return (3**n).bit_length()-1-n


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def forward(r):
    row = [1]
    out = [row]
    for n in range(1, r+1):
        carry = top(n)-top(n-1)
        acc = 0
        nxt = [0]*(top(n)+1)
        for i in reversed(range(len(nxt))):
            if i >= carry:
                acc += row[i-carry]
            nxt[i] = acc
        row = nxt
        out.append(row)
    return out


def back(weights, r, j):
    # A previous height i can reach 0 through i+carry, once each.
    row = weights
    for n in range(r, j, -1):
        carry = top(n)-top(n-1)
        acc, nxt = 0, []
        for i, x in enumerate(row):
            acc += x
            if i >= carry:
                nxt.append(acc)
        row = nxt
    return row


def columns(f, r, j):
    for k, size in enumerate(f[r]):
        v = back([int(i == k) for i in range(len(f[r]))], r, j)
        counts = [x*y for x, y in zip(v, f[j])]
        require(sum(counts) == size, "path count")
        yield [Q(x, size) for x in counts]


def represents(target, vectors):
    # Enumerate independent positive supports. A dependent representation
    # can always be shortened within the same union of bands.
    n = len(vectors)
    a = [list(row)+[x] for row, x in zip(zip(*vectors), target)]
    for i in range(n):
        k = next((k for k in range(i, len(a)) if a[k][i]), None)
        if k is None:
            return False
        a[k], a[i] = a[i], a[k]
        a[i] = [x/a[i][i] for x in a[i]]
        for k, row in enumerate(a):
            if k != i:
                a[k] = [x-row[i]*y for x, y in zip(row, a[i])]
    return all(row[-1] >= 0 for row in a[:n]) and all(not row[-1] for row in a[n:])


def cost(indices):
    i = count = 0
    while i < len(indices):
        count += 1
        i += 2 if i+1 < len(indices) and indices[i+1] == indices[i]+1 else 1
    return count


def exact():
    f = forward(10)
    cuts = tested = 0
    for r in range(1, 11):
        for j in range(r+1):
            cols = list(columns(f, r, j))
            target = [sum(v)/len(cols) for v in zip(*cols)]
            best = len(cols)
            for size in range(1, len(target)+1):
                for indices in combinations(range(len(cols)), size):
                    tested += 1
                    if represents(target, [cols[k] for k in indices]):
                        best = min(best, cost(indices))
            require(best == 1+top(j)//2, ("band count", r, j, best))
            cuts += 1
    print(f"Uniform terminal target: {cuts} cuts through r=10, {tested} supports, PASS")


def marginals(f, r, j):
    high = top(r)
    frac = r*beta-high
    mid = round(sqrt(3*var*r)-frac)
    upper = round(sqrt(6*var*r)-frac)
    # Exact columns for the three pinned bridges and their mixture.
    def pin(k):
        v = back([int(i == k) for i in range(high+1)], r, j)
        x = [Q(a*b, f[r][k]) for a, b in zip(v, f[j])]
        require(sum(x) == 1, "pin")
        return x
    low, crit, hi = pin(0), pin(mid), pin(upper)
    mix = [(x+y)/2 for x, y in zip(low, hi)]
    # For tilted laws use floating point. The factor p**r is common.
    def law(base, threshold=False):
        w = [base**(high-i) if not threshold or frac+i >= sqrt(var*r) else 0.
             for i in range(high+1)]
        total = fsum(a*b for a, b in zip(w, f[r]))
        v = back(w, r, j)
        x = [a*b/total for a, b in zip(v, f[j])]
        require(abs(fsum(x)-1) < 1e-12, "weighted law")
        return x
    return low, crit, hi, mix, law(0.5), law(q), law(q, True)


def compare():
    # Keep path counts within floating point range for the weighted sums.
    f = forward(512)
    print("r j   low  critical  high  mixture  Sharma  free  threshold")
    for r, j in ((64, 8), (128, 12), (256, 16)):
        a, b = marginals(f, r, j), marginals(f, 2*r, j)
        tv = [r/j*fsum(abs(x-y) for x, y in zip(u, v)) for u, v in zip(a, b)]
        print(r, j, *(f"{v:.7f}" for v in tv))


if __name__ == "__main__":
    exact()
    compare()
