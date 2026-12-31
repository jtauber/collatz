"""Finite verifications for branches.md. Run from this directory with python3 -B."""

from fractions import Fraction
from itertools import combinations
from math import comb
from density import (ROWS, check_head, contradiction, overlaps, positive,
                     require, safe_from_right, walk)


# length, weight, input parameter modulo 2^length, output parameter
CODES = (
    (5, 3, 19, 17),
    (10, 6, 666, 476),
    (13, 8, 4166, 3338),
    (13, 8, 5648, 4526),
    (16, 10, 30342, 27341),
    (22, 14, 1626998, 1855349),
    (22, 14, 3314550, 3779747),
)
# shift, L, tail length, adjusted weight, tail input, pivot
TAILS = ((1,7,6,3,8,0), (3,7,6,3,8,1),
         (2,8,7,4,106,3), (4,9,3,2,0,1))
TRIPLE = ((3,0),(9,0),(-11,1))


def code_check():
    for t,b,U,V in CODES:
        require(0 <= U < 1<<t, "residue")
        for v,e in TRIPLE:
            y, word = walk(v+3**e*U, t)
            require(sum(word)==b and y==v+3**e*V, "common block")
            scale = 8
            for j,bit in enumerate(word,1):
                scale *= 3 if bit else 1
                require(scale > 1<<j, "block dip")
    for (t,_,U,_),(a,_,V,_) in combinations(CODES,2):
        require((U-V) % (1<<min(t,a)) != 0, "disjoint cylinders")
    print("Seven block identities, prefix separation and height dips pass.")


def entrance():
    joins = check_head()
    require(tuple((v,e) for v,e,_ in joins[2:5]) == TRIPLE, "entry states")
    for j,d,h,z,e in ROWS[2:5]:
        y, bridge = walk(3737*3**d-5*h, 150, 5)
        require(y==z and sum(bridge)==87+e-d, "join")
        scale = 3**(12240+d)
        for t, bit in enumerate(bridge,1):
            if bit:
                scale *= 3
            require(scale > 1<<(19380+t), "entry positivity")
        require(scale == 3**(12327+e) and scale > 1<<(19530+3), "entry height")
    print("Three entrances through step 19530 pass.")


def finish():
    for step,L,t,f,V,pivot in TAILS:
        out = []
        for v,e in TRIPLE:
            y, tail = walk(v+3**e*V, t)
            require(sum(tail)==f-e, "terminal weight")
            z = 5*v + 31*3**e
            y0, down = walk(z,120,5)
            require(y0==z and sum(down)==72, "buffer")
            require(safe_from_right(down+tail,L,4), "reverse barrier")
            require(1<<(L+121+t) > 8*3**(4+72+f-e), "exit height")
            out.append(y)
        Y = tuple(x-out[0] for x in out)
        require(len({x%(1<<L) for x in Y})==3, "positions")
        graph,jump = overlaps(L,4,Y,step)
        c = jump[pivot]
        require(c!=0, "pivot")
        a = contradiction(graph,jump,step,(pivot,0),-c)
        b = contradiction(graph,jump,step,(pivot,1),c)
        require(a and b, "placement proof")
        print("shift L",step,L,"Y",Y,"pivot",pivot,"before",a,"after",b)


def counts(n, k, L, t, f):
    # Number of blocks of lengths 5, 10, 16, 13, 22. This also chooses
    # the least nonnegative length-five correction modulo six.
    a,b,c = 11*n//1000, 2*n//1000, 6*n//1000
    A = n-L-19650-t-5*a-10*b-16*c
    E = k-4-12399-f-3*a-6*b-10*c
    extra = (8*A-13*E)%6
    A -= 5*extra
    E -= 3*extra
    d,h = (14*A-22*E)//6, (13*E-8*A)//6
    require(13*d+22*h==A and 8*d+14*h==E, "count equations")
    return a+extra,b,c,d,h


def rate():
    require(3**665>2**1054 and 3**971<2**1539, "alpha bounds")
    lower = [11000,2000,6000,5924,34179]
    upper = [11000,2000,6000,5927,34182]
    logs = [2425,4885,3300,3317,789]
    for alpha in (Fraction(971,1539),Fraction(665,1054)):
        A,E = 829000, 10**6*alpha-105000
        d,h = (14*A-22*E)/6, (13*E-8*A)/6
        require(lower[3]<d<upper[3] and lower[4]<h<upper[4], "rate interval")
    for u,b in zip(upper,logs):
        require(sum(lower)**1000 > (u**1000)<<b, "log lower bound")
    num = sum(x*y for x,y in zip(lower,logs)) + 1000*sum(lower[3:])
    require(num==142965139 and 7*num > 10**9, "rate")
    print("Rate greater than",num,"/ 10^9 > 1/7.")


def sample():
    # Arithmetic example. Use an upper and a lower power to avoid computing
    # any rounded logarithms when identifying a tied date.
    n,k = 100000,63093
    while not (2**(n+1)<3**k and 3**(k+1)<2**(n+3)):
        n += 1
        if 3**k <= 2**n:
            k += 1
        require(n<100010, "sample tie")
    for step,L,t,f,_,_ in TAILS:
        nums = counts(n,k,L,t,f)
        require(min(nums)>0, "sample block counts")
        total = sum(nums)
        bound = 8 << (nums[3]+nums[4])
        left = total
        for count in nums:
            bound *= comb(left,count)
            left -= count
        power = (bound//total).bit_length()-1
        print("sample n k shift",n,k,step,"numbers",nums,"at least 2^",power)


def concatenate():
    # Exercise the inverse substitutions for several orders of a common
    # multiset. The input modulo the block length determines the whole order.
    n = sum(t for t,_,_,_ in CODES)
    bits = 1 << (n+10)
    starts = set()
    for order in (CODES, CODES[::-1]):
        for i in range(len(order)):
            blocks = order[i:]+order[:i]
            V = 8
            for t,b,U,Z in reversed(blocks):
                V = (U + (1 << t)*pow(3,-b,bits)*(V-Z)) % bits
            starts.add(V % (1 << n))
            for v,e in TRIPLE:
                y,word = walk(v+3**e*V,n)
                require(sum(word)==sum(b for _,b,_,_ in blocks), "combined weight")
                require((y-v-3**e*8)%1024==0, "combined state")
    require(len(starts)==14, "combined starts")
    print("All 14 concatenation tests pass.")


if __name__ == "__main__":
    code_check()
    concatenate()
    entrance()
    finish()
    rate()
    sample()
    print("PASS")
