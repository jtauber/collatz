"""Positive controls on small artificial boxes, independent of production results.

Leave eight.cpp intact. Compile a temporary copy with a smaller start, smaller
exit height, exact integer denominators and a relaxed score. Read every candidate
after the last congruence, before applying the final score or exit. For each
of the 24 placements compare filtered paths to a direct simulation from every
odd start. These are controls on the sieve, not a second proof at full scale.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import tempfile
import subprocess

if not __debug__:
    raise RuntimeError("Run without -O")

source = Path(__file__).with_name("eight.cpp").read_text()


def variant(n,g):
    edits=[
        ("U(28)*1000000000000000000ULL",str(n),1),
        ("(one<<80)-1",str(g),1),
        ("unit=I(1)<<35","unit=1",1),
        ("x>>35","x",1),
        ("424000","50000",4),
        ('puts("");\n#endif','puts("");\n        continue;\n#endif',1),
    ]
    text=source
    for old,new,hits in edits:
        assert text.count(old)==hits
        text=text.replace(old,new)
    with tempfile.TemporaryDirectory() as work:
        binary=Path(work)/"probe"
        subprocess.run(["clang++","-O2","-std=c++17","-DWITNESSES","-x","c++","-","-o",str(binary)],
                       input=text,text=True,check=True)
        for line in subprocess.check_output([str(binary)],text=True).splitlines():
            assert not line.startswith("wide ")
            if line.startswith("case "):
                _,delta,h,*path=line.split()
                yield int(delta),int(h),tuple(int(x,16) for x in path)


def accepted(n,g,delta,h,path):
    assert len(path)==8 and all(x%2 and x>n for x in path)
    assert path[0]<g and path[7]<g and 3*path[h]<=5*n
    if path[h]!=min(path):
        return False
    total=F(0)
    for i,x in enumerate(path):
        a=((x+1)&-(x+1)).bit_length()-1
        peak=((x+1)>>a)*3**a-1
        if i<7:
            target=path[i+1]+delta*(i+1==h)
            q,r=divmod(peak,target)
            assert r==0 and q>=2 and not q&(q-1)
        elif peak//(peak&-peak)<g:
            return False
        total+=F(n,x)*(1-F(2,3)**a)
        if i==h:
            total-=F(n,x)*delta
    # Stronger than the relaxed lower bound including its endpoint debit.
    return total>F(1,2)


def brute(n,g,delta,h):
    def descend(path):
        if len(path)==8:
            if path[-1]<g and accepted(n,g,delta,h,path):
                yield path
            return
        y=path[-1]
        while y%2:
            y=(3*y+1)//2
        while not y%2:
            y//=2
            z=y-delta*(len(path)==h)
            if z%2 and z>n and (len(path)!=h or 3*z<=5*n):
                yield from descend(path+(z,))
    for x in range(n+1,g,2):
        if h or 3*x<=5*n:
            yield from descend((x,))


print("n high delta h at_congruence survivors high_intermediate")
for n,g in ((8192,24575),(131072,393215)):
    buckets=Counter(variant(n,g))
    assert max(buckets.values())==1
    for d in (1,2,3):
        for h in range(8):
            cases=[w for delta,i,w in buckets if (delta,i)==(d,h)]
            retained=Counter(w for w in cases if accepted(n,g,d,h,w))
            expected=Counter(brute(n,g,d,h))
            assert retained==expected,(n,g,d,h,expected-retained,retained-expected)
            print(n,g,d,h,len(cases),len(retained),sum(max(w)>=g for w in retained))
print("PASS: exact survivor sets agree")
