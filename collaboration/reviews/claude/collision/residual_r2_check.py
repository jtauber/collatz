"""Cross-check of the residual cell law (21) at r=2: truncated enumeration and
a direct simulation of two length-2 words with distinct first letters."""
import random
from collections import Counter
inv = pow(2,-1,9)
def B(w):
    s,t,p=0,1,1
    for e in w:
        t=t*pow(inv,e,9)%9; s=(s+p*t)%9; p*=3
    return s
# exact by truncated enumeration
L=45
cell=Counter()
for e1 in range(1,L):
  for e2 in range(1,L):
    ya=B((e1,e2)); pa=2.0**-(e1+e2)
    for f1 in range(1,L):
      if f1==e1: continue
      for f2 in range(1,L):
        if B((f1,f2))==ya: cell[ya]+=pa*2.0**-(f1+f2)
tot=sum(cell.values())
print('enumeration', {y:round(cell[y]/tot,5) for y in sorted(cell)}, 'total', tot, 'x9 =', 9*tot)
rng=random.Random(99)
def letter():
    x=rng.getrandbits(64)
    return (x&-x).bit_length()
c=Counter()
for _ in range(10_000_000):
    a=(letter(),letter()); b=(letter(),letter())
    if a[0]!=b[0] and B(a)==B(b): c[B(a)]+=1
t=sum(c.values())
print('direct r=2 simulation', t, {y:round(c[y]/t,5) for y in sorted(c)})
