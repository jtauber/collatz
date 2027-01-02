"""Diagnostics for the conditional excursion bounds. Standard library only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil, expm1, isqrt, log, log1p


def best(h, q, a):
    """Optimal list ending at each choice, then take the best."""
    scores = []
    for j, t in enumerate(h):
        gain = 0
        high = t
        for i in range(j-1, -1, -1):
            high = max(high, h[i])
            if j-i >= high:
                gain = max(gain, scores[i]-q*high-a*log1p(j-i))
        scores.append(t+gain)
    return max(scores, default=0)


def brute(h, q, a):
    ans = 0
    for use in product((False, True), repeat=len(h)):
        ids = [i for i, flag in enumerate(use) if flag]
        value = sum(h[i] for i in ids)
        for i,j in zip(ids, ids[1:]):
            high = max(h[i:j+1])
            if j-i < high:
                break
            value -= q*high+a*log1p(j-i)
        else:
            ans = max(ans, value)
    return ans


def lists():
    checks = 0
    for n in range(1,8):
        for h in product((2, 2.5, 4), repeat=n):
            for q in (.5,.75):
                a = .2
                f = best(h,q,a)
                assert abs(brute(h,q,a)-f) < 1e-10
                t = max(h)
                for root, item in enumerate(h):
                    if item != t:
                        continue
                    left = h[:max(0,root-ceil(t)+1)]
                    right = h[root+ceil(t):]
                    x,y = sorted((best(left,q,a),best(right,q,a)), reverse=True)
                    error = a*log1p(n)
                    assert f+1e-10 >= x+(1-q)*t-error+max(0,y-q*t-error)
                    checks += 1
    print("all maximum choices and two-sided joins", checks)


def calibration():
    count = 0
    for b in (.1,.25,.375,.5):
        d = 1
        for k in range(1,5):
            c, old = 1/(4*(k+1)**2), 1/(4*k*k)
            l = d
            m = ceil((8*3**(2*b)*c*l**b/old**2)**(1/(1-b)))
            d = 3*l*m
            for w in (d,10*d,d*d):
                target = c*w**(-b)
                both = old**2*(3*l)**(-b)*w**(-b)
                gate = -expm1(log1p(-target)/m)/both
                assert 0 < gate <= .25000000001*(l/d)**b
                assert abs(expm1(m*log1p(-gate*both))/target+1)<1e-12
                count += 1
    print("numerical calibrations of (T8)-(T9)", count)


# A small exact version for checking all histories. Encode a height X by
# exp(X), an integer here. Each tick also carries all coins just revealed.
def paths(k, w):
    if k==0:
        p = Q(1, 4*(isqrt(w-1)+1))
        yield p, ((2, 's'),), True
        yield 1-p, ((1, 'f'),), False
        return
    l = 6**(k-1)
    gate = Q(1,10)
    idle = (1,'')
    def one():
        yield 1-gate, ((1,'0'),)+(idle,)*(3*l-1), False
        for p,left,yes in paths(k-1,3*l):
            left = ((left[0][0],'1'+left[0][1]),)+left[1:]
            if not yes:
                yield gate*p, left+(idle,)*(2*l), False
                continue
            middle = tuple((left[-1][0]*(1+t),'') for t in range(1,l+1))
            for u,right,win in paths(k-1,w):
                seq = tuple((middle[-1][0]*x,coin) for x,coin in right)
                if not win:
                    seq = seq[:-1]+((1,seq[-1][1]),)
                yield gate*p*u, left+middle+seq, win
    trials = list(one())
    for p,first,win in trials:
        if win:
            yield p, first+((first[-1][0],''),)*(3*l), True
        else:
            for z,second,last in trials:
                yield p*z, first+second, last


def conditional(k,w):
    d = 6**k
    c = sum(Q(1,4*(i+1)**2) for i in range(k+1))
    row = list(paths(k,w))
    assert sum(p for p,_,_ in row)==1
    high = max(seq[-1][0] for _,seq,_ in row)
    for _,seq,win in row:
        assert len(seq)==d and seq[-1][0]==(high if win else 1)
        assert all(1<=x<=high for x,_ in seq)
    tests = 0
    for i in range(d):
        parts = defaultdict(list)
        for p,seq,win in row:
            parts[seq[:i]].append((p,seq,win))
        for past,group in parts.items():
            total = sum(p for p,_,_ in group)
            x = past[-1][0] if i else 1
            if x<high:
                hit = sum(p for p,_,win in group if win)
                assert w*hit**2 <= (c*total)**2
            for j in range(i+1,d+1):
                if not i:
                    pos = sum(p for p,seq,_ in group if seq[j-1][0]>1)
                    assert d*pos**2 <= 1
                mass = sum(p for p,seq,_ in group if seq[j-1][0]>x*(1+j-i))
                assert (j-i)*mass**2 <= total**2
                tests += 1
    print("order, W, paths, conditional tests", k,w,len(row),tests)


if __name__ == '__main__':
    lists()
    calibration()
    for k in range(3):
        conditional(k,6**k)
        conditional(k,9*6**k)
