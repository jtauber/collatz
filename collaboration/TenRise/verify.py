"""Replay the numerical inputs to Frontier.lean. Run with Python 3.10+."""
from functools import cache
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def read(lines):
    pairs = lines[0].split()[1:]
    return dict(zip(pairs[::2], map(int, pairs[1::2]))), list(map(int, lines[1:]))


def trace(x):
    y, s = x, 0
    starts, counts = [x], [0]
    for _ in range(10):
        while y % 2:
            y = (3*y+1)//2
            s += 1
        while y % 2 == 0:
            y //= 2
        starts.append(y)
        counts.append(s)
    return starts, counts


def price(x, b, goal, cap):
    y, s = trace(x)
    low = 2**(b-6)
    cut = 48*low
    return (x % 2 and low <= x < cut and min(y[1:3]) >= cut and min(y[3:10]) >= 256*low
            and s[7] <= cap and s[10] >= goal)


def hit(x):
    for i in range(1025):
        if x == 1:
            return i
        x = (3*x+1)//2 if x % 2 else x//2
    raise AssertionError("late hit")


def sizes(b, goal, k, cap):
    # Count words by their last two indices, without using residues or buckets.
    @cache
    def left(i, s, f):
        if i > k:
            return 0, 1
        direct, full = 1, 0
        for a in range(s+1, min(b-f, cap+1)):
            last = (179*a-(739 if i >= 3 else 0))//305
            direct += a+last >= b
            for t in range(f+1, min(last+1, b-a)):
                d, l = left(i+1, a, t)
                direct += d
                full += l
        return direct, full

    @cache
    def right(i, s, f):
        count = 1
        if i <= 9:
            end = goal+9
            for a in range(s+1, min(end-f, cap+1 if i <= 7 else end)):
                last = (179*a-739)//305
                # search.cpp retains every opening with an admissible close.
                count += last > f
                for t in range(f+1, min(end-a, last+1)):
                    count += right(i+1, a, t)
        return count
    return (*left(1, 0, 0), right(k+1, (305*k+739+178)//179, k))


def check_counts(stats):
    assert sizes(*(stats[key] for key in ('bits', 'target', 'split', 'cap'))) == tuple(
        stats[key] for key in ('direct', 'full', 'right'))


def verify():
    stats, xs = read((HERE/'starts.txt').read_text().splitlines())
    check_counts(stats)
    listing = (HERE/'Prefix.lean').read_text().split('def xs : List ℕ :=')[1].split(']')[0]
    assert xs == sorted(set(xs)) == list(map(int, re.findall(r'\d+', listing)))
    assert len(xs) == stats['possible'] == 205
    assert all(price(x, 44, 70, 59) for x in xs)
    times = list(map(hit, xs))
    assert 2**44*3**69 < 2**(85+69)
    assert 3**69 < 2**110
    print('Words', stats['direct'], stats['full'], stats['right'])
    print('List', len(xs), 'sum', sum(xs), 'maximum S10', max(trace(x)[1][10] for x in xs))
    print('First hits of 1, maximum', max(times), 'sum', sum(times))
    if len(sys.argv) > 1:
        for b in (17, 18, 19):
            goal, cap = b+1, b
            want = {x for x in range(2**(b-6)+1, 3*2**(b-2), 2) if price(x, b, goal, cap)}
            for k in (5, 6, 7):
                cmd = [sys.argv[1], *map(str, (b, goal, k, cap))]
                stats, got = read(subprocess.check_output(cmd, text=True).splitlines())
                check_counts(stats)
                # The fast walk can report a hit before all nine landings.
                assert want == {x for x in got if price(x, b, goal, cap)}
            print('Brute force', b, 'bits, splits 5, 6 and 7, exact hits', len(want))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    verify()
