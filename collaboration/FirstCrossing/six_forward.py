"""Independent forward progression check of six.py. No shared search code."""
from fractions import Fraction
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28000000000000000000
U = 5*N
scale = 10**6
target = 4240000


def rounded_charge(x, a):
    p = 3**a
    return -((-scale*N*(p-2**a))//(p*x))


def verify(w, h, stats):
    """Simulate each of the five transitions and the long piece's opening."""
    score = Fraction(0)
    for i, x in enumerate(w):
        y = x
        a = 0
        while y % 2:
            y = (3*y+1)//2
            a += 1
        if i != h:
            score += Fraction(N,x)*(1 if i == 5 else 1-Fraction(2,3)**a)
        if i == 5:
            assert a >= 25
            while not y % 2:
                y //= 2
            break
        dest = w[i+1]+int(i+1 == h)
        assert not y % 2 and y > dest
        while y > dest and y % 2 == 0:
            y //= 2
        assert y == dest
    if 25*score <= 106:
        return
    stats["score"] += 1
    if w[h] != min(w):
        return
    stats["minimum"] += 1
    assert y+1 < 2**80


def check(h):
    stats = Counter()
    upper = [U-1]*6
    # From 4.24 < sum of five terms <= 5N/n.
    upper[h] = (125*N-1)//106

    def go(x,step,count,edges):
        stats["nodes"] += 1
        j = len(edges)
        if j == 5:
            # At the opening of the long piece impose the congruence last.
            m = 1<<24
            i = (-((x[-1]+1)//2)*pow(step[-1]//2,-1,m)) % m
            while i < count:
                z = [v+i*d for v,d in zip(x,step)]
                verify(z,h,stats)
                i += m
            return
        seam = int(j+1 == h)
        for a in range(1,67):
            # x' + seam = (3^a(x+1) - 2^a)/2^(a+b). x' is odd.
            p = 3**a
            t = (x[-1]+1)*p - (1<<a)
            v = step[-1]*p
            tmax = t+(count-1)*v
            for b in range(1,45):
                m = 1<<(a+b)
                if (N+1+seam)*m > tmax:
                    break
                top = (upper[j+1]+seam)*m
                if top < t:
                    continue
                left = max(0, -((t-(N+1+seam)*m)//v))
                right = min(count-1,(top-t)//v)
                if left > right:
                    continue
                i = left+((((1+seam)*m-t-left*v)//2)*pow(v//2,-1,m))%m
                if i > right:
                    continue
                y = (t+i*v)//m-seam
                assert (t+i*v)%m == 0 and y%2
                z = [w+i*d for w,d in zip(x,step)]+[y]
                path = edges+[a]
                possible = (5-len(path)-int(h>len(path)))*scale
                if h != len(path):
                    possible += -((-scale*N)//y)
                for k, r in enumerate(path):
                    if k != h:
                        possible += rounded_charge(z[k],r)
                if possible > target:
                    go(z,[d*m for d in step]+[v],1+(right-i)//m,path)

    go([N+1],[2],1+(upper[0]-N-1)//2,[])
    print(h, stats["nodes"], stats["score"], stats["minimum"],flush=True)


if __name__ == "__main__":
    print("position nodes above_score with_minimum")
    for h in range(6):
        check(h)
    print("PASS: no exits")
