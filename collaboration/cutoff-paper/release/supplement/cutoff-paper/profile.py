"""Small independent checks for profile.md, with Python's standard library."""
from collections import Counter
from math import ceil, erf, exp, floor, inf, log, log2, pi, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

alpha, mu = log2(3), 2-log2(3)
gamma, ln2 = mu/alpha, log(2)
periods = [inf, 1, alpha, alpha+1, 21*alpha+34]


def first_entries(N, R):
    ans = Counter()
    for x in range(1, N+1):
        t = j = 0
        y = x
        while y > R:
            assert t < 1000
            j += y % 2
            y = (3*y+1)//2 if y % 2 else y//2
            t += 1
        assert x*3**j <= y*2**t
        ans[y,t,j] += 1
    return ans


def exact_checks():
    """Boundary cells at zero and both sides of zero occur in these tests."""
    cells = boundary = above = folds = 0
    for N, R in [(3**6, 12), (4096, 19), (8192, 64), (15625, 99)]:
        initial = first_entries(N, R)
        enlarged = first_entries(2*N, R)
        for y,t,j in enlarged:
            if y*2**t <= N*3**j:
                assert enlarged[y,t,j] == initial[y,t,j]
                cells += 1
                boundary += y*2**t == N*3**j
            else:
                above += initial[y,t,j] > 0
        for a,b in [(1,0), (0,1), (1,1), (3,7), (21,34)]:
            grouped = {}
            divisor = 3**a * 2**b
            for y,t,j in initial:
                # Fold by exact rational comparisons. Negative representatives allowed.
                top, bottom = y*2**t, N*3**j
                step = 0
                while top > bottom:
                    bottom *= divisor
                    step -= 1
                while top*divisor <= bottom:
                    top *= divisor
                    step += 1
                assert top <= bottom < top*divisor
                pair = t+step*b, j-step*a
                n = a*t+b*j
                assert n == a*pair[0]+b*pair[1]
                assert grouped.setdefault((y,n), pair) == pair
                folds += 1
    assert min(cells,boundary,above) > 0
    print("Nonpositive-phase cells stable on doubling N", cells,
          "including equality", boundary, "positive-phase hits", above)
    print("Exact scalar representatives checked", folds)


def volume(d, Q):
    return 4*sqrt(2)/(3*mu*ln2)*(d**1.5-max(0., d-Q*ln2)**1.5)


def cdf(d):
    return erf(sqrt(d))-2*sqrt(d/pi)*exp(-d)


def curve(x, Q):
    lo, hi = 0., 1.
    while volume(hi,Q) < x:
        hi *= 2
    for _ in range(65):
        mid = (lo+hi)/2
        if volume(mid,Q) < x:
            lo = mid
        else:
            hi = mid
    d = hi
    return d, (cdf(d)-2**(-Q)*cdf(max(0., d-Q*ln2)))/(1-2**(-Q))


def compare_integrals():
    """Integrate vertical phase slices at fixed v. Independent of gamma formula."""
    error = 0.
    for Q in periods:
        for x in (.125, 1, 4, 12, 48):
            d, mass = curve(x,Q)
            step = sqrt(2*d)/16384
            vol = prob = 0.
            for k in range(16384):
                v = (k+.5)*step
                u = min(Q, (d-v*v/2)/ln2)
                vol += u
                prob += exp(-v*v/2)*(1-2**(-u))
            error = max(error, abs(2*step*vol/mu-x),
                        abs(2*step*prob/(sqrt(2*pi)*(1-2**(-Q)))-mass))
    assert error < 1e-6
    print("25 area and probability comparisons, max absolute error below 0.000001")
    print("x     pair      J         tau       tau+J     21tau+34J")
    for x in (1,4,12,48):
        print(f"{x:<4}", " ".join(f"{curve(x,Q)[1]:.7f}" for Q in periods))


def lattice_checks():
    """Sum top scores directly, over a box containing every relevant superlevel set."""
    print("Largest absolute difference between top lattice mass and limit")
    print("Three phase offsets, two margins, five clocks and four list lengths")
    for root in (16,64,256,1024):
        worst = 0.
        for offset in (-.94,-.5,0.):
            for h in (0.,.0625):
                # Translate the centre to t=0. The best 4*root scores all have d<3.
                points = []
                for t in range(-ceil(3*root/gamma), ceil(3*root/gamma)+1):
                    v = gamma*t/root
                    j0 = ceil((offset+t-h)/alpha)
                    for j in range(j0,j0+4):
                        u = h-offset-t+alpha*j
                        d = u*ln2 + v*v/2
                        if d < 3:
                            points.append((d,u))
                points.sort()
                for Q in periods:
                    values = [exp(-d) for d,u in points if u < Q]
                    assert len(values) >= 4*root
                    scale = mu*ln2/(sqrt(2*pi)*(1-2**(-Q))*root)
                    for length in (1, root//8, root, 4*root):
                        # Remove the common 2**h as in (8).
                        estimate = sum(values[:length])*scale
                        target = curve(length/root,Q)[1]
                        worst = max(worst, abs(estimate-target))
        print(f"sqrt(L)={root:4d}  {worst:.7f}")


if __name__ == "__main__":
    exact_checks()
    compare_integrals()
    lattice_checks()
