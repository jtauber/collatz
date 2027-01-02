"""Replay closed paths by individual shortcut steps and test two small boxes."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
two = runpy.run_path(str(Path(__file__).with_name("preimage_two.py")))
N,G = two["N"],two["G"]
work = Path(sys.argv[1])


def transition(x):
    a=b=0
    assert x % 2
    while x % 2:
        x=(3*x+1)//2
        a+=1
    while not x % 2:
        x//=2
        b+=1
    return x,a,b


def latest(y,g):
    for j in range(1,145):
        y=transition(y)[0]
        if y<g:
            return j
    return 145


def margins():
    from contextlib import redirect_stdout
    import io
    with redirect_stdout(io.StringIO()):
        b=runpy.run_path(str(Path(__file__).with_name("closed_bounds.py")))
    ext=b["extend"]
    D=lambda i:ext(80,142,b["D3"],i)
    B=200000000
    Q=4640282259296926456
    P=7354673373747273033
    assert b["U"](9)<22000
    assert D(149)+22000==3236827081141467829
    assert D(151)+B+22000<2*Q
    for i,cap in ((152,D(152)+B),(151,D(151)+B+22000)):
        with redirect_stdout(io.StringIO()):
            p,q,r,s=b["farey"](str(i),cap,N,F(755117,10**6))
        assert (r,s)==(P,Q) and N*(P*b["h2"]-Q*b["l3"])<F(755118,10**6)
        assert q>Q if i==152 else N*(q*b["l3"]-p*b["h2"])>F(3004,1000)
    with redirect_stdout(io.StringIO()):
        b["farey"]("large",D(149)+B+22000,N,F(4247225,10**6))
    assert F(4247225,10**6)-F(146*N,G)>F(42438,10000)
    assert F(755117,10**6)-F(153**2,2*N)-F(151*(N+1),G-153)>F(7516,10000)
    M,C=F(1),F(1,2)
    caps=[M]
    for _ in range(7):
        M,C=max(F(1,2)+M,1+C),max(F(1,4)+M,F(1,2)+C)
        caps.append(M)
    assert caps[5]==4
    print("margins pass, suffix caps",*caps)


def check_two():
    two["verify_bounds"]()
    data=(work/"two.txt").read_text().split()
    assert data[::2]==["rows","tested","direct","latest","witness"]
    r,n,d,j=map(int,data[1:-1:2])
    y=int(data[-1],16)
    assert 0<d<=n and 16<=j==latest(y,G)<=144
    found=False
    ks=[]
    counts=0
    with (work/"rows").open() as f:
        for a,b,c,h,x,e,m in two["rows"](N,G,two["low"],two["high"],two["scale"]):
            assert list(map(int,f.readline().split()))==[a,b,c,h,x,e,m]
            step=3**(a+c)<<e
            counts+=m
            if x<=y<x+m*step and not (y-x)%step:
                found=True
            peak=(((x+(m-1)*step+1)>>e)*3**e)-1
            ks.append((8*peak+G-1)//G)
        assert not f.read()
    assert min(ks)>=8 and max(ks)<=24 and found and len(ks)==r and counts==n
    print("two",*data,"k range",min(ks),max(ks))


def check_paths(file,n,g,t,threshold,control):
    @lru_cache(None)
    def valid(x,k=9):
        # Apply the inverse maps directly, without using the table of floors.
        if x<=n:
            return False
        if not k or x>n*3**k//2**k+2**k:
            return True
        if x%3==0:
            return True
        for e in range(1 if x%3==2 else 2,15,2):
            assert ((x<<e)-1)%3==0
            if not valid(((x<<e)-1)//3,k-1):
                return False
        return True

    def examine(x,reported):
        w=x
        score=F(0)
        passes=True
        for i in range(t+1):
            if i<len(reported):
                assert w==reported[i]
            z,a,b=transition(w)
            if w<=n:
                passes=False
            score+=F(n*(3**a-2**a),w*3**a)
            if not valid(w) or (i<t and b>=2 and not valid((w-1)//2)):
                passes=False
            if i<t:
                w=z
        return w,score,w<g and passes

    seen=set()
    lines=Counter()
    kept=set()
    qualified=scored=longest=0
    summary=None
    for line in file.read_text().splitlines():
        assert summary is None
        if line.startswith("counts "):
            summary=line.split()
            continue
        kind,*fields=line.split()
        assert kind in ("L","W")
        lines[kind]+=1
        w=[int(a,16) for a in fields]
        x=w[0]
        assert n<x<g and min(w)>n and all(v%2 for v in w)
        assert (kind=="L" and len(w)==t+1) or (kind=="W" and len(w)<=t)
        assert x not in seen
        seen.add(x)
        y,value,passes=examine(x,w)
        if value>threshold and y<g:
            scored+=1
            # For the main run check even the paths failing the deeper inverse bound.
            if passes:
                qualified+=1
            j=latest(y,g)
            longest=max(j,longest)
            if passes and j>1:
                kept.add(x)
    assert summary is not None and int(summary[1])==t and len(summary)==7+t
    assert int(summary[-3])==lines["L"] and int(summary[-1])==lines["W"]
    if control:
        correct=set()
        for x in range(n+1,g,2):
            y,value,passes=examine(x,[])
            if passes and value>threshold and transition(y)[0]>=g:
                correct.add(x)
        assert kept==correct and kept,(len(kept),len(correct),sorted(correct-kept)[:4])
    else:
        assert longest<=144
    print(file.name,*summary,"score",scored,"inverse",qualified,"high",len(kept),"latest",longest)


if __name__=="__main__":
    margins()
    check_two()
    for t in (6,7):
        check_paths(work/("s"+str(t)),8192,32767,t,F(1,2),True)
        check_paths(work/("big"+str(t)),N,G,t,F(42438,10000),False)
