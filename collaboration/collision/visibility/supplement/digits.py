"""Finite Haar projections, stopped prefixes and adaptive tests."""
from fractions import Fraction as Q


N = 6


def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


# The infinite geometric first-letter sum satisfies a cyclic difference equation
# b(y/2) = b(y)/2 + 3 a((y-1)/3)/2 on y = 1 mod 3, with zero source elsewhere.
def advance(a):
    m = 3*len(a)
    out = [Q(0)]*m
    y, u = 1, Q(0)
    period = 2*len(a)
    for lap in range(2):
        for _ in range(period):
            u = (u + (3*a[y//3] if y % 3 == 1 else 0))/2
            y = (y+m*(y % 2))//2
            out[y] = u
        check(y == 1, 'cycle')
        if lap == 0:
            u /= 1-Q(1, 2**period)
    check(sum(out) == m, 'mass')
    check(all(sum(out[y::len(a)]) == 3*v for y, v in enumerate(a)), 'projection')
    return out


def image(w, y, depth):
    mod = 3**depth
    for e in reversed(w):
        y = (3*y+1) * pow(2**e, -1, mod) % mod
    return y


def stopped(B):
    def visit(w, A):
        if A > B:
            yield w, A
            return
        a = A*Q(3, 2)
        e = 1
        while len(w) < N and a*Q(3, 2)**(N-len(w)-1) > B:
            yield from visit(w+(e,), a)
            a /= 2
            e += 1
    return sorted(visit((), Q(1)), key=lambda p: (len(p[0]), p[0]))


def proj(f, j):
    d = 3**j
    return [sum(f[i::d], Q(0))*d/len(f) for i in range(d)]


def excess(f, t):
    return sum((x-t)*t for x in f if x > t)/Q(len(f))


def correction(R):
    # Finite words with a total cutoff. These tests are pathwise.
    from itertools import combinations
    words = drops = maxima = previous_wrong = 0
    for n in range(1,6):
        for d in range(n,12):
            for cuts in combinations(range(1,d),n-1):
                w = tuple(b-a for a,b in zip((0,)+cuts, cuts+(d,)))
                words += 1
                A = Q(3**n,2**d)
                P = Q(1,2**d)
                r = R[n][image(w,0,n)]
                prev = R[n-1][image(w[1:],0,n-1)]
                delta = r/A - prev * Q(2**(d-w[0]),3**(n-1))
                V = r - Q(3,2**w[0])*prev
                check(delta>=0 and P*A*delta == P*V, 'weighted increment', w)
                badprev = R[n-1][image(w[:-1],0,n-1)]
                previous_wrong += P*A*delta != P*(r-Q(3,2**w[-1])*badprev)
                gains = [Q(1)]
                for e in w:
                    gains.append(gains[-1]*Q(3,2**e))
                rev = [Q(1)]
                for e in reversed(w):
                    rev.append(rev[-1]*Q(3,2**e))
                for B in (Q(1), Q(4,3), Q(2), Q(8,3)):
                    check((min(rev)>=1/B) == (max(gains)<=A*B), 'reverse cap')
                    maxima += 1
                    k = next((i for i,v in enumerate(rev) if v<1/B), None)
                    if k is None:
                        continue
                    drops += 1
                    scale = rev[k]
                    check(A/scale == gains[n-k], 'outside')
                    check(min(1/g for g in gains[n-k+1:])*gains[n-k] >= 1/(scale*B),
                          'descending reversal')
                    # Fix the inner cylinder, average the outside density over its suffix.
                    inner = image(w[-k:],0,k)
                    outer = w[:-k]
                    mass = sum(R[n][image(outer,y,n)] for y in range(inner,3**n,3**k))
                    avg = mass/(3**(n-k)*gains[n-k])
                    check(avg/scale == r/A, 'conditional composition')
    check(0 < previous_wrong < words and drops, 'controls')
    print('reverse increments', words, 'wrong end mismatches', previous_wrong)
    print('cap equivalences', maxima, 'stopped compositions', drops)



def main():
    R = [[Q(1)]]
    for _ in range(N):
        R.append(advance(R[-1]))
    correction(R)
    M = 3**N
    p0 = 1-sum(Q(1, 2**sum(w)) for w, _ in stopped(Q(1)))
    counts = dict(caps=0, words=0, projections=0, nested=0, multiple=0,
                  missed=0, adaptive=0, false_positive=0, gap=0, wrong_factor=0)
    for B in (Q(1), Q(9,8), Q(5,4), Q(3,2), Q(2), Q(9,4)):
        words = stopped(B)
        counts['caps'] += 1
        counts['words'] += len(words)
        cap = R[N].copy()
        branches = []
        for w, A in words:
            k = len(w)
            P = Q(1, 2**sum(w))
            tilt = A*P
            check(A == P*3**k and B < A <= Q(3,2)*B, 'gain')
            f = R[N-k]
            g = [Q(0)]*M
            for y, t in enumerate(f):
                v = image(w, y, N)
                g[v] = A*t
                cap[v] -= g[v]
                # Pull back along successive final segments of the reversed sample.
                z = t
                for i in range(1, k+1):
                    end = w[-i:]
                    val = R[N-k+i][image(end, y, N-k+i)] * Q(2**sum(end), 3**i)
                    check(val >= z, 'monotonicity', w, i, y)
                    z = val
                check(z*A == R[N][v], 'reverse endpoint')
            check(sum(g)/M == P, 'mass')
            for j in range(N-k+1):
                u = proj(g, k+j)
                for y, t in enumerate(R[j]):
                    check(u[image(w, y, k+j)] == A*t, 'projection')
                    counts['projections'] += 1
            branches.append((k, A, tilt, g))
        check(min(cap) >= 0 and sum(cap)/M + sum(p/a for k,a,p,g in branches)==1, 'cap')
        for j in range(N+1):
            # The finite cap is extended with the same lower bound p0 at every prefix.
            survival = R[j].copy()
            for k, A, p, g in branches:
                if k <= j:
                    survival = [a-b for a,b in zip(survival, proj(g,j))]
            check(all(p0*v <= u <= v for u,v in zip(proj(cap,j),survival)), 'survival')
        for v in range(M):
            counts['nested'] += len({k for k,a,p,g in branches if g[v]}) >= 2
        for t in (Q(1,3), Q(1), Q(2), Q(3), Q(4)):
            total = Q(0)
            for k,A,p,g in branches:
                f = R[N-k]
                check(excess(g,t) == p*excess(f,t/A), 'q')
                counts['wrong_factor'] += excess(g,t) != p/A*excess(f,t/A)
                check(t*t*sum(x>t for x in g)/M ==
                      p*(t/A)**2*sum(x>t/A for x in f)/len(f), 'tail')
                total += excess(g,t)
            D = Q(0)
            for v, r in enumerate(R[N]):
                values = [g[v] for k,A,p,g in branches if g[v]>t]
                defect = max(r-t,0)-sum(q-t for q in values)
                check(defect>=0, 'defect')
                if values:
                    check(defect == r-sum(values)+(len(values)-1)*t, 'count')
                counts['multiple'] += len(values)>1
                counts['missed'] += not values and r>t
                D += t*defect
            check(D/M == excess(R[N],t)-total, 'integrated defect')
        # Last possible observation is N. The delay is truncated at that horizon.
        for delay in (0, 1, 2):
            t = Q(3)
            c = Q(1,4)
            remain = set(range(M))
            for k,A,p,g in branches:
                j = min(k+delay, N)
                hat = proj(g,j)
                C = {v for v in remain if hat[v % 3**j] > t/2}
                check(len(C) == len({v % 3**j for v in C})*3**(N-j), 'adapted selection')
                remain.difference_update(C)
                if not C:
                    continue
                counts['adaptive'] += 1
                bad = sum(max(abs(R[d][v % 3**d]-R[N][v]) for d in range(j,N+1))>c*t
                          for v in C)
                error = sum(abs(R[N][v]-hat[v % 3**j]) for v in C)
                check(c*t*bad <= 2*error, 'local maximal inequality')
    for t in (Q(2), Q(3), Q(4)):
        for j in range(N+1):
            diffs = [r-R[j][v % 3**j] for v,r in enumerate(R[N]) if R[j][v % 3**j]>t]
            check(sum(diffs)==0, 'balance')
            counts['false_positive'] += sum(r<=t<R[j][v % 3**j] for v,r in enumerate(R[N]))
        for v,r in enumerate(R[N]):
            if r<=t:
                continue
            seq = [R[d][v % 3**d] for d in range(N+1)]
            H = next(i for i,s in enumerate(seq) if s>t/2)
            stop = min(i for i in range(N+1) if all(abs(s-r)<=t/4 for s in seq[i:]))
            check(stop>=H, 'timing')
            counts['gap'] += stop>H
    check(all(counts.values()), 'nonvacuity', counts)
    print('ternary depth', N, 'cells', M)
    for key, value in counts.items():
        print(key, value)
    print('finite projections PASS')


if __name__ == '__main__':
    main()
