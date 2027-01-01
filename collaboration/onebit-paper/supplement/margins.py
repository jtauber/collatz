"""Integrated accuracy gain at a tied date, conditional on the tied count."""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path


def powers(n, k):
    row = [1]
    costs = [1]
    for r in range(1, n+1):
        row = [a+b if 3**j > 2**r else 0
               for j,(a,b) in enumerate(zip([0]+row,row+[0]))]
        costs.append(sum(row[max(0,k-n+r):k+1]))
        assert 0 < costs[-1] <= 2*costs[-2]

    def radius(z):
        length = 0
        for r in reversed(range(n+1)):
            q,z = divmod(z,costs[r])
            length += q<<r
        return length

    @lru_cache(None)
    def total(r,z):
        # sum of radii at integer budgets 0,...,z with lengths <= 2**r
        if r < 0 or z < 0:
            return 0
        c = costs[r]
        q,t = divmod(z,c)
        ans = (c*q*(q-1)//2+q*(t+1)) << r
        if q:
            ans += q*total(r-1,c-1)
        return ans+total(r-1,t)

    # Independent optimisation for small budgets.
    opt = [0]
    for z in range(1,257):
        opt.append(max((1<<r)+opt[z-v] for r,v in enumerate(costs) if v<=z))
        assert opt[z] == radius(z)
        assert total(n,z) == sum(opt)

    def gain(v):
        assert v > 0
        return 4*v + 2*(total(n,(v-1)//2)+total(n,(v-2)//2))

    return radius,gain,costs[-1]


def report(n,k,counts):
    B = 2**n
    radius,gain,N = powers(n,k)
    assert N == sum(counts)
    labels = [1,-1,1,-1,1,1,-1,-1]
    for w in [1,3,5,7]:
        endpoints = volume = 0
        for i in range(8):
            a,b = [sum(counts[8*t+j]*labels[(3**k*(i-j+h))%8]
                        for h in range(w) for j in range(8)) for t in (0,1)]
            if a*b >= 0:
                continue
            v = min(abs(a),abs(b))
            r = radius((v-1)//2)
            assert 4+2*r <= B
            endpoints += 4+2*r
            volume += gain(v)
        probability = Fraction(volume,8*B*w*N)
        assert 0 <= probability <= 1
        print(n,w,N,endpoints,volume,probability*10**23//1)


if __name__ == "__main__":
    print("n w N endpoints score_sum floor(10^23 * conditional_gain_bound)")
    for line in Path(__file__).with_name("split.txt").read_text().splitlines():
        if line.startswith("bins 70 "):
            n,k,_,d,u,*counts = map(int,line.split()[1:])
            assert (d,u) == (0,0)
            report(n,k,counts)
