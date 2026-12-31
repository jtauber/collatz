"""Symbolic check of the drift identities in walks.md (A.1, A.3) for a generic centred step law."""
import sympy as sp
a, c, b = sp.symbols('a c beta')
m3, m4, m5 = sp.symbols('mu3 mu4 mu5')
moments = {0: 1, 1: 0, 2: b, 3: m3, 4: m4, 5: m5}
def E(expr):  # expectation over independent centred steps x (for a) and y (for c)
    x, y = sp.symbols('x y'); e = sp.expand(expr(a + x, c + y))
    poly = sp.Poly(e, x, y); out = 0
    for (i, j), coef in poly.terms(): out += coef * moments[i] * moments[j]
    return sp.expand(out)
H = lambda A, C: A*C*(C**2 - A**2)
Q = lambda A, C: A*C*(C - A)
J = lambda A, C: A*C**5 - A**5*C
rho = m3 / b
Pp = lambda A, C: A*C*(C - A)*(A + C - rho)
print("drift H  - mu3(a-c)            :", sp.simplify(E(H) - H(a, c) - m3*(a - c)))
print("drift ac(c-a) - beta(a-c)      :", sp.simplify(E(Q) - Q(a, c) - b*(a - c)))
print("drift P                        :", sp.simplify(E(Pp) - Pp(a, c)))
print("drift J - [10bH+10mu3 ac(c-a)+mu5(a-c)]:", sp.simplify(E(J) - J(a, c) - (10*b*H(a, c) + 10*m3*Q(a, c) + m5*(a - c))))
print("J == H (a^2+c^2)               :", sp.expand(J(a, c) - H(a, c)*(a**2 + c**2)))
x = sp.symbols('x'); cube = sp.expand(((1 + a + x)**3)); 
print("drift (1+X)^3 - [3 beta(1+X)+mu3]:", sp.simplify(sum(co*moments[i] for (i,), co in sp.Poly(cube, x).terms()) - (1 + a)**3 - (3*b*(1 + a) + m3)))
