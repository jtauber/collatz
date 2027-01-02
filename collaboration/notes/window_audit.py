"""Audit three-run windows by sorted residues instead of bit masks."""
from bisect import bisect_left
from time import perf_counter


def obstruction(B,H,L,G,P):
    """Check all allowed shifts. Discard points in decreasing q order."""
    for i in range(G):
        a,b = i*B//G+1,(i+1)*B//G
        D = H-b
        p = D+L
        M = 1<<p
        T = 3**(b-a) << (B-b)
        u = pow(3,-a,M)
        c = u
        inv = pow(3,-1,M)
        for m in range(1,P-a+1):
            if m>D:
                return a, b, m, "pair"
            c = 2*c*inv % M
            diff = (c-u) % M
            points = [(u+(diff<<l)) % M for l in range(1,p+1)]
            if min(points)<=T:
                return a, b, m, "tail"
            # For q < L the required precision depends on q.
            for q in range(2,min(p-m,L)):
                mask = (1<<(D+q))-1
                t = (c<<q) & mask
                for l in range(1,q):
                    if (points[l-1]-t) & mask <= T:
                        return a,b,m,q,l
            # For q >= L a sorted list supplies the next point. A
            # wraparound hit would already have failed the tail test.
            live = sorted(points[:max(0,p-m-2)])
            for q in range(p-m-1,max(2,L)-1,-1):
                t = (c<<q) % M
                j = bisect_left(live,t)
                if j<len(live) and live[j]-t <= T:
                    return a,b,m,q,points.index(live[j])+1
                del live[bisect_left(live,points[q-2])]


def pair(B,P):
    for k in range(1,B+1):
        inv = pow(3,-k,2**(P+1-k+2*B))
        for l in range(1,2*B+1):
            if inv*(1-2**l) % 2**(P+1-k+l) <= 2**(B-k):
                return k,l


if __name__ == "__main__":
    import sys
    tests = sys.argv[1:] or ["43,54,16,43,51", "77,88,16,77,84", "131,148,13,44,142",
                             "348,373,13,70,359", "563,590,14,113,578", "905,935,16,101,920",
                             "1444,1482,21,145,1473"]
    failed = False
    for test in tests:
        param = tuple(map(int,test.split(',')))
        begin = perf_counter()
        issue = pair(param[0],param[-1]) or obstruction(*param)
        print(param,issue or "passed",round(perf_counter()-begin,3),flush=True)
        failed |= issue is not None
    sys.exit(int(failed))
