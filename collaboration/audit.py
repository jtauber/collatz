"""Recompute the adaptive certificates from their Lean source using integer arithmetic.

The large-row test searches a binary string for a substring instead of building
a mask of surviving shifts. The Lean proof does not depend on this script.
"""
from pathlib import Path
import re
from limits import LO2, LO3, SCALE


def check_row(B, H, G):
    assert 1 <= G <= B < H
    for j in range(G):
        a, b = j*B//G+1, (j+1)*B//G
        if 485*b <= 306*(H-1-B):
            continue
        D = H-b
        M = 1 << D
        mask = M-1
        T = 3**(b-a) << (B-b)
        if D <= 256:
            u = pow(3, -a, M)
            assert all((u-(u << ell)) % M > T for ell in range(1, D+1))
            continue
        z = 3**a
        u = 1
        bits = 1
        while bits < D:
            bits = min(D, 2*bits)
            low = (1 << bits)-1
            u = (u*((2-(z & low)*u) & low)) & low
        assert (z*u) & mask == 1
        width = (b-a)*1584962500721156//10**15 + 1 + (B-b)
        assert T.bit_length() == width
        w = D - width
        assert 0 < w <= D
        x = u >> (D-w)
        assert x > 1
        # All D top-bit windows of (u << ell) mod M, for 1 <= ell <= D.
        windows = f"{u:0{D}b}"[1:] + "0"*w
        assert f"{x:0{w}b}" not in windows and f"{x-1:0{w}b}" not in windows


def arc(j, h, rows):
    total = 0
    for _, H, _ in rows:
        if j < 2:
            break
        total += H-1
        h += 179*(H-1)-610
        j -= 2
    for _ in range(j):
        total += h//306
        h += 179*(h//306)-305
    return total


def audit(source, e):
    section = source.split(f"private theorem r{e}_1 :", 1)[1].split("#print axioms", 1)[0]
    tab, proof = section.split(f"theorem rows{e} : tableOK ", 1)
    rows = [tuple(map(int, row)) for row in re.findall(r'row (\d+) (\d+) (\d+) = true', tab)]
    assert [(H, G) for _, H, G in rows] == [tuple(map(int, r)) for r in re.findall(r'\((\d+),(\d+)\)',proof)]
    h0 = 306 * int(re.match(r'\(306\*(\d+)\)',proof)[1])
    h = h0
    for B, H, G in rows:
        assert (h+305)//306 == B
        check_row(B, H, G)
        h += 179*(H-1)-610
    n, a, b, top = map(int, re.search(r'\(n:=(\d+)\) (\d+) (\d+) (\d+) hN', proof).groups())
    steps = re.findall(r'hn k(\d+) (\(restart )?rows\d+\)?\s+(\d+) (\d+) (\d+) (\d+) (\d+)', proof)
    N = 2**e
    K = 1
    assert len(steps) >= 4
    for index, (prev, restart, *vals) in enumerate(steps):
        assert int(prev) == index
        d, A, B, C, D = map(int, vals)
        assert A*D == B*C+1 and C*(LO2+1) < D*LO3
        h = h0 + (179*(rows[0][1]-1)-610 if restart else 0)
        U = 2**(h//306)
        table = rows[1:] if restart else rows
        assert all(n*arc(j, h, table) < j*K for j in range(1, d+1))
        r = n-d
        assert r >= 0
        Q = 11*(r//4) + 6*(r%4//2) + 4*(r%2)
        assert (d*4*N+U*Q)*SCALE < (A*LO2-B*(LO3+1))*U*4*N
        K = B+D
    assert K == top and 2*n <= N and n <= 2**a and K < 2**b
    assert (65**n-41**n)*(231+a+58*b) <= 24*K*41**(n-1)
    print(f"2^{e}: {len(rows)} rows, {len(steps)} comparisons, minimum {n+1} runs")


if __name__ == "__main__":
    lean = Path(__file__).with_name("Adaptive.lean").read_text()
    for exponent in (28, 38, 71):
        audit(lean, exponent)
