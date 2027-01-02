"""Independent finite check for the reply on rStation 543: in the positive-drift radix maps the
label-biased multiplicity moment E g_B^delta stays bounded as both lengths grow (delta below s),
while in the contracting case (2, 3) it grows.  Written without Astra's multiplicity.py."""
from collections import Counter

def step(x, l, q):
    c = q if x % l else 1
    return (c * x + (-c * x) % l) // l

def moment(l, q, L, t, delta):
    m, N = l ** L, L + t
    total, big = 0.0, 0
    for J in range(l ** t):
        fibre = Counter()
        for r in range(m):
            x = m * J + r
            for _ in range(N):
                x = step(x, l, q)
            fibre[x] += 1
        assert fibre[0] == (1 if J == 0 else 0)          # zero is alone in its fibre
        total += sum(g ** (1 + delta) for g in fibre.values())
        big = max(big, max(fibre.values()))
    return total / (m * l ** t), big

for l, q, delta in ((2, 5, 0.2), (2, 7, 0.2), (3, 7, 0.1), (2, 3, 0.2)):
    rho = lambda s: l ** s * (1 / l + (l - 1) / l * q ** -s)
    print(f"radix {l}, multiplier {q}: rho(1/4) = {rho(0.25):.4f}, drift {'positive' if q ** (l - 1) > l ** l else 'not positive'}")
    for L, t in ((6, 0), (8, 0), (10, 0), (12, 0), (8, 3), (10, 3), (10, 5)) if l == 2 else ((4, 0), (6, 0), (7, 0), (6, 2)):
        mean, big = moment(l, q, L, t, delta)
        print(f"  L={L:2d} t={t}: mean of g^{delta} = {mean:.4f}, largest fibre {big}")
