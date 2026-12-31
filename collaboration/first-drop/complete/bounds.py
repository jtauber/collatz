"""Read the 334-bit scan. Fractions throughout after reading exact hex floats."""
from fractions import Fraction as Q
from pathlib import Path
from replay import M,N,D,thresholds
from math import comb
from functools import lru_cache

HERE = Path(__file__).resolve().parent
C = thresholds()
A = 1<<48
H = 1<<16

def check(ok, label):
    if not ok:
        raise AssertionError(label)

def counts():
    v = [1]
    result = {}
    for i in range(1,350):
        v = [a+b for a,b in zip([0]+v,v+[0])]
        del v[i-C[i]+1:]
        if i >= M:
            result[i] = v
    return result

def read(path):
    sizes = counts()[M]
    rows = [[Q(0)]*16 for _ in sizes]
    data = iter(path.read_text().splitlines())
    for lo in range(0,D,D//4):
        check(next(data)==f"{lo} {lo+D//4}", "range")
        for z,row in enumerate(rows):
            j,*nums=next(data).split()
            check(int(j)==z and len(nums)==16, "row")
            for t,val in enumerate(nums):
                y=Q.from_float(float.fromhex(val))
                check(y>=0, "positive")
                row[t]+=y
    check(next(data,None) is None,"trailing data")
    return rows

@lru_cache(None)
def weights():
    sums=[0]*16
    for h in range(1,D):
        j=min((h&-h).bit_length()-1,15)
        sums[j]+=min((2*A-1)//(3*h)+1,2*A//H)+2*A//D
    return [Q(v,A) for v in sums]

def enclose(rows):
    sizes = counts()[M]
    ws=weights()
    for i,v in enumerate(ws):
        check(abs(rows[0][i]-v)<=v*Q(1,2**28),("unit column",i))
    result={}
    for z,row in enumerate(rows):
        for t in range(1,17):
            stride = 1<<(16-t)
            # Width as a probability, not relative to the fair probability.
            r = sum(row[16-t:])/sizes[z]
            w = sum(ws[16-t:])
            result[z,t] = stride*(Q(1,D)+r*(1+Q(1,2**28))+w*Q(1,2**32))
    return result

if __name__ == "__main__":
    errors=enclose(read(HERE/'columns.txt'))
    for z in range(1,17):
        print(z,*(f"{float(errors[z,t]*2**t):.9g}" for t in (1,2,4,8,16)))
    print("worst relative error past 9 zeros", max((float(v*H),z) for (z,t),v in errors.items() if z>=10 and t==16))
