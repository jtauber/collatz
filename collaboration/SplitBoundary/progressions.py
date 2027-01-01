"""Exact sample checks for progressions.md. No fitted constants in the proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name('orientation.py')))
levels, trit2 = lib['levels'], lib['trit2']
checks = Counter()


def level(k,t,n):
    # Independently enumerate every polynomial whose coefficients have
    # height at most 2^t. Nonzero constant polynomials are permitted.
    cap = 4*k*n
    a = 3**n
    best = t
    for v in product(range(-2**t,2**t+1), repeat=k):
        if not any(v):
            continue
        p = 0
        for e in v:
            p = a*p+e
        if not p:
            checks['exact_zeros']+=1
            assert a<=1+2**t
        l = (abs(p) & -abs(p)).bit_length()-1 if p else cap
        best=max(best,min(l,cap))
        checks['polynomials']+=1
    assert t<=best<=max(cap,t)
    if n & (n-1)==0 and n>=2:
        assert best>=n.bit_length()+1
    return best


def grids():
    # k=3, arbitrary shifts in multiples of 1/5, and odd multipliers.
    # Check the factorization of the uniform law and the finite
    # Fourier majorant on *all* tuples for each sampled grid.
    for n in range(1,5):
        a=3**n
        for widths in [(1,1,1),(min(2,n),1,0),(1,1,min(2,n))]:
            size=3**sum(widths)
            for m,shift in ((1,(0,0,0)),(5,(1,3,4))):
                def code(x,den):
                    return tuple((((x*m*scale*5+d*den) % (den*5))*3**w)//(den*5)
                                 for w,scale,d in zip(widths,(1,a,a*a),shift))
                # m cancels in the uniform law. For m=5 it suffices to
                # sample m complete periods by letting denominator grow.
                den=5*m*a**2*3**widths[-1]
                hist=Counter(code(i,den) for i in range(den))
                assert len(hist)==size and set(hist.values())=={den//size}
                checks['partitions']+=1
                for l in range(1,6):
                    q=2**l
                    bound=F(3,q)
                    for b,c in product(range(q),repeat=2):
                        if b or c:
                            d=(-a*b-a*a*c)%q
                            r=[x if x<=q//2 else x-q for x in (d,b,c)]
                            t=max(map(abs,r)).bit_length()
                            assert l<=4*3*n
                            if t<=2:
                                assert l<=U[3,t,n]
                                checks['shell_cutoffs']+=1
                            bound+=F(1,(1+abs(r[0]))*(1+abs(r[1]))*(1+abs(r[2])))
                            checks['grid_relations']+=1
                    for offset in (0,1,3):
                        hist=Counter(code(5*j+offset,5*q) for j in range(q))
                        assert max(abs(F(hist[z],q)-F(1,size)) for z in product(
                            *(range(3**w) for w in widths)))<=bound
                        checks['grids']+=1


def costs():
    # Check the TV/three-layer ratio on normalized and raw trits.
    # The first several grid levels in the proof cost at most one
    # each. Use a direct geometric remainder from the endpoint count.
    max_tv=F(0)
    for i,table,_ in levels(11):
        B=trit2(table)
        N=len(B)
        total=Counter(B)
        for k in (3,4):
            for n in range(1,(i-2)//(k-1)+1):
                for w in range(1,min(2,n)+1):
                    size=3**(w*k)
                    for j in range(i-(k-1)*n-w):
                        powers=[3**(i-1-w-j-z*n) for z in range(k)]
                        for raw in (0,1):
                            hist=[Counter() for _ in range(size)]
                            for u,v in enumerate(B):
                                key=0
                                for div in powers:
                                    key=key*3**w+(u-raw)//div % 3**w
                                hist[key][v]+=1
                            assert all(sum(a.values())*size==N for a in hist)
                            h=0
                            mass=[0]*size
                            cost=4*k*n+F(k*3**(k*n),2**(4*k*n))
                            for s in range(max(B),min(B)-1,-1):
                                h+=total[s]
                                band=sum(total[s-z] for z in (1,2,3))
                                mass=[p+a[s] for p,a in zip(mass,hist)]
                                tv=F(sum(abs(size*x-h) for x in mass),2*size)
                                assert tv<=17*band*cost
                                if band:
                                    max_tv=max(max_tv,tv/band)
                                checks['cost_laws']+=1
    print('max unnormalized TV / preceding three-layer mass',max_tv)


if __name__=='__main__':
    U={}
    print('k t G mean_U maximum_U steps_attaining_maximum')
    for k,t in [(3,1),(3,2),(3,3),(4,1),(4,2)]:
        row=[]
        for n in range(1,65):
            U[k,t,n]=level(k,t,n)
            row.append(U[k,t,n])
        print(k,t,len(row),F(sum(row),len(row)),max(row),
              [n for n,z in enumerate(row,1) if z==max(row)])
    grids()
    costs()
    print(sorted(checks.items()))
