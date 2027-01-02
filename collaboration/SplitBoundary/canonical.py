"""Check the prefix bound by suffix, with no truncation error in the mass sums."""
from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

# Compare coefficients before weighting, then sum at a rational bias.
T = 7
p = F(3, 5)
r = 1-p
# The integer has the final bit at the most significant place. At a
# common length, minimization is lexicographic starting at the end.
layer = [{0: 0}] + [{} for _ in range(T)]
M = [F(0) for _ in layer]
b = [F(0) for _ in layer]
counts = defaultdict(Counter)
totals = Counter()
j = 0
while True:
    for t, row in enumerate(layer):
        if row:
            M[t] += len(row)*p**t*r**(j-t)
    if j == 4*T:
        # The complete set of units stays complete. All d values
        # subsequently equal the number of cells at depth t-1.
        for t, row in enumerate(layer):
            assert len(row) == (2*3**(t-1) if t else 1)
            M[t] += len(row)*p**t*r**(j-t)*r/p
            if t:
                b[t] += len(layer[t-1])*p**(t-1)*r**(j-t)*r/p
        break
    new = []
    for t in range(T+1):
        m = 3**t
        inv = (m+1)//2
        zero = {y*inv % m: w for y,w in layer[t].items()}
        one = {((3*y+1)*inv) % m: w+(1 << j)
               for y,w in layer[t-1].items()} if t else {}
        assert len(zero) == len(layer[t]) and (not t or len(one) == len(layer[t-1]))
        new.append(one | zero)
        paired = zero.keys() & one.keys()
        if not paired:
            continue
        totals["paired"] += len(paired)
        b[t] += len(paired)*p**(t-1)*r**(j+1-t)
        for y in paired:
            for word in (zero[y], one[y]):
                for s in range(1, t+1):
                    prefix = word % (1 << (j+1-s))
                    u = word >> (j+1-s)
                    q = t-u.bit_count()
                    assert prefix in layers[j+1-s][q]
                    counts[t,s,u][j+1] += 1
                    totals["prefix"] += 1
    if not j:
        layers = [[set(row.values()) for row in layer]]
    layers.append([set(row.values()) for row in new])
    j += 1
    layer = new
for t in range(1,T+1):
    assert M[t-1]-M[t] == b[t]
for (t,s,u), by_time in sorted(counts.items()):
    a = u.bit_count()
    for j,k in by_time.items():
        assert k <= len(layers[j-s][t-a])
        totals["coefficient"] += 1
    # Account for the whole tail by subtracting the finite prefix
    # of the available mass. Upper bounds all future occurrences.
    partial = sum(k*p**t*r**(j-t) for j,k in by_time.items())
    capacity = sum(len(layers[j-s][t-a])*p**t*r**(j-t)
                   for j in range(max(t, t-a+s), 4*T+1))
    assert partial <= capacity <= p**a*r**(s-a)*M[t-a]
    totals["suffix"] += 1
print("rational mass identities through", T, "at p =", p)
print("canonical pairs and checks", sorted(totals.items()))

# Full losses, without suffix restrictions, at the actual critical bias.
getcontext().prec = 65
lo, hi = D("1.6"), D("1.7")
for _ in range(185):
    a = (lo+hi)/2
    if a*a.ln()-(a-1)*(a-1).ln() < D(3).ln():
        lo = a
    else:
        hi = a
p = 1/a
r = 1-p
mass = defaultdict(D)
mass[0] = 1/p
data = (Path(__file__).parent.parent/"SplitConverse/counts.txt").read_text()
for line in data.splitlines()[1:]:
    t,u,k,_,_ = map(int,line.split())
    mass[t] += k*p**(t-1)*r**(u-t)
assert all(mass[i-1] > mass[i] > 0 for i in range(1,17))
for t in range(T+1):
    assert abs(mass[t] - (sum(D(len(layers[j][t]))*p**t*r**(j-t)
                        for j in range(t,4*T)) +
                        len(layers[4*T][t])*p**(t-1)*r**(4*T-t))) < D("1e-57")
print("critical mass agrees with histograms through", T)
for s in (1,2,4,8):
    ratios = [(1-mass[i+s]/mass[i],i) for i in range(s,17-s,s)]
    mx,i = max(ratios)
    print("scale", s, "max full fractional loss on aligned blocks", f"{mx:.9f}", "start", i)
