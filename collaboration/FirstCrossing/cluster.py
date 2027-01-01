"""Exact suffix search for the five consecutive low starts in rises.md."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28*10**18
U = 5*N
cut = F(106,25)  # 4.24
powers = [3**i for i in range(67)]


def ceil(x,d):
    return -((-x)//d)


def score(y, edges):
    """y=x+1 at the first given low start. Charge the last start 1/x."""
    q = F(0)
    for a,b in edges:
        assert N+1 < y <= U
        assert y % (1 << (a+1)) == 1 << a
        q += F(N*(powers[a]-(1<<a)),powers[a]*(y-1))
        z = (y >> a)*powers[a]-1
        assert z % (1 << (b+1)) == 1 << b
        y = (z >> b)+1
    assert N+1 < y <= U and y % (1<<25) == 0
    return q+F(N,y-1), y


def possible():
    visits = [0]*5
    kept = [0]*5
    answers = []

    def take(low,step,count,edges):
        # y = x+1 runs through low + i*step for 0 <= i < count.
        k = len(edges)
        visits[k] += 1
        q,_ = score(low, edges)
        if q+(4-k) <= cut:
            return
        kept[k] += 1
        if k == 4:
            answers.append((low,step,count,edges))
            return
        # The previous y is 2^a (t + v i) / 3^a.
        for a in range(1,67):
            m = powers[a]
            for b in range(1,45):
                t = ((low-1)<<b)+1
                if (t<<a)>m*U:
                    break
                v = step<<b
                start = max(0,ceil((N+2)*m-(t<<a),v<<a))
                end = min(count-1,(U*m-(t<<a))//(v<<a))
                if start>end:
                    continue
                i = start+(-(t+start*v)*pow(v,-1,m))%m
                if i>end:
                    continue
                assert (t+i*v)%m == 0
                y = ((t+v*i)//m)<<a
                take(y,v<<a,(end-i)//m+1,((a,b),)+edges)

    s = 1<<25
    init = ceil(N+2,s)*s
    take(init,s,(U-init)//s+1,())
    return visits,kept,answers


def following(y):
    a = (y & -y).bit_length()-1
    z = (y >> a)*3**a-1
    b = (z & -z).bit_length()-1
    return a,b,(z >> b)


if __name__ == "__main__":
    assert U < 2**67
    assert U*3**66 < N*2**(66+45)
    assert U*3**24 < (2**80-1)*2**25
    visits,kept,rows = possible()
    print("visited",visits)
    print("kept",kept)
    tests = []
    for low,step,count,edges in rows:
        print("edges",edges,"first x",low-1,"step",step,"count",count)
        for i in range(count):
            x = low-1+i*step
            q,y = score(x+1,edges)
            if q>cut:
                a,b,z = following(y)
                print(" x",x,"floor(10^6 score)",int(10**6*q),"last x",y-1,
                      "last run",a,b,"next x",z)
                tests.append(x)
                assert z+1<2**80
    assert sorted(tests)==[30814346052954180703,31720401556147072095]
    print("PASS")
