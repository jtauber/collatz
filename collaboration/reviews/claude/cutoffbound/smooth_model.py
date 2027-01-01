"""The two early constants of smooth.md in the fair-bit model (t = o(m), product corrections dropped).
There log2(T^t X / N) = z + alpha*k - t with z ~ g and k ~ Binomial(t, 1/2), so
  D(t) = (1/2) int | f_{t+1}(u) - f_t(u) | du,  f_t(u) = sum_k b_t(k) g(u + t - alpha k).
Prediction: sqrt(t) D(t) -> phi(0) for the box and gamma*phi(0) for the triangle."""
from math import log, log2, sqrt, pi, exp, lgamma, floor, ceil
ALPHA = log2(3); GAMMA = (2 - ALPHA) / ALPHA
box = lambda w: 1 / ALPHA if -ALPHA < w <= 0 else 0.0
tri = lambda w: max(ALPHA - abs(w + ALPHA), 0.0) / ALPHA ** 2
def b(t, k):
    if k < 0 or k > t: return 0.0
    return exp(lgamma(t + 1) - lgamma(k + 1) - lgamma(t - k + 1) - t * log(2))
def f(g, t, u, width):
    k0 = ceil((u + t) / ALPHA)                     # indices with u + t - alpha k in (-width*alpha, 0]
    return sum(b(t, k) * g(u + t - ALPHA * k) for k in range(k0, k0 + width))
print("t        box sqrt(t)*D   triangle sqrt(t)*D")
for t in (100, 1000, 10000, 100000):
    lo = ALPHA * (t / 2 - 7 * sqrt(t)) - t; hi = ALPHA * (t / 2 + 7 * sqrt(t)) - t
    n = 40000; h = (hi - lo) / n; res = []
    for g, width in ((box, 1), (tri, 2)):
        s = 0.0
        for i in range(n):
            u = lo + (i + 0.5) * h
            s += abs(f(g, t + 1, u, width) - f(g, t, u, width))
        res.append(0.5 * s * h * sqrt(t))
    print(f"{t:6d}   {res[0]:.5f}         {res[1]:.5f}")
print(f"limits   {exp(0) / sqrt(2 * pi):.5f}         {GAMMA / sqrt(2 * pi):.5f}")
