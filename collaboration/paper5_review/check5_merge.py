"""Claude's independent check of Paper 5 §6 (31 Dec 2026). Logic written afresh; the jump rule and the sign
certificate are my own from the pair.md review (../paper4_review/pair/check_pair_signs.py).

  G1  geometry, sigma = 3: every support of <= 8 marks whose inactive sites fit in 5 consecutive positions,
      up to translation: none of size <= 7, exactly the two size-8 supports of §6.1; sigma = 5 is sigma = 3
      negated and translated (all y);
  G2  the two non-forcing constructions, built explicitly and tested stage by stage (integers, zero class
      sums, no adjacent strict opposite signs): (a) two inactive sites at distance >= 5; (b) the run lemma of
      §6.1 whenever a list lacks one of the four required subsequences: random lists, and every list obtained
      by deleting one letter from either length-14 witness;
  G3  a 4-letter permutation and its reverse have no common supersequence shorter than 7 (exhaustive);
      the runs' alphabets are disjoint and cover the support, so length >= 14;
  G4  the two length-14 lists certify a forced win at all stages 0..14 for sigma = 1, 3, 5, 7; the first under
      all three row permutations pi^q of Y - 21; R = (3,5,4,7,2,0,6,0,2,1,7,3,5,4) and R[:3] = R[11:];
  G5  2114 positive residues mod 2^16; min over 14-blocks of max_(j<3) (x_(j+11) - x_j) = 172;
  G6  the affine formula T^h(x) = 3^F/2^h (x + sum 2^(t_i)/3^(i+1)) and t_i <= floor(gamma i) on random
      inputs; the correction bound rules out h = 15 (gap 11) and h = 1138 (gap 172) for every weight,
      and allows (1139, 719).
"""
import random
import sys
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper4_review" / "pair"))
from check_pair_signs import certificate, jumps, stage_offsets  # noqa: E402

YE = (0, 3, 11, 54, 57, 24, 21, 14)
PI = {3: 5, 5: 4, 4: 3}
S1 = (0, 1, 3, 4, 11, 14, 22, 25)
S2 = (0, 1, 3, 11, 14, 22, 24, 25)
W1 = (1, 3, 4, 25, 22, 11, 0, 11, 22, 14, 25, 1, 3, 4)
W2 = (24, 25, 0, 14, 3, 14, 24, 25, 11, 1, 22, 11, 0, 1)
RUNS = {S1: ((1, 2, 3, 4), (10, 11, 12, 13)), S2: ((1, 2, 3, 4), (9, 10, 11, 12))}
CUT = 23


def sites(y, sigma=3):
    return {t for t, d in enumerate(jumps(y, sigma)) if d}


def canon(S):
    return min(tuple(sorted((y + c) % 32 for y in S)) for c in range(32))


def fits5(inactive):
    return any(all((s - a) % 32 < 5 for s in inactive) for a in range(32))


def g1():
    for y in range(32):
        j3, j5 = jumps(y, 3), jumps(y, 5)
        assert all(j5[(t + 20) % 32] == -j3[t] for t in range(32)), y
    mask = [sum(1 << t for t in sites(y)) for y in range(32)]
    assert all(bin(m).count("1") == 4 for m in mask)
    found = {7: set(), 8: set()}
    for size in (7, 8):
        for rest in combinations(range(1, 32), size - 1):
            u = mask[0]
            for y in rest:
                u |= mask[y]
            if bin(u).count("1") >= 27 and fits5([t for t in range(32) if not u >> t & 1]):
                found[size].add(canon((0,) + rest))
    assert not found[7] and found[8] == {canon(S1), canon(S2)}, found
    assert canon(S1) == S1 and canon(S2) == S2
    print("G1 ok: sigma = 5 jumps are sigma = 3 jumps negated and shifted 20 sites; supports of <= 8 marks whose inactive"
          f" sites fit in 5 consecutive positions: none of size <= 7, size 8 exactly {sorted(found[8])}")


def stages(marks, sigma, v0):
    rows = stage_offsets(marks, sigma)          # cumulative jumps; asserts zero class sums of the jumps
    return [[a + b for a, b in zip(v0, d)] for d in rows]


def no_win(marks, sigma, v0):
    assert all(sum(v0[r::4]) == 0 for r in range(4))
    for v in stages(marks, sigma, v0):
        for t in range(32):
            a, b = v[t], v[(t + 1) % 32]
            if (a > 0 and b < 0) or (a < 0 and b > 0):
                return False
    return True


def balance(v, pos_sites, neg_sites):
    for r in range(4):
        s = sum(v[r::4])
        if s > 0:
            t = next(x for x in neg_sites if x % 4 == r)
            v[t] -= s
        elif s < 0:
            t = next(x for x in pos_sites if x % 4 == r)
            v[t] -= s
    return v


def two_cut_vector(marks, sigma, i1, i2):
    big = 4 * len(marks) + 8
    arcA = [t % 32 for t in range(i1 + 1, i2 if i2 > i1 else i2 + 32)]
    arcB = [t % 32 for t in range(i2 + 1, i1 + 32 if i1 < i2 else i1)]
    v = [0] * 32
    for t in arcA:
        v[t] = big
    for t in arcB:
        v[t] = -big
    return balance(v, arcA, arcB)


def has_subseq(lst, word):
    it = iter(lst)
    return all(any(x == c for x in it) for c in word)


def run_vector(marks, support, run, anchor_right):
    """§6.1 construction in the frame u = -v (run jumps become +1). Returns v, or None if not applicable."""
    big = 4 * len(marks) + 8
    rows = stage_offsets(marks, 3)
    letter = {}
    for s in run:
        hit = [y for y in support if jumps(y, 3)[s]]
        assert len(hit) == 1 and jumps(hit[0], 3)[s] == -1, ("single down letter", s)
        letter[s] = hit[0]
    order = list(reversed(run)) if anchor_right else list(run)
    u = [0] * 32
    h_prev = None                                # stage at which the previous site first became positive
    for idx, s in enumerate(order):
        cnt = [-rows[h][s] for h in range(len(rows))]        # +1 per occurrence of the letter, cumulative
        if idx == 0:
            u[s] = 0
            start = 0
        elif h_prev is None:
            u[s] = -cnt[-1] - 1
            continue
        else:
            u[s] = -cnt[h_prev]
            start = h_prev
        h_prev = next((h for h in range(start + 1, len(rows)) if cnt[h] > cnt[h - 1]), None)
    lo, hi = run[0], run[-1]
    right = [t for t in range(hi + 1, CUT)]
    left = [t % 32 for t in range(CUT + 1, lo + 32)]
    pos, neg = (right, left) if anchor_right else (left, right)
    for t in pos:
        u[t] = big
    for t in neg:
        u[t] = -big
    u = balance(u, pos, neg)
    return [-x for x in u]


def g2(trials=20000):
    rng = random.Random(7)
    # (a) two inactive sites at distance >= 5
    count_a = 0
    for _ in range(trials // 4):
        size = rng.randint(1, 8)
        S = rng.sample(range(32), size)
        act = set().union(*(sites(y) for y in S))
        ina = [t for t in range(32) if t not in act]
        pairs = [(a, b) for a in ina for b in ina if 5 <= (b - a) % 32 <= 27]
        if not pairs:
            continue
        i1, i2 = pairs[0]
        marks = [rng.choice(S) for _ in range(rng.randint(1, 30))]
        for sigma in (3, 5):
            act5 = set().union(*(set(t for t, d in enumerate(jumps(y, sigma)) if d) for y in S))
            if i1 in act5 or i2 in act5:
                continue
            assert no_win(marks, sigma, two_cut_vector(marks, sigma, i1, i2)), (S, marks)
            count_a += 1
    # (b) the run lemma
    count_b, lists = 0, 0
    tests = []
    for S, W in ((S1, W1), (S2, W2)):
        for _ in range(trials):
            tests.append((S, [rng.choice(S) for _ in range(rng.randint(1, 22))]))
        for k in range(14):
            tests.append((S, list(W[:k] + W[k + 1:])))
    for S, marks in tests:
        lists += 1
        missing = 0
        for run in RUNS[S]:
            word_lr = [next(y for y in S if jumps(y, 3)[s]) for s in run]
            for anchor_right, word in ((True, word_lr[::-1]), (False, word_lr)):
                if has_subseq(marks, word):
                    continue
                missing += 1
                assert no_win(marks, 3, run_vector(marks, S, run, anchor_right)), (S, marks, run, anchor_right)
                count_b += 1
        if len(marks) <= 13:
            assert missing, ("a list of length <= 13 has all four subsequences", S, marks)
    for S, W in ((S1, W1), (S2, W2)):
        for run in RUNS[S]:
            word = [next(y for y in S if jumps(y, 3)[s]) for s in run]
            assert has_subseq(W, word) and has_subseq(W, word[::-1])
    print(f"G2 ok: (a) {count_a} explicit no-win vectors from two cuts at distance >= 5;"
          f" (b) {count_b} explicit no-win vectors from the run lemma over {lists} lists (incl. all 28 one-letter"
          f" deletions of the witnesses); no list of length <= 13 had all four subsequences; witnesses have all four")


def g3():
    a, b = "abcd", "dcba"
    short = [w for L in range(1, 7) for w in product(a, repeat=L) if has_subseq(w, a) and has_subseq(w, b)]
    seven = [w for w in product(a, repeat=7) if has_subseq(w, a) and has_subseq(w, b)]
    assert not short and seven
    for S in (S1, S2):
        words = [[next(y for y in S if jumps(y, 3)[s]) for s in run] for run in RUNS[S]]
        assert not set(words[0]) & set(words[1]) and sorted(words[0] + words[1]) == list(S)
    print(f"G3 ok: no word of length <= 6 contains abcd and dcba ({len(seven)} of length 7 do); run alphabets disjoint,"
          " covering each support: length >= 7 + 7 = 14")


def pi_pow(a, q):
    for _ in range(q % 3):
        a = PI.get(a, a)
    return a


def g4():
    res = tuple((y - 21) % 32 for y in YE)
    R = tuple(res.index(y) for y in W1)
    assert R == (3, 5, 4, 7, 2, 0, 6, 0, 2, 1, 7, 3, 5, 4) and R[:3] == R[11:] and sorted(set(res)) == list(S1)
    out = []
    for name, lists in (("W1", [tuple(res[pi_pow(a, q)] for a in R) for q in range(3)]), ("W2", [W2])):
        for q, marks in enumerate(lists):
            for sigma in (1, 3, 5, 7):
                cert = certificate(marks, sigma, stages=range(15))
                assert cert is not None, (name, q, sigma)
                out.append((name, q, sigma, cert[:2]))
    print(f"G4 ok: forced-win certificates for W1 (q = 0, 1, 2) and W2, every odd shift, stages 0..14: {out}")


def g5():
    live = []
    for x in range(1 << 16):
        y, p, ok = x, 1, True
        for t in range(1, 17):
            if y & 1:
                p *= 3
                y = (3 * y + 1) >> 1
            else:
                y >>= 1
            if p <= 1 << t:
                ok = False
                break
        if ok:
            live.append(x)
    ext = live + [x + (1 << 16) for x in live[:13]]
    best = min(max(ext[i + j + 11] - ext[i + j] for j in range(3)) for i in range(len(live)))
    assert len(live) == 2114 and best == 172
    print(f"G5 ok: {len(live)} positive residues mod 2^16; min over blocks of max span = {best}")
    return best


def floor_gamma(i):
    t = 0
    while 1 << (t + 1) < 3 ** i:
        t += 1
    return t if i else 0


def bound_ok(h, F, gap):
    """True if two positive words of length h, weight F, could have corrections differing by >= gap."""
    if 3 ** F <= 1 << h:
        return False
    G = sum(((1 << min(FG[i], h - F + i)) - (1 << i)) * 3 ** (F - 1 - i) for i in range(F))
    return G >= gap * 3 ** F


def g6(gap):
    rng = random.Random(11)
    for _ in range(300):
        h = rng.randint(1, 80)
        x = rng.randrange(1, 1 << 90)
        y, ts, F, p = x, [], 0, 1
        pos = True
        for t in range(h):
            if y & 1:
                ts.append(t)
                F += 1
                y = (3 * y + 1) >> 1
            else:
                y >>= 1
        assert Fraction(y) == Fraction(3 ** F, 1 << h) * (x + sum(Fraction(1 << ti, 3 ** (i + 1)) for i, ti in enumerate(ts)))
        A = 0
        bits = []
        z = x
        for t in range(h):
            bits.append(z & 1)
            z = (3 * z + 1) >> 1 if z & 1 else z >> 1
        if all(3 ** sum(bits[:t]) > 2 ** t for t in range(1, h + 1)):
            assert all(i <= ti <= min(floor_gamma(i), h - F + i) for i, ti in enumerate(ts))
    assert not any(bound_ok(15, F, 11) for F in range(16))
    assert not any(bound_ok(1138, F, gap) for F in range(1139))
    assert bound_ok(1139, 719, gap)
    print(f"G6 ok: affine formula and t_i <= min(floor(gamma i), h - F + i) on random inputs; no weight allows gap 11 at"
          f" h = 15 or gap {gap} at h = 1138; (1139, 719) is allowed by the bound")


FG = [floor_gamma(i) for i in range(1200)]

if __name__ == "__main__":
    g1()
    g2()
    g3()
    g4()
    g6(g5())
    print("ALL §6 CHECKS PASSED")
