"""An all-even example at n = 13815. Use Python 3.9+ with no dependencies."""

from pathlib import Path
import sys


N = 13815
K = 8717
M = N-3
LO, HI = -8192, 73727
MARKS = (21, 58, 50, 59, 12, 56, 25, 3, 55, 9, 32)
# shift, required stages, pair of stages bracketing the jump at site zero
PLANS = ((1, (0, 4, 7, 11), (4, 7)), (3, (0, 2, 6, 7, 11), (7, 11)))


def check(p, msg):
    if not p:
        raise ArithmeticError(msg)


def recover(lines):
    """Optional decoder for the search trace in reverse time order."""
    mod = 1 << (N+3)
    check(len(lines) == M-42, "trace length")
    u = 0
    for line in lines:
        c, bit, rise = map(int, line.split())
        z = 2*(u-c)
        if rise:
            z = (z+((-z)*pow(mod, -1, 3) % 3)*mod)//3
        u = (bit+z) % mod
    return ((u-1367)*pow(3, -30, mod) << 42) % mod


def barriers():
    check(2**(N+1) < 3**K and 3**(K+1) < 2**(N+3), "not tied")
    check(4*3**K < 9*2**N, "wrong phase")
    limit = [0]
    power = 1
    row = 1
    for t in range(1, M+1):
        if power.bit_length() <= t:
            power *= 3
            limit.append(limit[-1]+1)
        else:
            limit.append(limit[-1])
        row = (row ^ (row << 1)) & (-1 << limit[t])
    check(limit[-1] == K-2 and (row >> (K-2)) & 7 == 0, "not all even")
    return limit


def window(base, limit):
    # Test every offset. Before 42 steps use the small signed representative.
    check(0 < base+LO and base+HI < 1 << (N+3) and not base % (1 << 42),
          "base and width")
    result = []
    for offset in range(LO, HI+1):
        y, count = offset, 0
        for t in range(1, M+1):
            if t == 43:
                y += (base >> 42)*3**count
            if y % 2:
                count += 1
                y = 3*y+1
            y //= 2
            if count < limit[t]:
                break
        else:
            if count == K-1:
                result.append((offset, y % 64))
    check(tuple(y for _, y in result) == MARKS, "unexpected marks")
    return result


def steps(x):
    w = []
    for _ in range(3):
        w.append(x % 2)
        x = (3*x+1)//2 if x % 2 else x//2
    return x, tuple(w)


def offsets(marks, shift):
    # Compute each jump directly for every word and placement, then verify
    # that the three copies of a coordinate have identical histories.
    def drop(x):
        return int(sum(steps(x)[1]) < 2)
    inv = pow(3, -1, 64)
    rows = [[0]*64]
    for y in marks:
        jumps = [[] for _ in range(64)]
        for u in range(64):
            out = y+inv*u
            z, w = steps(out)
            if sum(w) != 1:
                continue
            other, w2 = steps(out+8*shift*inv)
            check(w == w2 and (other-z) % 8 == shift, "incoming label index")
            a = (u+(1 << w.index(1))) % 64
            jumps[a].append(drop(other)-drop(z))
        check(all((len(x) == 3 and len(set(x)) == 1) if (a+3*y) % 8 == 0 else not x
                  for a, x in enumerate(jumps)), "copies")
        rows.append([v+(x[0] if x else 0) for v, x in zip(rows[-1], jumps)])
    for row in rows:
        check(all(sum(row[r::8]) == 0 for r in range(8)), "zero-sum change")
    return rows


def certify(rows, stages, stage, sign, neighbours=range(-3, 4)):
    # Integer lower bounds for sign times the vote in units of two labels.
    # None denotes a coordinate with no known bound.
    lower = [None]*64
    lower[0] = 1-sign*rows[stage][0]
    while True:
        old = lower[:]
        for t in stages:
            row = rows[t]
            for a, bound in enumerate(old):
                if bound is None or bound+sign*row[a] <= 0:
                    continue
                for d in neighbours:
                    b = (a+d) % 64
                    need = -sign*row[b]
                    if lower[b] is None or lower[b] < need:
                        lower[b] = need
        for r in range(8):
            group = lower[r::8]
            if None not in group and sum(group) > 0:
                return r, sum(group)
        check(old != lower, "no contradiction")


def proof(base):
    result = window(base, barriers())
    print("verified odd count", K, "all cells even, marks", result)
    ends = [LO-1]+[x for x, _ in result]+[HI+1]
    sizes = [b-a for a, b in zip(ends, ends[1:])]
    print("stage sizes", sizes)
    for shift, stages, (t, u) in PLANS:
        rows = offsets(MARKS, shift)
        check(t in stages and u in stages and rows[t][0] > rows[u][0], "pivot")
        a, b = certify(rows, stages, t, 1), certify(rows, stages, u, -1)
        print("shift", shift, "stages", stages, "coset and lower bound", a, b,
              "winning placements >=", min(sizes[i] for i in stages))


if __name__ == "__main__":
    if sys.argv[1:] == ["decode"]:
        print(hex(recover(sys.stdin.read().splitlines())))
    elif len(sys.argv) == 1:
        proof(int(Path(__file__).with_suffix(".hex").read_text(), 16))
    else:
        raise SystemExit("usage: python3 -B eleven.py [decode]")
