"""Light finite checks of the Paper 4 proof, with Python integers only.

These checks do not prove any asymptotic statement. Run python3 -B check.py.
"""
from functools import lru_cache
from itertools import product


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def barriers(stop):
    c = [0]
    for i in range(1, stop+1):
        a = c[-1] + int(3**c[-1] < 2**i)
        need(3**(a-1) < 2**i < 3**a, "barrier")
        c.append(a)
    return c


c = barriers(1030)


@lru_cache(None)
def ways(s, a, end, k):
    """Completions from (s,a) to (end,k) above the barrier."""
    if a < c[s] or a > k or k-a > end-s:
        return 0
    if s == end:
        return 1
    return ways(s+1, a, end, k) + ways(s+1, a+1, end, k)


def endpoints():
    tested = pairs = 0
    for end in range(1, 37):
        for s in range(end):
            for a in range(c[s], s+1):
                prev = None
                for k in range(max(a, c[end]), a+end-s+1):
                    total = ways(s, a, end, k)
                    if not total:
                        continue
                    zero = ways(s+1, a, end, k)
                    one = ways(s+1, a+1, end, k)
                    need(one*(end-s) >= (k-a)*total, "one lower bound")
                    if prev:
                        p, q = prev
                        need(zero*q <= p*total, "endpoint monotonicity")
                        pairs += 1
                    prev = zero, total
                    tested += 1
    print("Bridge distributions", tested, "endpoint comparisons", pairs)
    # Strictly positive rotations >= (b-r*alpha)/(1-alpha).
    # If C < r then C*(1-alpha) >= b-r*alpha iff 2^(r-C) >= 3^(b-C).
    trials = 0
    for r in range(1, 14):
        for word in product((0, 1), repeat=r):
            b = sum(word)
            if b < c[r]:
                continue
            hits = 0
            for i in range(r):
                u = word[i:] + word[:i]
                hits += all(sum(u[:j]) >= c[j] for j in range(1, r+1))
            need(hits >= b or 2**(r-hits) >= 3**(b-hits), "rotation bound")
            trials += 1
    print("Positive drift rotation tests", trials)


def residues():
    checked = carries = 0
    for N in range(7, 15):
        Q = 1 << N
        data = {}
        # Build each source by forward iteration, independent of the formula.
        for x in range(Q):
            y, w = x, 0
            for _ in range(N):
                w = 2*w + (y & 1)
                y = (3*y+1)//2 if y & 1 else y//2
            data[w] = x
        need(len(data) == Q, "bijection")
        for s in range(0, N-3, 4):
            for w, x in data.items():
                if (w >> (N-s-4)) & 15 != 14:
                    continue
                a = bin(w >> (N-s)).count("1")
                delta = -(1 << (s+2))*pow(3, -a-3, Q)
                need((x+delta) % Q == data[w ^ (3 << (N-s-4))], "flip")
                checked += 1
    for d in range(8, 63):
        for f in (1, 3, 17, -23, 81, -2187):
            def center(t):
                return (t+(1 << (d-1))-1) % (1 << d) - (1 << (d-1)) + 1
            for e in range(3, 32):
                u = center(f*pow(3, -e, 1 << d))
                for b in range(5):
                    mod = 1 << (d-4)
                    v = (f*pow(3, -e-b, mod)+mod//2-1) % mod - mod//2+1
                    if 128*abs(u) <= 1 << d and 128*abs(v) <= mod:
                        need(u == 3**b*v, "consecutive bad groups")
                        carries += 1
    print("Direct switch translations", checked, "bad pair identities", carries)


@lru_cache(None)
def failures(pattern, excess=0):
    return sum(any(excess+sum(w[:i]) < barrier
                   for i, barrier in enumerate(pattern, 1))
               for w in product((0, 1), repeat=len(pattern)))


def phases():
    table = {(0,1,1):(2,0), (0,1,2):(4,1), (1,1,2):(5,1), (1,2,2):(6,2)}
    for t, expected in table.items():
        need(tuple(failures(t, e) for e in range(2)) == expected, "three")
    t = (0,1,2,2,3)
    for h, row in [(2,(1,0,0)), (3,(4,1,0)), (4,(8,2,0)), (5,(19,7,1))]:
        need(tuple(failures(t[:h], e) for e in range(3)) == row, "horizon")
    # Use full integer Pascal counts here, independently of the bitset test.
    # Independent full integer counts. Keep the two most recent parent rows.
    row, parent, grandparent = {0:1}, {}, {}
    last, selected, short = 0, set(), set()
    for r in range(1, 1022):
        m, b = r-1, c[r-1]
        if c[r] > b and row[b] % 2:
            last = m
            if m >= 4:
                # The phase inequalities in §4.3 can be tested using
                # 3^(b-1+a) versus 2^(m+j) for y < a-j*alpha.
                if 2**(m+4) < 3**(b+2):
                    n, hidden = m+3, row
                elif 2**(m+2) < 3**(b+1):
                    n, hidden = m+1, grandparent
                elif 2**(m+5) < 3**(b+3):
                    n, hidden = m+4, row
                else:
                    n, hidden = m+2, parent
                L = 4 if n == m+4 else 3
                if L == 3:
                    short.add(n)
                need(any(hidden.get(k, 0) % 2 for k in range(c[n]-L+1, c[n])),
                     "odd class with room for padding")
                need(c[n-1] == c[n]-1, "final swap")
                need(tuple(c[n+j]-c[n] for j in range(1,6)) == t, "full pattern")
                for i in (n-1, n+1):
                    v = tuple(c[i+j]-c[i] for j in (1,2,3))
                    need(4 not in table[v], "neighbour tie")
        if r >= 7:
            need(c[r]-1 <= last < r, "recent deletion")
            need(c[r] <= n <= r+3, "four-bit range")
            selected.add(n)
        nxt = {k: row.get(k, 0) + row.get(k-1, 0)
               for k in range(c[r], r+1)}
        grandparent, parent, row = parent, row, nxt
    print("Cutoffs 10 through 1024, distinct dates", len(selected))
    print("Of these, certified with three bits", len(short))
    print("First ten three-bit dates", sorted(short)[:10])


if __name__ == "__main__":
    endpoints()
    residues()
    phases()
    print("PASS")
