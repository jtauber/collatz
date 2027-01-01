"""Small exact checks for the three lifts, with the old histograms as controls."""
from collections import Counter, defaultdict
from pathlib import Path
from math import log, ceil, exp
from fractions import Fraction


def levels(maximum):
    old = [0]
    for n in range(1, maximum+1):
        m = 3**n
        costs = [999]*m
        # Starting at the cheapest permitted first letter, consider all
        # candidates that can improve the incumbent. No orbit scan.
        for x in range(1,m):
            if x % 3 == 0:
                continue
            e = 3-x%3
            z = ((x << e)-1)//3
            best = 4*n
            while e+n-1 < best:
                best = min(best,e+old[z % len(old)])
                z = 4*z+1
                e += 2
            costs[x] = best
        if n >= 2:
            yield n-1,old,costs
        old = costs


def table(old,new):
    rows = defaultdict(Counter)
    for x,c in enumerate(old):
        if c != 999:
            kind = tuple(sorted(new[x+i*len(old)]-c for i in range(3)))
            rows[c][kind] += 1
    return rows


types = ((1,2,4),(1,2,3),(1,2,2),(1,1,2),(1,1,1))


def prefixes(n, old, score, previous, previous_score, marks0, marks1):
    # Independent formula (2). Forward sparse state enumeration from the
    # parent minimum table, including ALL costs c and c+1, in reverse order.
    # A state is a bitset of terminal trits at one fixed lift.
    minmarks, plusmarks = [], []
    for x,c in enumerate(old):
        bits = [0,0]
        if x % 3:
            for e in range(3-x%3, c-n+3, 2):
                z = ((x << e)-1)//3
                if n == 1:
                    if e-c in (0,1):
                        bits[e-c] |= 1 << (z%3)
                    continue
                q = len(old)//3
                y = z % q
                u = previous[y]
                if e+u > c+1:
                    continue
                assert e+u >= c
                assert previous_score[y] <= score[x] or e+u > c
                for extra,source in enumerate((marks0,marks1)):
                    slot = e+u+extra-c
                    if slot <= 1:
                        for k in range(3):
                            if source[y] & (1 << k):
                                r = (k+(-1)**(u+extra)*(z//q)) % 3
                                bits[slot] |= 1 << r
            assert bits[0]
            vals = []
            for j in range(3):
                def hit(slot, trits):
                    return any(bits[slot] & (1 << k) and
                               (k+(-1)**(c+slot)*j)%3 in trits for k in range(3))
                vals.append(1 if hit(0,(2,)) else
                            2 if hit(0,(1,)) or hit(1,(2,)) else
                            4 if x in (len(old)-1,(len(old)-1)//2) else 3)
            assert tuple(sorted(vals)) == types[score[x]+1]
            assert bits[0].bit_count() == vals.count(1)
        minmarks.append(bits[0])
        plusmarks.append(bits[1])
    return minmarks,plusmarks


def main():
    previous = previous_score = marks0 = marks1 = None
    a,b = 1.6,1.7
    for _ in range(60):
        h = (a+b)/2
        if h*log(h)-(h-1)*log(h-1) < log(3):
            a = h
        else:
            b = h
    r = (a-1)/a
    data = defaultdict(Counter)
    path = Path(__file__).parent.parent/'SplitConverse'/'counts.txt'
    for line in path.read_text().splitlines()[1:]:
        n,u,v,_,_ = map(int,line.split())
        data[n][u] = v
    def mass(n):
        return sum(r**c*v for c,v in data[n].items())/(a-1)**n
    print('n parent_count 124 123 122 112 111  floor_d  min_tail_J_+2  threshold  mean_J_tilt')
    tests, parents, checked, least = 0,0,0,None
    by_depth, selected, reversals, convex = {}, [], [], []
    for n,old,new in levels(13):
        by_depth[n] = old
        # Count parents satisfying (8) for all 3**k simultaneous lifts.
        for k in range(1,min(n,4)+1):
            source = by_depth[n+1-k]
            good = [x for x,c in enumerate(source) if c < 999 and
                    max(new[x::len(source)])-c <= int(a*k)]
            if good:
                selected.append((n+1-k,k,len(good),good[0]))
            if k == 1:
                assert len(good) == sum(6-sum(new[x+j*len(old)]-c for j in range(3))==3
                                        for x,c in enumerate(old) if c<999)
        d = a*n+1.5*log(n+1)/log(a/(a-1))
        row = table(old,new)
        assert Counter(x for x in new if x!=999)==+data[n+1]
        freqs = sum(row.values(), Counter())
        assert not set(freqs).difference(types) and freqs[types[0]] == 2
        parents += sum(freqs.values())
        if n <= 9:
            score = [6-sum(new[x+i*len(old)]-c for i in range(3))
                     if c!=999 else None for x,c in enumerate(old)]
            marks0,marks1 = prefixes(n,old,score,previous,previous_score,marks0,marks1)
            previous,previous_score = old,score
            checked += sum(freqs.values())
        B = sum(count*r**c*sum(r**i for i in kind)
                for c,v in row.items() for kind,count in v.items())
        assert abs(B/(a-1)**(n+1)-mass(n+1))<1e-12
        last = None
        for c,v in sorted(row.items()):
            mean = Fraction(sum((6-sum(k))*count for k,count in v.items()),sum(v.values()))
            if last is not None and mean < last:
                reversals.append((n,c-1,last,c,mean))
            last = mean
        # Difference between the separate losses and the weighted slope.
        bn = [sum(r**j for j in word) for word in types]
        speed = a+1.5*log((n+2)/(n+1))/log(a/(a-1))
        kn = [sum((speed-j)*r**j for j in word) for word in types]
        def terms(c,kind):
            x = 1+d-c
            i = types.index(kind)
            h = max(0,ceil(x))
            weight = r**c/(a-1)**n
            psi = sum((x-j)*r**j for j in range(h))
            slope = sum(r**j for j in range(h))
            return weight*(a-1-bn[i])*psi,weight*kn[i]*slope
        parts = [(count,terms(c,kind)) for c,v in row.items() for kind,count in v.items()]
        loss,slope = (sum(count*pair[j] for count,pair in parts) for j in (0,1))
        convex.append((n,loss,slope,loss/slope))
        vals = []
        for s in range(ceil(d+2),max(row)+1):
            t = sum((v for k,v in row.items() if k>=s),Counter())
            size = sum(t.values())
            value = Fraction(sum((6-sum(k))*v for k,v in t.items()),size)
            vals.append((value,s))
            tests += 1
            if least is None or value < least[0]:
                least = (value,n,s)
        tick = .25
        m = sum(count*exp(tick*c)*(6-sum(k)) for c,v in row.items()
                for k,count in v.items())/sum(exp(tick*c)*sum(v.values()) for c,v in row.items())
        print(n,sum(freqs.values()),*(freqs[k] for k in types),int(d),
              *min(vals,default=('-','-')),f'{m:.6f}')
    print('n loss slope loss/slope')
    for n,x,y,z in convex:
        print(n,f'{x:.8f}',f'{y:.8f}',f'{z:.8f}')
    print('Positive counts in (8) through depth 13 for k=1..4')
    print('m k count first_residue')
    for line in selected:
        print(*line)
    print('Strict drops in same-cost mean (n,c,mean,c+1,mean)')
    for line in reversals:
        print(*line)
    print('parent cells',parents,'trit checks',checked,'nonempty tails',tests)
    print('least tail average',least[0],'n',least[1],'s',least[2])


if __name__ == '__main__':
    main()
