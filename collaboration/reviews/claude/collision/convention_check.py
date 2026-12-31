# Energy at depth 2 and 3 under Tao's convention B = sum 3^{i-1} 2^{-d_i} versus
# the reversed-power convention X = sum 3^{n-i} 2^{-d_i} (mod 3^n), letters 2^-e.
from collections import defaultdict
from itertools import product
def energies(n, L=26):
    M=3**n; inv=pow(2,-1,M)
    pa=defaultdict(float); pb=defaultdict(float)
    for w in product(range(1,L), repeat=n):
        p=2.0**-sum(w); d=0; a=b=0
        for i,e in enumerate(w,1):
            d+=e; t=pow(inv,d,M)
            a=(a+3**(i-1)*t)%M; b=(b+3**(n-i)*t)%M
        pa[a]+=p; pb[b]+=p
    return M*sum(v*v for v in pa.values()), M*sum(v*v for v in pb.values())
for n in (1,2,3):
    print(n, energies(n, 26 if n<3 else 22))
