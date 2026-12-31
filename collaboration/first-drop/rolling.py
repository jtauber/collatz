"""All observed times and deadlines. All comparisons are on integer counts."""
from verify import HERE, n, s, N, D, P, S, H, W, Q, active, read_errors, counts, check, up, lower, SIZES, continuation
from cuts import weight, adjacency, other_caps


def rolling():
    caps = other_caps()
    check(caps[16] == read_errors(HERE/'positive528.txt'), "independent coefficient sums")
    joint, _ = counts()
    total = sum(sum(t.values()) for t in joint.values())
    graph = {k:adjacency(k,continuation(k)) for k in range(lower[n],lower[N])}
    margins, ties, clocks = [], [], {}
    bad = {}
    for j in range(n+1,N+1):
        # v[k] counts future words giving a drop, including already failed states.
        v = [int(k<lower[j]) for k in range(j+1)]
        for i in range(j-1,n-1,-1):
            h = 2**(j-i)
            v = [h if k<lower[i] else v[k]+v[k+1] for k in range(i+1)]
            check(v == sorted(v,reverse=True), "monotonicity")
            clocks[i,j] = max((k for k in range(lower[i],lower[j]) if 2*v[k] > h),
                              default=None)
            for k in range(lower[i],lower[j]):
                margin = Q(abs(h-2*v[k]),h)
                if margin == 0:
                    ties.append((i,j,k))
                    continue
                margins.append((margin,i,j,k))
                # Pointwise relative bound suffices at every prefix length.
                # At the original time n also exploit cancellation of shared boundaries.
                run = None
                if i == n:
                    size = min(v[k], h-v[k])*(H//h)
                    r = weight(graph[k], set(range(n+1,j+1)))
                    if r:
                        b = max((b for b in range(10,17) if r*2**(s-b) >= size),
                                default=None)
                        if b is not None:
                            run = (r,b)
                for a in active:
                    width = H*caps[16][a]
                    if run:
                        r,b = run
                        width = min(width, 2*r*caps[b][a])
                    if margin <= width:
                        bad.setdefault(a,[]).append((i,j,k))
    print("Strict states and ties:", len(margins), len(ties))
    print("Smallest strict margins (gap, observation date, deadline, count):",sorted(margins)[:3])
    print("Ties:", ties)
    print("Strict yes cutoffs for deadline 528:", [clocks[i,N] for i in range(n,N)])
    print("Strict yes cutoffs at 512:", [clocks[n,j] for j in range(n+1,N+1)])
    print("a  one-word error  relative width  size-two arc error (units 1e-12)  unresolved strict states")
    for a in range(68,78):
        print(a, up(caps[16][a]), up(H*caps[16][a]), up(caps[15][a]), len(bad.get(a,[])))
    good = min(bad,default=87)-1
    print("All strict decisions through a =",good)
    print("Tail in 1e-12:",up(Q(sum(sum(joint[a].values()) for a in active if a>good),total)))
    print("First unresolved:",bad.get(good+1,[])[:5])
    return caps, margins, ties, clocks, bad


if __name__ == '__main__':
    rolling()
