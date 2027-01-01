"""Finite controls for majority.md. Tables are counts, without numerical limits."""
from collections import Counter
from math import comb, isqrt
from itertools import combinations


def central(m):
    # floor(2m/log_2(4/3)), no floating-point comparison at the cut.
    t = 0
    while 4**(t+1) <= 3**(t+1) << (2*m):
        t += 1
    assert 4**t < 3**t << (2*m)
    return t


def odd_date(x, k):
    s = (x & -x).bit_length()-1
    x >>= s
    for _ in range(k):
        x = 3*x+1
        e = (x & -x).bit_length()-1
        x >>= e
        s += e
    return s


def votes(m):
    t = central(m)
    late = 5*m
    signs, freq, hist = {}, Counter(), Counter()
    survivors = budget = 0
    n = t//2
    for a in range(1, (1 << m)+1):
        x, ones, word = a, 0, 0
        for i in range(late):
            odd = x % 2
            ones += odd
            if i < m:
                word |= odd << i
            x = (3*x+1)//2 if odd else x//2
            if i+1 == t:
                z, y = 2*ones-t, x
        assert word not in signs
        f = (z > 0)-(z < 0)
        signs[word] = f, a
        early = 2*word.bit_count()-m
        hist[early] += 1
        freq['win'] += z > 0
        freq['tie'] += z == 0
        freq['late'] += 2*ones > late
        freq['signed'] += early*f
        if early < 0 and early**2 >= m:
            freq['tail'] += 1
            freq['tail_yes'] += z > 0
        # The positive-offset numerator for the shortcut prefix is
        # 2^t y - 3^ones_at_t a. It must lie in the all-odd envelope.
        q = (z+t)//2
        assert 0 <= (y << t)-3**q*a <= 3**t-2**t
        if m <= 11:
            assert (z > 0) == (odd_date(a, n) < t)
            if t % 2 == 0:
                assert (z < 0) == (odd_date(a, n-1) >= t)
        if a % 2 and m <= 11:
            s = odd_date(a, n)
            v = a
            for _ in range(s):
                v = (3*v+1)//2 if v % 2 else v//2
            survivors += (v << s) < (3**n << m)
            budget += (1 << s) < (3**n << m)
    assert hist == Counter({2*j-m:comb(m,j) for j in range(m+1)})
    assert sum(j*j*count for j,count in hist.items()) == m*(1 << m)
    if m <= 11:
        assert survivors <= budget
    if m <= 10:
        slopes = [sum((1 if w & (1 << j) else -1)*f for w,(f,_) in signs.items())
                  for j in range(m)]
        assert sum(slopes) == freq['signed']
    return signs, freq, (m, n, survivors, budget)


def slice_test(m):
    # Independent reconstruction from the subset of positions read from the right.
    # A common denominator 2^m makes every offset integral after rescaling.
    t = central(m)
    freq = Counter()
    visited = set()
    for q in range(m+1):
        modulus = 3**q
        inv = pow(2, -m, modulus) if q else 0
        for positions in combinations(range(1, m+1), q):
            offset = sum(3**i << (m-j) for i,j in enumerate(positions))
            rep = (offset*inv-1) % modulus+1
            y = rep
            assert (rep << m) > offset
            a, rem = divmod((y << m)-offset, modulus)
            assert rem == 0 and 1 <= a <= 1 << m and a not in visited
            visited.add(a)
            x, count = a, 0
            for i in range(m):
                assert 1 <= x <= 3**count << (m-i)
                assert bool(x % 2) == (m-i in positions)
                count += x % 2
                x = (3*x+1)//2 if x % 2 else x//2
            assert x == y and count == q
            # Odd dates from this suffix alone determine the final vote.
            freq[q] += odd_date(y, t//2-q) < t-m
    assert len(visited) == 1 << m
    return freq


def main():
    print('m t size critical_yes ties late_yes early_times_sign tail_yes tail_size')
    comparison = []
    witness = None
    thin = []
    for m in range(2, 17):
        signs, freq, line = votes(m)
        print(m, central(m), len(signs), *(freq[k] for k in
              ('win','tie','late','signed','tail_yes','tail')))
        if m <= 11:
            comparison.append(line)
        if m <= 12:
            hist = slice_test(m)
            assert hist == Counter(w.bit_count() for w,(f,_) in signs.items() if f == 1)
        h = 1+isqrt(m*(m-1).bit_length()-1)
        low = (m-h)//2
        thin.append((m, low, comb(m, low),
                     sum(f == 1 for w,(f,_) in signs.items() if w.bit_count() == low),
                     sum(f == 1 for w,(f,_) in signs.items() if w.bit_count() == m-low)))
        if witness is None:
            for w,(f,x) in signs.items():
                if f != 1:
                    continue
                for j in range(m):
                    if w & (1 << j):
                        continue
                    g, y = signs[w | (1 << j)]
                    if g == -1:
                        witness = m, central(m), x, y, j
                        break
                if witness:
                    break
    assert witness
    print('strict reversal (m,t,start before,start after,bit from zero)', witness)
    print('odd sample m n below_cut below_budget')
    for line in comparison:
        print(*line)
    print('All conditional vote counts reconstructed at m=2..12 with lifts in [1,Q].')
    print('m q_m size low_yes high_yes')
    for line in thin:
        print(*line)


if __name__ == '__main__':
    main()
