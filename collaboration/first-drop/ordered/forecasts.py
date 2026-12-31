"""Literal sliding checks for the probability-forecast proposition.

The last three future parities define the event by a truth table. At each
count compare cell fractions by cross multiplication, with no fitting.
"""
from collections import Counter
from itertools import product


def need(ok):
    if not ok:
        raise ArithmeticError("forecast mismatch")


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def event(x, table):
    j = 0
    for _ in range(3):
        j = j*2+x%2
        x = step(x)
    return (table >> j) & 1


def records(n, N, table):
    # Larger than n*2^n, a crude bound on H_n.
    base = (n+1)*N*(1 << n)
    result = []
    for z in range(base, base+N*(1 << n)):
        x, ones, suffix = z, 0, 0
        for _ in range(n):
            ones += x%2
            suffix = (suffix*2+x%2)%4
            x = step(x)
            if x < z:
                result.append(None)
                break
        else:
            result.append((ones, suffix, event(x, table)))
    return result


def compare(n, N, labels, rec, w, L):
    B = 1 << n
    mask = (1 << L)-1
    counts, nums = Counter(), Counter()
    for i in range(w*B):
        row = rec[i % len(rec)]
        if row is not None:
            k, suffix, outcome = row
            key = k, suffix & mask
            counts[key] += 1
            nums[key] += outcome
    wins = Counter()
    # Only update the count affected by a change. Credit a whole run
    # to the old value when the answer changes.
    groups = {k: [key for key in counts if key[0] == k] for k, _ in counts}
    def different(k):
        a, *rest = groups[k]
        return any(nums[b]*counts[a] != nums[a]*counts[b] for b in rest)
    active = {k: different(k) for k in groups}
    start = {k: 0 for k in groups}
    for i, row in enumerate(rec):
        new = rec[(i+w*B) % len(rec)]
        if row is None:
            need(new is None)
            continue
        need(row[:2] == new[:2])
        k, suffix, outcome = row
        if outcome != new[2]:
            nums[k, suffix & mask] += new[2]-outcome
            changed = different(k)
            if changed != active[k]:
                if active[k]:
                    wins[k] += i+1-start[k]
                active[k], start[k] = changed, i+1
    for k in groups:
        if active[k]:
            wins[k] += len(rec)-start[k]
        P = sum(counts[a] for a in groups[k])//w
        diff = sum(labels[j] != labels[(j+3**k*w) % N] for j in range(N))
        possible = len(groups[k]) > 1 and w % N != 0
        need((wins[k] > 0) == possible)
        if possible:
            need(2*wins[k] >= P*diff)
        if k < n and w % N:
            shortest = 1 if 3**(k-1) >= 1 << (n-1) else 2
            need((wins[k] > 0) == (L >= shortest))
    return len(groups)


if __name__ == "__main__":
    total = 0
    for table in (0x0f, 0x33, 0x55, 0x01, 0x17, 0xf1):
        labels = [event(i, table) for i in range(8)]
        N = next(N for N in (2,4,8) if all(labels[i] == labels[i%N] for i in range(8)))
        tested = 0
        for n in range(6, 12):
            rec = records(n, N, table)
            for w, L in product(range(1,2*N+2), (1,2)):
                tested += compare(n, N, labels, rec, w, L)
        print("truth table", hex(table), "period", N, "comparisons", tested)
        total += tested
    print("PASS.", total, "count-specific comparisons over all placements.")
