"""SplitCrest §4-§5 numbers in 60-digit decimal arithmetic (Claude, 1 Jan 2027), independent of crest.py."""
from decimal import Decimal as D, getcontext
getcontext().prec = 60
L2 = D(2).ln()
log2 = lambda t: t.ln() / L2
H = lambda t: t * log2(t) - (t - 1) * log2(t - 1)
k = log2(D(3))
x, y = D("1.48431"), D("1.64179413")
print("H(y) - kappa =", H(y) - k)
a, v = k - x, y - k
theta = 2 * v / (a + 2 * v)
J = theta * (x - H(x))
print("theta =", theta); print("J = theta (x - H(x)) =", J)
print("-log2(0.95264249) =", -log2(D("0.95264249")), " J below it:", J < -log2(D("0.95264249")))
print("J below 0.06999319648:", J < D("0.06999319648"))
print("base 2^-J =", D(2) ** (-J), "  guesses per bit 1/J =", 1 / J, " 14.2871 J < 1:", D("14.2871") * J < 1)
# y* by bisection and the limiting rate alpha, the best J(x) over x on a grid
lo, hi = k, D(2)
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if H(mid) < k else (lo, mid)
ys = lo; alpha = 2 * (ys - k)
print("y* =", ys, " alpha =", alpha)
best = max(((D(2) ** (-(alpha / (alpha + k - t) * (t - H(t)))), t) for t in (D(1) + D(i) / 1000 for i in range(1, 585))))
print("best limiting base over x in the grid: %s at x = %s" % best)
rho = D(2) ** (H(k) - k)
print("rho = 2^(H(kappa)-kappa) =", rho)
# section 5: q* and u*, and log2 lambda_{q*} = -alpha u*
qs = log2(ys / (ys - 1)); us = qs / 2
lam = D(3) ** (qs - 1) / (D(2) ** qs - 1)
print("q* =", qs, " log2 lambda_q* + alpha u* =", log2(lam) + alpha * us)
