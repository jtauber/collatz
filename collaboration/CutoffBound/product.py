"""Upper certificate for the sum of odd reciprocal charges in bound.md.

Integer transition counts, exact ceiling on an octave grid, analytic bound
beyond the last enumerated step. No random sampling or floating-point gate.
"""
from fractions import Fraction as F


def ceil_ratio(a,b):
    return (a+b-1)//b


def rounded_index(a,b,d):
    """For a/b > 1 return least i with 2**(i//d)*(d+i%d)/d >= a/b."""
    assert a > b > 0
    j = a.bit_length()-b.bit_length()
    if a < b << j:
        j -= 1
    i = j*d+ceil_ratio(d*(a-(b<<j)),b<<j)
    def above(k):
        return ((d+k%d)*b << (k//d)) >= a*d
    assert above(i) and not above(i-1)
    return i


def certificate(J=38,K=7,d=512,L=330,pieces=4096,offset=4):
    H=1<<J
    # True walk's cubic-root moment decays after its first survival.
    # (1+q^(1/3))/(2*2^(1/3)) < 499/500 with q=(3+1/H)*(1+1/K).
    q=F((3*H+1)*(K+1),H*K)
    assert q < F(1509,1000)**3
    assert F(1259,1000)**3 < 2
    assert F(2509,2518) < F(499,500)
    # Grid units are in multiples of the threshold K.
    def odd(a,b):
        u=(K*a+b)*(3*H+1)
        v=2*K*b*H
        return rounded_index(u,v,d) if u>v else 0
    # Keys i=1,..., weights counting starting bins and words.
    weights=[0]*(d+1)
    for k in range(1,pieces+1):
        i=odd(k,pieces)
        assert i<=d
        if i: weights[i]+=1
    # The other first bit never survives. A live state at rank i has
    # an odd successor at rank <= i+d, and an even one at i-d if positive.
    trans=[0]
    partial=0
    for h in range(1,L+1):
        if h>=J-offset:
            partial+=sum(weights) << (L-h)
        if h==L:
            break
        for i in range(len(trans),len(weights)):
            v=odd((d+i%d) << (i//d),d)
            assert i < v <= i+d
            trans.append(v)
        nxt=[0]*(len(weights)+d)
        for i,c in enumerate(weights):
            if c:
                nxt[trans[i]]+=c
                if i>d: nxt[i-d]+=c
        weights=nxt
    # Round up the height to a power of 2 before taking its cubic root.
    moment=sum(c << ceil_ratio(ceil_ratio(i,d),3) for i,c in enumerate(weights))
    scale=F(K,pieces << L)
    tail=500*scale*moment
    partial*=scale
    A=1<<offset
    shell=max(sum(F(1,j) for j in range(A,2*A) if j%3!=s) for s in range(3))
    # One initial nonunit, and terminal points whose horizons were truncated.
    end=F((K+1)*(J-offset+3),H)
    bound=(shell*(partial+tail)+end)/3
    return shell,partial,tail,end,bound


def upper(x):
    return ceil_ratio(10**12*x.numerator,x.denominator)


if __name__=='__main__':
    vals=certificate()
    assert vals[-1]<F(147,1000)
    assert 2*F(1,13) > F(147,1000)  # log(7/6) > 2/13.
    print('Upper bounds in units of 10^-12')
    for key,v in zip(('shell','partial','tail','ends','log product'),vals):
        print(key,upper(v))
