import sympy as sp
X, Y, b = sp.symbols('X Y beta', positive=True)
p = 1/(1+b); q = 1-p
for name, steps in (("forward", [(b, p), (-1, q)]), ("reversed", [(-b, p), (1, q)])):
    m3 = sum(w*s**3 for s, w in steps)
    rho = sp.simplify(m3/b)
    K = lambda x, y: x*y*(y-x)*(x+y-rho)
    drift = sum(w1*w2*K(X+s1, Y+s2) for s1, w1 in steps for s2, w2 in steps) - K(X, Y)
    print(name, "mean", sp.simplify(sum(w*s for s, w in steps)), "var", sp.simplify(sum(w*s**2 for s, w in steps)),
          "rho", sp.factor(rho), "drift of K:", sp.simplify(sp.expand(drift)))
# sign of K at exit, numerically, for kappa = log2 3: states 0<=x<y, gap multiple of gamma
import math
g = math.log2(3); bv = g-1
for name, ups, down, rho in (("forward", bv, -1.0, bv-1), ("reversed", 1.0, -bv, 1-bv)):
    worst = 0.0; n = 0
    for i in range(0, 400):
        for k in range(1, 60):
            x = (i*0.01) ; y = x + k*g
            for sx in (ups, down):
                for sy in (ups, down):
                    nx, ny = x+sx, y+sy
                    if nx < 0 or ny <= nx:  # exit: lower negative, or meeting/crossing
                        val = nx*ny*(ny-nx)*(nx+ny-rho)
                        n += 1; worst = max(worst, val)
    print(name, "exit states", n, "max K at exit", worst)
