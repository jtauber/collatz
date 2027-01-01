"""Exact margins for incoming.md. Reuse the bracket and the three imported rows."""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

source = run_path(str(Path(__file__).with_name("comparisons.py")))
N, A, D1, D3, D4, extend, check = (
    source[k] for k in ("N", "A", "D1", "D3", "D4", "extend", "check"))
B = 200000000
assert source["h2"] < F(694,1000)
assert 1 < source["l3"] < source["h3"] < F(11,10)
assert 152*F(694,1000) + F(1,10) + F(4,10) < 107
assert 72*192*107**2 < B
assert 3**200*(N+1)**200 < 2**317*N**200
assert (8+F(133*152,10))*sum(A**i for i in range(151)) < 2**150
assert 151*152 < N
assert F(151*2**81,2**90-1) < 1
assert 107*90*sum(A**i for i in range(45)) < D1[2]
assert F(151*N,2**80-1) < F(4,1000)
assert F(755,1000) > F(3,4)
assert 2*N < 2**66
assert 1+F(8,1000)-F(755,1000) < F(N,N+1)
assert 5+F(8,1000)-F(4247,1000) < F(N,N+1)
assert 6+F(8,1000)-F(4247,1000) < F(2*N,N+2)
assert F(4247,1000)-F(4,1000) > F(106,25) > 4+F(1,5)
assert 5*N < 2**67
assert 5*3**66 < 2**(66+45)
assert 5*N*3**24 < (2**80-1)*2**25
print("bound D p q P Q floor(1000 times lower bound)")
check("initial",2**150,2**191-1,151)
check("high",extend(D1,150)+B,2**80-1,107)
check("short",D1[2],2**80-1,151)
check("one",extend(D3,150)+B,N,F(755,1000))
check("two",extend(D3,149)+B+extend(D4,75),N,F(4247,1000))
check("cut",extend(D3,144)+B+6*extend(D4,75),N,50)
check("last",D3[2]+9*extend(D4,75),N,151)
print("PASS")
