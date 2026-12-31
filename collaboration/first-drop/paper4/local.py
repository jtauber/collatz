"""Check the local two-bit gain certificates with Python integers alone."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def counts(n):
    barrier, p, k, row = [0], 1, 0, 1
    for t in range(1,n+4):
        if p < 1<<t:
            k += 1
            p *= 3
        barrier.append(k)
        if t <= n-2:
            row = (row ^ (row << 1)) & (-1 << k)
    return barrier, row


def label(y):
    # Starting at time n-2, decode suffix and three future parities.
    word = []
    for _ in range(5):
        word.append(y % 2)
        y = (3*y+1)//2 if y%2 else y//2
    return (1 if sum(word[2:]) < 2 else -1) if word[:2] == [1,0] else 0


def check(n, lo, hi, base):
    m = n-2
    c,row = counts(n)
    k = c[n]
    require(c[n-1:n+4] == [k-1,k,k,k+1,k+2], "tie")
    parities = tuple(row>>j & 1 for j in (k-2,k-1,k))
    require(parities in [(1,0,0),(0,0,1)], "exactly one odd extreme")
    extreme = k-2 if parities[0] else k
    require(0 < base+lo <= base+hi < 1<<m, "window")
    require(m > 20, "rejection length")
    # The low m bits suffice to test the first m steps. Start the longer
    # iterations only after a short cheap rejection test.
    hot = {w:set() for w in (1,3,5,7)}
    changes = {w:[[] for _ in range(32)] for w in hot}
    lift = pow(3,k-1,32)
    delta = -pow(3,-k,32) % 32
    survivors = []
    for u in range(lo,hi+1):
        a = 0
        y = (base+u) % (1<<20)
        for t in range(1,21):
            a += y%2
            y = (3*y+1)//2 if y%2 else y//2
            if a<c[t]:
                break
        else:
            a = 0
            y = base+u
            for t in range(1,m+1):
                a += y%2
                y = (3*y+1)//2 if y%2 else y//2
                if a<c[t]:
                    break
            else:
                require(a != extreme, "extreme cell can change")
                survivors.append((u,a,y%32))
                if a!=k-1:
                    continue
                for j in range(32):
                    z = (y + lift*delta*j) % 32
                    for w in hot:
                        diff = label(z + 4*w*lift) - label(z)
                        if diff:
                            hot[w].add(j)
                            changes[w][j].append((u+1,diff))
    print("n k parities",n,k,parities)
    print("window",lo,hi,"surviving (offset, weight, state mod 32)",survivors)
    marks = {z for u,a,z in survivors if a == k-1}
    simple = {(3*z+1+d)%32 for z in marks for d in (0,4,16,28)}
    require(simple == hot[3 if k%2 == 0 else 1], "residue formula")
    bounds = []
    for w,edges in hot.items():
        runs = [i for i in range(32) if all((i+t)%32 in edges for t in range(27))]
        require(runs, "no 27-edge run")
        costs = []
        for events in changes[w]:
            hist = Counter()
            level, start = 0, lo
            for point, diff in events+[(hi+2,0)]:
                hist[level] += point-start
                level += diff
                start = point
            require(sum(hist.values()) == hi-lo+2, "histogram")
            costs.append(hi-lo+2-max(hist.values()))
        best,i = max((min(costs[(j+t)%32] for t in range(27)),j) for j in runs)
        bounds.append(best)
        print("width",w,"uncovered edges",sorted(set(range(32))-edges),
              "run starts at",i,"placements >=",best)
    return min(bounds)


def check_steps():
    # Independently check all 32 residue effects and all shifts,
    # including the proposed pattern of eight residues.
    pattern = {1,12,23,2,9,20,31,10}
    for k in range(1,9):
        for w in (1,3,5,7):
            covered = set()
            for s in range(32):
                hits = set()
                for j in range(32):
                    y = s - pow(3,-1,32)*j
                    if label(y%32) != label((y + 4*w*3**(k-1))%32):
                        hits.add(j)
                if (w*3**k)%8 == 3:
                    require(hits == {(3*s+1+d)%32 for d in (0,4,16,28)}, "single mark")
                if s in pattern:
                    covered.update(hits)
            require(any(all((j+t)%32 in covered for t in range(28)) for j in range(32)),
                    "eight residues")
    # A run can be translated to begin at zero. For eight marks, each
    # class must contribute two, since one covers at most four edges.
    options = []
    for r in range(4):
        zs = [z for z in range(32) if (3*z+1)%4 == r]
        required = set(range(r,27,4))
        options.append([pair for pair in combinations(zs,2)
                        if required <= {(3*z+1+d)%32 for z in pair for d in (0,4,16,28)}])
    other = {2,3,5,6,13,16,24,27}
    def orbit(zs):
        return {frozenset((z+i)%32 for z in zs) for i in range(32)}
    found = set()
    for choice in product(*options):
        found.update(orbit(sum(choice,())))
    require(len(found)==64 and found == orbit(pattern) | orbit(other), "two orbits")
    print("All local shifts checked. Eight-mark sets",len(found),"pairs",options)


def family(extra, K=4096):
    # Compute the stopping barrier and all endpoint parities anew.
    f = [(3**i).bit_length()-1 for i in range(K+6)]
    end = {f[i]:i for i in range(K+6)}
    a = [0]*(K+6)
    row = 1
    k = 0
    for t in range(f[-1]+1):
        if t in end:
            a[k] = (row >> k) & 1
            k += 1
        row = (row ^ (row << 1)) & (-1 << k)
    dates = []
    missing = []
    for i in range(6,K-3):
        if a[i] and f[i+5]-f[i] == 7:
            t = f[i]
            dates.append((t-1,t+2,t+5))
            if a[i-1:i+5] == [0,1,1,1,1,1]:
                missing.append(dates[-1])
    require(all(extra.intersection(triple) for triple in missing), "exception")
    print("triples",len(dates),"of which parity misses",missing)


if __name__ == '__main__':
    check_steps()
    dates = set()
    for line in Path(__file__).with_name('local.tsv').read_text().splitlines():
        if line.startswith('#') or not line:
            continue
        n,lo,hi,base = (int(s,0) for s in line.split())
        value = check(n,lo,hi,base)
        require(value >= {4275:11232,5630:1796}.get(n,1), 'claimed placement minimum')
        dates.add(n)
    family(dates)
    print("PASS")
