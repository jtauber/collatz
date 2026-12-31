"""Integer controls for Large first-exit trees. Requires Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb


def step(x):
    a = 3*x+1
    v = (a & -a).bit_length()-1
    return a >> v, v


def walk(x, Y):
    """Odd steps, with a guard against assuming that a finite path exits."""
    seen, vals, path = set(), [0], [x]
    while x <= Y:
        if x in seen:
            return None
        seen.add(x)
        x, v = step(x)
        path.append(x)
        vals.append(vals[-1]+v)
    return path, vals


def cover(k, v):
    # Precompute the small covering sets independently of Y.
    rows = {}
    for rest in combinations(range(v+1, 2*k+14), k-2):
        times = (0, v)+rest
        if any(8*3**i > 3*2**times[i] for i in range(1, k)):
            continue
        num = sum(3**(k-1-i)*2**u for i, u in enumerate(times))
        residue = num % 3**k
        rows[residue] = min(rows.get(residue, (10**6,)), (times[-1], num, times))
    assert set(rows) == {r for r in range(3**k) if r % 3}
    print('cover', k, v, len(rows), max(row[0] for row in rows.values()))
    return rows


def pad(r, Y):
    assert r >= 11 and r % 2 and r % 3 and Y >= r << 19
    k = 4
    s = (Y*81//r).bit_length()-1
    if 5*r*2**s < 3*Y*81:
        k, s = 5, s+2
    assert 3*Y*3**k <= 5*r*2**s <= 5*Y*3**k
    pair = []
    for v in (4, 6):
        end, num, times = TABLE[k, v][(r << s) % 3**k]
        x, rem = divmod((r << s)-num, 3**k)
        assert not rem and x % 2 and Y < 2*x <= 2*Y and s-end >= 4
        # Independently follow every shortcut step and record the odd dates.
        w, dates = x, []
        for i in range(s):
            if w % 2:
                assert r < w <= Y
                dates.append(i)
                w = (3*w+1)//2
            else:
                w //= 2
        assert w == r and tuple(dates) == times and step(x)[1] == v
        pair.append(x)
    return k, s, pair


def pad_edges():
    counts = Counter()
    for r in range(11, 1200, 2):
        if r % 3 == 0:
            continue
        for s in (25, 26, 34, 85):
            for num, den in ((1,81), (5,243), (2,81)):
                centre = num*(r << s)//den
                for shift in (-1, 0, 1):
                    Y = centre+shift
                    if Y >= r << 19:
                        counts[pad(r, Y)[0]] += 1
        counts[pad(r, r << 19)[0]] += 1
    print('padding on both sides of switches', sorted(counts.items()))


def census(Y):
    # Top octave masses and full tree sizes. Tabulate without any hypothesis.
    allx, p, q, pc, qc = (Counter() for _ in range(5))
    n4, n6 = 0, 0
    for x in range(1,Y+1,2):
        v = step(x)[1] if 2*x > Y else 0
        n4 += v == 4
        n6 += v == 6
        res = walk(x, Y)
        if res is None:
            continue
        path, times = res
        label = (path[-1],len(times)-1,times[-1])
        allx[path[-1]] += 1
        if v in (4,6):
            (p if v==4 else q)[path[-1]] += 1
            (pc if v==4 else qc)[label] += 1
    cross = sum(p[y]*q[y] for y in p)
    exact = sum(pc[j]*qc[j] for j in pc)
    m,y = max((min(p[z]*n6,q[z]*n4), z) for z in allx)
    assert m*m <= cross*n4*n6 and cross <= 2*m and exact <= cross
    if Y==3076:
        assert allx[3077]==max(allx.values())==407
        assert (p[3077],q[3077],n4,n6,cross,exact)==(13,6,48,12,78,1)
    if Y==3077:
        assert cross==0 and max(allx.values())==15
    print('cap',Y,'sizes',n4,n6,'largest tree',max(allx.values()),
          'shared max numerator',m,'of',n4*n6,'at',y if m else '-',
          'pairs',cross,exact)


def transfer(x, Y, T):
    H = Y >> 22
    assert Y >= 2**32 and 1 <= T < Y.bit_length() and Y <= x << T
    path, times = walk(x,Y)
    q = next(q for q,u in enumerate(path) if u <= H)
    t,u = times[q],path[q]
    assert t <= T and (q == 0 or u % 3)
    r = u if u%3 else 4*u+1
    if q:
        assert x*3**q <= u*2**t <= (x+(t<<22))*3**q
    a,b,pair = pad(r,Y)
    k,s = len(times)-1,times[-1]
    direct = []
    for xp in pair:
        route,clocks = walk(xp,Y)
        assert route[a]==r and clocks[a]==b
        assert route[a+1:]==path[q+1:]
        direct.append((route[-1],len(clocks)-1,clocks[-1]))
    y,K,S = direct[0]
    assert direct[1]==direct[0] and y==path[-1]
    assert (K,S)==(k-q+a,s-t+b+2*(r!=u))
    dk,ds=k-K,s-S
    assert abs(dk)<=T+5 and abs(ds)<=T+40
    if q:
        # Exact test of |ds - log2(3) dk| <= 26.
        left = 2**max(ds,0)*3**max(-dk,0)
        right = 2**max(-ds,0)*3**max(dk,0)
        assert left <= right<<26 and right <= left<<26
    else:
        assert -5 <= dk <= -4
    return u,r,(y,k,s),(y,K,S),pair


def lifts():
    # A controlled initial climb gives an exit even at very large Y.
    cases=Counter()
    for d in (48,49,60,61,80,81,120,121,160,161):
        base=(1<<d)-1
        Y=1<<(d+23)
        H=Y>>22
        T=d+20
        old,new=Counter(),Counter()
        images={4:{},6:{}}
        roots={base}
        if base%3:
            for j in range(1,26):
                x,rem=divmod((base<<j)-1,3)
                if rem==0 and H < x <= Y:
                    roots.add(x)
        for x in sorted(roots):
            u,r,i,o,pair=transfer(x,Y,T)
            old[i]+=1
            new[o]+=1
            cases['high' if x>H else 'unit' if x%3 else 'converted']+=1
            for v,w in zip((4,6),pair):
                assert images[v].setdefault(w,o)==o
        assert len(new)==1 and sum(old.values())==sum(new.values())
        if d==49:
            print('example',Y,'inputs',len(roots),'distinct labels',len(old),
                  'image',next(iter(new)),'padded starts',pair)
    print('successful transports',sorted(cases.items()))


def strip_certificate():
    from fractions import Fraction as F
    a, b = F(15849,10000), F(317,200)
    assert 2**15849 < 3**10000 and 3**200 < 2**317
    w, R = F(29,250), F(1401,1000)
    def lo(t):
        return t-t**3/6
    def hi(t):
        return lo(t)+t**5/120
    assert (lo(w)/hi((b-1)*w))**200 > R**317
    assert hi(b*w)/(2*R*lo((a-1)*w)) < F(77,80)
    assert 77**200*2**11 < 80**200
    print('strip constants r > 1.401, lambda < 77/80 < 2^(-11/200)')


def in_strip(j,q,l):
    return 2**(j+l) <= (3**q << 23) and 3**q <= 2**(j+l+2)


def high_words(t,l):
    # Odd initial bit. The first prefix outside the strip forces all
    # remaining bits to be zero, hence exactly one completion to count.
    live = {1:1}
    done = 0
    for j in range(1,t):
        nxt = Counter()
        for q,mult in live.items():
            if in_strip(j,q,l):
                nxt[q] += mult
                nxt[q+1] += mult
            else:
                done += mult
        live = nxt
    return done + sum(live.values())


def by_last_one(t,l):
    # Independent sum by final odd position. Count words beginning in
    # one, with all prefixes valid through the final one. Compute the
    # band from bit lengths (3**q is never a power of two for q>=1).
    levels = [(3**q).bit_length()-1 for q in range(t+1)]
    count, prefixes = 1, {1:1}
    for j in range(1,t):
        ok = {q:v for q,v in prefixes.items()
              if j+l-23 <= levels[q] < j+l+2}
        count += sum(ok.values())   # append the last one here, then zeros
        # Both next-bit choices remain possible before a later last one.
        keys=set(ok) | {q+1 for q in ok}
        prefixes={q:ok.get(q-1,0)+ok.get(q,0) for q in keys}
    return count


def strip_examples():
    # Compare against full enumeration, testing every date through
    # the last odd position rather than stopping at the first failure.
    cases=0
    for t in range(1,14):
        for l in range(22):
            good=0
            for w in range(1,2**t,2):
                count=0
                for j in range(w.bit_length()):
                    if not in_strip(j,count,l):
                        break
                    count += (w >> j)&1
                else:
                    good+=1
            assert good == high_words(t,l)
            cases+=1
    print('strip prefix cases',cases)
    for n,exponent in [(256,8),(329,12),(512,23),(1024,51)]:
        pieces=[high_words(n-l-1,l) for l in range(22)]
        assert pieces==[by_last_one(n-l-1,l) for l in range(22)]
        exceptional=sum(pieces)
        short=16*(n+1)*(1+(n<<22))
        assert ((exceptional+short)<<exponent) < (1<<(n-1))
        print('bits',n,'short',short,'long',exceptional,
              'fraction < 2^(-%d)'%exponent)


def parity():
    # Count by the last odd position, including position zero. At each j
    # compare the binomial expression with all binary prefixes of length n.
    checks=0
    for n in range(1,16):
        for loss in (1,3,6,23):
            actual=0
            for w in range(1,1<<n):
                j=w.bit_length()-1
                if 3**(w.bit_count()-1)*2**loss >= 2**j:
                    actual+=1
            expected=sum(comb(j,q) for j in range(n) for q in range(j+1)
                         if 3**q*2**loss >= 2**j)
            assert actual==expected
            checks+=1
    print('last odd position counts',checks)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    TABLE={(k,v):cover(k,v) for k in (4,5) for v in (4,6)}
    pad_edges()
    parity()
    strip_certificate()
    strip_examples()
    lifts()
    for Y in (3076,3077,24576,98304,196608,393216):
        census(Y)
    print('PASS')
