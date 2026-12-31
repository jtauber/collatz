"""Uniform rolling forecasts from the last 100 parities and current count."""
from rolling import rolling
from verify import n, s, N, H, lower, active, P, Q, up, check, CUT
from cuts import adjacency, weight
from verify import continuation

def run(result):
    caps, margins, ties, clocks, bad = result
    groups = []
    for i in range(n, N):
        for k in range(lower[i], lower[N]):
            items = [(m,j) for m,d,j,l in margins if d==i and k==l]
            if items:
                groups.append((i,k,sorted(items)))
    # Prefix paths through m, indexed by a=J86 and by J_m.
    v = [[0]*a+[P[a]]+[0]*(86-a) for a in active]
    cache = {}
    close = []
    fail = []
    for end in range(CUT+1, 428):
        for u in v:
            u[:] = [x+y for x,y in zip([0]+u,u+[0])]
            u[:lower[end]] = [0]*lower[end]
        if end < 412:
            continue
        def worst(k,b):
            key = end,k,b
            if key not in cache:
                cache[key] = max((sum(u[l]*caps[b][a] for a,u in zip(active,v))/sum(u[l] for u in v),l)
                                 for l in range(lower[end],k+1))
            return cache[key]
        i = end+100
        for d,k,items in groups:
            if i != d:
                continue
            err,ell = worst(k,16)
            for margin,j in items:
                scale = H
                price = err
                limiting_l = ell
                if (d,j,k) == (512,524,325):
                    graph = adjacency(k, continuation(k))
                    sub = set(range(n+1,j+1))
                    r = weight(graph, sub)
                    labels = sum(continuation(k)[u] for u in sub)
                    check(r == 17280 and labels == 32224 < 2*r, "close decision")
                    price, limiting_l = worst(k,15)
                    scale = 2*r
                val = price*scale
                close.append((val/margin,d,j,k,limiting_l,up(val),margin))
                if val >= margin:
                    fail.append((d,j,k))
    print("Strict decisions checked",len(close),"unresolved",len(fail),fail[:12])
    print("Tightest comparisons as (i, j, count, worst prefix count, cost up in 1e-12, margin)")
    for r in sorted(close,reverse=True)[:12]:
        print(*r[1:])
    return close, fail

if __name__ == "__main__":
    run(rolling())
