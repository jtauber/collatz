"""Exact path, source and vote checks for joint.md and pairs.md."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from check import barrier, need, safe, label, walk


def moments(beta):
    for sign in (-1, 1):
        steps = [(sign*beta, 1/(1+beta)), (-sign, beta/(1+beta))]
        rho = sign*(beta-1)
        def poly(x, y):
            return x*y*(y-x)*(x+y-rho)
        for x, y in product(range(1,8), repeat=2):
            s = sum(p*q*poly(x+u,y+v) for (u,p),(v,q) in product(steps, repeat=2))
            need(s == poly(x,y), "harmonic polynomial")


def cells(n):
    k, B, Q = barrier(n), 1 << n, 8 << n
    cols = {(a,b): Counter() for a,b in product(range(2),repeat=2)}
    for t in range(3,B,4):
        y, word = walk(t,n)
        if sum(word) == k and safe(word):
            X = (t-B*y*pow(3,-k,8)) % Q
            z, u = walk(X,n)
            need(z%8 == 0 and u == word, "zero lift")
            cols[word[2],word[-1]][X] += 1
    return cols


def convolution(a,b,Q):
    result = Counter()
    for x,p in a.items():
        for y,q in b.items():
            result[(x+y)%Q] += p*q
    return result


def unpaired(n):
    # Independent ordered-pair recursion. Track the sum of the two sources.
    k, Q = barrier(n), 8 << n
    inv = [pow(3,-a,Q) for a in range(k+1)]
    start = -(2*inv[1]+4*inv[2]+4*inv[3]) % Q
    dist = Counter({(2,3,start):1})
    for s in range(3,n-1):
        out = Counter()
        for (u,v,x),count in dist.items():
            for i,j in product(range(2),repeat=2):
                a, b = u+i, v+j
                if barrier(s+1)<=a<b<=k:
                    z = (x-(1<<s)*(i*inv[a]+j*inv[b])) % Q
                    out[a,b,z] += count
        dist = out
    return Counter({(x-(1<<(n-1))*inv[k])%Q:count
                    for (a,b,x),count in dist.items() if (a,b)==(k-1,k)})


def exact(n):
    k, B, Q = barrier(n), 1 << n, 8 << n
    v = cells(n)
    a = convolution(v[0,1],v[1,0],Q)
    b = convolution(v[0,0],v[1,1],Q)
    res = unpaired(n)
    need(a == b+res, "determinant")
    need(all(x%8==2 for x in res), "pair residue")
    print("n", n, "cells 00 01 10 11", *(sum(c.values()) for c in v.values()),
          "ordered pairs", sum(res.values()), "sum bins", len(res))
    # For small dates integrate the two actual vote products over a full period.
    if n > 10:
        return
    for w in (1,3):
        f = [sum(label((3**k*((x+B-1)//B+h))%8)
                 for h in range(w)) for x in range(Q)]
        votes = {ab:[sum(c*f[(x-t)%Q] for t,c in h.items()) for x in range(Q)]
                 for ab,h in v.items()}
        for s in (0,1,B-3,3*B+7):
            left = sum(votes[0,1][i]*votes[1,0][(s-i)%Q] -
                       votes[0,0][i]*votes[1,1][(s-i)%Q] for i in range(Q))
            right = sum(c*sum(f[i]*f[(s-x-i)%Q] for i in range(Q)) for x,c in res.items())
            need(left == right, "vote determinant")


def orders(end):
    # Counts of nonmeeting pairs via the scalar determinant, not by using
    # asymptotics. Display the relative mass times n^2 as an exploratory check.
    rows = [[0,0,1,0],[0,0,0,1]]
    k = barrier(3)
    print("n  pair mass / positive diagonal times n^2")
    for n in range(4,end+1):
        if 3**k<2**n:
            k+=1
        if n>15 and 2**(n+1)<3**k and 3**(k+1)<2**(n+3):
            a,b = rows
            pos,neg = a[k-1]*b[k],a[k]*b[k-1]
            need(pos > neg > 0, "positive determinant")
            if n in [18,67,100,250,500,1000,2000,4000] or n in dates:
                print(n, round(n*n*(pos-neg)/pos, 7))
        rows = [[a+b if j>=k else 0 for j,(a,b) in enumerate(zip([0]+r,r+[0]))]
                for r in rows]


if __name__ == "__main__":
    for beta in (F(1,3), F(389,665), F(7,8)):
        moments(beta)
    for n in (5,10,13,18):
        exact(n)
    dates = set()
    for t in (100,250,500,1000,2000,4000):
        dates.add(next(n for n in range(t,t+12)
                       if 2**(n+1)<3**barrier(n) and 3**(barrier(n)+1)<2**(n+3)))
    orders(max(dates))
    print("PASS")
