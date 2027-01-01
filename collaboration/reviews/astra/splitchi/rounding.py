"""A counterexample only to a uniform 'within one' reading of SplitChi §3."""
from fractions import Fraction as F

M = 27  # r=3
def steps(H):
    y = 2
    acc = raw = 0
    for i in range(M+25):
        half = y*pow(2,-1,3*M)%(3*M)
        z = (half-1)//3
        hz = (0,H[2*z % M//3],4*H[z//3])[z%3]
        y = half*pow(2,-1,3*M)%(3*M)
        acc = (acc+36*hz)//16
        raw += (36*hz) << (4*i)
        yield y,acc,raw

# Solve for the last bits of the numerator at the 26th update.
# That is the last visit to its state in the M+25 updates.
def numerator(H):
    return list(steps(H))[25][2]

H=[256]*9
weights=[numerator([int(i==j) for i in range(9)]) for j in range(9)]
for lo,hi in [(8,56),(56,104)]:
    j=next(i for i,w in enumerate(weights) if w%(2**(lo+1))==2**lo)
    H[j]=0
    diff=-256-numerator(H)
    assert diff%2**lo==0
    H[j]=((diff>>lo)*pow(weights[j]>>lo,-1,2**(hi-lo)))%2**(hi-lo)
assert all(0<x<=2**55 for x in H)
assert numerator(H)%2**104==2**104-256
walk=list(steps(H))
y,V,total=walk[25]
assert all(a!=y for a,_,_ in walk[26:])
assert total//2**104==V
h=[(0,H[2*z % M//3],4*H[z//3])[z%3] for z in range(M)]
# Independent value via all exponent classes and their infinite tails.
true=sum(F(9*4**(2*M-e)*h[((2**e*y-1)//3)%M],4**(2*M)-1)
         for e in range(1,2*M,2))
assert 0<true-V-1<F(1,2**40)
print('H =',H)
print('after 52 steps, y =',y,'V =',V)
print('excess beyond one =',true-V-1)
