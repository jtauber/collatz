"""Finite comparison after Claude's review. One independent census by first entry."""
from collections import Counter
from math import erfc, exp, log, log2, sqrt
from check import step, band

alpha = log2(3)
c = 2/(2-alpha)
s = alpha*sqrt(2/(2-alpha)**3)
phi = lambda z: erfc(-z/sqrt(2))/2


def model(t,h):
    r = 2*h/(alpha*sqrt(t))
    x = t/(c*h)
    return phi(r*(x-1))+exp(2*r*r*x)*phi(-r*(x+1))


def count(m):
    n = 2**m
    starts = range(4*n//5+1,n+1)
    first = Counter()
    for x in starts:
        y,t = x,0
        while y!=2:
            y,t = step(y),t+1
            assert t<1000
        first[t] += 1
    dates = {5*m,10*m,round(c*m)}
    hist = Counter(starts)
    a = b = 0
    peak = 0
    rows = []
    for t in range(max(max(first),10*m)+1):
        a,b = b,a+first[t]
        assert a==hist[1] and b==hist[2]
        peak = max(peak,abs(b-a))
        after = Counter()
        for x,v in hist.items():
            after[step(x)] += v
        both = hist & after
        distance = len(starts)-sum(both.values())
        offcycle = len(starts)-a-b
        extra = max(a-b,0)+max(b-a-hist[4],0)
        overlap = sum(v for y,v in both.items() if y>2)
        assert distance==offcycle+extra-overlap
        if t in dates:
            contrast = sum(hist[y]-after[y] for y in hist.keys()|after.keys() if band(n,t,y))
            assert abs(contrast)<=distance
            rows.append((t,offcycle,extra,overlap,distance,contrast))
        hist = after
    print('m',m,'sample',len(starts),'peak absolute difference',peak)
    print('t offcycle extra overlap unmatched contrast on_cycle Gaussian IG')
    for t,o,x,l,d,b in rows:
        print(t,o,x,l,d,b,*(f'{z:.6f}' for z in
            (1-o/len(starts),phi((t-c*m)/(s*sqrt(m))),model(t,m+(4*log(5/4)-1)/log(2)))))


if __name__=='__main__':
    print('Gaussian survival at 5m and 10m')
    for m in (20,100,1000,10000):
        print(m,*(f'{phi((c-v)*sqrt(m)/s):.8g}' for v in (5,10)))
    print('first-order median shift for IG only',f'{s*s/(2*c):.6f}')
    for m in (12,16,18):
        count(m)
