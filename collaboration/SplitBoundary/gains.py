"""One-letter competitors and two-trit marks. All population counts are integers."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import runpy

here = Path(__file__).parent
levels = runpy.run_path(str(here/'lifts.py'))['levels']
test = runpy.run_path(str(here.parent/'SplitConverse/test.py'))
a,b,barrier = (test[n] for n in ('a','b','barrier'))


def move(bits,shift,d=0):
    return sum(1 << (((j+shift)*pow(2,-d,9))%9) for j in range(9) if bits>>j&1)


translate = [[[move(v,i,d) for v in range(512)] for i in range(9)] for d in (0,1,2)]
count = int.bit_count
power = [pow(2,e,9) for e in range(100)]


def score(A,B,C=0):
    M = translate[0]
    U = A|M[3][A]|M[5][A]|B
    V = U|M[2][A]|M[6][B]|M[7][B]|C
    return count(A)+count(U)+count(V)


def table():
    print('A, basic score, single extra gains at 0..8, least scores by number of extras')
    for j in range(5):
        A = 1 | (1 << j)
        base = score(A,A)
        choices = [B for B in range(512) if B&A==A]
        mins = [min(score(A,B) for B in choices if count(B^A)==h)
                for h in range(10-count(A))]
        print(j,base,[score(A,A|1<<z)-base for z in range(9)],mins)
    tests = 0
    for A in range(1,512):
        for B in range(512):
            if A&B!=A:
                continue
            assert score(A,A)<=score(A,B)
            tests += 1
    print('nested nonempty pairs',tests)


def run(nmax):
    costs = [[0]]
    for i,old,new in levels(nmax+2):
        if i==1:
            costs.append(old)
        costs.append(new)
    previous = {0:(1<<8,0,0)}
    total = checks = lexchecks = tails = 0
    sizes = [None]
    minima = [None]
    print('i z parents basic inherited plus_one exact parents_improved improved_small total_gain max_gain')
    for i in range(1,nmax+1):
        m = 3**i
        cur = {}
        lo,hi = barrier(i)
        assert int(lo)==int(hi) and int(lo)<lo
        rows = []
        for y,c in enumerate(costs[i]):
            if c==999:
                continue
            A=B=C=inherited=0
            for e in range(3-y%3,c+4-i,2):
                l,z = divmod(((y << e)-1)//3,m//3)
                cc = costs[i-1][z]
                d = e+cc-c
                if d>2:
                    continue
                assert d>=0
                trans = translate[d][-power[cc]*l%9]
                u,v,w = previous[z]
                if d==0:
                    A |= trans[u]
                    inherited |= trans[v]
                    C |= trans[w]
                if d==1:
                    B |= trans[u]
                    C |= trans[v]
                if d==2:
                    C |= trans[u]
            B |= inherited
            cur[y] = A,B,C
            assert A
            if y in (m-1,(m-1)//2):
                continue
            assert B&A==A
            basic = score(A,A)
            legacy = score(A,inherited|A)
            plus = score(A,B)
            exact = score(A,B,C)
            assert basic<=legacy<=plus<=exact
            assert exact == 45-sum(costs[i+2][y+t*m]-c for t in range(9))
            total += 1
            if c>int(lo)+2:
                rows.append((c,basic,legacy,plus,exact,count(A)))
        sizes.append({x:sum(map(count,W)) for x,W in cur.items()})
        # Lexicographically first minimizing exponent.
        winner = {}
        for x in cur:
            e = 3-x%3
            while e+costs[i-1][(((x<<e)-1)//3)%(m//3)]!=costs[i][x]:
                e += 2
                assert e<=costs[i][x]
            winner[x] = e
        minima.append(winner)
        if i>1:
            # Compare the first failed extension determined by the two directions
            # around T with direct computation of all first letters up to 10.
            for z,(u,v,w) in previous.items():
                cc = costs[i-1][z]
                def threat(j,lex=False):
                    X = z
                    if j>=0:
                        for _ in range(j):
                            X = 4*X+1
                    else:
                        X = ((z-(4**(-j)-1)//3)*pow(4,j,3*m))%(3*m)
                    q,h = divmod(X,m//3)
                    hh = costs[i-1][h]
                    delta = 2*j+hh-cc
                    if delta<0 or (lex and j<0 and delta==0):
                        return True
                    if delta>2:
                        return False
                    W = previous[h]
                    return any(translate[delta][-power[hh]*q%9][W[k]]
                               & ~(u,v,w)[k+delta] for k in range(3-delta))
                fails = any(threat(j) for j in range(1,(cc-i+3)//2+1))
                lexfails = fails
                for e in range(1,11):
                    if e in (3,5,7,9):
                        fails = fails or threat(-(e//2))
                        lexfails = lexfails or threat(-(e//2),True)
                    # Compute the target independently by forward composition.
                    target = (3*z+1)*pow(2,-e,9*m)%(9*m)
                    h = target%m
                    good = costs[i][h]==e+cc and sum(map(count,cur[h]))==sum(map(count,(u,v,w)))
                    assert good!=fails,(i,z,e,cc,h)
                    assert (good and winner[h]==e)!=lexfails
                    checks += 1
        previous = cur
        for excess in range(2,7):
            tail = [row for row in rows if row[0]>int(lo)+excess]
            if not tail:
                break
            gain = [r[3]-r[2] for r in tail]
            means = [F(sum(r[k] for r in tail),len(tail)) for k in range(1,5)]
            assert all(x>45-18*a or x<45-18*b for x in means)
            print(i,excess,len(tail),*means,sum(x>0 for x in gain),
                  sum(x>0 and r[-1]<3 for r,x in zip(tail,gain)),sum(gain),max(gain))
    print('two-trit scores checked',total,'extensions in both conventions',checks)
    print('block length, total, suffix depth, all allowed, population')
    # Count distinct eligible prefixes by peeling actual lexicographic winners.
    from math import comb
    for k,h in ((1,4),(1,6),(2,8),(3,12)):
        choices = comb(h-1,k-1)
        for i in range(1,nmax+1-k):
            hits = Counter()
            for y in minima[i+k]:
                z,S = y,0
                for j in range(i+k,i,-1):
                    e = minima[j][z]
                    S += e
                    z = (((z << e)-1)//3) % 3**(j-1)
                if S==h and sizes[i+k][y]==sizes[i][z]:
                    hits[z] += 1
                    assert costs[i+k][y]==costs[i][z]+h
                    lexchecks += 1
            assert max(hits.values(),default=0)<=choices
            chosen = [z for z,v in hits.items() if v==choices]
            for s in set(costs[i])-{999}:
                num = sum(costs[i][z]>=s for z in chosen)
                den = sum(s<=v<999 for v in costs[i])
                assert num*choices <= (3**k)*den
                tails += 1
            if i+k==nmax:
                print(k,h,i,len(chosen),len(minima[i]))
    print('admissible blocks counted',lexchecks,'cost tails checked',tails)


if __name__=='__main__':
    table()
    run(10)
