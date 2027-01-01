"""Finite integer and rational checks for orientation.md (standard library)."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
lib = runpy.run_path(str(here/'savings.py'))
levels, saving, barrier = (lib[k] for k in ('levels', 'saving', 'barrier'))
checks = Counter()
worst = Counter()
rows = []


def trit2(table):
    N = len(table)//3
    return [table[(3*u-1) % (3*N)] for u in range(N)]


def moves(i, table, child):
    B = trit2(table)
    n = len(B)
    D = [2*u % n for u in range(n)]
    E = [(32*u-7) % n for u in range(n)]
    assert sorted(D) == sorted(E) == list(range(n))
    seq, u = [], 0
    for _ in range(n):
        seq.append(u)
        u = D[E[u]]
    assert u == 0 and len(set(seq)) == n
    l, r = B, B
    for _ in range(2*(max(B)//6+2)):
        l, r = ([min(b,5+r[E[u]]) for u,b in enumerate(B)],
                [min(b,1+l[D[u]]) for u,b in enumerate(B)])
    for u,b in enumerate(B):
        x = (3*u-1) % (3*n)
        assert b-l[u] == saving(table, x)
        assert b-r[u] == saving(table, x*pow(2,-1,3*n) % (3*n))
        checks['cycle_cells'] += 1
    assert Counter(trit2(child)) == Counter(
        v for u in range(n) for v in (1+l[u],2+r[u],4+r[u]))
    for z in [F(17,16), F(6,5)]:
        # Common denominator including both shifts and the next depth.
        scale = max(max(B)+5, max(trit2(child)))
        powers = [z.numerator**v*z.denominator**(scale-v) for v in range(scale+1)]
        Z = sum(powers[v] for v in B)
        P = 1-F(sum(powers[v] for v in l), Z)
        Q = 1-F(sum(powers[v] for v in r), Z)
        A = F(sum(abs(powers[b]-powers[5+r[E[u]]]) for u,b in enumerate(B)), Z)+1-z**5
        H = F(sum(abs(powers[b]-powers[1+l[D[u]]]) for u,b in enumerate(B)), Z)+1-z
        V = z*P+(z**2+z**4)*Q
        assert A+z**5*Q == 2*P and H+z*P == 2*Q
        assert F(sum(powers[v] for v in trit2(child)), Z) == z+z**2+z**4-V
        assert V*(4-z**6) == (2*z+z**3+z**5)*A+(z**6+2*z**2+2*z**4)*H
        checks['tilts'] += 1
    return B, D, E, l, r


def indicators(i, B, D, E, l, r):
    n = len(B)
    lo, hi = barrier(i)
    assert int(lo)==int(hi) and int(lo)<lo
    base = int(lo)+1
    for s in range(min(B), max(B)+1):
        g = [int(x>=s) for x in B]
        h = sum(g)
        b = sum(s-3<=v<s for v in B)
        x = [max(0,v-s) for v in B]
        for perm,d in ((D,1),(E,5)):
            changes = [v-x[perm[u]] for u,v in enumerate(x)]
            assert 2*sum(max(0,v-d) for v in changes) == (
                sum(map(abs,changes))-2*sum(min(d,max(0,v)) for v in changes))
            checks['signs'] += 1
        for a,b0 in ((2,17),(3,64)):
            # Lift to a grid with a*n steps. The dilation integral has denominator a*n.
            diff = sum(abs(g[u]-g[(a*u+j)%n]) for u in range(n) for j in range(a))
            assert diff <= a*b0*b
            if b:
                worst['change'+str(a)] = max(worst['change'+str(a)], F(diff,a*b))
            checks['circle'] += 1
        if s in (base,base+1,base+2) or (s==min(B) and i==10):
            drop = [v-B[D[u]] for u,v in enumerate(B) if v>=s]
            back = [v-B[u] for u,w in enumerate(D) if (v:=B[w])>=s]
            def score(v):
                return F(sum((x>=3)-(x<=1) for x in v),len(v))
            first = sum(2*max(0,d-1) for d in drop)
            second = sum(max(0,v-B[E[u]]-5) for u,v in enumerate(B) if v>=s)
            full = sum(3*v-l[u]-2*r[u] for u,v in enumerate(B) if v>=s)
            assert first+second <= full
            rows.append((i,s,h,F(b,h),score(drop),score(back),F(first,h),F(first+second,h),F(full,h)))
        if i<=8:
            for K in (1,2):
                m = 6**K
                # On the m*n refined grid each orbit is one residue modulo n.
                pairs = sum(sum(g[(j+a*n)//m] for a in range(m))**2 for j in range(n))
                assert max(0,h-81*K*b)*m*m <= pairs <= h*m*m
                checks['overlap'] += 1
                if i>K and s==min(B):
                    short = allB[i-K]
                    assert n==len(short)*3**K
                    for j in range(n):
                        left = min(B[(j+a*n)//m] for a in range(m))
                        right = K+min(short[((j+a*n)//m) % len(short)] for a in range(2**K))
                        assert left==right
                        checks['grid_minima'] += 1

            for K in (2,3):
                # Compute (9) exactly in the spatial domain on a common refinement.
                m = 6**(K-1)
                scales = [2**a*3**d for a in range(K) for d in range(K)]
                samples = [sum(g[(t*j//m)%n] for t in scales) for j in range(m*n)]
                assert sum(samples)==m*h*K**2
                energy = F(sum(v*v for v in samples),m*n*K**4)-F(h,n)**2
                variance = F(h*(n-h),n*n)
                assert variance >= energy >= variance-81*K*F(b,n)
                checks['rectangle_energy'] += 1


def windows(i, B):
    n = len(B)
    for w in range(1,min(4,i-1)+1):
        M = 3**w
        k = 17*(M.bit_length()+2)
        for j in range(i-w):
            for raw in (0,1):
                parts = (3**(i-1-w-j))
                hist = [Counter() for _ in range(M)]
                for u,v in enumerate(B):
                    hist[((u-raw)//parts)%M][v] += 1
                assert all(sum(a.values())*M==n for a in hist)
                mass = [0]*M
                diff = [0]*M
                total = Counter(B)
                for s in range(max(B),min(B)-1,-1):
                    for d in range(M):
                        mass[d] += hist[d][s]
                    h = sum(mass)
                    b = sum(total[s-jj] for jj in (1,2,3))
                    differences = [abs(m*M-h) for m in mass]
                    assert max(differences) <= 34*b*M
                    assert sum(differences) <= 2*k*b*M
                    diff = [a+b1 for a,b1 in zip(diff,differences)]
                    checks['window_thresholds'] += 1
                assert max(diff)<=102*M*n and sum(diff)<=6*k*M*n
                worst['mean_W1'] = max(worst['mean_W1'], F(sum(diff),M*n))
                worst['single_W1'] = max(worst['single_W1'], F(max(diff),n))
                checks['windows'] += 1


if __name__ == '__main__':
    allB = {}
    for i, table, child in levels(11):
        B, D, E, l, r = moves(i,table,child)
        allB[i] = B
        indicators(i, B, D, E, l, r)
        windows(i, B)
    print("depth threshold cells band/mass signed_forward signed_reverse first first+second full")
    for row in rows:
        print(*row)
    print("check counts",sorted(checks.items()))
    print("largest ratios and distances",sorted(worst.items()))
