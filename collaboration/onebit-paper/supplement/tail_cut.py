"""Recompute the hidden all-zero column alone. Exact rational duals and integer attacks."""
from bisect import bisect_left
from functools import lru_cache
from itertools import combinations_with_replacement
from math import isqrt
from tail_lp import bins, certify, score, weights


def need(v):
    if not v:
        raise ArithmeticError("tail check failed")


@lru_cache(None)
def P(m,a):
    if not 0<=a<=m or 3**a < 2**m: return 0
    if not m: return 1
    return P(m-1,a-1)+P(m-1,a)


@lru_cache(None)
def hidden(n,k,h,L):
    B=1<<n
    Q=8*B
    m=n-L
    N=P(m,k)
    if not N: return (0,)*8
    inv=[pow(3,-a,Q) for a in range(k+1)]
    def left(i,a,X):
        if not P(i,a): return
        if not i:
            yield X%Q
            return
        yield from left(i-1,a,X)
        yield from left(i-1,a-1,X-(inv[a]<<(i-1)))
    def right(i,a,X):
        if a>k or i-a>m-k or not P(i,a): return
        if i==m:
            yield X%Q
            return
        yield from right(i+1,a,X)
        if a<k:
            yield from right(i+1,a+1,X-(inv[a+1]<<i))
    if N==1:
        X,=left(m,k,-h)
        return tuple(int(i==X//B) for i in range(8))
    # Cut at the first edge across sqrt(N) in the forward path count.
    cut=isqrt(N)
    H=[0]*8
    for i in range(m):
        for a in range(max(0,k-m+i),min(k,i)+1):
            if not 0<P(i,a)<=cut: continue
            for b in (0,1):
                if a+b>k or P(i+1,a+b)<=cut: continue
                A=sorted(left(i,a,-h))
                C=sorted(right(i+1,a+b,-(b*inv[a+b]<<i)))
                need(len(A)==P(i,a) and len(C)<=cut)
                if len(A)>len(C): A,C=C,A
                if not A: continue
                CC=C+[c+Q for c in C]
                for x in A:
                    lo=bisect_left(CC,Q-x)
                    for j in range(8):
                        hi=bisect_left(CC,Q-x+(j+1)*B,lo)
                        H[j]+=hi-lo
                        lo=hi
    need(sum(H)==N)
    return tuple(H)


def integer_attack(y,N,A,B,F):
    # Uniform padding is invisible. Try roundings of the small remainder.
    z=[int(a) for a in y]
    if sum(z)>N: return
    q,r=divmod(N-sum(z),8)
    for lesser in range(min(q,1)+1):
        for extra in combinations_with_replacement(range(8),r+8*lesser):
            G=[v+q-lesser for v in z]
            for j in extra: G[j]+=1
            if all((a+c)*b>=0 for a,c,b in zip(A,score(G,F),B)):
                need(sum(G)==N and min(G)>=0)
                return G


def run(n,k,h,H0,H1,w):
    F=weights(k,w)
    B=score(H1,F)
    # Begin with the empty column, then enlarge until the adversary wins.
    win=None
    for L in range(n-k+1,0,-1):
        H=hidden(n,k,h,L)
        K=[a-b for a,b in zip(H0,H)]
        N=sum(H)
        need(min(K)>=0)
        opt,t,U,y=certify(K,H1,k,w)
        A=score(K,F)
        gap=-sum(a*b for a,b in zip(t,A))-N*max(U)
        if gap>0:
            need(all(a==0 or a*b>0 for a,b in zip(t,B)))
            win=L,N,t,gap,H
            continue
        G=integer_attack(y,N,A,B,F)
        if G is None:
            print("unresolved",n,h,w,L,N,opt,flush=True)
            return
        if win:
            l,r,t,gap,erase=win
            need(l==L+1)
            print("cut",n,h,w,l,r,"t",*t,"gap",gap,"hidden",*erase)
        else:
            print("no genuine grid win",n,h,w)
        print("attack",n,h,w,L,N,"fill",*G,"hidden",*H,flush=True)
        return
    raise ArithmeticError("allowing the entire cell to change must permit agreement")


if __name__=="__main__":
    for n,k,h,H0,H1 in bins():
        for w in (1,3):
            run(n,k,h,H0,H1,w)
