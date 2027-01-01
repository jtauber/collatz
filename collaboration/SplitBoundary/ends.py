"""Finite offset sets, extension costs, and the one-digit inequality in ends.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
converse = runpy.run_path(str(root/'SplitConverse/test.py'))
levels = runpy.run_path(str(root/'SplitBoundary/lifts.py'))['levels']
a, b, bounds, barrier = (converse[key] for key in ('a','b','log_bounds','barrier'))


def digit():
    l3,h3 = bounds(F(3))
    l13,h13 = bounds(F(13))
    assert F('.69292') < l13/h3-b < h13/l3-a < F('.69293')
    tested = tight = 0
    for v in product(range(13),repeat=3):
        if not sum(v):
            continue
        # h_i=max_j q_j 3^(-((i+j) mod 3)), denominator omitted.
        H = [max(v[j]*3**(2-((i+j)%3)) for j in range(3)) for i in range(3)]
        assert all(3*H[i] >= H[i-1] for i in range(3))
        assert sum(H) >= 9*sum(v)
        assert 13**3*prod(H) >= (3*sum(H))**3
        tested += 1
        tight += 13**3*prod(H) == (27*sum(v))**3
    assert tight > 0
    print('digit inequality: triples, equality cases',tested,tight)


def offsets(i, y, h, costs, modulus, previous):
    # Terminal remainders for the representative y at every cost c,...,c+h.
    c = costs[i][y]
    sets = [set() for _ in range(h+1)]
    for e in range(3-y%3,c+h-i+2,2):
        t,z = divmod(((y << e)-1)//3,3**(i-1))
        old = costs[i-1][z]
        delta = e+old-c
        assert delta >= 0
        for d in range(h+1-delta):
            sets[d+delta].update((v+(t << (old+d))) % modulus
                                 for v in previous[z][d])
    assert sets[0]
    return sets


def direct(i, y, h, costs, modulus):
    # Independent recursive expansion without using any shorter minimum.
    c = costs[i][y]
    out = [set() for _ in range(h+1)]
    def walk(l,z,u):
        if l == 0:
            assert u >= c
            out[u-c].add(z%modulus)
            return
        if z%3:
            for e in range(3-z%3,c+h-u-l+2,2):
                walk(l-1,((z << e)-1)//3,u+e)
    walk(i,y,0)
    return out


def marks(sets):
    return [{((-1-v)*pow(2,-d,9))%9 for v in V} for d,V in enumerate(sets)]


def first_letters(i, y, costs, previous, target):
    """Check (13) with the marks at all three costs, modulo nine."""
    c = costs[i][y]
    out = [set(),set(),set()]
    for e in range(3-y%3,c+4-i,2):
        l,z = divmod(((y << e)-1)//3,3**(i-1))
        v = costs[i-1][z]
        delta = e+v-c
        if delta>2:
            continue
        assert delta>=0
        for d in range(delta,3):
            out[d].update(((u-(l << v))*pow(2,-delta,9))%9
                          for u in previous[z][d-delta])
    assert out==target


def score(sets, costs, y, i, actual):
    m = 9
    A,B,C = marks(sets)
    assert A<=B and {(u+5)%m for u in A}<=C
    def add(T,D):
        return {(t+d)%m for t in T for d in D}
    U = add(A,(0,3,5)) | B
    V = add(A,(0,2,3,5)) | add(B,(0,6,7)) | C
    v0 = add(A,(0,2,3,5,6,7))
    simple = len(A)+len(add(A,(0,3,5)))+len(v0)
    P = (5,4,3,5,3,4,4,5,2)
    assert simple==45-sum(min(P[(u-v-1)%9] for v in A) for u in range(9))
    first = len(A)+len(U)+len(v0 | add(B,(0,6,7)))
    c = costs[i][y]
    exact = len(A)+len(U)+len(V)
    assert all(inc==5-sum((t*pow(2,c,m))%m in T for T in (A,U,V))
               for t,inc in enumerate(actual))
    assert 45-sum(actual)==exact and simple<=first<=exact
    return (c,len(A),simple,first,exact)


def two_trits():
    from itertools import combinations
    P = (5,4,3,5,3,4,4,5,2)
    for m in range(1,10):
        vals = [45-sum(min(P[(i+x)%9] for x in t) for i in range(9))
                for t in combinations(range(9),m)]
        print('size and guaranteed score range',m,min(vals),max(vals))


def check():
    H, K, N = 2, 4, 11
    costs = [[0]]
    for i,old,new in levels(N):
        if i==1:
            costs.append(old)
        costs.append(new)
    previous = {0:[{0},set(),set()]}
    parents = direct_checks = lifts = 0
    scores = []
    extra = []
    paired = mark_checks = 0
    print('i k excess parents mean_size max_size mean_cost_0 mean_cost_1 mean_cost_2 actual')
    for i in range(1,N):
        lo,hi = barrier(i)
        assert int(lo)==int(hi) and int(lo)<lo
        cur = {}
        for y,c in enumerate(costs[i]):
            if c==999:
                continue
            cur[y] = offsets(i,y,H,costs,3**K,previous)
            parents += 1
            if i<=6:
                assert cur[y]==direct(i,y,H,costs,3**K)
                direct_checks += 1
        newmarks = {y:marks(V) for y,V in cur.items()}
        if i>1:
            for y,V in newmarks.items():
                first_letters(i,y,costs,oldmarks,V)
                mark_checks += 1
        oldmarks = newmarks
        previous = cur
        for k in range(1,min(K,N-i)+1):
            m = 3**k
            pay = [costs[k][s] if s%3 else 2+costs[k][(4*s+1)%m]
                   for s in range(m)]
            rows = []
            pairs = []
            for y,sets in cur.items():
                c = costs[i][y]
                offsets0 = {v%m for v in sets[0]}
                total = []
                fees = [1000]*m
                for d,V in enumerate(sets):
                    step = pow(2,c+d,m)
                    for v in {v%m for v in V}:
                        for t in range(m):
                            fees[t] = min(fees[t],d+pay[(v+step*t)%m])
                    total.append(sum(fees))
                actual = [costs[i+k][y+3**i*t]-c for t in range(m)]
                if k==2 and y not in (3**i-1,(3**i-1)//2):
                    pairs.append(score(sets,costs,y,i,actual))
                    paired += 1
                assert all(x<=f for x,f in zip(actual,fees))
                assert (k!=1 or actual.count(1)==len(offsets0))
                # Test the expectation bound with 3 as the exponential base.
                assert 3**total[0]*len(offsets0)**m <= (9*13**k)**m
                lifts += m
                rows.append((c,len(offsets0),*total,sum(actual)))
            for z in (2,3,4):
                sel = [row for row in rows if row[0]>=int(lo)+1+z]
                if not sel:
                    continue
                count = len(sel)
                q = [row[1] for row in sel]
                tot = [F(sum(row[j] for row in sel),m*count) for j in range(2,6)]
                assert all(v<k*a or v>k*b for v in tot)
                print(i,k,z,count,F(sum(q),count),max(q),*tot)
                scores.append((z,[v<k*a for v in tot]))
                if k==2:
                    chosen = [r for r in pairs if r[0]>=int(lo)+1+z]
                    assert len(chosen)==count
                    extra.append((i,z,count,*[F(sum(r[j] for r in chosen),count)
                                               for j in (2,3,4)]))
    print('parents, direct comparisons, individual lifts',parents,direct_checks,lifts)
    for lower in (2,3):
        rows = [r for z,r in scores if z>=lower]
        print('excess >=',lower,'tests',len(rows),'below ak',*map(sum,zip(*rows)))
    print('first-letter checks',mark_checks)
    print('nonexceptional two-trit parents',paired)
    print('depth excess parents minimum_only with_first exact')
    for line in extra:
        print(*line)


def ordered():
    from collections import Counter, defaultdict
    hist = defaultdict(Counter)
    for row in (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
        n,u,count,*_ = map(int,row.split())
        if count:
            hist[n][u] = count
    assert all(sum(hist[i].values())==2*3**(i-1) for i in range(1,17))
    print('ordering starting at excess >=4: k tests below ak max_per_trit parent cutoff')
    for k in range(1,5):
        cases = []
        for i in range(1,17-k):
            lo,hi = barrier(i)
            assert int(lo)==int(hi) and int(lo)<lo
            for cut in range(5+int(lo),1+max(hist[i])):
                need = size = sum(t for v,t in hist[i].items() if v>=cut)*3**k
                change = -sum(v*t for v,t in hist[i].items() if v>=cut)*3**k
                for v in sorted(hist[i+k],reverse=True):
                    take = min(need,hist[i+k][v])
                    need -= take
                    change += v*take
                assert not need
                gain = F(change,k*size)
                assert gain<a or gain>b
                cases.append((gain,i,cut))
        print(k,len(cases),sum(v<a for v,i,s in cases),*max(cases))
        if k==2:
            assert max(cases)==(F(1642,1005),12,28)


if __name__ == '__main__':
    digit()
    check()
    ordered()
    two_trits()
