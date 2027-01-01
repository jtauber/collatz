from math import *
from collections import defaultdict
def run(K,N=96, h=34):
    x=defaultdict(float)
    slots=1000
    for i in range(1,slots+1):
        z=1.500000001*(i*K/slots+1)
        if z>K: x[ceil(N*log2(z/K))]+=K/slots/2
    from functools import cache
    @cache
    def push(i):
        return ceil(N*log2(1.500000001*(2**(i/N)+1/K)))
    s=0
    for step in range(1,201):
        if step>=h:s+=sum(x.values())
        w=defaultdict(float)
        for i,v in x.items():
            w[push(i)]+=v/2
            if i>N:w[i-N]+=v/2
        x=w
    print(K,N,s,s*.494/3,sum(x.values()))
if __name__=='__main__':
    for k in (6,9,12,15,20,25,30,40):
        run(k)
