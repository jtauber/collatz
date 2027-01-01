"""Conditional union bounds on joint (7), in the depth-22 example.
Run python3 -B collaboration/SplitBoundary/conditional_lifts.py.
"""
from pathlib import Path
import runpy

joint = runpy.run_path(str(Path(__file__).with_name('joint.py')))
n, x = 11, 87316
M = 3**n
cost = joint['cost']
for i, old, new in joint['lib']['levels'](n):
    if i == 1:
        cost.append(old)
    cost.append(new)
c = cost[n][x]
assert c == 27 and sum(t >= 27 and t < 999 for t in cost[n]) == 1


def profile(counts):
    # Counts of covering groups for each lift, then their sums per cylinder.
    ans = []
    size = 1
    while True:
        ans.append(sum(max(0, size-v) for v in counts))
        q = len(counts)//3
        if not q:
            break
        counts = [counts[i]+counts[i+q]+counts[i+2*q] for i in range(q)]
        size *= 3
    assert ans == sorted(ans, reverse=True)
    return ans[::-1]


def add_mask(counts, mask):
    raw = mask.to_bytes((M+7)//8, 'little')
    for u in range(M):
        counts[u] += (raw[u//8] >> (u%8)) & 1


def probe(L, exact):
    pts = joint['offsets'](n,x,L-1-n,M)
    all_costs = [0]*(L-c-n)
    # A translated suffix mask for each offset. Also sum its multiplicity
    # by cost via the recurrence for cyclic convolution with a sparse list.
    by_d = [[] for _ in all_costs]
    for z, d in pts.items():
        by_d[d].append(z)
    # Pack one unsigned count per 16 bits. The sum cannot carry.
    assert len(pts) < 65536
    whole = 0
    for d, offsets in enumerate(by_d):
        bits = joint['low'](n,d,L-c-d)
        raw = bits.to_bytes((M+7)//8,'little')
        wide = bytearray(2*M)
        for u in range(M):
            wide[2*u] = (raw[u//8] >> (u%8)) & 1
        mask = int.from_bytes(wide,'little')
        for z in offsets:
            all_costs[d] |= joint['rotate'](bits,z,M)
            whole += joint['rotate'](mask,16*z,16*M)
    raw = whole.to_bytes(2*M,'little')
    multiplicity = [raw[2*i]+256*raw[2*i+1] for i in range(M)]
    assert multiplicity.count(0) == exact
    print('L',L,'offsets',len(pts),'lifts',M,'survive',exact)
    print('h', *range(n+1))
    last = profile(multiplicity)
    print('separate', *last)
    for width in (1,2,4,8):
        counts = [0]*M
        for start in range(0,len(by_d),width):
            group = 0
            for mask in all_costs[start:start+width]:
                group |= mask
            add_mask(counts,group)
        bound = profile(counts)
        assert all(u <= v <= exact for u,v in zip(last,bound)) and bound[-1] == exact
        print('width',width,*bound)
        last = bound


if __name__ == '__main__':
    probe(47,1363)
    probe(46,27937)
