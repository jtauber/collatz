"""An eight-step permutation in the three-bit problem. Standard library only."""
from collections import Counter
from four import ROWS, D, head, walk, positive, safe_backwards, check

Z = (574, 431, 1393, 1445, 473, 395)
E = (1, 1, 1, 1, 0, 0)
VEC = (-65, -76, -2, 2, 0, -6)
PERM = (0, 1, 4, 2, 3, 5)
V = 6933993672709692037204024107503625574389208296760620107203030112730972218555695145768041615
Y = (0, -6, 41, 42, 35, 36)


def identities():
    head()
    check(2**8 - 3**5 == 13 and 8*12-5*19 == 1, "drift and determinant")
    check(7460*971 > 4705*1539 and 391*4706 > 92*20000, "onset")
    for i, (_, d, h, _, _) in enumerate(ROWS):
        z, e, r = Z[i], E[i], PERM[i]
        br = 2722*3**d - 13*h
        u, prefix = walk(br, 260, 13)
        check(u == z and sum(prefix)+d == 161+e, "bridge")
        z1, word = walk(z, 8, 13)
        check(z1 == Z[r] and e+sum(word) == 5+E[r], "permutation")
        check(PERM[PERM[r]] == i and z == 13*VEC[i]+473*3**e, "join")
    for q in range(6):
        final = []
        for i, (_, d, h, _, _) in enumerate(ROWS):
            z, br = walk(2722*3**d - 13*h, 260+8*q, 13)
            r = i
            for _ in range(q):
                r = PERM[r]
            check(z == Z[r] and sum(br)+d == 161+5*q+E[r], "phase")
            out, tail = walk(VEC[r]+3**E[r]*V, 299)
            check(E[r]+sum(tail) == 189, "common final weight")
            check(safe_backwards(br+tail, 1, 3), "terminal segment barrier")
            final.append(out)
            check(out-final[0] == Y[r], "exact terminal differences")
        print("q", q, "differences", [u-final[0] for u in final])


def fixed_sign():
    def label(j):
        return 1 if sum(walk(j, 3)[1]) < 2 else -1
    for step in (1, 3):
        changed = set()
        for y in Y:
            lifts = [set() for _ in range(8)]
            for u in range(64):
                x = y+pow(3, -1, 64)*u
                z, word = walk(x, 3)
                if sum(word) == 1:
                    z2, word2 = walk(x+pow(3, -1, 64)*8*step, 3)
                    check(word2 == word and (z2-z) % 8 == step, "incoming")
                    lifts[z % 8].add(u)
            for j in range(8):
                site = (8*j-3*y) % 64
                check(lifts[j] == hits(site), "translation")
                if label(j+step) != label(j):
                    changed.add(site)
        check(0 in changed, "pivot")
        comp = hits(0)
        while True:
            enlarged = comp.copy()
            for a in changed:
                if comp & hits(a):
                    enlarged |= hits(a)
            if comp == enlarged:
                break
            comp = enlarged
        witnesses = [min(comp & hits(8*j)) for j in range(8)]
        print("shift", step, "sites", len(changed), "component", len(comp),
              "witnesses", witnesses)


def hits(a):
    return {(a-x) % 64 for x in (1, 2, 4)}


def literal(n, k, p, q):
    mod = 1 << (n+3)
    u = -6027*pow(D, -1, mod)
    U = (2722*pow(13, -1, mod) + (1 << (260+8*q))*pow(3, -(161+5*q), mod)
         *(V-473*pow(13, -1, mod))) % mod
    x = (u + (1 << (380+19*p))*pow(3, -(240+12*p), mod)*(U-u)) % mod + mod
    states = []
    for i, (j, *_) in enumerate(ROWS):
        z, word = walk(x-j, n-3)
        check(positive(word) and sum(word) == k-1, "full prefix")
        states.append(z)
        r = i
        for _ in range(q % 3):
            r = PERM[r]
        check((z-states[0]-Y[r]) % 64 == 0, "full differences")
    print("full example n k p q", n, k, p, q)


def census():
    # Keep the lowest allowed weight at bit zero in the rolling parity vector.
    row, power, b = 1, 1, 0
    cases = Counter()
    seen = set()
    remaining = []
    low = []
    for m in range(1, 100000-2):
        row ^= row << 1
        if power.bit_length() <= m:
            power *= 3
            b += 1
            row >>= 1
        n = m+3
        if n < 7460:
            continue
        # At a tie, c_(n-3) = k-2.
        k = b+2
        if not ((1 << (n+1)) < 9*power and 27*power < (1 << (n+3))):
            continue
        A, B = n-942, k-591
        p, q = 8*B-5*A, 12*A-19*B
        check(p >= 0 and q >= 0 and (19*p+8*q, 12*p+5*q) == (A, B), "loops")
        if q % 3 not in seen:
            literal(n, k, p, q)
            seen.add(q % 3)
        if n < 13800:
            continue
        if k % 2 == 0:
            cases["even count"] += 1
        elif row & 3:
            cases["swap"] += 1
        elif row & 4:
            if 4*power < (1 << n):
                cases["new low phase"] += 1
            else:
                cases["old high phase"] += 1
        else:
            cases["all even"] += 1
            remaining.append(n)
            if 4*power < (1 << n):
                low.append(n)
    check(len(seen) == 3, "all rotation phases")
    print("partition", sorted(cases.items()))
    print("covered before individual checks", sum(cases.values())-cases["all even"],
          "of", sum(cases.values()))
    check(remaining[:2] == [13815, 13856], "first two all-even gaps")
    print("first two all-even gaps", remaining[:2])
    check(low[:2] == [13815, 13964], "first two lower-phase gaps")
    print("of the all-even gaps, upper", len(remaining)-len(low), "lower", len(low))
    print("after upper phase and 13815", sum(cases.values())-len(low)+1, "of",
          sum(cases.values()), "first gap", low[1])


def expansion(a,b):
    # Circular binary words. Low bit of state is the previous letter.
    costs = [65]*65
    for start in range(1<<b):
        current = {(start,0):0}
        for _ in range(64):
            nxt = {}
            for (s,k), cost in current.items():
                dest = (s << 1) & ((1<<b)-1)
                new = cost + int(bool(s & ((1<<(a-1)) | (1<<(b-1)))))
                nxt[dest,k] = min(new, nxt.get((dest,k),65))
                nxt[dest+1,k+1] = min(cost, nxt.get((dest+1,k+1),65))
            current = nxt
        for k in range(65):
            costs[k] = min(costs[k], current.get((start,k),65))
    return costs


if __name__ == "__main__":
    identities()
    fixed_sign()
    census()
    for a, b, low in ((1, 3, 8), (2, 5, 7)):
        e = expansion(a, b)
        high = 64-low-b
        check(min(e[low:high+1]) == b, "cyclic growth")
        print("offsets", (0, a, b), "sizes", low, "through", high,
              "minimum growth", b)
