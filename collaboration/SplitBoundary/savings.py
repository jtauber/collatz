"""Exact checks for the two ways of passing from depth i to depth i+1."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
levels = runpy.run_path(str(here/'lifts.py'))['levels']
test = runpy.run_path(str(here.parent/'SplitConverse/test.py'))
a, b, barrier = (test[n] for n in ('a', 'b', 'barrier'))


def saving(cost, z, k=None):
    v = cost[z]
    assert v < 999
    best, j = 0, 0
    while 2*(j+1) < v and (k is None or j < k):
        j += 1
        z = (4*z+1) % len(cost)
        best = max(best, v-2*j-cost[z])
    return best


def main():
    c = {i:v for i, v, _ in levels(13)}
    sm = {}
    for i, table in c.items():
        sm[i] = {z:saving(table, z) for z in range(len(table)) if z % 3}
    checks = Counter()
    print("depth excess cells J Q one_shift two_shifts four_shifts Q_cap4 clipped drop2 drop3 minmean")
    results = []
    for i in range(1, 12):
        m = 3**i
        n = 3*m
        lo, hi = barrier(i)
        assert int(lo)==int(hi) and lo>int(lo)
        base = 1+int(lo)
        vals = []
        target = []
        for u in range(2, m, 3):
            v = c[i][u]
            t = u*pow(2, -1, m) % m
            assert c[i][t] == v+1
            q0, q1 = sm[i][u], sm[i][t]
            g = [1-q0, 2-q1, 4-q1]
            d = [c[i+1][u+m*j]-v for j in range(3)]
            kids = [(1+3*w)*pow(2, -e, n) % n for e, w in [(1,u),(1,t),(3,t)]]
            assert [c[i+1][x]-v for x in kids] == g
            target.extend(kids)
            checks['parents'] += 1
            for j, x in enumerate(kids):
                for k in (1, 2):
                    if i+1+k > max(c):
                        continue
                    size = 3**k
                    delta = []
                    actual = []
                    diff = []
                    for r in range(size):
                        w = u+r*m
                        y = w if j==0 else w*pow(2,-1,m*size) % (m*size)
                        e = 1 if j!=2 else 3
                        xx = (1+3*y)*pow(2,-e,n*size) % (n*size)
                        assert xx % n == x
                        delta.append(c[i+k][w]-v)
                        actual.append(c[i+1+k][xx]-c[i+1][x])
                        diff.append(sm[i+k][y]-(q0 if j==0 else q1))
                    assert all(p-r==s for p,r,s in zip(delta,actual,diff))
                    assert sum(diff)==sum(delta)-sum(actual)
                    checks['scores_k'+str(k)] += 1
                    if k==1:
                        h = sum(p>1 and s==p-1 for p,s in zip(delta,diff))
                        l = sum(p==1 and s<0 for p,s in zip(delta,diff))
                        assert actual.count(1)==delta.count(1)+h-l
                        assert l==0 or (q0 if j==0 else q1)>0
                        checks['new_marks'] += h
                        checks['lost_marks'] += l
                        if (q0 if j==0 else q1)==0:
                            checks['gained_at_zero'] += h
                            if h:
                                # Verify the tie on the parent using first letters.
                                active = [e for e in range(1,c[i+1][x]-i+1,2)
                                          if e+c[i][((x<<e)-1)//3 % m]==c[i+1][x]]
                                assert len(active)>=2
                                checks['tie_branches'] += 1
            partial = [saving(c[i],u,k)+2*saving(c[i],t,k) for k in (1,2,4)]
            first = max(0, v-c[i][(2*u+1)%m]-1)
            assert partial[0] == 2*first
            assert partial[1] == (2*first+max(0, v-c[i][(32*u+10)%m]-5))
            vals.append((v, d, g, q0, q1, partial))
        assert sorted(target)==list(range(2, n, 3))
        for s in range(i, max(v for v,*_ in vals)+1):
            high = [r for r in vals if r[0]>=s]
            def clipped(v, d, g, q0, q1, partial):
                return min(q0,v-s+1)+min(q1,v-s+2)+min(q1,v-s+4)
            L = sum(7-sum(d)-clipped(v,d,g,q0,q1,p) for v,d,g,q0,q1,p in high)
            R = sum(sum(max(0,v-s+x) for x in d)-sum(max(0,v-s+x) for x in g)
                    for v,d,g,*_ in vals if s-3<=v<s)
            assert L == R
            positive = sum(v>s for v,*_ in vals)
            F0 = [max(0,v-s) for v in c[i]]
            for slope, offset, bound in ((2,1,7),(1,3,18)):
                loss = sum(abs(F0[u]-F0[(slope*u+offset)%m]) for u in range(2,m,3))
                assert loss <= bound*positive
                checks['oscillation'] += 1
            checks['thresholds'] += 1
            if s-base < 1:
                continue
            h = len(high)
            row = [sum(6-sum(d) for _,d,*_ in high),
                   sum(q+2*r for _,_,_,q,r,_ in high),
                   *(sum(p[k] for *_,p in high) for k in range(3)),
                   sum(min(q,4)+2*min(r,4) for _,_,_,q,r,_ in high),
                   sum(clipped(*args) for args in high),
                   *(sum(min(p[0],2*k) for *_,p in high) for k in (2,3)),
                   sum(d.count(1) for _,d,*_ in high)]
            print(i, s-base, h, *(str(F(x,h)) for x in row))
            results.append([s-base]+[F(x,h) for x in row])
    for excess in (1,2,3):
        rows = [r for r in results if r[0]>=excess]
        wins = []
        for j in range(1,10):
            target = 6 if j==1 else 7
            assert all(x[j]>target-3*a or x[j]<target-3*b for x in rows)
            wins.append(sum(x[j]>target-3*a for x in rows))
        print("above threshold at excess >=",excess,"out of",len(rows),wins)
    assert min(r[8]/2 for r in results)==F(41,21)
    assert all(r[8]>7-3*a+F(1,5) for r in results)
    assert all(r[8]==4 for r in results if r[0]>=2)
    print(sorted(checks.items()))
    print("first displacement, bounded at 2, all depth-11 tails")
    i = 11
    m = 3**i
    for s in range(i,max(c[i][2::3])+1):
        gap = Counter(min(2, max(0,v-c[i][(2*u+1) % m]-1))
                      for u,v in enumerate(c[i]) if u%3==2 and v>=s)
        print(s, *(gap[k] for k in range(3)), F(gap[1]+2*gap[2],sum(gap.values())))


if __name__ == '__main__':
    main()
