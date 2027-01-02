"""Replay the two return witnesses, check path outputs, and test positive controls."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import sys
import runpy
if not __debug__:
    raise RuntimeError("Enable assertions")
rows=runpy.run_path(str(Path(__file__).with_name("closed_two.py")))["rows"]
work=Path(sys.argv[1])
N,G=28*10**18, 2**80-1


def pair(x):
    a=0
    while x%2:
        x=(3*x+1)//2
        a+=1
    assert a
    while not x%2:
        x//=2
    return x,a


def latest(y,limit):
    for j in range(1,145):
        y=pair(y)[0]
        if y<limit:
            return j
    return 145


def single():
    u=2**28
    lo=N*100000//75514+1
    hi=(N*10000-1)//7516
    progressions=[((lo+u)//u*u-1,u,(hi+1)//u-lo//u)]
    for name in ("one","two"):
        if name=="two":
            progressions=list(rows(N,G))
        data=(work/(name+".out")).read_text().split()
        assert len(data)==8 and data[::2]==["rows","tested","latest","witness"]
        r,count,depth=map(int,data[1:6:2])
        y=int(data[-1],16)
        assert r==len(progressions) and count==sum(size for _,_,size in progressions)
        assert any(y==x or (d and y>x and not (y-x)%d and y-x<d*size)
                   for x,d,size in progressions)
        assert latest(y,G)==depth<=144
        print(name,*data)
    # Test the inclusion for a small interval directly, even with repeated y.
    small=0
    for n,g in ((8192,32767),(65536,262143),(45678,131071)):
        generated=Counter(x+d*i for x,d,size in rows(n,g) for i in range(size)
                          if pair(x+d*i)[0]>=g)
        direct=Counter()
        for x in range(n+1,g,2):
            y,a=pair(x)
            if not (n<y<g and pair(y)[0]>=g):
                continue
            b=((x+1)//2**a*3**a-1)//y
            value=F(n*(2**a*b+3**a-2**a),y*b*2**a)
            if F(7516,10000)<value<F(75514,100000):
                direct[y]+=1
        assert generated==direct
        small+=sum(direct.values())
    print("two-start positive controls",small)
    assert small


def check(file,n,g,cut,stops,control):
    seen=set()
    lines=Counter()
    kept=Counter()
    latest_start=0
    high=score=0
    longest=0
    summary=None
    with file.open() as f:
        for line in f:
            assert summary is None
            if line.startswith("counts "):
                summary=line.split()
                continue
            kind,*fields=line.split()
            assert kind in ("L","W")
            lines[kind]+=1
            w=[int(a,16) for a in fields]
            assert n<w[0]<g and min(w)>n and all(x%2 for x in w)
            assert all(pair(x)[0]==y for x,y in zip(w,w[1:]))
            assert (kind=="L" and len(w)==stops+1) or (kind=="W" and len(w)<=stops)
            if kind=="W":
                while len(w)<=stops and w[-1]>n:
                    w.append(pair(w[-1])[0])
            if min(w)<=n or w[-1]>=g:
                continue
            assert w[0] not in seen
            seen.add(w[0])
            value=sum(F(n*(3**a-2**a),x*3**a) for x in w for a in [pair(x)[1]])
            if value<=cut:
                continue
            score+=1
            j=latest(w[-1],g)
            if j>1:
                high+=1
                if control:
                    kept[w[0]]+=1
            if j>longest:
                longest=j
                latest_start=w[0]
    assert summary is not None and int(summary[1])==stops and len(summary)==7+stops
    assert int(summary[-3])==lines["L"] and int(summary[-1])==lines["W"]
    if control:
        direct=Counter()
        for x in range(n+1,g,2):
            y=x
            value=F(0)
            for _ in range(stops+1):
                if y<=n:
                    break
                z,a=pair(y)
                value+=F(n*(3**a-2**a),y*3**a)
                y,z=z,y
            else:
                if z<g and y>=g and value>cut:
                    direct[x]+=1
        assert kept==direct and kept
    else:
        assert longest<=144
    print(file.name,*summary,"score",score,"high",high,"latest",longest,"first",latest_start)


if __name__=="__main__":
    single()
    for stop in (4,5,6):
        check(work/("s"+str(stop)),8192,32767,F(1,2),stop,True)
        check(work/("full"+str(stop)),N,G,F(106,25),stop,False)
