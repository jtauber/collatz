"""Exhaustive small cases for source shifts, cyclic boundaries and date histograms."""
from collections import Counter
from itertools import product
from scan import check, thresholds


def parity(x, length):
    word = []
    for _ in range(length):
        word.append(x%2)
        x = (3*x+1)//2 if x%2 else x//2
    return tuple(word)


def source(bits):
    c = 0
    for i,b in enumerate(bits):
        c = (3*c+(1 << i)) if b else c
    return -c*pow(3,-sum(bits),2**len(bits)) % 2**len(bits)


def audit(n, s, cut):
    H, B = 2**s, 2**n
    t = thresholds()
    prefixes = [u for u in product((0, 1), repeat=cut)
                if all(sum(u[:j]) >= t[j] for j in range(1, cut+1))]
    groups = {}
    for u in prefixes:
        groups.setdefault(sum(u), []).append(source(u + (0,)*(n+s-cut)))
    # Complete set of possible translates modulo 2^(n+s), including wraparound.
    count = 0
    for x0 in range(2, 2+B*H):
        expected, actual = Counter(), Counter()
        for x in range(x0, x0+B):
            word = parity(x,n+s)
            if any(sum(word[:j]) < t[j] for j in range(1,n+1)):
                continue
            y = x
            stop = n+s+1
            for j in range(1,n+s+1):
                y = (3*y+1)//2 if y%2 else y//2
                if y < x:
                    stop = j
                    break
            actual[sum(word[:cut]), word[cut:n], stop] += 1
        for a,xs in groups.items():
            for w in product((0, 1), repeat=n-cut):
                if any(a+sum(w[:j]) < t[cut+j] for j in range(1,len(w)+1)):
                    continue
                count += 1
                shift = (2**cut*pow(3,-a,B*H)*source(w+(0,)*s))%(B*H)
                k = a+sum(w)
                for x in xs:
                    # Unique g with (x + shift + B*g - x0) mod (H*B) in [0,B).
                    g = -((x+shift-x0)//B) % H
                    v = parity((g*3**k)%H,s)
                    stop = next((n+j for j in range(1,s+1)
                                 if k+sum(v[:j]) < t[n+j]), n+s+1)
                    expected[a,w,stop] += 1
        check(actual == expected, ("all cells and dates", n,s,cut,x0))
    print("n", n, "s", s, "hidden", cut, "translates", B*H, "observations", count)


if __name__ == "__main__":
    for parameters in [(5, 3, 3), (6, 4, 4), (7, 3, 5), (8, 3, 6)]:
        audit(*parameters)
