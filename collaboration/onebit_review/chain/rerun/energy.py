"""Verify the high-bit energy and orientation-free tests in energy.md."""
from pathlib import Path
from itertools import product
from check import label, need


def kernel(g, w):
    v = [sum(label(g*(j+d) % 8) for d in range(w)) for j in range(8)]
    u = [(y+v[(i+4) % 8])//2 for i, y in enumerate(v)]
    return v, u, [y-z for y, z in zip(v, u)]


def apply(h, v):
    return [sum(x*v[(j-i) % 8] for i, x in enumerate(h)) for j in range(8)]


def energy(g, w, m):
    d = sum(x*x for x in m)
    a = sum(x*y for x, y in zip(m, m[1:])) - m[-1]*m[0]
    if g == w == 1:
        return 2*d-2*a
    if g == w == 3:
        return 10*d+14*a
    return 2*d+2*a


def stats(h, g):
    c = [x+y for x, y in zip(h, h[4:])]
    m = [x-y for x, y in zip(h, h[4:])]
    e = apply(c, kernel(g, 1)[1])[:4]
    t = sum(map(abs, m))
    l = apply(list(map(abs, m)), list(map(abs, kernel(g, 1)[2])))[:4]
    r = l if g == 1 else [2*t-x for x in l]
    for w in (1, 3):
        v, u, f = kernel(g, w)
        d, ue, o = apply(h, v), apply(c, u), apply(m, f)
        need(all(d[j] == ue[j]+o[j] for j in range(8)), "decomposition")
        for j in range(4):
            need(ue[j+(w-1)//2] == (2-w)*e[j], "even shift")
        need(sum(x*x for x in o[:4]) == energy(g, w, m), "energy")
        for signs in product([-1, 1], repeat=4):
            z = apply([x*s for x,s in zip(m,signs)],f)
            for j in range(4):
                need(abs(z[j+(w-1)//2]) <= (l if w==1 else r)[j], "orientation")
    return e, r, max(energy(g, w, m) for w in (1, 3))


def main():
    for g, w in product((1, 3), repeat=2):
        _, u, f = kernel(g, w)
        a = [sum(f[i]*f[(i-j) % 8] for i in range(4)) for j in range(4)]
        need(a[2] == 0 and a[1] == -a[3], "Gram coefficients")
        print("g w", g, w, "even", u[:4], "odd", f[:4], "Gram", a)
    passed, bounded = set(), set()
    for row in Path(__file__).with_name("split.txt").read_text().splitlines():
        if not row.startswith("bins "):
            continue
        n,k,_,p,q,*v = map(int,row.split()[1:])
        g = pow(3,k,8)
        for b in (0,1):
            e,r,cost = stats(v[8*b:8*b+8],g)
            h = v[8*(1-b):8*(1-b)+8]
            f = stats(h,g)[0]
            indices = [j for j in range(4) if e[j]*f[j]<0]
            mass = sum(e[j]**2 for j in indices)
            if mass>cost:
                passed.add(n)
                print("energy n x/B bit",n,f"{q}/{2**p}",b,mass,">",cost)
            for j in indices:
                margin = min(abs(e[j])-r[j],abs(f[j]))
                if margin>0:
                    bounded.add(n)
                    print("orientation n x/B bit j margin",n,f"{q}/{2**p}",b,j,margin)
                    for w in (1,3):
                        z = kernel(g,w)[0]
                        d = apply(v[8*b:8*b+8],z)
                        y = apply(h,z)
                        need(any(d[i]*y[i]<0 and min(abs(d[i]),abs(y[i]))>=margin
                                 for i in [j+(w-1)//2,(j+(w-1)//2+4)%8]),"literal margin")
    print("energy",sorted(passed),"orientation",sorted(bounded))


if __name__ == "__main__":
    main()
