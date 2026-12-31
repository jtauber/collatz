"""Independent exact check of the tilted first-passage probabilities in
collision/visibility/manuscript.md §9 and supplement/expected.txt.

tau = first i >= 1 with A_i = 3^i / 2^(s_i) > B, letters i.i.d. P_*(e) = 3 * 4^-e.
Method: integer DP on the letter sum s with counts c_i(s) of surviving
compositions, P_*(composition) = 3^i 4^-s. States with s >= s_min(n) can never
cross by time n and are dropped. A third, brute-force enumeration is used for
small n. Written from the statements, not from the supplement's code."""
from fractions import Fraction as Q
import sys, time

def s_min(i, B):
    # least s >= 0 with 3^i / 2^s <= B, i.e. 3^i * den <= num * 2^s
    lhs = 3**i * B.denominator
    s = max(0, (lhs // B.numerator).bit_length() - 1)
    while B.numerator << s < lhs:
        s += 1
    while s > 0 and B.numerator << (s-1) >= lhs:
        s -= 1
    return s

def passage(n, B):
    """Return (P_*(tau <= n) as Fraction, number of first-crossing words)."""
    assert B >= 1
    smin = [s_min(i, B) for i in range(n+1)]
    assert all(smin[i] <= smin[i+1] for i in range(n))
    top = smin[n]                      # s >= top: survives through n
    c = {0: 1}                         # survivors at time 0 (A_0 = 1 <= B)
    num = 0                            # crossing probability * 4^top
    words = 0
    for i in range(1, n+1):
        m = smin[i] - 1                # crossing at i  <=>  s_i <= m
        for s, cnt in c.items():
            if m - s >= 1:             # letters e = 1 .. m-s cross
                num += 3**(i-1) * cnt * (4**(top-s) - 4**(top-m))
                words += cnt * (m - s)
        # survivors at time i with s' in [smin[i], top)
        new = {}
        keys = sorted(c)
        acc = 0; j = 0
        for s2 in range(smin[i], top):
            while j < len(keys) and keys[j] < s2:
                acc += c[keys[j]]; j += 1
            if acc:
                new[s2] = acc
        c = new
    return Q(num, 4**top), words

def brute(n, B):
    """Enumerate every first-crossing word directly."""
    tot = Q(0); words = 0
    def go(i, s, A):
        nonlocal tot, words
        # extend by one letter
        e = 1
        while True:
            A2 = A * Q(3, 2**e)
            if A2 > B:
                tot += Q(3**(i+1), 4**(s+e)); words += 1
            elif i+1 < n:
                # can it still cross by n? best case all remaining letters 1
                if A2 * Q(3, 2)**(n-i-1) > B:
                    go(i+1, s+e, A2)
                else:
                    if A2 * Q(3, 2)**(n-i-1) <= B and e > 1:
                        break
            if A2 * Q(3, 2)**(n-i-1) <= B:
                break
            e += 1
    go(0, 0, Q(1))
    return tot, words

def rnd8(v):
    return '%d.%08d' % divmod(round(v * 10**8), 10**8)

if __name__ == '__main__':
    t0 = time.time()
    expected = {
        Q(1): (154, Q(261340851, 268435456)),
        Q(9, 8): (224, Q(259571127, 268435456)),
        Q(5, 4): (224, Q(1034879349, 1073741824)),
        Q(3, 2): (443, Q(1007885763, 1073741824)),
        Q(2): (153, Q(60014259, 67108864)),
        Q(9, 4): (223, Q(58244535, 67108864)),
        Q(27, 8): (384, Q(217405863, 268435456)),
    }
    for B, (w_exp, p_exp) in expected.items():
        p, w = passage(10, B)
        pb, wb = brute(10, B)
        print('B', B, 'words', w, 'passage', p, 'match' if (p, w) == (p_exp, w_exp) == (pb, wb) else 'MISMATCH')
        assert (p, w) == (p_exp, w_exp) == (pb, wb)
    table = {12: '0.59531934', 48: '0.55999505', 192: '0.53231753', 768: '0.51648797', 1536: '0.51169890'}
    for n, val in table.items():
        assert n % 3 == 0
        B = Q(3**n, 2**(4*n//3))
        p, w = passage(n, B)
        if n == 12:
            assert brute(n, B) == (p, w)
        print(n, rnd8(p), 'manuscript', val, 'match' if rnd8(p) == val else 'MISMATCH',
              ' (p-1/2)*sqrt(n) = %.4f' % ((float(p) - 0.5) * n**0.5))
        assert rnd8(p) == val
    print('passage_check PASS  %.1f s' % (time.time() - t0))
