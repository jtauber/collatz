"""Constants and the exceptional-vertex step of meeting.md (4).

Reviewer code (Claude). Run with
  uv run --offline --with mpmath python -B constants.py
Exact integers for all counts; mpmath (60 digits) only for logarithms.

1. p = log_3 2, eps = (1-p)/2; 1 - p - eps = eps; Hoeffding rate 2 eps^2.
2. At every tie: c_{n-1} = k-1, and both terminal heights
   gamma(k-1) - (n-1), gamma k - (n-1) (gamma = log_2 3) lie in a fixed
   compact positive interval.
3. The bridge mass A_b = P_{m,k-b} p^{k-b} (1-p)^{m-k+b} (positive Bernoulli(p)
   paths to the cell) times m^{3/2}: bounded above and below over ties
   (the curve.md Section 5 input), and the cruder bound P_{m,u} >= C(m,u)/m.
4. The exceptional fraction: for j >= delta n, the exact probability, under
   each cell, of a count above (p+eps) j at time j, divided by
   Pr(R > n-j) = U_{n-j}/(N0 N1).  Must tend to zero.
"""
from mpmath import mp, mpf, log, binomial
from tail_law import cc, is_tie, forward, backward, U_exchange

mp.dps = 60
p = log(2)/log(3)
eps = (1-p)/2
print(f"p = log_3 2 = {mp.nstr(p, 30)}")
print(f"eps = (1-p)/2 = {mp.nstr(eps, 30)};  1-p-eps-eps = {mp.nstr(1-p-2*eps, 5)}")
print(f"(p+eps) = (1+p)/2 = {mp.nstr(p+eps, 30)}; Hoeffding exponent 2 eps^2 = {mp.nstr(2*eps**2, 20)}")

ties = [n for n in range(5, 1003) if is_tie(n)]
g = log(3)/log(2)
lo, hi = mpf(10), mpf(-10)
for n in ties:
    k = cc(n)
    assert cc(n-1) == k-1
    for h in (g*(k-1)-(n-1), g*k-(n-1)):
        lo, hi = min(lo, h), max(hi, h)
print(f"\nall {len(ties)} ties 5..1002: c_(n-1) = k-1; terminal heights in "
      f"[{mp.nstr(lo, 8)}, {mp.nstr(hi, 8)}] (log2(4/3) = {mp.nstr(log(mpf(4)/3, 2), 8)}, "
      f"log2(16/9)+log2 3 = {mp.nstr(log(mpf(16)/9, 2)+g, 8)})")

amin, amax, cyc = mpf(10**9), mpf(0), True
for n in ties:
    k, m = cc(n), n-1
    P, c = forward(n)
    for b in (0, 1):
        u = k-b
        A = P[m][u]*p**u*(1-p)**(m-u)
        r = A*mpf(m)**1.5
        amin, amax = min(amin, r), max(amax, r)
        cyc = cyc and P[m][u]*m >= binomial(m, u)
print(f"bridge mass times m^(3/2) over all ties 5..1002 and both cells: "
      f"[{mp.nstr(amin, 6)}, {mp.nstr(amax, 6)}]; P_(m,u) >= C(m,u)/m at every tie: {cyc}")

print("\nexceptional fraction / Pr(R > L), maximised over j >= delta n (delta = 0.1, 0.25):")
for n in (102, 251, 503, 701, 1002):
    if not is_tie(n):
        continue
    k, m = cc(n), n-1
    P, c = forward(n)
    gb = backward(n, c)
    U, N0, N1, _ = U_exchange(n)
    out = []
    for delta in (0.1, 0.25):
        worst = mpf(0)
        for j in range(max(3, int(delta*n)), m):
            hi_mass = [0, 0]
            for a, v in P[j].items():
                # a > (1+p) j / 2  <=>  2^j < 3^(2a-j)
                if 2*a-j > 0 and 2**j < 3**(2*a-j) and a in gb[j]:
                    hi_mass[0] += v*gb[j][a][0]
                    hi_mass[1] += v*gb[j][a][1]
            frac = mpf(hi_mass[0])/N0 + mpf(hi_mass[1])/N1
            worst = max(worst, frac/(mpf(U[n-j])/(N0*N1)))
        out.append(mp.nstr(worst, 5))
    print(f"  n={n}: {out[0]} (delta 0.1), {out[1]} (delta 0.25)")
print("done")
