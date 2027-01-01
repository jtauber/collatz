"""Exact finite checks for transfer.md. Python 3.11+, standard library."""
from collections import Counter
import contextlib
from fractions import Fraction as F
import io
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
unit=runpy.run_path(str(root/'SplitBoundary/halves.py'))
recovery=runpy.run_path(str(root/'split-paper/supplement/split_recovery.py'))
transfer=recovery['transfer']
rows=unit['rows']
checks=Counter()


def cut(l):
    return unit['budget'](l)[0]-1


def quantile(h,s):
    count=0
    edge=s*sum(h.values())
    for k in sorted(h,reverse=True):
        count+=h[k]
        if count>edge:
            return k
    raise AssertionError(s)


def doubling(l,c):
    with contextlib.redirect_stdout(io.StringIO()):
        H=unit['sample'](l,c)
    q,r,v=Counter(),Counter(),Counter()
    d,e=cut(l),cut(2*l)
    for (a,b,f,j),num in H.items():
        x,y,z=a-d,b-d,f-e
        err=max(0,x+y-z)+max(0,-x)+max(0,-y)
        assert max(0,x,y)<=max(0,z)+err
        q[max(x,0)]+=num
        r[max(z,0)]+=num
        v[err]+=num
    points={F(0),F(1,4)}
    for h,factor in [(q,F(1)),(r,F(2,3)),(v,F(4))]:
        weight=0
        for k in sorted(h,reverse=True):
            weight+=h[k]
            s=factor*weight/sum(h.values())
            if s<=F(1,4):
                points.add(s)
    for s in sorted(points):
        assert quantile(q,s)<=quantile(r,3*s/2)+quantile(v,s/4)
        checks['quantile_pieces']+=1
    checks['pairs_with_index']+=sum(H.values())


def mean(a):
    return F(sum(a),len(a))


def conditional(l,c):
    for j in range(1,l):
        k=l-j
        for y,b in enumerate(c[j]):
            if b==999:
                continue
            h=Counter(a-b for a in c[l][y::3**j])
            for t in range(max(h)+1):
                # Compare each conditional tail with C_k+4 under the unit law.
                bad=sum(v for a,v in h.items() if a>t)
                rich=sum(v for a,v in rows[k].items() if a+4>t)
                assert 2*bad<=3*rich
                checks['prefix_tails']+=1


def residual(c,nmax):
    f=t=[F(1)]
    rho={}
    for n in range(1,nmax+1):
        diagonal=transfer([a*a for a in f],2)
        f=transfer(f,1)
        t=transfer(t,2)
        gap=[a*a-b for a,b in zip(f,diagonal)]
        mass=mean(gap)
        rho[n]=[a/mass for a in gap]
        assert mean(rho[n])==1
        for x,a in enumerate(rho[n]):
            if x%3:
                assert a>0 and t[x]>=F(9**n,4**c[n][x])
                checks['cell_floor']+=1
            else:
                assert a==t[x]==0
        for l in range(1,n+1):
            m=3**l
            proj=[mean(rho[n][x::m]) for x in range(m)]
            row=proj
            actual=rho[n]
            for i in range(nmax-n+1):
                # Reconstruct each early row by projection before or after
                # summing the shared letters. Check the law on every cell.
                depth=3**(l+i)
                projected=[mean(actual[x::depth]) for x in range(depth)]
                assert projected==row and mean(row)==1
                checks['projected_rows']+=1
                checks['cells']+=len(row)
                if i<nmax-n:
                    row=transfer(row,2)
                    actual=transfer(actual,2)
            center=cut(l)
            for p in (1,2,3):
                g=[max(a-center,0)**p if a!=999 else 0 for a in c[l]]
                target=mean([a*b for a,b in zip(proj,g)])
                signed=variation=F()
                for j in range(1,n+1):
                    old=rho.get(j-1,[F()])
                    # Integrate each difference by conditioning on the j-cell.
                    fbar=[mean(g[x::3**j]) if j<l else g[x%m] for x in range(3**j)]
                    diff=[a-old[x%len(old)] for x,a in enumerate(rho[j])]
                    delta=[a*b for a,b in zip(fbar,diff)]
                    signed+=mean(delta)
                    variation+=mean(list(map(abs,delta)))
                assert target==signed<=variation,(n,l,p,target,signed,variation)
                checks['telescopes']+=1


if __name__=='__main__':
    c=[[0]]
    for n,old,new in unit['levels'](12):
        if n==1:
            c.append(old)
        c.append(new)
    for l in range(1,7):
        doubling(l,c)
    for l in range(2,10):
        conditional(l,c)
    residual(c,5)
    print(sorted(checks.items()))
