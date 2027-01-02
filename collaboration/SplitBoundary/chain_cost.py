"""Minimum product of charged (length + 1) over disjoint groups in chain_cost.md."""
from itertools import product
from math import prod, log

if not __debug__:
    raise RuntimeError("Enable assertions")


def optimum(lengths, H):
    # For each J, a recovery after I saves (1+length[J]) on the prefix
    # ending at J. The allowed savings in the part up to I remain available.
    best = [1]
    for j,L in enumerate(lengths):
        v = best[-1]
        between = 2
        for i in reversed(range(j)):
            if lengths[i] >= 2*(between+H):
                v = max(v,(L+1)*best[i+1])
            between += 2+lengths[i]
        best.append(v)
    return prod(x+1 for x in lengths)//best[-1]


def brute(lengths,H):
    def charge(bits):
        cost = 1
        left = 0
        for j,stop in enumerate((*bits,1)):
            if not stop:
                cost *= 1+lengths[j]
                continue
            b = sum(lengths[left:j])+2*(j-left+1)
            if not left or lengths[left-1] < 2*(b+H):
                cost *= 1+lengths[j]
            left = j+1
        return cost
    return min(map(charge,product((0,1), repeat=len(lengths)-1)))


count = 0
for k in range(1,7):
    for w in product((2,4,16), repeat=k):
        for H in (0,1,6):
            assert brute(w,H) == optimum(w,H)
            count += 1
print("partition checks", count)
print("t    E/V(H=0)   E/V(H=ceiling(log^3 n))")
for t in (2,3,4,6,8,10):
    B = t*(t+1)//2
    w = ([2**i for i in reversed(range(1,t+1))]+[2**B])*t**2
    n = sum(w)+2*len(w)
    V = log(prod(x+1 for x in w))
    A = optimum(w,0)
    D = optimum(w,int(log(n)**3)+1)
    assert D >= A >= 2**(B*t*t)
    print(t,round(log(A)/V,8),round(log(D)/V,8))
