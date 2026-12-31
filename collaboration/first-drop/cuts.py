"""Boundary cancellation for the censored first-drop law. No floating point."""
from collections import Counter
from verify import HERE, n, s, N, D, P, S, H, W, Q, SIZES, active, read_errors, counts, analyse, check, up, lower


def standard(path):
    total = (D-1)*(2*W//D)+sum((2*W-1)//(3*h)+1 for h in range(1, D))
    prices = {}
    for line in path.read_text().splitlines()[2:]:
        a, raw, *_ = line.split()
        a = int(a)
        prices[a] = (Q(1, D)+Q(1, 2**(N-86))+Q(int(raw, 16), W*S*P[a])
                     +Q(total, W*2**36))
    check(list(prices) == active, "standard column")
    return prices


def adjacency(k, law):
    # gamma = 3^(-k) times the source residue of the continuation.
    # A full cycle includes the edge from H-1 to zero.
    multiplier = pow(3, k, H)
    row = []
    for g in range(H):
        y = g*multiplier % H
        a = k
        for j in range(n+1, N+1):
            a += y % 2
            y = (3*y+1)//2 if y%2 else y//2
            if a < lower[j]:
                row.append(j)
                break
        else:
            row.append(N+1)
    check(Counter(row) == Counter({j:v for j,v in law.items() if v}), ("label counts", k))
    return Counter(tuple(sorted((u,v))) for u,v in zip(row, row[1:]+row[:1]) if u != v)


def weight(edges, subset):
    crossings = sum(w for (i,j),w in edges.items() if (i in subset) != (j in subset))
    check(crossings % 2 == 0, "even boundary")
    return crossings//2


def other_caps():
    # Compute each cap from the same 2/(3h) series, using only the short
    # low-frequency prefix where its value exceeds the cap.
    baseline = (D-1)*(2*W//D)+sum((2*W-1)//(3*h)+1 for h in range(1, D))
    rows = [line.split() for line in (HERE/'positive528.txt').read_text().splitlines()[2:]]
    caps = {}
    for b in range(10,17):
        limit = 2*(W >> b)+1
        end = (2*W-1)//(3*limit)
        cost = baseline - sum((2*W-1)//(3*h)+1-limit for h in range(1,end+1))
        caps[b] = {}
        for row in rows:
            a = int(row[0])
            cap = int(row[3+SIZES.index(b)],16)
            caps[b][a] = Q(1,D)+Q(1,2**(N-86))+Q(cap,W*S*P[a])+Q(cost,W*2**36)
    return caps


def budget(m, r):
    # Work with the smaller of an event and its complement. For r runs,
    # use the sharpest available cap covering their mean length.
    size = min(m, H-m)
    if r == 0:
        check(size == 0, "zero boundary")
        return 0, 16
    check(r <= size, "number of runs")
    b = max((b for b in range(10,17) if r*2**(16-b) >= size), default=0)
    return r,b  # b=0 denotes the uncapped weight


def report():
    path = HERE/'positive528.txt'
    joint, direct = counts()
    caps = other_caps()
    caps[0] = standard(path)
    check(caps[16] == read_errors(path), "independent coefficient sums")
    mult, _, _, survivors = analyse(caps[16], joint, direct)
    bins = [j for j in direct if direct[j]]
    check(len(bins) == 11 and bins[-1] == N+1, "dates")
    live = list(range(lower[n], lower[N]))
    graph = {k:adjacency(k, mult[k]) for k in live}
    cost = {(k,b):sum(joint[a].get(k, 0)*caps[b][a] for a in active)/survivors
            for k in live for b in caps}

    def exact(dates):
        return Q(sum(direct[j] for j in dates), H*survivors)

    def cut(k, dates):
        size = sum(mult[k][j] for j in dates)
        return budget(size, weight(graph[k],dates))

    def bound(dates):
        total = Q(0)
        for k in live:
            r,b = cut(k, dates)
            total += r*cost[k,b]
        return total

    maximal = {(k,a):Q(0) for k in live for a in active}
    common, choice = Q(-1), set()
    # Enumerate one representative from every complementary pair.
    for mask in range(1 << (len(bins)-1)):
        subset = {j for i,j in enumerate(bins[:-1]) if (mask >> i) & 1}
        common_here = Q(0)
        for k in live:
            r,b = cut(k, subset)
            common_here += cost[k,b]*r
            for a in active:
                maximal[k,a] = max(maximal[k,a], r*caps[b][a])
        if common_here > common:
            common, choice = common_here, subset
    adaptive = sum(joint[a].get(k,0)*price for (k,a),price in maximal.items())/survivors
    print("Largest common cost (not necessarily attained), subset:", *sorted(choice))
    print("Common TV, joint TV after disclosure, in 1e-12:", up(common), up(adaptive))
    print("Unconditional common TV in 1e-18:", up(common*Q(survivors, 2**n), 18))
    print("date  reference  run error  lower  upper  relative  (1e-12)")
    for j in bins:
        p = exact({j})
        b = bound({j})
        print(j, up(p), up(b), (p-b)*10**12//1, up(p+b), up(b/p))
    p = exact(set(bins[:-1]))
    b = bound({N+1})
    print("Drop by 528 using cyclic runs:", (p-b)*10**12//1, up(p+b))
    return common, adaptive, maximal, graph, exact, bound, survivors, cost, mult, joint, caps


if __name__ == '__main__':
    report()
