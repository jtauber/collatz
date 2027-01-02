"""Exact projection inequalities and optimal choices on low-trit records."""
from collections import Counter, defaultdict
from itertools import product, accumulate
from pathlib import Path
from runpy import run_path
import struct

if not __debug__:
    raise RuntimeError("Enable assertions")

word = run_path(str(Path(__file__).with_name("binary.py")))
tables, image = word["tables"], word["image"]
N = 9
costs = tables["histograms"](N)


def conv(a,b):
    # Polynomial multiplication in base 65536, folded modulo x^M-1.
    M = len(a)
    assert len(b)==M and min(a)>=0 and min(b)>=0
    assert min(max(a)*sum(b),max(b)*sum(a))<65536
    mask = (1 << (16*M))-1
    def encode(v):
        return int.from_bytes(struct.pack("<%dH"%M,*v),"little")
    x = encode(a)*encode(b)
    v = (x & mask)+(x >> (16*M))
    c = struct.unpack("<%dH"%M,v.to_bytes(2*M,"little"))
    assert sum(c)==sum(a)*sum(b)
    return c


def record(f,threshold):
    # Smallest multiplier lambda=e^t, rounded UP to a multiple of 1/1000.
    num = [sum(x>=z for x in f) for z in range(threshold,min(f)-1,-1)]
    def test(r):
        return all(num[0]*r**i>=x*1000**i for i,x in enumerate(num))
    a,b = 999,1000
    while not test(b):
        b *= 2
    while a+1<b:
        mid = (a+b)//2
        if test(mid):
            b = mid
        else:
            a = mid
    assert test(b) and not test(b-1)
    return b


def fold(v):
    H = len(v)//3
    return [v[i]+v[i+H]+v[i+2*H] for i in range(H)]


class Measure:
    def __init__(self,m):
        self.pair = [defaultdict(int) for _ in range(m)]
        self.dest = [0]*(3**m)
        self.numerator = 0

    def add(self,d,a,shifts,H):
        out = conv(a,shifts)
        for i,k in enumerate(out):
            self.dest[i] += k
        self.numerator += sum(x*y for x,y in zip(out,H))
        for layer in self.pair[::-1]:
            j = d%len(a)
            for i,k in enumerate(a):
                if k:
                    layer[i,j] += k
            a = fold(a)

    def verify(self,fair,E):
        W = len(fair)
        total = W*sum(E)
        assert sum(self.dest)==W*total
        a = self.dest
        for h,layer in reversed(list(enumerate(self.pair,1))):
            M = 3**h
            Y = Counter(y%M for y in fair)
            assert len(Y)==2**h and max(Y.values())*len(Y)==W
            assert sum(layer.values())==total
            c = fold(a)
            lhs = M*sum(x*x for x in a)-(M//3)*sum(x*x for x in c)
            rhs = M*M*sum(x*x for x in layer.values())*sum(x*x for x in Y.values())
            assert 0<=lhs<=rhs
            prefix = max(sum(E[u::M]) for u in range(M))
            assert max(layer.values()) <= 3**(h//4)*prefix*(W//len(Y))
            a = c
        assert self.numerator==sum(v for v,ok in zip(self.dest,E) if ok)


def experiment(n):
    m,M = n-1,3**(n-1)
    f = [costs[n][3*u-1] for u in range(M)]
    centre = tables["thresholds"](n)[0]
    rate,s = min((record(f,z),z) for z in range(centre,max(f)+1))
    E = [int(x>=s) for x in f]
    fair = [image(tuple(accumulate(w)),M) for w in product((1,2),repeat=m)]
    W = len(fair)
    assert len(set(fair))==W
    editable = [3**i for i in range(3,m,4)]
    blocks = defaultdict(list)
    for u in range(M):
        blocks[u-sum((u//j)%3*j for j in editable)].append(u)
    groups = [(cells,sum(E[w] for w in cells)) for cells in blocks.values()]
    groups = [(cells,k) for cells,k in groups if k]
    lower,upper = Measure(m),Measure(m)
    base = 0
    for d in fair:
        shifts = [0]*M
        for y in fair:
            shifts[(d*y)%M] += 1
        hits = conv(E,[shifts[0]]+shifts[:0:-1])
        if n<=6:
            assert all(hits[u]==sum(E[(u+d*y)%M] for y in fair) for u in range(M))
        small,big = [0]*M,[0]*M
        for cells,k in groups:
            small[min(cells,key=hits.__getitem__)] += k
            big[max(cells,key=hits.__getitem__)] += k
        lower.add(d,small,shifts,E)
        upper.add(d,big,shifts,E)
        base += sum(x*y for x,y in zip(E,hits))
    lower.verify(fair,E)
    upper.verify(fair,E)
    assert lower.numerator<=base<=upper.numerator
    print(n,s-centre,rate,sum(E),M,W*W*sum(E),lower.numerator,base,upper.numerator,flush=True)


def obstruction():
    for m in range(4,101):
        a,b,c = m-1,m//2-1,(m+1)//2-1
        assert all(2*h-sum(min(j,h) for j in (a,b,c))<=3 for h in range(1,m+1))
        assert 3**a-1+(3**b-1)*(3**c-1)<2*3**(m-1)
    assert 3*219**12<242**12 and 3**5<4**4 and 27<32


if __name__=="__main__":
    obstruction()
    print("depth offset 1000lambda high cells denom min unedited max")
    for n in range(5,N+1):
        experiment(n)
