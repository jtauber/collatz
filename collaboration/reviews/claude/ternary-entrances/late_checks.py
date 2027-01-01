"""Claude's sanity checks for ternary-entrances/late.md (body 65ebe014ca61). Standard library only.
The note's analytic steps are reviewed in TernaryEntrancesReview.md; these check its constants and
look at the two statistics it bounds at small caps."""
from collections import Counter
from math import log2, sqrt

alpha = log2(3); mu = 2 - alpha
gamma = 1 / mu + 1 / (alpha - 1)
assert abs(gamma - 4.1189) < 5e-5 and 4 < gamma
print("gamma = 1/mu + 1/(alpha-1) = %.6f" % gamma)

def S(x, d):
    y = 3 * x + d
    v = (y & -y).bit_length() - 1
    return y >> v, v

# §4: S(x) + d <= (3/2)(x + d) for odd x, so reaching above Y from a takes >= log_{3/2}((Y+d)/(a+d)) steps
for d in (1, 5, 7, 23):
    assert all(2 * (S(x, d)[0] + d) <= 3 * (x + d) for x in range(1, 200001, 2))

# §2.2 ranges: for 0 < delta < mu/2 and t = l/10, 0.9 l <= l' <= (1 - c) l
for delta in (0.01, 0.1, 0.2):
    assert 1 - (mu + delta) / 10 >= 0.9 and (mu - delta) / 10 > 0

# §3 and §4 at small caps (d = 1, 5, 7; samples v = 4 and v = 6, q = 1): the largest single label
# probability times sqrt(L), and sqrt(L) Q_Y(b) for b = 0 and b = 4 (expected to be small in the
# bounded case; the note proves no rate).
def labels(Y, d, v):
    cnt, n = Counter(), 0
    for x in range(Y // 2 + 1, Y + 1):
        if x % 2 == 0 or (d > 1 and x % d == 0):
            continue
        y = 3 * x + d
        if (y & -y).bit_length() - 1 != v:
            continue
        n += 1
        z, k, s, seen = x, 0, 0, set()
        while z <= Y:
            if z in seen:
                break
            seen.add(z)
            z, e = S(z, d)
            k += 1; s += e
        if z > Y:
            cnt[z, k, s] += 1
    return cnt, n

for d in (1, 5, 7):
    for L in (14, 16, 18, 20, 22):
        Y = 2 ** L
        c4, n4 = labels(Y, d, 4)
        c6, n6 = labels(Y, d, 6)
        mx = max(max(c4.values(), default=0) / n4, max(c6.values(), default=0) / n6)
        Q0 = sum(c4[k] * c6[k] for k in c4 if k in c6) / (n4 * n6)
        Q4 = sum(c4[k] * c6[k] for k in c4 if k in c6 and k[1] >= 4 * L) / (n4 * n6)
        print("d %d L %2d  sqrt(L) max label prob %.3f   sqrt(L) Q(0) %.4f   sqrt(L) Q(4) %.5f"
              % (d, L, sqrt(L) * mx, sqrt(L) * Q0, sqrt(L) * Q4))
print("PASS")
