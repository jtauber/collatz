"""Independent check via the affine recursion on x+1, joining at a middle zero."""
from bisect import bisect_left
from functools import lru_cache
from pathlib import Path

here = Path(__file__).parent


def check(ok):
    if not ok:
        raise ArithmeticError("erasure certificate")


@lru_cache(None)
def bins(n, k, shift, L):
    # For y=x+1 each odd step gives 3y/2, each even step gives (y+1)/2.
    # At m=n-L we require T^m(x)=0 mod 8*2^L. Only zero positions enter.
    B, Q, m = 1 << n, 8 << n, n-L
    count = m-k
    H = [0]*8
    if count < 0:
        return H
    origin = ((1 << m)*pow(3, -k, Q)-1-shift) % Q
    if not count:
        H[origin//B] += 1
        return H
    # Position i of the jth zero has i+1-j ones before it. Testing the
    # barrier at every zero suffices, since odd steps increase the height.
    terms = {j: [(i, (-pow(3, -(i+1-j), Q) << i) % Q)
                 for i in range(j-1, k+j) if 3**(i+1-j) > 2**(i+1)]
             for j in range(1, count+1)}

    def side(j, stop, lo, hi, total):
        if j == stop:
            yield total % Q
            return
        for i, t in terms[j]:
            if lo <= i <= hi-(stop-j):
                yield from side(j+1, stop, i+1, hi, total+t)

    pivot = (count+1)//2
    for p, d in terms[pivot]:
        left = list(side(1, pivot, 0, p, origin+d))
        right = list(side(pivot+1, count+1, p+1, m, 0))
        if len(left) > len(right):
            left, right = right, left
        right.sort()
        for x in left:
            edges = [bisect_left(right, (j*B-x) % Q) for j in range(8)]
            # The interval containing x can wrap even if its ranks coincide.
            for j in range(8):
                H[j] += edges[(j+1)%8]-edges[j]
            H[(x-1)%Q//B] += len(right)
    return H


def label(y):
    weight = 0
    for i in range(3):
        weight += y%2
        y = (3*y+1)//2 if y%2 else y//2
    return 1 if weight < 2 else -1


def main():
    data = {}
    for line in (here/"alternate.txt").read_text().splitlines():
        if line.startswith("bins "):
            n,k,_,r,h,*v = map(int,line.split()[1:])
            data[n,(h << n) >> r] = k,v[:8],v[8:]
    cuts, attacks, misses = {}, {}, set()
    for line in (here/"tail_cut.txt").read_text().splitlines():
        a = line.split()
        if a[0] == "no":
            misses.add(tuple(map(int,a[-3:])))
            continue
        n,h,w,L,M = map(int,a[1:6])
        key = n,h,w
        k,A,C = data[n,h]
        hidden = bins(n,k,h,L)
        check(hidden == list(map(int,a[-8:])) and sum(hidden)==M)
        K = [x-y for x,y in zip(A,hidden)]
        check(min(K)>=0)

        def at(i,j):
            return sum(label((pow(3,k,8)*(i+z-j))%8) for z in range(w))

        def votes(H):
            return [sum(H[j]*at(i,j) for j in range(8)) for i in range(8)]

        B = votes(C)
        t = list(map(int,a[7:15]))
        if a[0]=="cut":
            check(all(u==0 or u*b>0 for u,b in zip(t,B)))
            W = [sum(u*at(i,j) for i,u in enumerate(t)) for j in range(8)]
            gap = -sum(u*v for u,v in zip(K,W))-M*max(W)
            check(gap==int(a[16]) and gap>0)
            cuts[key]=L
        else:
            check(a[0]=="attack" and sum(t)==M and min(t)>=0)
            Z = votes([x+y for x,y in zip(K,t)])
            check(all(x*y>=0 for x,y in zip(Z,B)))
            attacks[key]=L
            if key in misses:
                check(not M)
    keys = {(n,h,w) for n,h in data for w in (1,3)}
    check(attacks.keys()==keys and cuts.keys()==keys-misses)
    check(all(attacks[key]+1==L for key,L in cuts.items()))
    print("dates",len({n for n,h in data}),"grids",len(data),"width classes",len(keys))
    print("positive certificates",len(cuts),"integer refills",len(attacks),
          "including genuine grid failures",len(misses))
    print("independent hidden histograms",bins.cache_info().currsize)
    print("PASS")


if __name__=="__main__":
    main()
