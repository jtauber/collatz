"""Slide through a whole period and count full-history wins for a two-flip label."""
from collections import Counter
from certificate import need, walk, safe


def run(n, h, w, d):
    B, N = 1 << n, 1 << h
    Q, width = B*N, w*B
    labels = [(-1 if y%2 else 1)*(-1 if y in (0,d) else 1) for y in range(N)]
    need(sum(labels) == 0 and labels[:N//2] != labels[N//2:], "balance and period")
    # Use translated representatives so the window is far above H_n.
    cutoff = max(i*3**a//(3*(2**i-3**a))
                 for i in range(1,n+1)
                 for a in range(i) if 3**a < 2**i < 3**(a+1))
    base = (1+cutoff//Q)*Q
    weights = {}
    votes = Counter()
    wins = Counter()
    for i in range(B):
        x, k, bits = walk(base+i,n)
        if safe(bits):
            weights[i] = k
            votes[i] = sum(labels[(x+j*3**k)%N] for j in range(w))
    initial = votes.copy()
    # Keep both signs by count. The tests use complete (singleton-word) cells.
    plus = {k:set() for k in set(weights.values())}
    minus = {k:set() for k in set(weights.values())}
    def update(i):
        k = weights[i]
        for s, sign in ((plus,1),(minus,-1)):
            if sign*votes[i] > 0:
                s[k].add(i)
            else:
                s[k].discard(i)
    for i in weights:
        update(i)
    for t in range(Q):
        for k in plus:
            if plus[k] and minus[k]:
                wins[k] += 1
        i = t%B
        if i not in weights:
            continue
        x, a, _ = walk(base+t, n)
        y, b, _ = walk(base+t+width, n)
        need(a == b == weights[i] and y-x == w*3**a, "return after one width")
        votes[i] += labels[y%N]-labels[x%N]
        update(i)
    need(dict(votes) == dict(initial), "period closure")
    print("n", n, "h", h, "w", w, "d", d, "period", Q, "wins by count", dict(wins))
    return wins


if __name__ == "__main__":
    need(not run(6,10,2,511), "even width obstruction")
    need(run(6,10,1,511), "odd width comparison")
    need(not run(6,10,2,1), "smallest gap also excluded")
    need(run(6,10,2,15) == {4:116}, "reachable gap control")
    print("PASS. All placements, all counts, full history.")
