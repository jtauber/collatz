"""Six low starts with one transition ending at n+1. Integer intervals only."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28*10**18
U = 5*N
cut = F(106,25)
pow3 = [3**i for i in range(67)]


def ceil(x,d):
    return -((-x)//d)


def solve(h):
    """h is the position of n. Position 5 starts the long piece."""
    visits = [0]*6
    kept = [0]*6
    answers = []

    def step(y, stride, count, edges):
        pos = 5-len(edges)
        visits[pos] += 1
        # The represented starts are increasing in y. For each of the
        # five charged starts retain the best possible term on this suffix.
        z = y
        score = F(0)
        for i, (a,b) in enumerate(edges,pos):
            assert N+1 < z <= U and z % (2<<a) == 1<<a
            if i != h:
                score += F(N*(pow3[a]-(1<<a)),pow3[a]*(z-1))
            t = (z >> a)*pow3[a]-1
            assert not (t % (1<<b))
            z = (t >> b)+1-(i+1 == h)
        assert N+1 < z <= U and z % (1<<25) == 0
        if h != 5:
            score += F(N,z-1)
        if score+pos-(h < pos) <= cut:
            return
        kept[pos] += 1
        if pos == 0:
            answers.append((y,stride,count,edges))
            return
        # Require the preceding start t to lie in the same box.
        end_value = y-1+(pos == h)
        for a in range(1,67):
            m = pow3[a]
            for b in range(1,45):
                t = (end_value << b)+1
                if t << a > U*m:
                    break
                v = stride << b
                left = max(0,ceil((N+2)*m-(t<<a),v<<a))
                right = min(count-1,(U*m-(t<<a))//(v<<a))
                if left > right:
                    continue
                i = left+(-(t+left*v)*pow(v,-1,m))%m
                if i > right:
                    continue
                assert (t+i*v)%m == 0
                step(((t+i*v)//m)<<a, v<<a, (right-i)//m+1, ((a,b),)+edges)

    d = 1<<25
    init = d*ceil(N+2,d)
    step(init,d,(U-init)//d+1,())
    return visits, kept, answers


def test(h, y, edges):
    w = []
    charge = F(0)
    for i, (a,b) in enumerate(edges):
        w.append(y-1)
        assert N+1 < y <= U and y % (2<<a) == 1<<a
        if i != h:
            charge += F(N*(pow3[a]-(1<<a)),pow3[a]*(y-1))
        t = (y >> a)*pow3[a]-1
        assert t % (1<<b) == 0
        y = (t >> b)+1-(i+1 == h)
    w.append(y-1)
    assert N+1 < y <= U and y % (1<<25) == 0
    if h != 5:
        charge += F(N,y-1)
    if charge <= cut or min(w) != w[h]:
        return False
    a = (y & -y).bit_length()-1
    t = (y >> a)*pow3[a]-1
    nxt = t//(t & -t)
    return nxt >= 2**80-1


if __name__ == "__main__":
    for h in range(6):
        visits, kept, answers = solve(h)
        print(h, "calls",sum(visits), "retained",kept, "members",sum(row[2] for row in answers),flush=True)
        possible = 0
        for y, stride, count, edges in answers:
            for i in range(count):
                if test(h,y+i*stride,edges):
                    possible += 1
        assert not possible
    print("PASS: no exits")
