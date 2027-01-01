"""Direct comparisons of the two ways to sum (14). Run python3 -B pairs_trits.py."""
from collections import Counter, defaultdict
from itertools import combinations
from functools import lru_cache
from pairs import budgets, numerator, inverse, viable

if not __debug__:
    raise RuntimeError("Run without -O")


def sample(n, s):
    # A finite analogue of (10), with nonpositive terminal excess.
    for cut in combinations(range(1,s[n]+1),n):
        if any(abs(a-s[n]+s[n-i])>3 for i,a in enumerate(cut,1)):
            continue
        w = tuple(b-a for a,b in zip((0,)+cut,cut))
        debt = max([0]+[s[n]-s[n-i]-a for i,a in enumerate(cut,1)])
        weight = 4**(s[n]-sum(w))*16**(3-debt)
        y = 0
        for e in reversed(w):
            y = (3*y+1)*pow(2,-e,3**n) % 3**n
        yield w,weight,y


@lru_cache(None)
def details(g):
    return sum(g),numerator(g)


def probe(t,n,j,items,s):
    size = 3**(t+j)
    by_parent = defaultdict(list)
    for v,m,y in items:
        by_parent[y%3**j].append((v,m,y))
    stats = Counter()
    types = {}
    for x in range(size):
        if x%3 == 0:
            continue
        lifts = [x+d*size for d in range(3)]
        groups = defaultdict(lambda: [0]*3)
        mass = defaultdict(lambda: [0]*3)
        for w,y in viable(t,x,j):
            for v,m,target in by_parent[y]:
                g = w+v[:j]
                # Determine the successful child using the full suffix residue.
                good = [d for d,X in enumerate(lifts)
                        if (inverse(w,X)-target)%3**(j+1) == 0]
                assert len(good) == 1
                groups[g][good[0]] += m
                mass[g][pow(2,-v[j],3)] += m
        if not groups:
            continue
        labels = sorted(groups,key=details)
        for g in labels:
            pref = g[t:]
            total = debt = 0
            for i,e in enumerate(pref,1):
                total += e
                debt = max(debt,s[n]-s[n-i]-total)
            key = total,debt
            assert types.setdefault(key,mass[g]) == mass[g]
        pred = [sum(a[d] for a in groups.values()) for d in range(3)]
        whole = 3*sum(v*v for v in pred)-sum(pred)**2
        recovered = 0
        for i,g in enumerate(labels):
            sg,ng = details(g)
            for k in range(i,len(labels)):
                r = labels[k]
                sr,nr = details(r)
                b = sr-sg
                z,rem = divmod((ng<<b)-nr,size)
                assert not rem
                a,c = mass[g],mass[r]
                offset = 3*sum(a[l]*c[((l<<b)+z)%3] for l in range(3))-sum(a)*sum(c)
                direct = 3*sum(p*q for p,q in zip(groups[g],groups[r]))-sum(a)*sum(c)
                assert offset == direct
                mult = 1 if k==i else 2
                recovered += mult*offset
                stats['pairs'] += mult
                if abs(z)>2:
                    stats['far'] += mult
                    stats['positive' if offset>0 else 'negative' if offset<0 else 'zero'] += mult
                    # Square of the 3^j cylinder normalisation times parent mass.
                    stats['net'] += (3**j)*mult*offset
                    stats['absolute'] += (3**j)*mult*abs(offset)
        assert recovered == whole
    return stats


if __name__ == "__main__":
    s = budgets(5)
    print("n t ordered |z|>2 positive negative zero signed/absolute_far")
    for n in range(2,6):
        items = list(sample(n,s))
        for t in (1,2,3):
            data = Counter()
            for j in range(1,n):
                data.update(probe(t,n,j,items,s))
            print(n,t,*(data[k] for k in ('pairs','far','positive','negative','zero')),
                  f"{data['net']/max(1,data['absolute']):.7f}",flush=True)
    print("PASS")
