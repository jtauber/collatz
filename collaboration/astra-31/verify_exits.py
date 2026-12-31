"""Finite controls for confined.md, synchronised.md and two-scale.md (Python 3.10+).
Run with python3 -I -B collaboration/astra-31/verify_exits.py. Standard library only.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product, zip_longest
from math import comb


def step(x):
    v = 3*x+1
    b = v & -v
    return v//b, b.bit_length()-1


def forward(x, Y):
    """Stop at a repeat or the first odd value strictly above Y."""
    seen, s = set(), 0
    while x <= Y and x not in seen:
        seen.add(x)
        x, v = step(x)
        s += v
    return None if x <= Y else (x, len(seen), s)


def first_letters():
    for residue, modulus, v in [(5, 32, 4), (21, 128, 6)]:
        assert [x for x in range(1, modulus, 2) if step(x)[1] == v] == [residue]
    # Each affine pair (a,b) represents a+b*j. Both coefficients must agree.
    for a, word in [(8037, (4, 1, 7)), (7957, (6, 5, 1))]:
        b = 8192
        path = [(a, b)]
        for v in word:
            c, d = 3*a+1, 3*b
            assert c % (2 << v) == (1 << v) and d % (2 << v) == 0
            a, b = c >> v, d >> v
            path.append((a, b))
        assert (a, b) == (53, 54) and sum(word) == 12
        assert all(c <= path[0][0] and d <= path[0][1] for c, d in path)
        print("  affine coefficients", path)
    hit = (2270045, 36, 57)
    for x in (2178917, 2178837):
        assert forward(x, 2178917) == hit
    assert 2**hit[1] < 2178917**4
    print("  cap 2178917, joint exit and clocks", hit, "(early)")


def exit_tables(Y):
    """Traverse the inverse trees of all possible exits, with no depth cutoff."""
    labels = {}
    for y in range(Y+1+Y%2, (3*Y+1)//2+1, 2):
        pending = [(y, 0, 0)]
        while pending:
            u, k, s = pending.pop()
            v, b = 1, 2*u
            while b <= 3*Y+1:
                if b % 3 == 1:
                    x = (b-1)//3
                    assert x not in labels
                    labels[x] = y, k+1, s+v
                    pending.append((x, k+1, s+v))
                v, b = v+1, 2*b
    return labels


def landing_checks():
    """Compute two layers of first-landing restrictions in opposite directions."""
    Y = 2**18
    print("  lower cap  common cells  cross pairs   biggest cell (a,k,s), counts")
    for M in (1,5,11,31,101):
        down = {4:{}, 6:{}}
        for v,r,step_size in [(4,5,32), (6,21,128)]:
            for x in range(Y//2+r,Y+1,step_size):
                z, s, seen = x, 0, set()
                while z>M and z not in seen:
                    seen.add(z)
                    z, w = step(z)
                    s += w
                    if 8*z>3*Y:
                        break
                if z<=M:
                    down[v][x] = z,len(seen),s
        up = {4:{}, 6:{}}
        todo = [(a,a,0,0) for a in range(1,M+1,2)]
        visited = set()
        while todo:
            z,a,k,s = todo.pop()
            assert z not in visited
            visited.add(z)
            for w in range(1, (3*Y+1).bit_length()+1):
                b = z << w
                if b>3*Y+1:
                    break
                if b%3!=1:
                    continue
                x = (b-1)//3
                if x>M and x<=3*Y//8:
                    todo.append((x,a,k+1,s+w))
                elif x>Y//2 and w in up:
                    assert x not in up[w]
                    up[w][x] = a,k+1,s+w
        assert down==up
        c, d = (Counter(up[v].values()) for v in (4,6))
        shared = c.keys() & d.keys()
        assert shared
        biggest = max(shared,key=lambda q:(c[q]*d[q],q))
        pairs = sum(c[q]*d[q] for q in shared)
        print(f"{M:11d} {len(shared):13d} {pairs:12d}   {biggest} {c[biggest]} {d[biggest]}")


def histograms(Y, labels, direct=False):
    counts, sizes = [], []
    for r, m in [(5, 32), (21, 128)]:
        population = range(r+m*((Y//2-r)//m+1), Y+1, m)
        sizes.append(len(population))
        if direct:
            hist = Counter(forward(x, Y) for x in population)
            del hist[None]
        else:
            hist = Counter(lab for x, lab in labels.items() if 2*x>Y and x%m==r)
        counts.append(hist)
    return sizes, counts


def label_checks():
    large = (3076, 3077, 24576, 98304, 196608, 393216, 786432, 1572864)
    caps = [*range(33,700), *large]
    cells, sources = [0,0], [0,0]
    print("  cap    population4 population6  exit_only  both_clocks   late_clocks")
    for Y in caps:
        labels = exit_tables(Y)
        sizes, counts = histograms(Y, labels)
        assert histograms(Y, labels, True) == (sizes, counts)
        for i in range(2):
            cells[i] += len(counts[i])
            sources[i] += sum(counts[i].values())
        if Y in large:
            c, d = counts
            endpoints = []
            for group in counts:
                end = Counter()
                for (y,k,s),freq in group.items():
                    end[y] += freq
                endpoints.append(end)
            same = sum(v*endpoints[1][y] for y,v in endpoints[0].items())
            total = sum(v*d[lab] for lab,v in c.items())
            late = sum(v*d[lab] for lab,v in c.items() if 2**lab[1] >= Y**4)
            assert 0<=late<=total<=same<=sizes[0]*sizes[1]
            print(f"{Y:8d} {sizes[0]:12d} {sizes[1]:11d} {same:10d} {total:12d} {late:13d}")
        del labels
    print("  caps", len(caps), "cells", cells, "exiting starts", sources)


def eligible(x):
    power = 1
    for j in range(1, x.bit_length()-1):
        if x % 2:
            power *= 3
            x = (3*x+1)//2
        else:
            x //= 2
        if power <= 2**j:
            return False
    return True


def short_intervals(Y, n):
    """Independent residue construction. Keep prefixes with low interim gain too."""
    old, out = [(1, Q(0), Q(2*Y))], {}
    for k in range(1,n+1):
        p = 3**k
        new = []
        for den0, b0, u0 in old:
            den = den0*2
            # A continuation of length n-k can multiply gain by at most (3/2)^(n-k).
            while den*2**(n-k) < 3**n:
                b = b0+Q(p//3, den)
                u = min(u0, Y*Q(p,den)+b)
                if u>Y:
                    new.append((den,b,u))
                    if p>den:
                        r = b.numerator*pow(b.denominator,-1,p) % p
                        z = Y+1+(r-Y-1)%p
                        if z%2==0:
                            z += p
                        while z<=u:
                            out[z] = max(out.get(z,0), Q(p,den*z))
                            z += 2*p
                den *= 2
        old = new
    return out


def distance(xs, ys):
    return sum(abs(x-y) for x,y in zip_longest(sorted(xs,reverse=True),
               sorted(ys,reverse=True),fillvalue=0))


def split(w):
    return [x/2 for x in w for _ in range(2)]


def short_checks():
    caps = [*range(3,170),242,243,244,728,729,730,2186,2187,2188,6561,19683]
    entries = 0
    for Y in caps:
        n = 0
        while 3**(n+1)<=Y:
            n += 1
        tables = []
        for X in (Y,2*Y):
            all_w, short, seeds = {}, {}, {}
            for x in range(1,X+1,2):
                lab = forward(x,X)
                if lab is None:
                    continue
                y,k,s = lab
                w = Q(3**k, 2**s*y)
                all_w[y] = max(w,all_w.get(y,0))
                if eligible(x):
                    seeds[y] = max(w,seeds.get(y,0))
                if k<=n:
                    short[y] = max(w,short.get(y,0))
            assert short == short_intervals(X,n)
            assert all(max(short.get(y,0),seeds.get(y,0))==w for y,w in all_w.items())
            entries += len(short)
            tables.append((all_w.values(),short.values(),sum(seeds.values())))
        (a,b,c),(d,e,f) = tables
        assert f <= c+sum(Q(1,x) for x in range(Y+1,2*Y+1) if x%2 and eligible(x))
        assert distance(d,split(a)) <= distance(e,split(b))+c+f
    print("  short profiles",2*len(caps),"entries", entries)


def suffix_checks():
    counts = Counter()
    for n in range(1,11):
        s = 2*n+2
        for cut in combinations(range(1,s),n-1):
            partial = (0,)+cut+(s,)
            counts['all'] += 1
            v = s-partial[-2]
            if v not in (4,6):
                continue
            if all(2**(s-partial[n-j]) >= 4*3**j for j in range(1,n+1,2)):
                assert all(8*3**j <= 3*2**(s-partial[n-j]) for j in range(1,n+1))
                counts[v] += 1
    print("  compositions",counts['all'],"barrier passes",counts[4],counts[6])
    assert (counts['all'],counts[4],counts[6]) == (395693,23625,8513)
    # Exact negative-binomial decrement ratios used in confined (6).
    def pm(b,u):
        return Q(comb(u-1,b-1),2**u)
    for b in range(2,35):
        for u in range(b+1,4*b+1):
            assert pm(b,u-1)/pm(b,u) == Q(2*(u-b),u-1)
            assert pm(b-1,u-1)/pm(b,u) == Q(2*(b-1),u-1)
    # Wren's grouped kernel bound. Test every output residue and every input
    # class at three small tail lengths, separately for each prefix total.
    tests = 0
    for d in (1,2,3,4):
        for l in range(d,3*d+1):
            nums = [sum(3**i*2**(l-s) for i,s in enumerate(cut+(l,)))
                    for cut in combinations(range(1,l),d-1)]
            assert len(set(nums)) == len(nums)
            for t in (1,2,3):
                for r in range(3**(d+t)):
                    pre = Counter((2**l*r-b)//3**d % 3**t for b in nums
                                  if (2**l*r-b)%3**d==0)
                    assert max(pre.values(),default=0)*3**(d+t) <= max(nums)+3**(d+t)
                    tests += 1
    print("  grouped residue cases",tests)


def barrier_probability(v,n):
    """Exact finite survival over unbounded valuations via first failures."""
    after = {v:1}
    loss = Q(0)
    cap = (4*3**n).bit_length()
    for j in range(3,n+1,2):
        edge = (4*3**j).bit_length()-1
        row = {}
        value = previous = 0
        for s in range(v+2,cap+1):
            previous += after.get(s-2,0)
            value += previous
            if s<=edge:
                loss += Q(value,2**s)
            else:
                row[s] = value
        after = row
    return Q(1,2**v)-loss


def peak_cdf(u, n):
    """Probability of no crossing of 1/u in n odd steps. All comparisons exact."""
    # The cut at each date is the largest integer s with 2^s < u*3^j.
    cuts = []
    top = u.numerator
    for _ in range(n):
        top *= 3
        cuts.append(((top-1)//u.denominator).bit_length()-1)
    max_extra = cuts[-1]-n
    if max_extra<0:
        return Q(1)
    # Row counts at s=j+i. If i>max_extra no later crossing is possible.
    row = [1]+[0]*max_extra
    failures = 0
    for j,c in enumerate(cuts,1):
        tot = 0
        for i,num in enumerate(row):
            tot += num
            if j+i<=c:
                failures += tot << (cuts[-1]-j-i)
                row[i] = 0
            else:
                row[i] = tot
    return 1-Q(failures,2**cuts[-1])


def peak_enclosure(n, lo, hi):
    edges = [lo,hi]
    for j in range(1,n+1):
        p = 3**j
        s = ((p*hi.numerator-1)//hi.denominator).bit_length()-1
        if s>=j and lo<Q(2**s,p)<hi:
            edges.append(Q(2**s,p))
    edges.sort()
    area = sum((b-a)*peak_cdf((a+b)/2,n) for a,b in zip(edges,edges[1:]))
    upper = area/(hi-lo)
    # sqrt(3)/(2*sqrt(2)-1) < 948/1000, by squaring twice.
    r = Q(948,1000)
    assert 9*r*r>3 and (9*r*r-3)**2>32*r**4
    # Separate calculation on shortcut time. For a state after s bits with
    # j successes, a success at s+1 kills precisely if u*3^(j+1)>2^(s+1).
    # Strict crossing puts a breakpoint in the interval ending there.
    # Generate the subdivision again, this time in order of bit count.
    alt_edges = {lo,hi}
    j = 1
    for bit in range(1,(3**n).bit_length()+1):
        while j<=n and (hi.denominator<<bit) >= hi.numerator*3**j:
            j += 1
        if j>n:
            break
        if bit>=j and Q(1<<bit,3**j)>lo:
            alt_edges.add(Q(1<<bit,3**j))
    assert sorted(alt_edges)==edges
    alternate = sum((b-a)*peak_bits(b,n) for a,b in zip(edges,edges[1:]))
    assert area == alternate
    divisor = 2 if hi>Q(1,16) else (4 if hi>Q(1,144) else 12)
    assert hi*divisor**2 <= 1
    return upper-r**n/divisor,upper,len(edges)-1


def peak_bits(u,n):
    # Value at the right endpoint uses strict crossing. Count in reverse
    # through the binary tree, dropping states which cannot possibly hit.
    S = (u.numerator*3**n//u.denominator).bit_length()-1
    if S<n:
        return Q(1)
    powers = [u.numerator*3**i for i in range(n+1)]
    # At date S no subsequent success can cross. At date s the minimum
    # successes j to allow a future crossing satisfies j>=n-(S-s).
    future = [0]*(n+1)
    first = n
    for s in range(S-1,-1,-1):
        bound = u.denominator << (s+1)
        while first and powers[first] > bound:
            first -= 1
        # first = largest safe number of successes at s+1 (or n).
        # A halving/even step leaves the success count unchanged.
        for j in range(max(0,n-S+s),min(first,s,n-1)+1):
            future[j] += (1 << (S-s-1)) if j+1>first else future[j+1]
    return 1-Q(future[0],1<<S)


def peak_checks():
    # Separate shortcut-bit calculation at odd observation times.
    # After an odd input, each further parity bit is fair. The j-th return
    # to odd occurs at the j-th success. A crossing needs s <= cuts[-1].
    for n in (12,15,17,21,30):
        for u in (Q(1,250), Q(1,201), Q(1,160)):
            safe = {0:Q(1)}
            fail = Q(0)
            for s in range(1, (3**n).bit_length()+1):
                row = Counter()
                for j,p in safe.items():
                    row[j] += p/2
                    if 3**(j+1)*u>2**s:
                        fail += p/2
                    elif j+1<n:
                        row[j+1] += p/2
                safe = row
            assert peak_cdf(u,n)==1-fail
    bounds = {}
    for tag,lo,hi in [('b0',Q(1,250),Q(1,160)), ('b4',Q(3,32),Q(3,16)),
                      ('b6',Q(3,128),Q(3,64))]:
        bounds[tag] = print_enclosure(tag,lo,hi,320)
    assert bounds['b4'][0]*bounds['b6'][0] > Q(85757361,10**8)
    assert bounds['b4'][1]*bounds['b6'][1] < Q(85757365,10**8)
    assert 1-bounds['b0'][1] >= Q(4263584987,10**12)
    assert 1-bounds['b0'][0] <= Q(4263588146,10**12)


def print_enclosure(tag,lo,hi,n):
    lower,upper,cells = peak_enclosure(n,lo,hi)
    scale = 10**12
    a = (lower*scale)//1
    b = -((-upper*scale)//1)
    print(f"  {tag}: n={n}, position intervals={cells}")
    print(f"  {a}/{scale} <= {tag} <= {b}/{scale}")
    assert 1-hi<lower<upper<1
    return Q(a,scale),Q(b,scale)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("python3 -I -B collaboration/astra-31/verify_exits.py")
    first_letters()
    suffix_checks()
    for v in (4,6):
        value = barrier_probability(v,401)
        assert value>Q(1,2**v)*(1-Q(12,2**v))
        print(f"  v={v} through 401, rounded {float(value):.14f}")
    peak_checks()
    short_checks()
    landing_checks()
    label_checks()
    print("Finite checks passed. No asymptotic or external theorem tested.")

