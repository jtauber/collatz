"""Exact finite checks for the survival and finite-period estimates in section 2."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")

BLOCK = {"A": "110", "B": "101"}


def endpoint(j, word):
    for letter in word:
        for bit in BLOCK[letter]:
            j = ((3 if bit == "1" else 1)*j + 1) // 2
    return j


def survival(word):
    previous = 0
    for j in range(1, 8**len(word)+1):
        right = endpoint(j, word)
        yield right-previous
        previous = right


def undecided(h):
    return 2*6**h - 5**h


def counts(word):
    # Numerators for survival from input lengths one and two.
    u = v = d = 1
    for letter in reversed(word):
        if letter == "A":
            u, v = 5*u+2*v, 6*v+2*d
        else:
            u, v = 3*u+3*v, 2*u+2*v+4*d
        d *= 8
    return u, v


def main():
    for letter in BLOCK:
        rows = []
        for length in (1, 2, 3):
            c = Counter(min(3, endpoint(j+length, letter)-endpoint(j, letter))
                        for j in range(8))
            rows.append([c[i] for i in range(4)])
        print(letter, "lengths 1,2,3 in bins 0,1,2,>=3:", rows)
        assert rows == {"A": [[1, 5, 2, 0], [0, 0, 6, 2], [0, 0, 0, 8]],
                        "B": [[2, 3, 3, 0], [0, 2, 2, 4], [0, 0, 0, 8]]}[letter]

    checks = 0
    for k in range(6):
        period = 8**k
        worst = 0
        for letters in product("AB", repeat=k):
            word = "".join(letters)
            lengths = list(survival(word))
            active = sum(d in (1, 2) for d in lengths)
            assert active <= undecided(k)
            if word == "A"*k:
                assert active == undecided(k)
            worst = max(worst, active)
            u, v = counts(word)
            assert sum(d > 0 for d in lengths) == u
            assert sum(endpoint(j+2, word) > endpoint(j, word)
                       for j in range(period)) == v
            alive = 0
            for x, length in enumerate(lengths, 1):
                alive += length > 0
                error = abs(period*alive-x*u)
                cost = 0
                for h in range(k+1):
                    residual = 0 if h == k else undecided(h)*(period+x*(period//8**h))
                    assert error <= cost*period + residual, (word, x, h)
                    cost += 2*undecided(h)
                    checks += 1
        print("depth, largest unresolved count, formula:", k, worst, undecided(k))
    print("Word, sample length and truncation checks:", checks)

    # Matrix domination, including the multiplier 6 for the common weight.
    for i in range(301):
        x, y = undecided(i), 6**i
        assert (5*x+2*y, 6*y) == (undecided(i+1), 6**(i+1))
        assert 3*(x+y) <= undecided(i+1) and 2*(x+y) <= 6**(i+1)
    print("Componentwise recurrence checks through depth 301 passed.")


if __name__ == "__main__":
    main()
