"""Independent exact checks for the wide-interval corollary (Section 8)."""
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("width check failed")


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def drop(x, excess, row):
    for need in row:
        excess += x & 1
        if excess < need:
            return True
        x = step(x)
    return False


def inspect(h):
    rows = [(1, 2, 2, 3), (1, 1, 2, 3), (1, 1, 2, 2),
            (0, 1, 2, 2), (0, 1, 1, 2)]
    period = 1 << h
    bad, large = set(), set()
    for row, excess in product(rows, range(3)):
        if row == (0, 1, 2, 2):
            continue
        labels = [drop(x, excess, row[:h]) for x in range(period)]
        check(2*sum(labels) != period)
        minority = tuple(x for x, v in enumerate(labels) if v != (2*sum(labels) > period))
        check(len(minority) <= 3*period//8)
        if len(minority) == 6:
            large.add(minority)
            check(any(set(range(i, 16, 4)) <= set(minority) for i in range(4)))
        for delta in {pow(3, a, period) for a in range(4)}:
            for start in range(period):
                total = 0
                # One verification for each remainder. Complete periods
                # always increase the margin of the fair majority.
                for w in range(1, 2*period + 1):
                    total += (start+(w-1)*delta) % period in minority
                    if w % 2 and 2*total > w:
                        bad.add(w)
    check(bad == set(range(1, 7 if h == 3 else 11, 2)))
    print("h", h, "odd multipliers admitting a reversing history", sorted(bad))
    if h == 4:
        check(large == {(0, 4, 5, 8, 10, 12), (1, 3, 7, 9, 11, 15)})
        print("six-element minorities", sorted(large))


def residue(word):
    # Build the unique start modulo 2^n, re-evaluating its known prefix.
    r = 0
    for i, bit in enumerate(word):
        y = r
        for _ in range(i):
            y = step(y)
        if (y & 1) != bit:
            r += 1 << i
    return r


def votes(endpoint, word, h, w):
    n = len(word)
    B = 1 << n
    first = endpoint + (residue(word)-endpoint) % B
    result = 0
    for i in range(w):
        x = y = first+i*B
        for bit in word:
            check(y % 2 == bit)
            y = step(y)
            check(y >= x)
        for _ in range(h):
            y = step(y)
            if y < x:
                result += 1
                break
        else:
            result -= 1
    return result


def witness(n, h, w, row, state):
    k, B = 52, 1 << n
    check(3**(k-1) < B < 3**k)
    for i, d in enumerate(row, 1):
        check(3**(k+d-1) < 1 << (n+i) < 3**(k+d))
    for length in range(1, w+1, 2):
        drops = sum(drop((state+i*3**k) % (1 << h), 0, row[:h]) for i in range(length))
        check((drops if h == 4 else length-drops) == (length+1)//2)
    a = [1]*k+[0]*(n-k)
    b = [1]*(k-1)+[0, 1]+[0]*(n-k-1)
    # This common offset exceeds the cutoff since H_s <= s*2^s.
    base = (n+h+1) << (n+h)
    for j in range(1 << h):
        for r in sorted({0, residue(a)+1, residue(b)+1}):
            x = base + j*B+r
            p, q = votes(x, a, h, w), votes(x, b, h, w)
            if p*q < 0:
                print("n h w endpoint votes", n, h, w, x, p, q)
                return
    raise ArithmeticError("missing boundary witness")


if __name__ == "__main__":
    inspect(3)
    inspect(4)
    for w in range(1, 10, 2):
        witness(81, 4, w, (0, 1, 1, 2), 4)
    for w in range(1, 6, 2):
        witness(82, 3, w, (1, 1, 2, 3), 7)
