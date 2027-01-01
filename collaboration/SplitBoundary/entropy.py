"""Finite record charges for the entropy bound, using only the standard library."""
from math import comb, exp, expm1, floor, fsum, log, pi, sqrt
from pathlib import Path
from runpy import run_path

model = run_path(str(Path(__file__).with_name("derivative.py")))
a, theta, r, step = (model[k] for k in ("a", "theta", "r", "step"))
lam = theta * sqrt(a*(a-1))
A = theta*(a-1)
rho = 1 - (A+expm1(-A))/(a*A)


def records(n):
    """First strict ascending ladder law, then renewal of the two rewards."""
    cap = floor(n*a)
    live = [1.] + [0.]*cap
    heights, first = [0.], [0.]
    u, q = [0.], [0.]
    for j in range(1, n+1):
        assert abs(a*j-round(a*j)) > 1e-8
        k = floor(a*j)
        current = [0.]*(cap+1)
        for t in range(j, cap+1):
            current[t] = current[t-1]*r + live[t-1]/a
        # A first crossing can only occur at one integer total.
        assert not any(current[:k])
        first.append(current[k])
        heights.append(theta*(a*j-k))
        current[k] = 0.
        live = current
        u.append(fsum(first[i]*(heights[i]+u[j-i]) for i in range(1, j+1)))
        q.append(fsum(first[i]*(-expm1(-heights[i])+q[j-i]) for i in range(1, j+1)))
        assert 0 < q[j] <= rho*u[j]+1e-11
    return u, q, first


def direct(n):
    """Sum over compositions up to the last possible positive score."""
    total = [0., 0.]
    def walk(j, cost, prev):
        if j == n:
            return
        for s in range(cost+1, floor(a*n)+1):
            height = theta*((j+1)*a-s)
            if height > prev:
                prob = r**(s-j-1) / a**(j+1)
                total[0] += prob*(height-prev)
                total[1] += prob*(-expm1(prev-height))
            walk(j+1, s, max(prev, height))
    walk(0, 0, 0.)
    return total


def envelope(g, j):
    """All scores through date j, including earlier decisions to stop."""
    m = 3*len(g)
    out = [0.]*m
    for x in range(m):
        y = x
        for e in range(1, 2+floor(j*(a-1))):
            y = (y*2) % m
            if y % 3 == 1:
                out[x] = max(out[x], theta*(a-e)+g[y//3])
    return out


def mplus(j):
    """Separate marginal check using the negative binomial sum for E B_j^+."""
    return fsum(theta*(a*j-s)*comb(s-1, j-1)*r**(s-j)/a**j
                for s in range(j, floor(a*j)+1))


def disintegration(n, u, first):
    """Check (10) cell by cell, using different word partitions on the two sides."""
    # The first maximum is attained either at a strict record or at zero.
    rec = [[()]]+[[] for _ in range(n)]
    cross = [[] for _ in range(n+1)]

    def tree(w, total, best):
        j = len(w)+1
        if j > n:
            return
        for s in range(total+1, floor(a*n)+1):
            h = theta*(a*j-s)
            v = w+(s-total,)
            if h > best:
                rec[j].append(v)
                if best == 0:
                    cross[j].append(v)
            tree(v, s, max(best, h))

    tree((), 0, 0.)

    def weight(w):
        return r**(sum(w)-len(w))/a**len(w)

    def transfer(w, suff):
        M = 3**len(w) * len(suff)
        b, g = 0, 1
        for e in reversed(w):
            h = pow(2, -e, M)
            b, g = ((3*b+1)*h) % M, (3*g*h) % M
        p = weight(w)
        for y, mass in enumerate(suff):
            if mass:
                yield (b+g*y) % M, p*mass

    z, d = [1.], [0.]
    prob, kill = [[1.]], [[1.]]
    surv, entropy = [1.], [0.]
    print("n   survival    E log t      E k    H(prefix|trits)     K        error")
    for j in range(1, n+1):
        z, d = step(z, d)
        p = [x/len(z) for x in z]
        prob.append(p)
        alive = p.copy()
        for i in range(1,j+1):
            for w in cross[i]:
                for x, val in transfer(w, prob[j-i]):
                    alive[x] -= val
        assert min(alive) >= -1e-14
        alive = [max(0., t) for t in alive]
        kill.append(alive)
        t = fsum(alive)
        assert abs(t-1+fsum(first[:j+1])) < 1e-11
        surv.append(t)
        entropy.append(fsum(v/t*log(len(z)*v/t) for v in alive if v))
        mixed = [0.]*len(z)
        logt, ek, ha = 0., 0., 0.
        for i in range(j+1):
            l = j-i
            for w in rec[i]:
                pw = weight(w)*surv[l]
                logt += pw*log(surv[l])
                ek += pw*entropy[l]
                for x, val in transfer(w, kill[l]):
                    mixed[x] += val
                    ha -= val*log(val/p[x])
        assert fsum(abs(x-y) for x,y in zip(p,mixed)) < 1e-11
        k = fsum(x*log(len(z)*x) for x in p if x)
        err = abs(k-u[j]-logt-ek-ha)
        assert err < 1e-10
        print(f"{j:2d} {t:10.7f} {logt:11.7f} {ek:10.7f} {ha:13.7f} {k:11.7f}   < 1e-10")


def main():
    n = 512
    u, q, first = records(n)
    disintegration(9, u, first)
    for j in range(1, 10):
        x, y = direct(j)
        assert abs(x-u[j])+abs(y-q[j]) < 1e-10
    # Spitzer's mean identity is a check only.
    test = 0.
    for j in range(1, 101):
        test += mplus(j)/j
        assert abs(test-u[j]) < 1e-10
    print("ladder vs composition sums 9/9, mean vs marginal sums 100/100")
    print(f"rho {rho:.8f}  entropy coefficient {lam*sqrt(2/pi):.8f}"
          f"  increment coefficient {lam/sqrt(2*pi):.8f}")
    print("n    E max      charge   Haar excess    K        scaled K   scaled increment")
    z, d, g = [1.], [0.], [0.]
    k0 = 0.
    for j in range(1, 12):
        z, d = step(z, d)
        g1 = envelope(g, j)
        assert all(w >= g[x % len(g)]-1e-11 for x, w in enumerate(g1))
        g = g1
        excess = fsum(expm1(w) for w in g)/len(g)
        gain = fsum(w*p for w,p in zip(g,z))/len(g)
        k = fsum(p*log(p) for p in z if p)/len(z)
        assert excess <= q[j]+1e-11 and gain >= u[j]-1e-11
        assert k >= gain-log(1+excess)-1e-11
        print(f"{j:2d} {u[j]:10.7f} {q[j]:10.7f} {excess:11.7f}"
              f" {k:11.7f} {k/sqrt(j):11.7f} {(k-k0)*sqrt(j):14.7f}")
        k0 = k
    print("n    E max     charge   Lemma 5      (1)      increment over Lemma 5")
    for j in (16, 32, 64, 128, 256, n):
        base = u[j]-log(u[j])-1 if u[j] > 1 else 0
        new = u[j]-log(1+q[j])
        assert new > base
        print(f"{j:3d} {u[j]:9.6f} {q[j]:9.6f} {base:9.6f}"
              f" {new:10.6f} {new-base:12.6f}")


if __name__ == "__main__":
    main()
