"""Check six witnesses for papers 342, 347, 349 and 358. Run with Python 3 and c++.
Candidate search uses doubles. Every acceptance test below uses integers only.
"""
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run without -O")

M = 3**11
D = 10**22
Q = 100
# paper, gamma or s in hundredths, theta in hundredths
TESTS = [(347,53,0), (349,90,25), (349,99,30), (342,81,0),
         (358,29,0), (358,36,0)]


def scaled(num, den, lower):
    """Enclose D times the positive 100th root of num/den."""
    a = num*D**Q
    lo, hi = 0, 2*D
    assert den*hi**Q > a
    while hi-lo > 1:
        mid = (hi+lo)//2
        if den*mid**Q <= a:
            lo = mid
        else:
            hi = mid
    assert den*lo**Q <= a < den*hi**Q
    return lo if lower else hi


def check(paper, p, theta, x):
    mask = paper == 358
    lower = paper == 342 or (mask and p == 29)
    assert len(x) == M and min(x) >= 0 and max(x) > 0
    units = [u for u in range(M) if u%3 and
             not (mask and u%27 in (20, 26))]
    assert all(v == 0 for u,v in enumerate(x)
               if u%3 == 0 or (mask and u%27 in (20, 26)))
    if not (mask and lower):
        assert min(x[u] for u in units) > 0

    # For 347 divide the row by 2^(457/1000), via a separate
    # lower-rounded right side. For 349 absorb (9/20)^(-theta).
    rhs = D
    if paper == 347:
        rhs = 13726800000000000000000  # 1.37268 < 2^.457
        assert rhs**1000 < 2**457 * D**1000
    if mask:
        even = scaled(1, 2**p, lower)
        odd = scaled(3**p, 2**p, lower)
    else:
        cap = 8 if lower else 100
        w = [scaled(3**p * 20**theta, 2**(p*v) * 9**theta, lower)
             for v in range(1, cap+1)]
        if paper == 349:
            w[0] = (9*w[0]+19)//20
        # The omitted terms sum to the final weight / (2^gamma - 1).
        # gamma >= 1/2, so three times that weight is an upper bound.
        assert p >= 50 and cap > 1
        tail = 0 if lower else 3*w[-1]*max(x)
    choose = min if lower else max
    lifts = [choose(x[j], x[j+M//3], x[j+2*(M//3)]) for j in range(M//3)]
    smallest = None
    for u in units:
        if mask:
            y = even*x[2*u % M]
            if u%3 == 2:
                y += odd*lifts[((2*u-1)//3) % (M//3)]
        else:
            y = tail
            for v, weight in enumerate(w, 1):
                z = (u << v) % M
                if z%9 in (4,7):
                    y += weight*lifts[(z-1)//3]
        gap = y - rhs*x[u] if lower else rhs*x[u] - y
        assert gap >= 0 and (not x[u] or gap > 0), (paper, p, u, gap)
        if x[u] and (smallest is None or gap < smallest):
            smallest = gap
    print(paper, p, theta, len(units), sum(v > 0 for v in x), smallest, flush=True)


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/'search'
        src = Path(__file__).with_name('bellman_search.cpp')
        run(['c++', '-O3', '-std=c++17', str(src), '-o', str(exe)], check=True)
        print('paper p theta rows positive min_positive_row_slack')
        for paper, p, theta in TESTS:
            raw = check_output([str(exe), str(paper), str(p), str(M)])
            check(paper, p, theta, list(map(int, raw.split())))
