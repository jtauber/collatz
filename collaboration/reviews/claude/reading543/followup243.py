"""Exact checks for the follow-up on rStation post 243: at t = 0 every start of weight k has
intercept below 2 q^k, and a blocked moment never exceeds the single-block moment of the same N."""
from collections import Counter

def run(x, l, q, N):
    k = 0
    for _ in range(N):
        if x % l: x, k = (q * x + (-q * x) % l) // l, k + 1
        else: x //= l
    return x, k

def moment(l, q, L, t, delta):
    m, N, total = l ** L, L + t, 0.0
    for J in range(l ** t):
        fibre = Counter(run(m * J + r, l, q, N)[0] for r in range(m))
        total += sum(g ** (1 + delta) for g in fibre.values())
    return total / l ** N

for l, q, N in ((2, 5, 14), (2, 7, 14), (3, 7, 8), (3, 11, 8)):
    worst = max(b / q ** k for b, k in (run(x, l, q, N) for x in range(l ** N)))
    print(f"radix {l}, multiplier {q}, N = {N}, t = 0: largest B_N / q^k = {worst:.4f} (claimed below 2)")
    assert worst < 2
for l, q, delta, cases in ((2, 5, 0.3, ((8, 3), (6, 6), (4, 8))), (2, 5, 1.0, ((6, 6),)), (3, 7, 0.3, ((5, 2), (3, 4)))):
    for L, t in cases:
        blocked, single = moment(l, q, L, t, delta), moment(l, q, L + t, 0, delta)
        print(f"radix {l}, multiplier {q}, delta = {delta}: L = {L}, t = {t} gives {blocked:.4f}; one block of length {L + t} gives {single:.4f}")
        assert blocked <= single + 1e-12
