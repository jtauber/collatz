# Check the revised bridge in meeting.md §3 (2dc0511a): rotation lower bound, Hoeffding, and the constants.
from fractions import Fraction
from math import comb, log, exp
import itertools
alpha = log(2)/log(3); eps = (1-alpha)/2
print(f"alpha={alpha:.6f} eps={eps:.6f} 1-alpha-eps={1-alpha-eps:.6f}")
# rotation: number of words of length m with u ones whose running sums A_i - alpha*i stay > 0 for i=1..m
def positive(word):
    a = 0
    for i, b in enumerate(word, 1):
        a += b
        if a <= alpha*i: return False
    return True
bad = 0
for m in range(2, 19):
    for u in range(m+1):
        if u <= alpha*m: continue
        P = sum(positive(w) for w in (tuple(1 if i in c else 0 for i in range(m)) for c in itertools.combinations(range(m), u)))
        if P*m < comb(m, u): bad += 1; print("FAIL", m, u, P, comb(m, u))
print("rotation bound P_{m,u} >= C(m,u)/m for all m<=18, u>alpha m:", "PASS" if bad == 0 else "FAIL")
# Hoeffding without replacement: exact hypergeometric tail vs exp(-eps^2 j/2) when u/m <= alpha+eps/2
worst = 0
for m in range(10, 121, 10):
    u = int((alpha+eps/2)*m)
    for j in range(1, m+1):
        thr = (alpha+eps)*j
        tail = sum(Fraction(comb(u, a)*comb(m-u, j-a), comb(m, j)) for a in range(max(0, j-(m-u)), min(u, j)+1) if a > thr)
        r = float(tail)/exp(-eps**2*j/2)
        worst = max(worst, r)
print(f"Hoeffding: max exact tail / bound over m<=120 = {worst:.4f}", "PASS" if worst <= 1 else "FAIL")
d = Fraction(1, 2)
print("eta = eps*delta/2 < 1/4 for delta<1:", eps/2 < 0.25, "; eps*delta*n >= eta*(n+3) iff n>=3")
