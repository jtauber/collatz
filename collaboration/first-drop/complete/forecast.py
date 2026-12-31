"""Certificate of every strict binary decision for length 178."""
from bounds import Q, C, M, N, D, H, HERE, check, enclose, read, counts


def transfer(widths):
    # For q later bits, attach the relative errors to counts first, then
    # propagate by the triangle inequality. No independence assumption.
    paths = counts()
    base = paths[M]
    raw = {q:[num*widths[z,q]*(1<<q) for z,num in enumerate(base)]
           for q in range(1,17)}
    costs = {}
    for i in range(512,528):
        m = i-178
        for q in range(1,17):
            if m > M:
                v = raw[q]
                raw[q]=[x+y for x,y in zip([0]+v,v+[0])][:len(paths[m])]
            # Current count k bounds the unknown count at m from above.
            # Maximise over the larger set c_m <= ell <= k.
            worst = Q(0)
            for ell in range(C[m], 334):
                z = m-ell
                worst = max(worst,raw[q][z]/paths[m][z])
                if ell >= C[i]:
                    costs[i,ell,q] = worst
    return costs


def forecast(costs,n=512):
    rows = []
    ties = []
    for j in range(n+1,N+1):
        v = [int(k<C[j]) for k in range(j+1)]
        for i in range(j-1,n-1,-1):
            h = 1<<(j-i)
            v = [h if k<C[i] else v[k]+v[k+1] for k in range(i+1)]
            for k in range(C[i],C[j]):
                p = Q(v[k], h)
                if p == Q(1,2):
                    ties.append((i,j,k))
                    continue
                gap = abs(1-2*p)
                a = costs[i,k,j-n]
                b = costs.get((i,k,i-n),Q(0))
                # Direct difference, or total less twice the minority.
                cost = min(a, b + (1-gap)*a)
                rows.append((cost/gap, i, j, k, p, gap, cost, a, b))
    return rows, ties


def up(x):
    return -(-x*10**12//1)


if __name__ == '__main__':
    errors = enclose(read(HERE/'columns.txt'))
    costs = transfer(errors)
    rows, ties = forecast(costs)
    print("Strict, ties, unresolved",len(rows),len(ties),sum(t[0]>=1 for t in rows))
    for rel,i,j,k,p,gap,cost,a,b in sorted(rows,reverse=True)[:16]:
        print(i,j,k,p,gap,up(cost),up(rel),up(a),up(b))
