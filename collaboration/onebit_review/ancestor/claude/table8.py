"""Claude's independent recount of AncestorGain.md §8 (frozen 31543fda1356ffa6), stdlib only.
First-hit inverse words w = (l_1..l_k), k <= depth: G_i = 3^i / 2^(s_i) < X for i < k, G_k >= X.
Cylinder: y = b_w (mod 3^k), b_w = sum_i 3^(i-1) 2^(-s_i) in Z_3. Units: residues mod 3^depth.
Prints first-hit words, the sum of cylinder sizes (overlaps counted), and the size of the union;
cross-checks the union at depth 8 by a direct inverse search on every residue y mod 3^8, using the
odd positive representative y and testing integrality of (2^l y - 1)/3 step by step."""
from fractions import Fraction
import sys

def run(depth, X):
    mod = 3**depth
    words = []
    def rec(k, s, G, b, mk):  # mk = 3^k; b = b_w mod 3^k
        if k == depth:
            return
        for l in range(1, 200):
            G2 = G * Fraction(3, 2**l)
            if G2 * Fraction(3, 2)**(depth - k - 1) < X:
                break  # larger l only lowers the gain further
            s2 = s + l
            mk2 = mk * 3
            b2 = (b + (3**k) * pow(2, -s2, mod)) % mod   # keep full precision mod 3^depth
            if G2 >= X:
                words.append((k + 1, b2 % mk2))
            else:
                rec(k + 1, s2, G2, b2, mk2)
    rec(0, 0, Fraction(1), 0, 1)
    total = sum(3**(depth - k) for k, _ in words)
    union = set()
    for k, b in words:
        for t in range(3**(depth - k)):
            union.add(b + t * 3**k)
    return len(words), total, union

def direct(depth, X, y):
    """some inverse path from the odd representative y reaches gain >= X within depth steps?"""
    def rec(v, k, G):
        if G >= X:
            return True
        if k == depth or G * Fraction(3, 2)**(depth - k) < X:
            return False
        for l in range(1, 200):
            G2 = G * Fraction(3, 2**l)
            if G2 * Fraction(3, 2)**(depth - k - 1) < X:
                break
            num = 2**l * v - 1
            if num % 3 == 0 and rec(num // 3, k + 1, G2):
                return True
        return False
    return rec(y, 0, Fraction(1))

for depth in (8, 11):
    for X in (2, 4, 8):
        n, tot, union = run(depth, X)
        line = f"depth {depth:2d} threshold {X}: first-hit words {n:5d}  sum with overlaps {tot:6d}  union {len(union):6d}"
        if depth == 8:
            mod = 3**8
            ok = all(((y in union) == direct(8, X, y if y % 2 else y + mod)) for y in range(mod))
            line += f"   direct search agrees on all {mod} residues: {ok}"
        print(line, flush=True)
