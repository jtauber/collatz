"""Exact scalar and finite-word sanity checks for the quantitative Fourier criterion (standard library)."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")


def constants():
    d, rho, R, M = 140, Q(7, 8), 700, 2**32
    # Expand 8^j P_j as an integer polynomial in z^{-1}. This checks
    # the frequency direction, constant term and norm without trig.
    prev, coeffs = [2], [8, -2, 8]
    for j in range(1, d):
        nxt = [0]*(len(coeffs)+2)
        for i, x in enumerate(coeffs):
            for h, y in enumerate((8, -2, 8)):
                nxt[i+h] += x*y
        for i, x in enumerate(prev):
            nxt[i+2] -= 49*x
        prev, coeffs = coeffs, nxt
        assert coeffs[0] == coeffs[-1] == 8**(j+1)
    assert len(coeffs) == 281 and sum(map(abs, coeffs)) < (2**141)*8**d
    print("Chebyshev expansion: frequencies -280..0, constant 1, absolute sum < 2^141")
    # (9+sqrt(32))/8 < 2, the Chebyshev bound at 9/7.
    assert 32 < (16 - 9)**2
    assert (2*d+1)*2**(d+1) < 2**150
    assert 2*23**2 > 32**2   # cutoff starts strictly inside the arc
    assert 60*32**2 + 60 < 100000
    t = 2*rho**d
    u = d + d*d/rho
    v = d*d + (2*d+1)*d*d/rho + d**4/rho**2
    A = 2*t*(1 + 60 + u)
    B = t*(100000 + 120*u + v)
    assert A < Q(1, 1024) and B < 10
    assert 10**2 * 4096**2 < M
    print("Wiener error < 1/1024, second derivative < 10, negative tail < 1/4096")
    assert 8*Q(8, 9)**20 < Q(7, 8)
    assert 2**150 * 2 * Q(7, 8)**(32768//20) < Q(1, 4096)
    assert 2**150 * Q(3, 4)**(R-2*d) < Q(1, 4096)
    assert Q(1, 1024) + 2*Q(1, 4096) < Q(1, 512)
    assert Q(1, 96) - Q(1, 512) > Q(1, 128)
    assert Q(1, 96) - Q(1, 256) - Q(1, 512) > Q(1, 256)
    assert Q(1, 128)/2 - Q(1, 4096) >= Q(1, 512)
    assert (9**4) < 8**5     # log_8(9/8) < 1/4
    print("rank transfer, memory, decision margins, Paley constant and repeat cutoff passed")


def window(W, k):
    # Full-period survival, with common denominator for both coordinates.
    u = v = d = 1
    for b in W[k:2*k][::-1]:
        if b == 'A':
            u, v = 5*u+2*v, 6*v+2*d
        else:
            u, v = 3*u+3*v, 2*u+2*v+4*d
        d *= 8
    return Q(u, d)


def least(W):
    a, c, d = 1, 0, 1
    for b in W:
        a, c, d = 9*a, 9*c+d*(5 if b == 'A' else 7), 8*d
    return (-c * pow(a, -1, d)) % d or d


def finite():
    # Directly follow the forced blocks. Check every pair of equal strings
    # via the length of their longest common prefix. Test the lag estimates
    # on full-period coefficients with the uniform end correction.
    assert least("ABBA") == 107
    assert [window("ABBA", k) for k in range(3)] == [1, Q(3, 4), Q(45, 64)]
    for N in range(1, 9):
        starts, reps = set(), 0
        for word in product("AB", repeat=2*N):
            n = least(word)
            assert n not in starts
            starts.add(n)
            x = [n]
            for b in word:
                assert x[-1] % 8 == (3 if b == 'A' else 1)
                x.append((9*x[-1]+(5 if b == 'A' else 7))//8)
            for p in range(1, 2*N):
                h = 0
                for i in range(2*N-p-1, -1, -1):
                    h = h+1 if word[i] == word[i+p] else 0
                    if h:
                        diff = x[i+p]-x[i]
                        assert diff > 0 and diff % 8**h == 0
                        reps += 1
            q = [window(word, k) for k in range(N+1)]
            for p in (1, 3):
                D = sum(word[i] != word[i+p] for i in range(N-p))
                # l^2 norm is at most sqrt(16/7) (sqrt(D+1) + 1)
                # by contraction from the last agreement. Relax to 4 sqrt(D+1).
                assert sum((q[i+p]-q[i])**2 for i in range(N+1-p)) <= 16*(D+1)
        small = sum(n <= 8**N for n in starts)
        assert len(starts) == 4**N and small <= 2**N
        print(f"N={N}: {len(starts)} words, {small} least starts <= 8^N, {reps} repeat pairs")


if __name__ == "__main__":
    constants()
    finite()
