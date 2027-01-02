"""Finite controls for doubling.md. Run python3 -B doubling.py."""
from fractions import Fraction
from math import isqrt
from outgoing import exact_lift, step
from ranks import advance, unit

if not __debug__:
    raise RuntimeError("Enable assertions")

SCALE = 10**18
OUT = 10**12  # print in millionths


def rounding(lo, hi):
    return lo//OUT, -(-hi//OUT)


def selected(a, n, t):
    # epsilon=1/10; the short prefix uses odd-step time.
    v, total = a, 0
    for j in range(1, isqrt(n)+1):
        v, d = step(v)
        total += d
        if 4*total > 7*j:
            return False
    # The long test uses shortcut time, including the original site.
    v = a
    odd = 0
    for _ in range(t):
        if v % 2:
            odd += 1
            v = (3*v+1)//2
        else:
            v //= 2
    return 10*odd >= 9*n


def bit_test(a, n, t):
    pos = []
    for i in range(t):
        if a % 2:
            pos.append(i)
            a = 3*a+1
        a //= 2
    return (10*len(pos) >= 9*n and len(pos) > isqrt(n)
            and all(4*pos[i] <= 7*i for i in range(1, isqrt(n)+1)))


def below(n, x, y, err, exact, i, j):
    # Test n*x <= y. Resolve interval overlaps by rational data if available.
    certain, possible = n*(x+err) <= y, n*x <= y+err
    if certain != possible and exact is not None:
        value = n*exact[i] <= exact[j]
        return value, value
    return certain, possible


def scan(n, row, err, nxt, new_err, exact, exact_next):
    q = len(row)
    t = q.bit_length()-1
    low = high = 0
    count, units = 0, 0
    total = [0, 0]
    drops = [0, 0]
    sib = [0, 0]
    for a in range(1, 2*q, 2):
        v = row[a % q]
        w = 3*v - 2*row[(2*a) % q] - row[(4*a) % q]
        low += (w-3*err)*SCALE//(4*a*unit)
        high += (w+3*err)*SCALE//(4*a*unit)+1
        keep = selected(a, n, t)
        if t > 7*isqrt(n)//4 and n <= 9:
            assert keep == bit_test(a, n, t)
        if not keep:
            continue
        count += 1
        total[0] += v*SCALE//(a*unit)
        total[1] += (v+err)*SCALE//(a*unit)+1
        u = (3*a+1)//2
        assert step(a) == (u, 1)
        v1 = nxt[u % (3*q)]
        v2 = nxt[(2*u) % (3*q)]
        # Enclose the identity 2 rho'(u) - rho'(2u) = 3 rho(a).
        assert 2*v1-(v2+new_err) <= 3*(v+err)
        assert 2*(v1+new_err)-v2 >= 3*v
        certain, possible = below(n, v2, v1, new_err, exact_next,
                                  (2*u) % (3*q), u % (3*q))
        if certain:
            drops[0] += 3*v*SCALE//((3*a+1)*unit)
        if possible:
            drops[1] += 3*(v+err)*SCALE//((3*a+1)*unit)+1
        if a % 3 == 0:
            continue
        units += 1
        b = 4*a+1 if a % 3 == 1 else 16*a+5
        assert b % 3 and step(b)[0] == u and step(b)[1] > 1
        other = row[b % q]
        certain, possible = below(n, other, v, err, exact, b % q, a % q)
        if certain:
            sib[0] += v*SCALE//(a*unit)
        if possible:
            sib[1] += (v+err)*SCALE//(a*unit)+1
    return (n, q, count, units, *rounding(low, high), *rounding(*total),
            *rounding(*drops), *rounding(*sib))


def inverse_control(old, den, nxt, den2):
    # Check every chain through one full valuation period and sum its tail.
    q = len(old)
    period = 2*q
    for z in range(1, 6*q, 2):
        for h in range(3):
            block = 0
            for j in range(1, period+1):
                u = (z << (j+h))-1
                if u % 3 == 0:
                    block += 3*old[(u//3) % q]*(1 << (period-j))
            assert block*den2 == nxt[(z << h) % (3*q)]*den*((1 << period)-1)
    # P on one period via the two successive signed differences.
    a = sum(Fraction(3*nxt[z % (3*q)]-2*nxt[2*z % (3*q)]-nxt[4*z % (3*q)], 4*z)
            for z in range(1, 6*q, 2))
    b = 0
    for z in range(1, 6*q, 2):
        b += Fraction(3*(nxt[z % (3*q)]-nxt[2*z % (3*q)]), 4*z)
        b += Fraction(nxt[2*z % (3*q)]-nxt[4*z % (3*q)], 4*z)
    assert a == b


def check_entries():
    # Off-ray edge count for simple paths up to their first periodic vertex.
    # Includes direct early entrance to a later site and subsequent coincidences.
    tests = entrants = 0
    for head in (7, 27, 41, 97, 871, 6171):
        sites = [head]
        while sites[-1] != 1:
            sites.append(step(sites[-1])[0])
        assert len(set(sites)) == len(sites)
        edges = dict(zip(sites[1:-1], sites[:-2]))
        for source in range(1, 1024, 2):
            tests += 1
            hits = 0
            a = source
            while a != 1:
                b = step(a)[0]
                hits += int(b in edges and edges[b] != a)
                a = b
            assert hits <= 1
            entrants += hits
    print("off-ray pairs, competing entrances", tests, entrants)


def persistent(rows):
    print("n H floor; mass for (57) and for minimum over n,n+1,n+2 in millionths")
    for n in range(1,11):
        H = n*3**n//2**n
        sums = [0]*4
        for a in range(1,H+1,2):
            u = (3*a+1)//2
            choices = []
            for row, err in rows[n+1:n+4]:
                v = row[u%len(row)]-n*row[(2*u)%len(row)]
                choices.append((max(0, v-n*err), max(0, v+err)))
            for j, bounds in enumerate((choices[0], tuple(map(min, zip(*choices))))):
                sums[2*j] += bounds[0]*SCALE//(u*unit)
                sums[2*j+1] += bounds[1]*SCALE//(u*unit)+1
        print(n, H, *rounding(*sums[:2]), *rounding(*sums[2:]))


def main():
    check_entries()
    row, err = [unit], 0
    rows = [(row, err)]
    nums, den = [1], 1
    print("epsilon=1/10 A=0; each mass pair gives lower and upper millionths")
    print("n q size units P_lo P_hi mask_lo mask_hi J_lo J_hi sibling_lo sibling_hi")
    for n in range(13):
        nxt, ne = advance(row, err)
        exact = nums if n <= 8 else None
        if n < 8:
            new, nd = exact_lift(nums, den)
            assert all(x*nd <= v*unit <= (x+ne)*nd for x, v in zip(nxt, new))
            if n < 5:
                inverse_control(nums, den, new, nd)
            nums, den = new, nd
        if n:
            print(*scan(n, row, err, nxt, ne, exact, nums if n < 8 else None))
        row, err = nxt, ne
        rows.append((row, err))
    persistent(rows)


if __name__ == "__main__":
    main()
