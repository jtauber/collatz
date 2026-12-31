"""Claude's independent checks of chain.md (frozen 21d3ba67dfcaa429...).

Written from the definitions in onebit.md §1 and chain.md, sharing no code with chain.py,
check.py or affine13.py. Two independent levels are compared:

  * start level: every residue s mod Q = 2^(n+3), iterated with the exact shortcut map;
  * mark level: states y mod 8d at date m = n - D, iterated D steps.

Checks:
  1. tie identities c_{n-1} = k-1 and c_{n-3} = k-2, and the final height theta + D - 2 kappa;
  2. P_{m,u} against 2^(n H(alpha)) n^(-3/2);
  3. the switch y -> y + 4d is realised by a translation of the source inside the family:
     the same bits 0..n+1, bit n+2 toggled, the terminal state + 4 mod 8;
  4. mark level: V(a+4d) = -V(a); every difference V(a+3^u) - V(a) lies in one cell; and both a
     nonzero horizontal and a nonzero vertical difference exist (the Lemma), over many ties and depths;
  5. start level, on every arc and both widths: inactive families have constant contributions on the
     arc, and the change from switching a family equals -2 V(first mark) at mark level;
  6. the Lemma's groups of four: switching a whole group shifts the arc path by exactly -2v,
     v1 > 0 > v2, recomputed from scratch; the number of disjoint groups, against P;
  7. random switch assignments: one-coordinate edges of size 0 or 2, mean zero, a strict win;
     exhaustive at n = 10, D = 3;
  8. the chain property on translated arcs: at most one admissible count b.
"""
import math
import random
import sys

L = (1, -1, 1, -1, 1, 1, -1, -1)          # label of the state at date n mod 8; +1 means drop
KAPPA = math.log2(3)
ALPHA = math.log(2) / math.log(3)
FAIL = []


def need(ok, msg):
    if not ok:
        FAIL.append(msg)
        print("FAIL:", msg)


def cbar(i):
    """c_i = ceil(i log_3 2): the least c with 3^c >= 2^i."""
    c = max(0, int(i * ALPHA) - 2)
    p, t = 3 ** c, 1 << i
    while p < t:
        p *= 3
        c += 1
    return c


def tied(n):
    k = cbar(n)
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


def H2(p):
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def positive_count(m, u):
    """Words of length m and weight u with A_j >= c_j for all j <= m."""
    cs = [cbar(j) for j in range(m + 1)]
    row = {0: 1}
    for j in range(m):
        new = {}
        for a, v in row.items():
            for b in (0, 1):
                if a + b >= cs[j + 1]:
                    new[a + b] = new.get(a + b, 0) + v
        row = new
    return row.get(u, 0)


# ---------------------------------------------------------------- 1, 2
ties = [n for n in range(5, 3001) if tied(n)]
for n in ties:
    k = cbar(n)
    need(cbar(n - 1) == k - 1, f"c_(n-1) at {n}")
    need(cbar(n - 3) == k - 2, f"c_(n-3) at {n}")
heights = [KAPPA * cbar(n) - n + 3 - 2 * KAPPA for n in ties]
print(f"1. ties 5..3000: {len(ties)}; c_(n-1) = k-1 and c_(n-3) = k-2 at all; "
      f"final height at D = 3 in [{min(heights):.4f}, {max(heights):.4f}]")
need(min(heights) > 0.8, "final height bounded away from zero")

line = []
for n in [t for t in ties if t >= 60][::40][:8]:
    k = cbar(n)
    P = positive_count(n - 3, k - 2)
    r = 2 ** (math.log2(P) - n * H2(ALPHA) + 1.5 * math.log2(n))
    line.append(f"{n}:{r:.4f}")
print("2. P_(n-3,k-2) / (2^(n H(alpha)) n^(-3/2)) at ties", " ".join(line))


# ---------------------------------------------------------------- mark level
def mark_level(n, D, w):
    """Contribution of each state y mod 8d at date m, F, and V as (vote to D_1, vote to D_0)."""
    k = cbar(n)
    u, m, d = k - 2, n - D, 1 << D
    R = 8 * d
    cs = [cbar(m + i) for i in range(D + 1)]
    atom = []
    for y in range(R):
        x, s, ok = y, 0, True
        last = None
        for i in range(D):
            if u + s < cs[i]:
                ok = False
            b = x & 1
            s += b
            last = b
            x = (3 * x + 1) >> 1 if b else x >> 1
        ok = ok and s == 2 and u + s >= cs[D]
        lab = L[x % 8] if ok else 0
        atom.append((lab if last == 1 else 0, lab if last == 0 else 0))
    step = pow(3, u, R)

    def F(a):
        v1 = v0 = 0
        for i in range(w * d):
            c1, c0 = atom[(a + i * step) % R]
            v1 += c1
            v0 += c0
        return v1, v0

    Fs = [F(a) for a in range(R)]
    V = []
    for a in range(R):
        e, f = Fs[a], Fs[(a + 4 * d) % R]
        need((e[0] - f[0]) % 2 == 0 and (e[1] - f[1]) % 2 == 0, "V integral")
        V.append(((e[0] - f[0]) // 2, (e[1] - f[1]) // 2))
    return V, step, R, d


# ---------------------------------------------------------------- 4
lemma_cases = 0
for n in [t for t in ties if t <= 400]:
    for D in range(3, 8):
        if n - D < 4:
            continue
        for w in (1, 3):
            V, step, R, d = mark_level(n, D, w)
            hor = ver = False
            for a in range(R):
                need(V[(a + 4 * d) % R] == (-V[a][0], -V[a][1]), f"V(a+4d) = -V(a) at {n},{D},{w}")
                df = (V[(a + step) % R][0] - V[a][0], V[(a + step) % R][1] - V[a][1])
                need(df[0] == 0 or df[1] == 0, f"difference in one cell at {n},{D},{w},{a}")
                hor |= df[0] != 0 and df[1] == 0
                ver |= df[1] != 0 and df[0] == 0
            need(hor and ver, f"Lemma at n={n} D={D} w={w}")
            lemma_cases += 1
print(f"4. Lemma, V(a+4d) = -V(a), one-cell differences: {lemma_cases} cases (ties <= 400, D = 3..7, w = 1,3)")


# ---------------------------------------------------------------- start level
def start_table(n):
    k = cbar(n)
    Q = 1 << (n + 3)
    cs = [cbar(i) for i in range(n + 1)]
    mask = [0] * Q
    term = bytearray(Q)
    elig = bytearray(Q)          # 1 if positive through n with count k
    cell = bytearray(Q)
    pw = {}                      # prefix weight at date m, per D, filled later
    A_at = [None] * Q
    for s in range(Q):
        x, A, pos, bm = s, 0, True, 0
        As = []
        for i in range(n + 3):
            if i <= n:
                As.append(A)
                if A < cs[i]:
                    pos = False
            b = x & 1
            bm |= b << i
            if i < n:
                A += b
            if i == n:
                term[s] = x % 8
            x = (3 * x + 1) >> 1 if b else x >> 1
        mask[s] = bm
        if pos and As[n] == k:
            elig[s] = 1
            cell[s] = (bm >> (n - 1)) & 1
        A_at[s] = As
    return Q, mask, term, elig, cell, A_at


def votes(Q, B, w, lab1, lab0):
    """D_1(x), D_0(x) for every left endpoint x, window of w B starts."""
    W = w * B
    out1, out0 = [0] * Q, [0] * Q
    v1 = sum(lab1[i % Q] for i in range(W))
    v0 = sum(lab0[i % Q] for i in range(W))
    for x in range(Q):
        out1[x], out0[x] = v1, v0
        v1 += lab1[(x + W) % Q] - lab1[x]
        v0 += lab0[(x + W) % Q] - lab0[x]
    return out1, out0


def labels(Q, term, elig, cell, switched_z, M):
    lab1, lab0 = [0] * Q, [0] * Q
    for s in range(Q):
        if elig[s]:
            t = term[s]
            if (s % M) in switched_z:
                t = (t + 4) % 8
            if cell[s]:
                lab1[s] = L[t]
            else:
                lab0[s] = L[t]
    return lab1, lab0


def has_win(o1, o0):
    return any(a * b < 0 for a, b in zip(o1, o0))


def in_quadrants_visits_origin(path):
    """Closed quadrants ab >= 0 at every point (edges move one coordinate), and an origin visit,
    possibly halfway along an edge."""
    if any(a * b < 0 for a, b in path):
        return False
    for (a, b), (c, e) in zip(path, path[1:]):
        if (a, b) == (0, 0) or (c, e) == (0, 0):
            return True
        if a == c == 0 and b * e < 0:
            return True
        if b == e == 0 and a * c < 0:
            return True
    return path[-1] == (0, 0)


def study(n, D, random_assignments, rng, exhaustive=False):
    k = cbar(n)
    u, m, d = k - 2, n - D, 1 << D
    M, B = 1 << m, 1 << n
    Q, mask, term, elig, cell, A_at = start_table(n)
    cs = [cbar(i) for i in range(m + 1)]
    # switchable families: positive length-m prefixes of weight u, by representative z < M
    fam = sorted(z for z in range(M)
                 if A_at[z][m] == u and all(A_at[z][i] >= cs[i] for i in range(m + 1)))
    P = len(fam)
    need(P == positive_count(m, u), f"P at {n},{D}")
    # 3. the switch as a source translation inside the family
    R = 8 * d
    j4 = (4 * d * pow(3, -u, R)) % R
    famset = set(fam)
    checked = 0
    for s in range(Q):
        if (s % M) in famset:
            s2 = (s + M * j4) % Q
            need(mask[s2] == mask[s] ^ (1 << (n + 2)), f"bits kept, n+2 toggled at {n},{s}")
            need(term[s2] == (term[s] + 4) % 8, f"terminal + 4 at {n},{s}")
            need(elig[s2] == elig[s] and cell[s2] == cell[s], f"eligibility kept at {n},{s}")
            checked += 1
    print(f"3. n={n} D={D}: P = {P}; switch = translation by {j4} M checked on {checked} sources")
    # 5, 6 arcs
    groups_min = None
    shifts_tested = 0
    for w in (1, 3):
        V, step, R_, d_ = mark_level(n, D, w)
        base1, base0 = labels(Q, term, elig, cell, set(), M)
        o1, o0 = votes(Q, B, w, base1, base0)
        for j in range(16 * d):
            x0 = j * (M // 2)
            half = (j + 1) % 2                      # complementary half-block of residues
            inactive = [z for z in fam if (z >= M // 2) == bool(half)]
            N = {}
            delta = {}
            for z in inactive:
                f0 = x0 + ((z - x0) % M)
                lifts = [f0 + i * M for i in range(w * d)]                # positions, not mod Q
                need(lifts[-1] < x0 + w * B <= lifts[-1] + M, "wd lifts in the window")
                need(len(lifts) == w * d, "wd lifts")
                first = lifts[0] % Q
                a = 0
                # first mark: T^m(first lift) mod 8d at start level
                xx = first
                for i in range(m):
                    xx = (3 * xx + 1) >> 1 if xx & 1 else xx >> 1
                a = xx % R
                N[a] = N.get(a, 0) + 1
                # change from switching z, at the left, middle and right endpoints of the arc
                vals = []
                for x in (x0, x0 + M // 4, x0 + M // 2):
                    c1 = c0 = 0
                    f = x + ((z - x) % M)
                    for i in range(w * d):
                        sq = (f + i * M) % Q
                        if elig[sq]:
                            dv = L[(term[sq] + 4) % 8] - L[term[sq]]
                            if cell[sq]:
                                c1 += dv
                            else:
                                c0 += dv
                    vals.append((c1, c0))
                need(vals[0] == vals[1] == vals[2], f"constant on arc at {n},{w},{j},{z}")
                need(vals[0] == (-2 * V[a][0], -2 * V[a][1]), f"-2V(first mark) at {n},{w},{j},{z}")
                delta[z] = (a, vals[0])
            # groups of four with the same sum, from the Lemma's construction
            best = None
            hor = [a for a in range(R) if V[(a + step) % R][1] == V[a][1] and V[(a + step) % R][0] != V[a][0]]
            ver = [a for a in range(R) if V[(a + step) % R][0] == V[a][0] and V[(a + step) % R][1] != V[a][1]]
            for ah in hor:
                hval = V[(ah + step) % R][0] - V[ah][0]
                # V-sum +h from marks (ah+step, ah+4d); -h from (ah, ah+step+4d)
                hp = ((ah + step) % R, (ah + 4 * d) % R) if hval < 0 else (ah, (ah + step + 4 * d) % R)
                for ag in ver:
                    gval = V[(ag + step) % R][1] - V[ag][1]
                    gp = ((ag + step) % R, (ag + 4 * d) % R) if gval > 0 else (ag, (ag + step + 4 * d) % R)
                    marks = hp + gp
                    mult = {}
                    for a in marks:
                        mult[a] = mult.get(a, 0) + 1
                    g = min(N.get(a, 0) // c for a, c in mult.items())
                    if best is None or g > best[0]:
                        best = (g, marks)
            g, marks = best
            groups_min = g if groups_min is None else min(groups_min, g)
            if g == 0:
                continue
            # 6. switch one whole group and recompute the arc path from scratch
            pool = {}
            for z, (a, _) in delta.items():
                pool.setdefault(a, []).append(z)
            take = {}
            group = []
            for a in marks:
                i = take.get(a, 0)
                group.append(pool[a][i])
                take[a] = i + 1
            v = [0, 0]
            for z in group:
                v[0] += delta[z][1][0]
                v[1] += delta[z][1][1]
            need(v[0] < 0 < v[1] or v[0] > 0 > v[1], f"group sum has opposite signs at {n},{w},{j}")
            s1, s0 = list(base1), list(base0)
            gz = set(group)
            for s in range(Q):
                if elig[s] and (s % M) in gz:
                    t = (term[s] + 4) % 8
                    if cell[s]:
                        s1[s] = L[t]
                    else:
                        s0[s] = L[t]
            W = w * B
            p1 = sum(s1[i % Q] for i in range(x0, x0 + W))
            p0 = sum(s0[i % Q] for i in range(x0, x0 + W))
            for x in range(x0, x0 + M // 2 + 1):
                xq = x % Q
                need((p1 - o1[xq], p0 - o0[xq]) == tuple(v), f"group shift at {n},{w},{j},{x}")
                p1 += s1[(x + W) % Q] - s1[xq]
                p0 += s0[(x + W) % Q] - s0[xq]
            shifts_tested += 1
    print(f"5. n={n} D={D}: inactive families constant on every arc, change = -2V(first mark), both widths")
    print(f"6. n={n} D={D}: {shifts_tested} group switches shift their arc by exactly the group sum; "
          f"fewest disjoint groups on any arc and width = {groups_min} (P = {P}, P/(64d) = {P / (64 * d):.1f})")
    # 7, 8 random assignments
    if exhaustive:
        assignments = [set(z for i, z in enumerate(fam) if mask_ >> i & 1) for mask_ in range(1 << P)]
    else:
        assignments = [set(z for z in fam if rng.random() < 0.5) for _ in range(random_assignments)]
    fails = 0
    for sw in assignments:
        l1, l0 = labels(Q, term, elig, cell, sw, M)
        for w in (1, 3):
            o1, o0 = votes(Q, B, w, l1, l0)
            need(sum(o1) == 0 and sum(o0) == 0, "mean zero")
            for x in range(Q):
                y = (x + 1) % Q
                e1, e0 = o1[y] - o1[x], o0[y] - o0[x]
                need((e1 == 0 or e0 == 0) and abs(e1) in (0, 2) and abs(e0) in (0, 2), "edge")
            if not has_win(o1, o0):
                fails += 1
    print(f"7. n={n} D={D}: {len(assignments)} {'(all)' if exhaustive else 'random'} assignments x 2 widths: "
          f"edges and means hold; failures {fails}")


rng = random.Random(20261231)
study(10, 3, 0, rng, exhaustive=True)
study(13, 3, 60, rng)
study(13, 4, 30, rng)
if "--big" in sys.argv:
    study(18, 3, 4, rng)


# ---------------------------------------------------------------- 8 chain property, synthetic
def chain_trial(rng):
    """Random axis-parallel path; translations by -2 b v on a line with v1 > 0 > v2:
    at most one b keeps it in the closed quadrants with an origin visit."""
    T = rng.randint(4, 40)
    p = [(rng.randint(-3, 3), rng.randint(-3, 3))]
    for _ in range(T):
        a, b = p[-1]
        if rng.random() < 0.5:
            a += rng.choice((-2, 0, 2))
        else:
            b += rng.choice((-2, 0, 2))
        p.append((a, b))
    v = (rng.randint(1, 4), -rng.randint(1, 4))
    ok = 0
    for b in range(-12, 13):
        q = [(a - 2 * b * v[0], c - 2 * b * v[1]) for a, c in p]
        ok += in_quadrants_visits_origin(q)
    return ok


worst = max(chain_trial(rng) for _ in range(200000))
need(worst <= 1, "chain property")
print(f"8. chain property: 200,000 random arcs, at most {worst} admissible translation")
print("PASS" if not FAIL else f"FAILURES {len(FAIL)}")
