"""Exact checks for simultaneous suffixes and the run inequality. Python 3."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

sr = run_path(str(Path(__file__).with_name("shortrange.py")))
tables = sr["tables"]
c = sr["costs"]
n = len(c)-1


def all_suffixes():
    joins = paths = laws = 0
    for i in range(1, n):
        h = n-i
        for b in range(3**i):
            if not b % 3:
                continue
            pre = sr["minimum"](i,b)
            coeffs = Counter()
            for x in range(b, 3**n, 3**i):
                y = sr["remainder"](x,pre)
                for r in range(3):
                    if y % 3:
                        coeffs[y % 3**h, r] += 1
                        for j in range(1,h+1):
                            lhs = c[i+j][x % 3**(i+j)] - c[i][b]
                            assert lhs <= 2*r + c[j][y % 3**j]
                            joins += 1
                        paths += 1
                    y = 4*y+1
            assert len(coeffs) == 2*3**h and set(coeffs.values()) == {1}
            laws += 1
    print("depth, prefix laws, common paths, joins:",n,laws,paths,joins)


def exact_rises():
    # More demanding than the uniform allowance in (3): subtract
    # beta ln((i+1)(j+1)/(i+j+1)) separately at each possible j.
    # This leaves C_{i+j}-C_i-4-d_j on the left.
    depth = 11
    costs = tables["histograms"](depth)
    thresholds = {}
    for j in range(1,depth+1):
        lo,hi = tables["barrier"](j)
        assert int(lo)==int(hi)
        thresholds[j] = int(lo)
    tested = active = hits = 0
    for h in range(1, depth):
        i = depth-h
        def peak(x,i):
            return max(costs[i+j][x%3**(i+j)]-costs[i][x%3**i]-thresholds[j]
                       for j in range(1,h+1))
        law = Counter(peak(y,0) for y in range(3**h) if y%3)
        tails = [sum(v for u,v in law.items() if u>y) for y in range(7)]
        for b in range(3**i):
            if b%3==0:
                continue
            freq = Counter(peak(x,i) for x in range(b,3**depth,3**i))
            for y,rich in enumerate(tails):
                bad = sum(v for u,v in freq.items() if u>y+4)
                assert 2*bad <= 3*rich
                tested += 1
                active += bool(rich and 3*rich<2*3**h)
                hits += bool(bad)
    print("max-tail comparisons, RHS inside (0,1), positive LHS:",tested,active,hits)
    assert hits


def runs():
    # Check the counting behind (5) with exact worst conditional
    # probabilities for a rise, using smaller jumps to exercise k>1.
    # X scaled by 16 and floored using a rational enclosure.
    scaled = [0]
    for j in range(1,n+1):
        lo,hi = tables["barrier"](j)
        assert int(16*lo)<16*lo and int(16*lo)==int(16*hi)
        scaled.append(int(16*hi)+1)
    paths = [[16*c[i][x%3**i]-scaled[i] for i in range(n+1)]
             for x in range(3**n) if x%3]
    assert all(p[0]==0 for p in paths)
    tests = short = chains = 0
    qs = []
    for h in (3,5,7):
        for r in (0,3,7):
            # Restart at the attained value on the first strict rise.
            def steps(p,i):
                num = 0
                anchor = p[i]
                for x in p[i+1:i+h+1]:
                    if x>anchor+r:
                        anchor = x
                        num += 1
                return num
            suffix = [[steps(p,i) for p in paths] for i in range(n)]
            q = F(0)
            for i,ns in enumerate(suffix):
                stride = 2*3**(i-1) if i else 1
                freq = Counter(j%stride for j,num in enumerate(ns) if num)
                q = max(q,F(max(freq.values(),default=0),len(paths)//stride))
            qs.append(q)
            for v in (0,8,16):
                above = [sum(x>v for x in p) for p in paths]
                for k in (1,2,3):
                    # An excursion beginning today with k further rises
                    # in its first h steps. Do not select by future length.
                    beginnings = successes = small = 0
                    for j,p in enumerate(paths):
                        for i in range(1,n):
                            if p[i-1]<=v<p[i]:
                                beginnings += 1
                                if suffix[i][j]>=k:
                                    successes += 1
                                    small += above[j]<h
                    assert successes <= beginnings*q**k
                    assert beginnings <= sum(above)
                    assert sum(a>=h for a in above)*h <= sum(above)
                    tests += 1
                    if k>1:
                        chains += successes
                        short += small
    assert short and max(qs)<1
    print("extreme conditional rise probabilities:",min(qs),max(qs))
    print("run tests, repeated rises, with fewer than h high dates:",tests,chains,short)



def grid():
    # Abstract worst placement of one selected date per complete block.
    # An interval can miss every block it fails to contain completely.
    tests = placements = 0
    for g in range(1,10):
        for omitted in range(13):
            for h in range(max(1,2*omitted+4*g),105):
                for left in range(35):
                    first = max(0,(left-omitted+g-1)//g)
                    stop = (left+h-omitted)//g
                    assert 2*g*max(0,stop-first) >= h
                    placements += 1
    for denominator in range(2,38):
        B = F(1,denominator)
        delta, b = 1-B/2, B/4
        k = int((1+b)/(delta*b))+1
        D = 2
        while k*delta**D >= 1:
            D *= 2
        assert 1-B-delta < -b and 1-k*delta*b < -b
        assert k*delta**D < 1
        tests += 1
    print("grid placements and exponent tests:", placements, tests)


if __name__=="__main__":
    all_suffixes()
    exact_rises()
    runs()
    grid()
