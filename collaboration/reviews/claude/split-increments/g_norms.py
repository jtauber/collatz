"""L^p norms of G_j, the input sup_j ||G_j||_p < infinity of SplitIncrements.md (4).

Claude review code. Uses only the transfer in orbit_scores.py (same folder),
in binary64. Run: python3 -B g_norms.py

The exact identity F_1(F_2(-1)) = F_3(-1) = -1/4 puts two branches of size
about (3/2)^j over the depth-j cell of -1/4, since f_j(-1) grows like (3/2)^j
(-1 is the fixed point of F_1). So G_j is about (9/4)^j on a cell of measure
3^-j, and int G_j^p >= c ((9/4)^p/3)^j. This grows for p > log 3/log(9/4).
The note needs the bound only for some p > 1.
"""
from fractions import Fraction as Q
from math import fsum, log
import time
import orbit_scores as O

JMAX = 13


def F(e, y):
    return (3*y+1)/Q(2**e)


def main():
    t0 = time.time()
    require = O.require
    require(F(1, F(2, Q(-1))) == F(3, Q(-1)) == Q(-1, 4), "identity")
    require(F(1, Q(-1)) == -1, "fixed point")
    print("F_1(F_2(-1)) = F_3(-1) = -1/4 and F_1(-1) = -1: checked exactly")
    print("critical exponent log 3 / log(9/4) =", f"{log(3)/log(9/4):.6f}")
    f = [1.0]
    fs = {0: f}
    for j in range(1, JMAX+1):
        f = O.transfer(f, 1, False)
        fs[j] = f
    ps = (1.1, 1.2, 1.25, 1.3, 1.5, 2.0)
    print()
    print(" j   int G_j   G_j(-1/4)/(9/4)^j  f_j(-1)/(3/2)^j   " + "  ".join(f"||G||_{p:<4}" for p in ps))
    for j in range(1, JMAX+1):
        Tf = O.transfer([x*x for x in fs[j-1]], 2, False)
        G = [max(0.0, a*a-b) for a, b in zip(fs[j], Tf)]
        m = 3**j
        x = (-pow(4, -1, m)) % m
        y = (-1) % m
        norms = [(fsum(g**p for g in G)/m)**(1/p) for p in ps]
        print(f"{j:2}  {fsum(G)/m:.6f}   {G[x]/2.25**j:.6f}           {fs[j][y]/1.5**j:.6f}        "
              + "  ".join(f"{v:9.4f}" for v in norms))
    print()
    print("Tail of G at depth", JMAX, ": s * m(G > s) and s^1.355 * m(G > s)")
    g = G
    n = len(g)
    for s in (1, 4, 16, 64, 256, 1024, 4096):
        ms = sum(1 for v in g if v > s)/n
        print(f" s={s:5d}  m={ms:.3e}  s*m={s*ms:.3e}  s^1.355*m={s**1.355*ms:.3e}")
    print(f"Total time {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
