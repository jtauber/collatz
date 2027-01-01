"""Integer walk, word counts and exact determinant comparisons for Six75."""
from functools import cache
from fractions import Fraction as Q
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def replay(x):
    assert x % 2 and 2**71 <= x < 2**75
    s, f, y = 0, 0, x
    for i in range(6):
        assert y >= 2**71
        a = ((y+1) & -(y+1)).bit_length()-1
        z = 3**a * ((y+1) >> a) - 1
        l = (z & -z).bit_length()-1
        s, f, y = s+a, f+l, z >> l
        if i < 5:
            assert 305*f <= 179*s+1224
    assert s >= 91
    y, drop = x, None
    for j in range(3000):
        if y < 2**71 and drop is None:
            drop = j
        if y == 1:
            return s, drop, j
        y = (3*y+1)//2 if y % 2 else y//2
    raise AssertionError('late hit')


@cache
def sizes(k, width, s, f, right):
    if not k:
        return (1, 0) if right else (0, 1)
    direct, full = 1, 0
    for a in range(s+1, width-f):
        last = (179*a+1224)//305
        direct += last+a >= width
        for t in range(f+1, min(width-a, last+1)):
            if not right:
                assert t <= 29
            d, l = sizes(k-1, width, a, t, right)
            direct, full = direct+d, full+l
    return direct, full


def check():
    rows = (HERE/'six.txt').read_text().splitlines()
    xs = list(map(int, rows[1:]))
    lean = (HERE/'Six.lean').read_text().split('def sixStarts : List ℕ :=')[1].split(']')[0]
    assert xs == sorted(set(xs)) == list(map(int, re.findall(r'\d+', lean)))
    assert len(xs) == 567
    direct, full = sizes(3, 75, 0, 0, False)
    right, _ = sizes(2, 96, 3, 3, True)
    assert f'direct {direct} full {full} right {right} joined' in rows[0]
    assert 2**75 * 3**90 < 2**(128+90)
    print('Words', direct, full, right)
    s, drop, hit = zip(*map(replay, xs))
    assert max(drop) <= 1024
    print('List', len(xs), 'sum', sum(xs), 'maximum S6', max(s))
    print('Latest drop below 2^71', max(drop), 'latest visit to 1 (first hits)', max(hit))
    print('Sum of first hits', sum(hit))


def bracket(x):
    # log(x) = 2 atanh(t), positive series with geometric tail bound.
    t = Q(x-1, x+1)
    partial = 2*sum(t**i/i for i in range(1, 301, 2))
    return partial, partial + 2*t**301/(301*(1-t*t))


l2, u2 = bracket(2)
l3, u3 = bracket(3)


def jump(limit, a, b, c, d):
    assert a*d-b*c == 1 and c*u2 < d*l3
    gap = (a*l2-b*u3)*2**71
    assert limit < gap
    print('K >=', b+d, 'scaled upper and determinant lower', float(limit), float(gap))
    return b+d


def tail(n):
    h, cost = 1178508152627, 6580868245
    for _ in range(n):
        k = h//306
        cost += k
        h += 179*k-305
    return cost


def w(j):
    return 2972419+(tail(j-86) if j > 50 else 0)


def length(k, f):
    return next((j-1 for j in range(1, 145) if 144*f(j) >= j*k), 144)


def scalar():
    assert 306*75+179*90-305*6 == 37230 < 306*122
    k1 = jump(144, 630118245525664765, 397560349370386783, 6724555128221608268, 4242721909926539673)
    g = lambda j: 97+w(j-4)
    assert (length(k1, w), length(k1, g)) == (130, 134)
    k2 = jump(Q(2038, 324)+Q(4, 64)+Q(130, 2**51),
              123139092617126647266, 77692117359936589403, 202780263237295321099, 127940101513462006853)
    assert (length(k2, w), length(k2, g), length(k2, lambda j: 90+w(j-5)),
            length(k2, lambda j: 90+w(j-6))) == (138, 142, 143, 144)
    k3 = jump(Q(138, 2**51)+Q(4, 64)+Q(2, 16),
              325919355854421968365, 205632218873398596256, 12261796429850908150604, 7736332199829210068325)
    assert length(k3, w) == 144
    k4 = jump(Q(144, 2**51), 8558191802412312660447051101, 5399617844913267584627353565,
              4693379534815017050757210536, 2961192793318160248825795741)
    n = 144
    assert (65**n-41**n)*(231+8+58*111) <= 24*2**110*41**(n-1)
    assert 2**173*n*2**(110*58) < 2**9322
    b = 2954331+tail(n-51)
    assert 2**94 < b < 2**95
    assert 2**173*n*2**(95*58) < 2**5847
    c = 2961877+tail(n-54)
    assert 5399617844913267584627353565 < c < k4
    print('Restart bounds', b, c, 'final margin', k4-c)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    check()
    scalar()
