"""Integer checks for sharp.md. The bridge identity is valid for arbitrary terminal weights."""
from collections import Counter
from check import barrier, need
from sharma import histories


def lengths(r):
    return range(r, (3**r).bit_length())


def extend(level, t, a):
    row = Counter({a:1})
    for s in range(level+1,t+1):
        low = barrier(s)
        new = Counter()
        for u,w in row.items():
            for z in [u,u+1]:
                if z>=low:
                    new[z]+=w
        row=new
    return row


def bridge():
    tests,negative = 0,0
    for m in range(5,20):
        for s in range(3,m):
            targets={a:extend(s,m,a) for a in range(barrier(s),s+1)}
            for u,lo in targets.items():
                for v,hi in targets.items():
                    if v<=u:
                        continue
                    # Terminal test 1+y^2 in count coordinates. All binary
                    # paths have unit weight. Meeting paths must cancel.
                    h=lambda y: 1+y*y
                    weighted=lambda a:sum(h(b)*c for b,c in a.items())
                    a,b=weighted(lo),weighted(hi)
                    pairs=Counter({(u,v):1})
                    for i in range(s+1,m+1):
                        out=Counter()
                        for (x,y),c in pairs.items():
                            for l in [x,x+1]:
                                for r in [y,y+1]:
                                    if barrier(i)<=l<r:
                                        out[l,r]+=c
                        pairs=out
                    for z in range(barrier(m),m+1):
                        pos=sum(h(y)*c for (x,y),c in pairs.items() if x==z)
                        neg=sum(h(x)*c for (x,y),c in pairs.items() if y==z)
                        need(lo[z]*b-hi[z]*a==pos-neg,"free-endpoint identity")
                        negative+=neg>0
                        tests+=1
    print("determinants",tests,"with nonzero negative term",negative)


def coding():
    tests=0
    for r in range(2,25):
        cap=max(lengths(r))
        geom=histories(0,0,r,cap)
        for m in lengths(r):
            need(geom[r][m]==extend(0,m,0)[r],"whole paths")
        for j in range(1,r):
            for k in geom[j]:
                # Every particular valid prefix of j valuations and sum k.
                suffix=histories(j,k,r-j,cap-k)[-1]
                for m in lengths(r):
                    val=extend(k+1,m,j+1)[r] if m>=k+1 else 0
                    need(suffix[m-k]==val,("prefix including next one",r,j,k,m))
                    tests+=1
    print("prefix cylinders by total length",tests)
    # First valuation always 1. At j>=2 both initial three-bit choices exist.
    need(histories(0,0,2,4)[2]==Counter({2:1,3:1}),"short prefixes")


if __name__=="__main__":
    bridge()
    coding()
    print("PASS")
