"""Brute-force checks of all_links.md at small tied dates (independent of all_links.py).

For each tie n in {5, 10, 13, 18} every residue mod B = 2^n is walked n steps.
Checks (literal walks, exact integers):
  * families by the positions of the first k-1 ones: sizes t+1, root/member bits,
    populations P_{n-1,k-1} and P_{n-1,k};
  * member residue = root residue + delta_r (mod B) and zero-state lifts differ by
    delta_r (mod Q); all members congruent mod 2^(k-1);
  * under random common family shifts: vote parity, zero mean over 8 translates,
    complements w <-> 8-w, period 8 in w, the transport identity (1) of onebit.md,
    and the confinement of a swap of two same-column families (section 6);
  * both-odd dates: every random assignment has a strict win;
  * section 4: the packet construction applied to ALL families (treated as long),
    with arms in an interval of 2^(k-1) sites: directed weak signs on both arms at
    both targets in both bits, and the size of the long-family vote everywhere.
Run: python3 -B brute_check.py
"""
import random
from array import array

ELL = [1, -1, 1, -1, 1, 1, -1, -1]
TABLE = {4: [(1, 1), (1, 0), (1, 0), (-1, 1), (-1, 1), (-1, -1), (0, -1), (0, -1)],
         3: [(1, 1), (1, 0), (0, 1), (0, 0), (0, 0), (-1, 0), (0, -1), (-1, -1)]}


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def ceil_div(a, b):
    return -((-a) // b)


def ties(limit):
    out = []
    for n in range(1, limit + 1):
        k = 0
        while 3 ** k < 2 ** n:
            k += 1          # k = c_n = ceil(n log_3 2)
        if 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3):
            out.append((n, k))
    return out


def positive_count(s, a):
    # P_{s,a}: words of length s, weight a, with 3^{A_j} > 2^j for 1 <= j <= s
    cnt = {0: 1}
    for j in range(1, s + 1):
        new = {}
        for w, c in cnt.items():
            for b in (0, 1):
                w2 = w + b
                if 3 ** w2 > 2 ** j:
                    new[w2] = new.get(w2, 0) + c
        cnt = new
    return cnt.get(a, 0)


class Date:
    def __init__(self, n, k):
        self.n, self.k = n, k
        self.B, self.Q = 2 ** n, 2 ** (n + 3)
        self.g = pow(3, k, 8)
        self.ginv = pow(self.g, -1, 8)
        B = self.B
        self.valid = bytearray(B)
        self.bit = bytearray(B)
        self.state = bytearray(B)      # true T^n(h) mod 8 at the residue h in [0,B)
        self.words = {}
        for h in range(B):
            x, A, good, wd = h, 0, True, []
            for j in range(1, n + 1):
                b = x % 2
                wd.append(b)
                A += b
                x = T(x)
                if 3 ** A <= 2 ** j:
                    good = False
                    break
            if good and A == k:
                self.valid[h] = 1
                self.bit[h] = wd[-1]
                self.state[h] = x % 8
                self.words[h] = wd
        # families
        fam = {}
        for h, wd in self.words.items():
            ones = [i for i, b in enumerate(wd) if b]
            fam.setdefault(tuple(ones[:-1]), []).append((ones[-1], h))
        self.families = []
        self.fam_of = {}
        for key, mem in fam.items():
            mem.sort(reverse=True)               # last one at n-1 first (root)
            root_pos, root = mem[0]
            assert root_pos == n - 1, "root must end in one"
            t = n - 2 - (key[-1] if key else -1)
            self.families.append((t, root, [h for _, h in mem]))
            fid = len(self.families) - 1
            for _, h in mem:
                self.fam_of[h] = fid

    def site_state(self, y, shift):
        h = y % self.B
        return (self.state[h] + shift[self.fam_of[h]] + (y // self.B) * self.g) % 8

    def window(self, x, w, shift, select=None):
        """Direct vote in [x, x+wB) for both bits (or for the residues in select)."""
        D = [0, 0]
        hs = self.words.keys() if select is None else select
        for h in hs:
            j0 = ceil_div(x - h, self.B)
            for a in range(w):
                y = h + (j0 + a) * self.B
                D[self.bit[h]] += ELL[self.site_state(y, shift)]
        return D

    def slide(self, w, shift):
        """D_b(x) for every x in [0,Q), both bits, by sliding."""
        B, Q, g = self.B, self.Q, self.g
        D0, D1 = self.window(0, w, shift)
        out0 = array('i', [0]) * Q
        out1 = array('i', [0]) * Q
        st, va, bi, fo = self.state, self.valid, self.bit, self.fam_of
        for x in range(Q):
            out0[x], out1[x] = D0, D1
            h = x % B
            if va[h]:
                s = (st[h] + shift[fo[h]] + (x // B) * g) % 8
                ch = ELL[(s + w * g) % 8] - ELL[s]
                if bi[h]:
                    D1 += ch
                else:
                    D0 += ch
        return out0, out1


def run(n, k, rng, log):
    d = Date(n, k)
    B, Q, g = d.B, d.Q, d.g
    P1, P0 = positive_count(n - 1, k - 1), positive_count(n - 1, k)
    n1 = sum(1 for h in d.words if d.bit[h])
    n0 = len(d.words) - n1
    assert (n1, n0) == (P1, P0)
    inv = pow(3, -k, Q)
    delta = [((2 ** (n - 1) - 2 ** (n - 1 - r)) * inv) % Q for r in range(n - k + 1)]
    # zero-state lift X of each word, two ways
    X = {}
    for h, wd in d.words.items():
        X[h] = (h + ((-d.state[h]) * pow(3, -k, 8) % 8) * B) % Q
        ones = [i for i, b in enumerate(wd) if b]
        X2 = (-sum(2 ** i * pow(3, -(a + 1), Q) for a, i in enumerate(ones))) % Q
        assert X[h] == X2
    tmax = 0
    for t, root, mem in d.families:
        assert len(mem) == t + 1 and d.bit[root] == 1
        assert all(d.bit[h] == 0 for h in mem[1:])
        for r, h in enumerate(mem):
            assert h == (root + delta[r]) % B, "member residue"
            assert X[h] == (X[root] + delta[r]) % Q, "member lift"
            assert h % 2 ** (k - 1) == root % 2 ** (k - 1)
        tmax = max(tmax, t)
    log.append(f"n={n} k={k} g={g}: {len(d.families)} families (t <= {tmax}), "
               f"populations P1={P1} P0={P0} ({'odd' if P1 % 2 else 'even'}/{'odd' if P0 % 2 else 'even'}); "
               f"member residues and lifts match delta_r")
    nf = len(d.families)
    # random assignments
    for trial in range(3):
        shift = [rng.randrange(8) for _ in range(nf)]
        xs = [rng.randrange(Q) for _ in range(40 if n <= 13 else 8)]
        for x in xs:
            for w in (1, 3, 5, 7):
                Dw = d.window(x, w, shift)
                assert Dw[0] % 2 == (w * P0) % 2 and Dw[1] % 2 == (w * P1) % 2
                comp = d.window((x + w * B) % Q, 8 - w, shift)
                assert [Dw[0], Dw[1]] == [-comp[0], -comp[1]], "complement"
                assert d.window(x, w + 8, shift) == Dw, "period"
            tot = [0, 0]
            for i in range(8):
                Di = d.window((x + i * B) % Q, 1, shift)
                tot[0] += Di[0]; tot[1] += Di[1]
            assert tot == [0, 0], "zero mean over eight translates"
            # transport identity (1): D_0(x) = sum_r J_r(x - delta_r), J_r = roots with t >= r
            for w in (1, 3):
                rhs = 0
                for r in range(1, n - k + 1):
                    sel = [root for t, root, mem in d.families if t >= r]
                    rhs += d.window((x - delta[r]) % Q, w, shift, sel)[1]
                assert rhs == d.window(x, w, shift)[0], "transport identity"
    log.append("   random family shifts: parity, complements, period, zero mean, transport (1) hold at 3 x (40 or 8) endpoints")
    # both odd: strict win always
    if P0 % 2 and P1 % 2:
        for trial in range(3):
            shift = [rng.randrange(8) for _ in range(nf)]
            for w in (1, 3):
                a0, a1 = d.slide(w, shift)
                assert any(a0[x] * a1[x] < 0 for x in range(Q))
        log.append("   both populations odd: every random assignment tried has a strict win (w=1,3)")
    return d, delta


def swap_check(d, delta, rng, log, R=2):
    n, k, B, Q = d.n, d.k, d.B, d.Q
    dd = 2 ** (R + 1)
    M = B // dd
    # two type-1 families with roots in the same column (origin a = 0) and s_A < s_B
    ones = [(root, mem) for t, root, mem in d.families if t == 1]
    by_col = {}
    for root, mem in ones:
        by_col.setdefault(root // M, []).append(root)
    col, roots = max(by_col.items(), key=lambda kv: len(kv[1]))
    roots.sort(key=lambda h: h % M)
    A, Bf = roots[0], roots[-1]
    sA, sB = A % M, Bf % M
    assert sA < sB
    fA, fB = d.fam_of[A], d.fam_of[Bf]
    nf = len(d.families)
    shift = [rng.randrange(8) for _ in range(nf)]
    while shift[fA] == shift[fB]:
        shift[fB] = rng.randrange(8)
    sw = shift.copy()
    sw[fA], sw[fB] = shift[fB], shift[fA]
    # swapping shifts = swapping root indices only when the true root indices agree;
    # in general swap the *assigned root indices*: new shift so that index(A) <-> index(B)
    iA = (d.state[A] + shift[fA]) % 8
    iB = (d.state[Bf] + shift[fB]) % 8
    sw = shift.copy()
    sw[fA] = (iB - d.state[A]) % 8
    sw[fB] = (iA - d.state[Bf]) % 8
    changed_out = 0
    changed_in = 0
    for w in (1, 3):
        b0, b1 = d.slide(w, shift)
        a0, a1 = d.slide(w, sw)
        for x in range(Q):
            if (b0[x], b1[x]) != (a0[x], a1[x]):
                if sA < x % M <= sB:
                    changed_in += 1
                else:
                    changed_out += 1
    assert changed_out == 0
    log.append(f"   swap of two type-1 roots in one column (R={R}, s_A={sA}, s_B={sB}): "
               f"{changed_in} changed (endpoint,width) pairs, all with s in (s_A, s_B]; none outside")


def packets_check(d, delta, rng, log, w):
    """Section 4 with every family treated as long."""
    n, k, B, Q, g = d.n, d.k, d.B, d.Q, d.g
    bstar = 4 if w == g else 3
    L = 2 ** (k - 1)
    I0 = rng.randrange(B)
    cut = I0 + L // 2
    # physical arm sites: [I0, cut) left, [cut, I0+L) right (as integers, may exceed B)
    nf = len(d.families)
    shift = [None] * nf
    per_t = {}
    for fid, (t, root, mem) in enumerate(d.families):
        per_t.setdefault(t, []).append((root, fid))
    triples = 0
    max_sub = {}
    hits_seen = 0
    full_packets = 0
    for t, lst in per_t.items():
        lst.sort()
        sig_list = []
        for root, fid in lst:
            sig = []
            for r in range(t + 1):
                m = (root + delta[r]) % B
                off = (m - I0) % B
                if off < L:
                    site = I0 + off
                    side = 'L' if site < cut else 'R'
                    sig.append((side, site - root))
                else:
                    # not hit; record wrap class so that runs keep a fixed lift
                    sig.append(('-', (root + delta[r] % B) >= B))
            sig_list.append(tuple(sig))
        # maximal runs of equal signature
        runs = []
        for idx, sgn in enumerate(sig_list):
            if runs and runs[-1][0] == sgn:
                runs[-1][1].append(idx)
            else:
                runs.append([sgn, [idx]])
        max_sub[t] = len(runs)
        for sgn, idxs in runs:
            triples += t + 1
            hit = [(r, s) for r, s in enumerate(sgn) if s[0] in 'LR']
            assert len(hit) <= 1, "a family met the arms twice"
            members = [lst[i] for i in idxs]
            if hit:
                hits_seen += len(members)
                r, (side, off) = hit[0]
                members.sort(key=lambda rf: rf[0], reverse=(side == 'L'))   # outwards
                full = len(members) // 8 * 8
                full_packets += full // 8
                for p0 in range(0, len(members), 8):
                    pack = members[p0:p0 + 8]
                    want = TABLE[bstar] if p0 < full else [(1, 1)] * len(pack)
                    for (root, fid), pv in zip(pack, want):
                        # choose the index at the arm site with p = pv
                        site = root + off
                        m = site % B
                        for i in range(8):
                            v = [ELL[(g * j) % 8] for j in range(8)]
                            Dl = [v[(j + w) % 8] - v[j] for j in range(8)]
                            if (-Dl[i] // 2, Dl[(i + bstar) % 8] // 2) == pv:
                                break
                        target_state = (g * i) % 8
                        base = (d.state[m] + (site // B) * g) % 8
                        shift[fid] = (target_state - base) % 8
            else:
                full = len(members) // 8 * 8
                for p0 in range(0, len(members), 8):
                    pack = members[p0:p0 + 8]
                    for j, (root, fid) in enumerate(pack):
                        idx = j if p0 < full else rng.randrange(8)
                        shift[fid] = ((g * idx) - d.state[root]) % 8
    assert None not in shift
    a0, a1 = d.slide(w, shift)
    big = max(max(abs(v) for v in a0), max(abs(v) for v in a1))
    assert big <= triples * 15 * w, "packet bound"
    r0, r1 = d.slide(w, [rng.randrange(8) for _ in range(nf)])
    rand_big = max(max(abs(v) for v in r0), max(abs(v) for v in r1))
    del r0, r1
    # arms
    xt = (cut + bstar * B) % Q
    for arr in (a0, a1):
        c0, t0 = arr[cut % Q], arr[xt]
        for y in range(0, I0 + L - cut + 1):
            assert arr[(cut + y) % Q] <= c0 and arr[(xt + y) % Q] >= t0, "right arm"
        for y in range(0, cut - I0 + 1):
            assert arr[(cut - y) % Q] >= c0 and arr[(xt - y) % Q] <= t0, "left arm"
    log.append(f"   section 4, w={w}, b*={bstar}: {hits_seen} arm hits ({full_packets} complete packets in order (1)) in an interval of {L} sites; "
               f"at most one member per family; directed weak signs on both arms, both targets, both bits; "
               f"max |vote| over all {Q} endpoints = {big} (random shifts: {rand_big}); (t,sublist,r) triples = {triples}; "
               f"max sublists per t = {max(max_sub.values())} (max t = {max(per_t)})")
    return big, triples


def main():
    rng = random.Random(20261231)
    log = []
    tl = ties(40)
    log.append("ties up to 40: " + ", ".join(f"{n}" for n, k in tl))
    for n, k in tl:
        if n > 21 or n < 5:
            continue
        d, delta = run(n, k, rng, log)
        if n >= 13:
            swap_check(d, delta, rng, log)
        for w in (1, 3):
            for rep in range(2):
                packets_check(d, delta, rng, log, w)
    log.append("PASS")
    print("\n".join(log))


if __name__ == "__main__":
    main()
