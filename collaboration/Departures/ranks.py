"""Enclosures of ranked odd density values, with rational controls at small depths."""
from heapq import nlargest
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
lift = run_path(str(Path(__file__).with_name("outgoing.py")))["exact_lift"]
unit = 1 << 64
scale = 10**9


def advance(old, err):
    q = len(old)
    m = 3*q
    out = [0]*m
    z = 1
    v = 0
    # Inverse doubling. Rounding costs less than two units in a full sweep.
    for _ in range(2*q+96):
        z = (z+(z % 2)*m)//2
        v = (v+(3*old[(2*z-1)//3 % q] if z%3==2 else 0))//2
        out[z] = v
    return out, 2*err+4


def ranked(t, den, err, n):
    # Round each quotient outwards BEFORE sorting. Changing the sort order
    # of nearly tied entries is harmless by monotonicity of the ranks.
    q = len(t)
    lo = nlargest(n*n, (t[z%q]*scale//(den*z) for z in range(1,2*q,2)))
    hi = nlargest(n*n, ((t[z%q]+err)*scale//(den*z)+1 for z in range(1,2*q,2)))
    return lo,hi


def main():
    old,err=[unit],0
    exact,den=[1],1
    print("n  ceil(n/2)  top n mean  top n^2 sum / n   (each pair in units of 10^-9)")
    for n in range(1,13):
        old,err=advance(old,err)
        lo,hi=ranked(old,unit,err,n)
        if n<=8:
            exact,den=lift(exact,den)
            assert all(x*den<=y*unit<=(x+err)*den for x,y in zip(old,exact))
            a,b=ranked(exact,den,0,n)
            assert all(x<=s<=t<=y for x,s,t,y in zip(lo,a,b,hi))
        k=(n-1)//2
        print(n,lo[k],hi[k],sum(lo[:n])//n,(sum(hi[:n])+n-1)//n,
              sum(lo)//n,(sum(hi)+n-1)//n)


if __name__=="__main__":
    main()
