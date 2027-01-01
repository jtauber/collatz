"""Numbers in the new subsection of Part III of the Paper 14 v2 draft (body b4a6ada5a7d4). Standard library only.
Run: python3 -I -B v2_read_check.py > v2_read_check.txt"""
import math
K = math.log2(3)
def c(k):                      # E min(1, A_k) as the two binomial tails of Proposition III.2a
    s = int(k * K)
    return sum(math.comb(s, j) for j in range(k, s + 1)) / 2 ** s + sum(math.comb(s, j) * 3 ** j for j in range(k)) / 4 ** s
N = 1600
cs = [0.0] + [c(k) for k in range(1, N + 1)]
U = [1.0]
for k in range(1, N + 1): U.append(sum(cs[i] * U[k - i] for i in range(1, k + 1)) / k)
U1 = math.exp(sum(cs[k] / k for k in range(1, N + 1)))
th = math.log2(math.log(3) / math.log(1.5)) - 1          # minimiser of 3^t / (2^(1+t) - 1)
rho = 3 ** th / (2 ** (1 + th) - 1)
print(f"rho = {rho:.10f}, xi = {th:.6f}")
print(f"sqrt3/(2 sqrt2 - 1) = {3 ** .5 / (2 * 2 ** .5 - 1):.6f}; largest c_k (20/19)^k for k < 200: {max(cs[k] / .95 ** k for k in range(1, 200)):.4f}")
r = [cs[k] * k ** .5 / rho ** k for k in range(20, 1600)]
print(f"c_k sqrt(k) / rho^k for 20 <= k < 1600: between {min(r):.3f} and {max(r):.3f}")
print("U_j j / c_j:", ", ".join(f"{j}: {U[j] * j / cs[j]:.1f}" for j in (25, 100, 400, 1600)),
      f"; exp(sum c_k rho^-k / k) through {N}: {math.exp(sum(cs[k] / rho ** k / k for k in range(1, N + 1))):.1f}")
print(f"limiting probabilities sum to {sum(U) / U1:.9f}; error with 53 guesses {1 - sum(U[:53]) / U1:.7f}, with 54 {1 - sum(U[:54]) / U1:.7f}")
