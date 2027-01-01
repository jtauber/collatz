"""Read seven.cpp -DWITNESSES output on stdin. Check each test case as a path."""
import sys
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

N, high = 28*10**18, 2**80-1
seen, table = set(), []
count = 0


def run(x):
    length = 0
    while x%2:
        x = (3*x+1)//2
        length += 1
    assert length and x > 0
    return x, length


for line in sys.stdin:
    if not line.startswith("case "):
        table.append(line)
        continue
    _,delta,h,*data = line.split()
    delta,h = int(delta),int(h)
    w = tuple(int(s,16) for s in data)
    key = delta,h,w
    assert len(w)==7 and key not in seen
    seen.add(key)
    assert w[0]<high and w[-1]<high and min(w)>N
    score = F(0)
    for i,x in enumerate(w):
        y,a = run(x)
        if i!=h:
            score+=F(N,x)*(1-F(2,3)**a)
        if i<6:
            z = w[i+1]+delta*(i+1==h)
            assert y > z
            while y>z and not y%2:
                y//=2
            assert y==z
    if w[h] != min(w) or score <= F(106,25):
        continue
    count+=1
    for j in range(1,146):
        while not y%2:
            y//=2
        if y<high:
            break
        y,_ = run(y)
    else:
        raise AssertionError(key)
    print("position",h,"initial",w[h],"low again after",j)
assert "".join(table)==Path(__file__).with_name("seven.txt").read_text()
assert len(seen)==sum(int(s.split()[-4]) for s in table[1:])
print("PASS",len(seen),"paths checked,",count,"met minimum and exact score")
