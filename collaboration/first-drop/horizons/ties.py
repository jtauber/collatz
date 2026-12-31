"""Translate a swapped suffix through a full orbit. No Fourier data required."""
from collections import Counter


def need(test, what):
    if not test:
        raise ArithmeticError(what)


def counts(stop):
    # Prefix table indexed by number of ones. Calculate the barrier directly.
    rows = [{0: 1}]
    for r in range(1, stop+1):
        prev = rows[-1]
        rows.append({k: prev.get(k-1, 0) + prev.get(k, 0)
                     for k in range(r+1) if 3**k > 2**r})
    return rows


def tied(n, j, rows):
    # Independent reference calculation by propagating survivor counts.
    for k in range(min(rows[n]), min(rows[j])):
        row = {k: 1}
        for r in range(n+1, j+1):
            nxt = Counter()
            for u, count in row.items():
                for v in (u, u+1):
                    if v in rows[r]:
                        nxt[v] += count
            row = nxt
        if sum(row.values())*2 == 1 << (j-n):
            yield k


def swap(n, k, rows):
    a = n-2 if k-1 in rows[n-1] else n-3
    need(k-1 in rows[a+1] and k-1 <= a, "admissible swap")
    m = next(h for h in range(a, k-2, -1) if rows[h].get(k-1, 0) % 2)
    return a, n-m, rows[m][k-1]


def calendar():
    rows = counts(542)
    jump = [0]
    for r in range(1, 543):
        jump.append(r if min(rows[r]) > min(rows[r-1]) else jump[-1])
    cases = {}
    terminal = set()
    any_ties = set()
    pairs = set()
    for F in range(514, 543):
        for n in range(512 if F <= 529 else 525, jump[F]-1):
            pairs.add((n, F))
            for r in range(n+1, F+1):
                for k in tied(n, r, rows):
                    j = jump[r]
                    a, L, P = swap(n, k, rows)
                    need(k in tied(n, j, rows) and P % 2, "tie and odd row")
                    need(L <= 9 and j-a-1 <= 4, "any deadline")
                    cases[n, j, k] = a, L, P
                    any_ties.add((n, F))
                    if r == F:
                        terminal.add((n, F))
                        need(L <= 7 and j-a-1 == 4 and k == min(rows[n])
                             and j == n+3 and a == n-2, "terminal")
    print("n jump k swap_position L P_mod_1000000 fraction_at_least")
    for (n, j, k), (a, L, P) in sorted(cases.items()):
        print(n, j, k, a, L, P % 1000000, "1/"+str(1 << (j-a-1)))
    totals = len(pairs), len(cases), len(terminal), len(any_ties)
    need(totals == (255, 24, 14, 212), "coverage")
    print("Pairs, distinct ties, pairs tied at F, pairs tied at some date", *totals)


def direct():
    # Build labelled source residues from actual orbits. Check every
    # translate, including all individual cycles of the proposed shift.
    rows = counts(16)
    tests = cycles = 0
    for n in range(2, 14):
        B = 1 << n
        for j in range(n+1, min(n+5, 17)):
            Q = 1 << j
            for k in tied(n, j, rows):
                if rows[n][k] == 1:
                    continue
                a, L, P = swap(n, k, rows)
                step = -(1 << a)*pow(3, -k, Q) % Q
                signs = [[0]*Q for _ in range(2)]
                for r in range(Q):
                    x = (1 << 20) + r
                    y, ones, suffix = x, 0, 0
                    for h in range(j):
                        bit = y & 1
                        if h < n:
                            ones += bit
                            if h >= n-L:
                                suffix += bit << h
                        y = (3*y+1)//2 if bit else y//2
                        if y < x:
                            break
                    if h+1 <= n or ones != k:
                        continue
                    for t in (0, 1):
                        if suffix == 1 << (a+t):
                            signs[t][r] = 1 if y < x else -1
                need(all(sum(row) == 0 and sum(map(abs, row)) == P*(Q//B)
                         for row in signs), "signed population")
                for odd in (1, 3, 5):
                    w = odd*B
                    sums = []
                    for row in signs:
                        v = sum(row[:w % Q])  # each full period sums to zero
                        line = []
                        for x in range(Q):
                            line.append(v)
                            v += row[(x+w) % Q] - row[x]
                        sums.append(line)
                    for x in range(Q):
                        need(sums[0][x] == sums[1][(x+step) % Q]
                             and sums[0][x] % 2, "swapped labels")
                    for b in range(1 << a):
                        changes = sum(sums[0][x]*sums[1][x] < 0
                                      for x in range(b, Q, 1 << a))
                        need(changes >= 2, "two transitions per cycle")
                        cycles += 1
                    tests += 1
    print("Exhaustive small tests, cycles", tests, cycles)
    need(tests > 0, "coverage")


if __name__ == "__main__":
    calendar()
    direct()
    print("PASS")
