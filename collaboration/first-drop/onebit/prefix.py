"""Exact total variation on every prefix length, by two positive Pascal tables."""
from fractions import Fraction as F
from collections import Counter
from check import barrier, tied, walk, safe, need


def literal(n,j):
    k = barrier(n)
    v = [Counter(),Counter()]
    for z in range(3,1<<n,4):
        _,w = walk(z,n)
        if sum(w)==k and safe(w):
            v[w[-1]][z % (1<<j)]+=1
    a,b = v
    x,y = sum(a.values()),sum(b.values())
    return F(sum(abs(y*a[i]-x*b[i]) for i in a.keys()|b.keys()),2*x*y)


def ratios(n):
    k,m = barrier(n),n-1
    p=[[1]]
    for j in range(1,m+1):
        above = barrier(j)
        prev = p[-1]
        p.append([x+y if a>=above else 0
                  for a,(x,y) in enumerate(zip([0]+prev,prev+[0]))])
    totals = [p[m][k-b] for b in (0,1)]
    f = [(int(a==k),int(a==k-1)) for a in range(m+1)]
    for j in range(m,0,-1):
        v = [r*(u*totals[1]-w*totals[0]) for r,(u,w) in zip(p[j],f)]
        need(sum(v)==0, "total probability")
        need([z>0 for z in v if z] == sorted(z>0 for z in v if z), "one crossing")
        d = F(sum(abs(z) for z in v), 2*totals[0]*totals[1])
        need((d>0)==(j>=3), "support")
        if n<=13:
            need(literal(n,j)==d,"actual residues")
        if j>=3:
            yield j,d
        low = barrier(j-1)
        f = [(x+u,y+w) if a>=low else (0,0)
             for a,((x,y),(u,w)) in enumerate(zip(f,f[1:]))]


if __name__=="__main__":
    print("n j=3 TV  min and max TV*n*(n-j)/j over 3<=j<n")
    for n in list(filter(tied,range(5,68)))+[102,251,503,1002]:
        need(tied(n),"tie")
        t = dict(ratios(n))
        need(t[n-1]==1,"disjoint")
        v = [d*n*(n-j)/j for j,d in t.items()]
        print(n, "%.10g %.8f %.8f"%(t[3],min(v),max(v)))
    print("PASS")
