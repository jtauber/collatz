"""Positive controls for both search directions with small artificial boxes.

Keep the five-step geometry and the initial-start cap. Relax the charge,
last divisibility and exit tests so that actual survivors can be counted.
All changes are to strings in memory. Neither search file is rewritten.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).parent
BOUND = Fraction(1,2)


def brute(n, h):
    """Start from each odd w0, try every possible last even date directly."""
    out = []

    def advance(path, total):
        i = len(path)-1
        x = path[-1]
        z = x
        a = 0
        while z % 2:
            z = (3*z+1)//2
            a += 1
        if i != h:
            total += Fraction(n,x)*(1 if i == 5 else 1-Fraction(2,3)**a)
        if i == 5:
            if (a >= 3 and total > BOUND and min(path) == path[h]
                    and 106*path[h] < 125*n):
                out.append(path[0])
            return
        while z % 2 == 0:
            z //= 2
            w = z-int(i+1 == h)
            if w % 2 and n < w < 5*n:
                advance(path+[w], total)

    for x in range(n+1, 5*n, 2):
        advance([x], Fraction(0))
    return Counter(out)


def small(name, changes):
    src = (HERE/name).read_text()
    for old, new in changes.items():
        assert old in src, old
        src = src.replace(old, new)
    # Even the largest box lies below 2^17 and 5*(3/2)^16 < 2^12.
    src = src.replace("range(1,67)", "range(1,17)").replace("range(1,45)", "range(1,13)")
    ns = {"__name__": "controls"}
    exec(compile(src, name, "exec"), ns)
    return ns


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    left = small("six_forward.py", {
        "1<<24": "1<<2", "a >= 25": "a >= 3",
        "25*score <= 106": "2*score <= 1",
        "assert y+1 < 2**80": "found.append(w[0])",
        'print(h, stats["nodes"], stats["score"], stats["minimum"],flush=True)': 'return'
    })
    right = small("six.py", {
        "1<<25": "1<<3",
        "return nxt >= 2**80-1": "return 106*w[h] < 125*N"
    })
    print("N position counts h=0..5 (brute, forward, backward agree)")
    for n in (256, 2000, 10000):
        assert 5*n < 2**17
        left.update(N=n,U=5*n,target=500000)
        right.update(N=n,U=5*n,cut=BOUND)
        counts = []
        for h in range(6):
            expected = brute(n, h)
            left["found"] = []
            left["check"](h)
            backward = []
            for y, step, count, edges in right["solve"](h)[2]:
                for j in range(count):
                    start = y+j*step
                    if right["test"](h,start,edges):
                        backward.append(start-1)
            assert expected == Counter(left["found"]) == Counter(backward), (n,h)
            counts.append(sum(expected.values()))
        print(n, *counts,flush=True)
    assert min(counts) > 0
    print("PASS")


if __name__ == "__main__":
    main()
