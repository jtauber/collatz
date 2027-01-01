"""Small independent checks for occupation.md. Only integers and rationals."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
levels = runpy.run_path(str(root/'SplitBoundary/lifts.py'))['levels']
source = runpy.run_path(str(root/'SplitConverse/test.py'))
a,b,barrier = (source[t] for t in ('a','b','barrier'))


def thresholds(n):
    lo,hi = barrier(n)
    assert int(lo)==int(hi) and int(n*a)==int(n*b) and int(n*a)<n*a
    return int(lo),int(n*a)


def histograms(N):
    costs = [[0]]
    for i,old,new in levels(N):
        if i==1:
            costs.append(old)
        costs.append(new)
    return costs


def cover(costs):
    # For every budget and every prefix cell, use its cheapest word.
    # This gives the strongest comparison among words for that cell.
    tests = strict = active = 0
    for n,D in enumerate(costs[1:],1):
        peak = max(x for x in D if x<999)
        for j in range(1,n):
            d = costs[j]
            m = len(d)
            pop = 2*3**(n-j-1)
            freq = Counter(h for h in costs[n-j] if h<999)
            tails = {k:sum(v for l,v in freq.items() if l>=k)
                     for k in range(-4*n,4*n+1)}
            for s in range(n,peak+1):
                for x,y in enumerate(d):
                    if y==999:
                        continue
                    count = sum(w>=s for w in D[x::m])
                    rhs = tails[s-y-4]
                    assert count*pop <= rhs*(len(D)//m)
                    active += rhs<pop
                    strict += count*pop < rhs*(len(D)//m)
                    tests += 1
    print('conditional cylinder bounds: all, nontrivial RHS, strict',tests,active,strict)


def visits(n,H,costs):
    # Stop at ANY prefix, without requiring that a continuation exist.
    cap = [H]+[thresholds(j)[1]+H for j in range(1,n+1)]
    limit = cap[n]
    m = 3**n
    best = [0]*m
    inverse = [pow(2,-s,m) for s in range(limit+1)]
    stopped = Counter()
    direct = [[None]+[999]*(3**j-1) for j in range(n+1)]

    def forward(j,S,x,h):
        if j==n:
            return
        for t in range(S+1,limit+1):
            # F_w(0) = sum 3^(k-1) 2^(-S_k) with first letter outermost.
            image = (x+3**j*inverse[t]) % m
            z = image % (3**(j+1))
            direct[j+1][z] = min(direct[j+1][z],t)
            hit = t<=cap[j+1]
            if hit:
                stopped[h+1] += F(1,3**(j+1))
                for y in range(z,m,3**(j+1)):
                    best[y] = max(best[y],h+1)
            forward(j+1,t,image,h+hit)
    forward(0,0,0,0)
    for j in range(1,n+1):
        assert direct[j][1:]==[t if t<=limit else 999 for t in costs[j][1:]]

    @lru_cache(None)
    def backward(j,S,y):
        if j==n or not y%3:
            return 0
        out = 0
        for e in range(3-y%3,limit-S+1,2):
            z = (((y<<e)-1)//3) % 3**(n-j-1)
            out = max(out,int(S+e<=cap[j+1])+backward(j+1,S+e,z))
        return out

    assert best==[backward(0,0,y) for y in range(m)]
    freq = Counter(best[y] for y in range(m) if y%3)
    for k in range(1,n+1):
        assert F(sum(f for t,f in freq.items() if t>=k),m)<=stopped[k]
    return [freq[i] for i in range(n+1)]


def bridge(costs):
    @lru_cache(None)
    def hit(t,u):
        return sum(c<=u for c in costs[t])

    @lru_cache(None)
    def keep(t,u):
        # 1/rho, with the factor of three cancelled by cell counts.
        return F(hit(t,u),sum(hit(t-1,u-e) for e in range(1,u+1)))

    print('depth budget all_words covered_cells chord_words fraction_product_at_least_1/2')
    observed = {}
    for n in range(1,len(costs)):
        s = thresholds(n)[0]
        words = chord = few = modified = 0
        mass = weighted = F(0)
        images = Counter()
        K = 2
        def walk(v,S,p,ok):
            nonlocal words,chord,few,modified,mass,weighted
            j = len(v)
            if j<n:
                q = p*keep(n-j,s-S)
                assert 0<q<=p
                for e in range(1,s-S-(n-j)+2):
                    walk(v+(e,),S+e,q,ok and (S+e)*n>=(j+1)*s)
                return
            words += 1
            mass += p
            if ok:
                assert S==s
                chord += 1
                weighted += p
                few += p>=F(1,2)
            if n>2*K and all(n*sum(v[:j])>=j*s for j in range(K,n-K+1)):
                w = ((sum(v[:K])-1,1)+v[K:-K]+(s-sum(v[:-K])-1,1))
                assert min(w)>0 and sum(w)==s
                assert all(n*sum(w[:j])>=j*s for j in range(n+1))
                assert all(sum(w[:j])==sum(v[:j]) for j in range(K,n-K+1))
                images[w] += 1
                modified += 1
        walk((),0,F(1),True)
        assert mass==hit(n,s) and words==comb(s,n) and n*chord>=comb(s-1,n-1)
        observed[n] = chord,weighted
        for w,cnt in images.items():
            assert cnt==comb(sum(w[:K])-1,K-1)*comb(sum(w[-K:]),K)
        assert sum(images.values())==modified
        print(n,s,words,mass,chord,F(few,chord),'trimmed',modified,'images',len(images))
    return observed


def middle(observed):
    # Read the uniform chord in reverse, so the partial budget is at most t*s/n.
    hits = Counter()
    divisor = {}
    rows = (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]
    for row in rows:
        t,u,exact,options,_ = map(int,row.split())
        hits[t] += exact
        divisor[t,u] = F(hits[t],options)
        assert 0 < divisor[t,u] <= 1

    def aggregate(n,s,J):
        prev = {0:(1,F(1))}
        for t in range(1,n+1):
            curr = {}
            count = 0
            wt = F(0)
            for u in range(t,t*s//n+1):
                k,w = prev.get(u-1,(0,0))
                count += k
                wt += w
                curr[u] = (count,wt*(divisor[t,u] if J<t<=n-J else 1))
            prev = curr
        return prev[s]

    print('depth budget chord_count mean_retention J=0,1,2 (floor in millionths)')
    for n in sorted(hits):
        s = thresholds(n)[0]
        chord,mass = aggregate(n,s,0)
        if n in observed:
            assert observed[n]==(chord,mass)
        retained = [aggregate(n,s,J)[1]/chord for J in range(3)]
        assert 0<retained[0]<=retained[1]<=retained[2]<=1
        print(n,s,chord,*(int(10**6*x) for x in retained))


def pairs(costs):
    # Direct distinct retained first letters versus summed equal-budget overlaps.
    tests = active = comparisons = 0
    print('depth truncation tests, largest exact mean excess')
    for t in range(2,len(costs)):
        table = costs[t-1]
        m = len(table)
        prefix = costs[t]
        maximum = F(0)
        cap = int(barrier(t)[0])
        assert cap<=4*t

        @lru_cache(None)
        def pair_count(v,k):
            # T^k, on full Haar. The nonunits have cost 999.
            shift = (4**k-1)//3
            return sum(c<=v and table[(4**k*z+shift)%m]<=v
                       for z,c in enumerate(table))

        local = 0
        for L in (4,6,8,10,12,16,24):
            for u in range(t,cap+1):
                hit = [sum(w<=u-e for w in table) for e in range(1,L+1)]
                overlap = sum(pair_count(u-e,k) for e in range(1,L+1)
                              for k in range(1,(L-e)//2+1))
                multiple = Counter()
                for x,c in enumerate(prefix):
                    if c>u:
                        continue
                    r = sum(e+table[(((x<<e)-1)//3)%m]<=u
                            for e in range(3-x%3,L+1,2))
                    if r:
                        multiple[r] += 1
                den = sum(multiple.values())
                num = sum(r*v for r,v in multiple.items())
                both = sum(comb(r,2)*v for r,v in multiple.items())
                assert sum(hit)==num and num>=den>0 and both<=overlap
                excess = F(num-den,den)
                assert excess<=F(2*both,num)<=F(2*overlap,num)
                if den<num:
                    active += 1
                comparisons += num
                maximum = max(maximum,excess)
                tests += 1
                local += 1
        print(t,local,maximum)
    print('equal-budget pair bounds: all, positive excess, successful letters',tests,active,comparisons)


def profile():
    costs = histograms(11)
    rows = (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]
    hits = Counter()
    excess = {}
    for row in rows:
        t,u,exact,options,_ = map(int,row.split())
        hits[t] += exact
        excess[t,u] = F(options-hits[t],hits[t])

    @lru_cache(None)
    def overlaps(t,k):
        table = costs[t-1]
        m = len(table)
        a,b = 4**k,(4**k-1)//3
        return Counter(max(c,table[(a*z+b)%m]) for z,c in enumerate(table) if c<999)

    @lru_cache(None)
    def joint(t,k):
        table = costs[t-1]
        m = len(table)
        a,b = 4**k,(4**k-1)//3
        return Counter(max(c,table[(a*z+b)%m]+2*k) for z,c in enumerate(table) if c<999)

    @lru_cache(None)
    def bound(t,u):
        # Use every feasible first letter for a finite comparison.
        L = u-t+1
        table = costs[t-1]
        hit = sum(max(0,min(L,u-c)) for c in table)
        assert hit
        both = different = 0
        for e in range(1,L+1):
            for k in range(1,(L-e)//2+1):
                both += sum(num for v,num in overlaps(t,k).items() if v<=u-e)
                different += sum(num for v,num in joint(t,k).items() if v<=u-e)
        assert excess[t,u]<=F(2*different,hit)<=F(2*both,hit)
        return F(2*different,hit),F(2*both,hit)

    print('depth, chord-weighted sums of mean excess and unequal-, equal-budget bounds, by dyadic 1+min(t,n-t), floor in millionths')
    for n in (8,10,11,12,16):
        s = thresholds(n)[0]
        ways = {(0,0):1}
        for t in range(1,n+1):
            for u in range(t,t*s//n+1):
                ways[t,u] = sum(ways.get((t-1,v),0) for v in range(t-1,u))
        active = {s:1}
        losses = Counter()
        upper = Counter()
        actual = Counter()
        for t in range(n,0,-1):
            scale = 1<<((1+min(t,n-t)).bit_length()-1)
            assert sum(ways[t,u]*count for u,count in active.items())==ways[n,s]
            for u,count in active.items():
                probability = F(ways[t,u]*count,ways[n,s])
                losses[scale] += probability*excess[t,u]
                if n<=12:
                    a,b = bound(t,u)
                    actual[scale] += probability*a
                    upper[scale] += probability*b
            active = {v:sum(h for u,h in active.items() if u>v)
                      for v in range(t-1,(t-1)*s//n+1)}
        assert active=={0:ways[n,s]}
        def show(d):
            return [int(10**6*d[k]) for k in sorted(d)]
        print(n,show(losses),show(actual) if actual else 'not computed',show(upper) if upper else 'not computed')


def last():
    totals = Counter()
    seen = {}
    exact = {}
    psi = {}
    rows = (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]
    for row in rows:
        t,u,count,options,_ = map(int,row.split())
        totals[t] += count
        seen[t,u] = totals[t]
        exact[t,u] = count
        num = 1 if t==1 else seen.get((t-1,u-1),totals[t-1])
        psi[t-1,u-1] = 1-F(count,num)
        assert 0<=psi[t-1,u-1]<=1
        assert sum(1 if t==1 else seen.get((t-1,z),totals[t-1])
                   for z in range(t-1,u))==options
    checks = 0
    for i,cost in enumerate(histograms(8)):
        m = len(cost)
        for v in range(i,4*(i+1)):
            rejected = 0
            for z,c in enumerate(cost):
                if c>v:
                    continue
                cur = z
                for k in range(1,(v-i)//2+1):
                    cur = (4*cur+1)%m
                    if cost[cur]<=v-2*k:
                        rejected += 1
                        break
            assert F(rejected,sum(c<=v for c in cost))==psi[i,v]
            checks += 1
    # Rebuild every budget count, with unused budget at depth zero,
    # and compare product and union bounds on straight bridges.
    budgets = 0
    for (t,u),h in seen.items():
        total = sum((1-psi[t-1,v])*(1 if t==1 else seen.get((t-1,v),totals[t-1]))
                    for v in range(t-1,u))
        assert total==h
        budgets += 1
    print('reconstructed budget counts',budgets)
    print('last-success identity, budgets checked directly',checks)
    print('depth, chord mean sum of probabilities of a later success over J<=t<n-J for J=0,1,2,3 (millionths)')
    for n in range(6,17):
        s = thresholds(n)[0]
        acc = {(0,0):(1,[F(0)]*4)}
        for t in range(n):
            for u in range(t,t*s//n+1):
                count,a = acc[t,u]
                for v in range(u+1,(t+1)*s//n+1):
                    b,w = acc.get((t+1,v),(0,[F(0)]*4))
                    acc[t+1,v] = count+b,[w[J]+a[J]+count*psi[t,u]*(J<=t<n-J)
                                              for J in range(4)]
        count,w = acc[n,s]
        products = {(0,0):[F(1)]*4}
        for t in range(n):
            for v in range(t+1,(t+1)*s//n+1):
                products[t+1,v] = [
                    sum(products[t,u][J]*(1-psi[t,u] if J<=t<n-J else 1)
                        for u in range(t,min(v,t*s//n+1)))
                    for J in range(4)]
        values = products[n,s]
        assert all(count-w[J]<=q<=count for J,q in enumerate(values))
        assert values==sorted(values) and values[0]<=seen[n,s]
        print(n,*(int(y*10**6/count) for y in w))


if __name__=='__main__':
    N = 8
    costs = histograms(N)
    middle(bridge(costs))
    cover(costs)
    pairs(costs)
    profile()
    last()
    tests = 0
    for n in range(1,N+1):
        for H in range(3):
            row = visits(n,H,costs)
            tests += 2*3**(n-1)
            if n==N:
                print('max prefix visits: n, H, histogram',n,H,row)
    print('unit, depth and threshold cases checked in both directions',tests)
