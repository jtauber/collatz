"""Finite checks for the infinite family in Theorem C. No Fourier input."""
from collections import Counter
import ties


def need(test, what):
    if not test:
        raise ArithmeticError(what)


def witnesses(stop):
    # Polynomial of positive prefix counts modulo two.
    c, odd, last, bottom, row = [0], set(), 0, 0, 1
    for m in range(1, stop+4):
        bottom += int(3**bottom < 2**m)
        need(3**(bottom-1) < 2**m < 3**bottom, "barrier")
        c.append(bottom)
        row ^= row << 1
        row &= -1 << bottom
        if row & (1 << bottom):
            odd.add(m)
            last = m
        need(last and last >= c[m]-1, "recent odd row")
    test = Counter()
    seen = set()
    for X in range(10, stop+1):
        t = X-6
        m = next(h for h in range(t-1, c[t]-2, -1) if h in odd)
        n = next(h for h in range(m+3, m+8)
                 if c[h-1:h+4] == [c[h]-1,c[h],c[h],c[h]+1,c[h]+2])
        k = c[n]
        need(c[t]+2 <= n <= X and 0 <= k-1-c[m] <= n-2-m,
             "coverage and padding")
        test[n-m] += 1
        seen.add((m, n))
    print("All cutoffs from 10 to", stop, "tested")
    print("Distinct witnesses", len(seen), "lengths by cutoff", sorted(test.items()))
    return c, sorted(seen)


def small(c, cases):
    # Literal positive prefix counts and all translates of the padded pair.
    rows = ties.counts(21)
    checked = 0
    for m, n in cases:
        if n > 18:
            continue
        k, j, L = c[n], n+3, n-m
        Q, B = 1 << j, 1 << n
        P = rows[m][c[m]]
        need(P % 2 and k in ties.tied(n, j, rows), "odd tied pair")
        padding = (1 << (k-1-c[m]))-1
        words = [padding | (1 << bit) for bit in (L-2, L-1)]
        signs = [[0]*Q for _ in words]
        for x in range(Q):
            start = y = x+(1 << 24)
            a = suffix = 0
            for h in range(j):
                bit = y & 1
                if h < n:
                    a += bit
                    if h >= m:
                        suffix |= bit << (h-m)
                y = (3*y+1)//2 if bit else y//2
                if y < start:
                    break
            if h+1 > n and a == k and suffix in words:
                signs[words.index(suffix)][x] = 1 if y < start else -1
        v, w = signs
        need(all(sum(row) == 0 and sum(map(abs, row)) == P*8
                 for row in signs), "signed population")
        a, b = sum(v[:B]), sum(w[:B])
        changes = 0
        for x in range(Q):
            need(a % 2 and b % 2, "strict")
            changes += int(a*b < 0)
            a += v[(x+B) % Q] - v[x]
            b += w[(x+B) % Q] - w[x]
        need(changes >= Q//16, "fraction")
        print("m n L opposite placements period", m, n, L, changes, Q)
        checked += 1
    need(checked, "small witnesses")


if __name__ == "__main__":
    small(*witnesses(4096))
    print("PASS")
