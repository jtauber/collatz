"""Compare the exact gap criterion with actual sliding votes for two flipped labels."""
from collections import defaultdict
from itertools import product
from certificate import need, walk, safe


def equations(n, N, w, d):
    B = 1 << n
    r = w % N
    if not r:
        return set()
    words = defaultdict(list)
    for bits in product((0,1), repeat=n):
        if not safe(bits):
            continue
        c = 0
        for i,b in enumerate(bits):
            if b:
                c = 3*c+(1 << i)
        words[sum(bits)].append(c)
    wins = set()
    for k, corrections in words.items():
        inverse = pow(3,-k,B*N)
        delta = d*inverse % N
        lo = (2*max(0,r+delta-N)-r)*B
        hi = (2*min(r,delta)-r)*B
        need(0 < hi-lo <= B*N, "length of gap interval")
        for a,b in product(corrections,repeat=2):
            # First solution of the affine congruence strictly above lo.
            g = lo+1+((B*d+a-b)*inverse-lo-1) % (B*N)
            if g < hi:
                need(a != b, "must have distinct histories")
                wins.add(k)
                break
    return wins


def sliding(n, N, w, d):
    B = 1 << n
    label = [(-1)**(u%2 + (u in (0,d))) for u in range(N)]
    # Walk all starts once and update the full-word sums at every placement.
    cohort = defaultdict(list)
    row = {}
    totals = {}
    for i in range(B):
        _, k, bits = walk(i,n)
        if not safe(bits):
            continue
        cohort[k].append(i)
        row[i] = [label[walk(i+B*t, n)[0]%N] for t in range(w+N)]
        totals[i] = sum(row[i][:w])
    wins = set()
    for t in range(N):
        for i in range(B):
            if i not in totals:
                continue
            totals[i] += row[i][t+w]-row[i][t]
            for k, group in cohort.items():
                if k in wins:
                    continue
                votes = [totals[z] for z in group]
                if min(votes)<0<max(votes):
                    wins.add(k)
    return wins


if __name__ == "__main__":
    cases = positive = 0
    for n in range(3,8):
        for h in range(2,6):
            N = 1 << h
            for w in range(2, N+5, 2):
                for d in range(1, N, 2):
                    a, b = equations(n,N,w,d), sliding(n,N,w,d)
                    need(a == b, (n,h,w,d,a,b))
                    cases += 1
                    positive += bool(a)
    for d in [1,15,511]:
        print("n=6 h=10 w=2 d=%d winning counts" % d,
              sorted(equations(6,1024,2,d)))
    print("PASS.",cases,"cases, including",positive,"with a winning count.")
