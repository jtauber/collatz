"""Exact integer checks of shell subtraction in entry-law.md, §§2–3."""
from collections import Counter
from itertools import product


def step(x):
    u = 3*x+1
    e = (u & -u).bit_length()-1
    return u >> e, e


def simple(y, n):
    seen = set()
    for _ in range(n+1):
        if y in seen:
            return False
        seen.add(y)
        y = step(y)[0]
    return True


def trial(r, L):
    H, Y = 1 << r, 1 << L
    starts = arrived = delayed = 0
    shells = Counter()
    seen = set()
    for x in range(Y//2 + 1, Y, 2):
        starts += 1
        y, word = x, []
        while y > H and len(word) < 9*r:
            y, e = step(y)
            word.append(e)
        if y > H:
            continue
        arrived += 1
        delayed += simple(y, 9*r)
        j = (H//y).bit_length()-1
        shifted = y << j
        assert H//2 < shifted <= H and y % 3
        shells[j] += 1
        rev = list(reversed(word))
        rev[0] -= j
        key = (y, tuple(rev))
        assert key not in seen
        seen.add(key)
        U, three, num = 0, 1, 0
        for e in rev:
            assert e > 0
            U += e
            num = (num << e) + three  # 2^U times beta
            three *= 3
            assert 1 << U > three
            assert ((shifted << U)-num) % three == 0
            assert (shifted << U)-num > H*three
        assert (shifted << U)-num == x*three
        if len(rev) <= 3*H//4:
            assert Y*three <= (2*H << U) <= 8*Y*three
    count = sum(simple(y, 9*r) for y in range(1, H, 2) if y % 3)
    print(r, L, starts, arrived, delayed, count, sorted(shells.items()))


def lift():
    # An affine prefix should map a complete set of suffix lifts bijectively
    # onto the lifts of the prefixed cylinder. Include nontrivial unit parts.
    checks = 0
    for a in range(1, 4):
        for letters in product(range(1, 5), repeat=a):
            for depth in (1, 2, 3):
                M = 3**(a+depth+2)
                for base in range(3**depth):
                    image = set()
                    for i in range(9):
                        y = base + 3**depth*i
                        for e in reversed(letters):
                            y = (3*y+1)*pow(2**e, -1, M) % M
                        image.add(y)
                    assert len(image) == 9
                    assert len({y % (M//9) for y in image}) == 1
                    checks += 1
    print("affine lift checks", checks)


if __name__ == "__main__":
    print("r L starts timely delayed simple_units shell_counts")
    for r in range(3, 7):
        trial(r, 3*r)
    for r in (10, 14, 16):
        trial(r, 18)
    lift()
