"""Small direct controls and large return witnesses. Read triple.py --rows."""
from contextlib import redirect_stdout, redirect_stderr
from collections import defaultdict
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).parent


def peak(x):
    length=0
    while x%2:
        x=(3*x+1)//2
        length+=1
    assert length
    return x,length


def choices(x,offset,n):
    x,a=peak(x)
    b=0
    while x%2==0:
        x//=2
        b+=1
        if x-offset>n and (x-offset)%2:
            yield x-offset,a,b


def direct(n,g,delta,h):
    for x in range(n+1,g,2):
        for z,a,b in choices(x,delta*(h==1),n):
            for y,c,d in choices(z,delta*(h==2),n):
                w=(x,z,y)
                if y>=g or min(w)!=w[h] or w[h]>4*n or peak(y)[0]<2*g: continue
                r=F(3**a,2**(a+b))
                s=F(3**c,2**(c+d))
                C=r*s*(1-F(2,3)**a)+s*(1-F(2,3)**c)+1-delta*(r*s,s,1)[h]
                if F(1,1000)<n*C/y<3:
                    yield a,b,c,d,y


def check(n,g):
    # Widen only the test interval in (4), remove the imported small-start
    # cutoff for equality and rescale N,G. Unchanged intersection and CRT.
    source=(here/"triple.py").read_text()
    for old,new in (("2**66 if delta==0 else N+1","N+1"),("75514*z","300000*z"),
                    ("7516*z","10*z"),("range(1,80)","range(1,G.bit_length())"),
                    ("if '--rows' in sys.argv:","if True:")):
        assert source.count(old)==1
        source=source.replace(old,new)
    env={'__name__':'controls'}
    exec(compile(source,'triple_small.py','exec'),env)
    env.update(N=n,G=g)
    for delta in range(3):
        for h in range(3):
            out=StringIO()
            with redirect_stdout(out),redirect_stderr(StringIO()):
                env['ranges'](delta,h)
            got=[]
            for line in out.getvalue().splitlines():
                if line.startswith("triple "): continue
                dd,hh,a,b,c,d,base,step,count=map(int,line.split())
                assert (dd,hh)==(delta,h)
                for j in range(count):
                    y=base+j*step
                    if peak(y)[0]>=2*g:
                        got.append((a,b,c,d,y))
            expected=list(direct(n,g,delta,h))
            assert sorted(got)==sorted(expected)
            print(n,g,delta,h,len(got))


def witnesses():
    rows=defaultdict(list)
    for line in sys.stdin:
        d,h,a,b,c,e,x,s,t=map(int,line.split())
        rows[d,h].append((x,s,t))
    total=0
    for line in (here/'triple_run.txt').read_text().splitlines()[1:]:
        d,h,r,count,latest,where,full=line.split()
        group=rows.pop((int(d),int(h)))
        assert len(group)==int(r) and sum(t for x,s,t in group)==int(count)
        total+=int(count)
        w=int(where,16)
        assert any(w==x or (s and (w-x)%s==0 and 0<(w-x)//s<t) for x,s,t in group)
        for j in range(1,int(latest)+1):
            w,_=peak(w)
            while w%2==0:
                w//=2
            assert (w<2**80-1)==(j==int(latest))
        assert full=="0"
    assert not rows
    print("Nine latest returns verified by direct steps. Candidates:",total)


print("N G delta h direct_matches")
check(256,4095)
check(8192,32767)
witnesses()
