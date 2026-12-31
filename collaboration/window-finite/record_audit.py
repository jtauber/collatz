"""Exact local checks for the finite-first draft. Python 3.9+, standard library.

Run python3 -B record_audit.py suffix_certificate.txt from the review bundle.
This checks constants and finite identities, not the general analytic proof.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
if not (here / "effective_audit.py").exists():
    sys.path.insert(0, str(here.parent))
from effective_audit import check, log_bounds, passes
from suffix_certificate import check_lifts, survivor_masses, report


def analytic_constants():
    lo, hi = log_bounds(2)
    # Sine Taylor lower bound at 1/sqrt(97). Use pi in (3.14,22/7).
    check((Q("3.14")*(1-Q(22, 7)**2/(6*97)))**2 > Q("9.5"), "clipping")
    check(Q("9.5")*Q("0.369")*Q("0.99")/97 > Q(1, 28), "record energy")
    check(Q("9.5")*Q("0.37")/97 < lo, "lost carry")
    check(hi/21+Q(1, 50) < Q("0.06"), "frequency range")
    check(3+3*hi < 6, "harmonic cost")
    # Use a near-central weight below pn and rotate at a prefix minimum.
    check(128*Q("0.630") > 80 and 128*Q("0.369") > 47, "binomial range")
    check((1-Q(1, 80))/(1+Q(2, 47)) > Q(9, 10) and
          Q(9, 10)**2 > Q("0.59") and 2*Q("1.585") < 12, "rotation")
    # e > 8/3, and sqrt(2) < 3/2.
    check(4+38*2**32*Q(3, 2) < 2**38, "TV cost")
    check(38*lo > Q(4000, 900) and 7*lo > 2, "small U variation and L cutoff")
    # Joint count cutoff. Bound the tilted d-sum on any lattice of spacing 1.
    tau, t, beta = Q("0.6081"), Q("0.43"), Q(7, 300)
    alpha = 1 - Q("1.585")*tau
    r = Q(100, 109)
    geom = 2/(1-r) + r/(1-r)**2
    check(log_bounds(Q(100, 59))[0] > t+Q("0.09"), "tilted tail")
    check(geom < 256 and 72/Q("0.58")**8 + geom < 2**14, "tilted sum")
    check(t*(tau-Q(1, 2))-t*t/8 == Q("0.0233705") > beta, "joint tail")
    check(alpha > Q(1, 28) and lo > Q("0.693") and
          alpha*Q("0.94")*Q("0.693") > beta, "nonexceptional states")
    check(beta/21 == Q(1, 900) and Q(1, 56)-hi/42 > beta/21+Q(1, 4200),
          "transfer slack")
    check(6+84*Q(3, 8) < 38 and 5*2**60 + 38*Q(3, 2)*2**61 < 2**67,
          "exceptional count")
    check(4000 < 900*7*lo and (4000//21) >= 190 and 190*alpha > 4, "window")
    check(36+32 == 68 and 68/(1-beta) < 96, "rounding")
    check(12*hi+8*hi/900 < 128*Q("0.24")*lo and
          (Q(3, 2)+Q(1, 900))/128 < Q("0.24")*lo, "small starts")
    check(Q(1, 5)*8000-3 > Q(8000, 900), "extra depth")
    print("Joint cutoff: tail rate", t*(tau-Q(1, 2))-t*t/8,
          "image rate >", alpha*Q("0.94")*Q("0.693"), "target", beta)
    print("Clipping, weighted energy, frequency range, TV and compression constants passed.")


def change_of_law():
    # q may vary with all preceding pairs. The local identities are affine in q
    # before normalisation, so testing endpoints also checks their extreme cases.
    for p in (Q(63, 100), Q(631, 1000)):
        for q in (Q(0), Q(1, 7), Q(3, 4), Q(1)):
            delta = 2*p*(1-p)*(1-q)
            old = [(1-p)**2, p*(1-p)*q, p*(1-p)*q, p*p]
            new = old.copy()
            new[0] += delta*(1-1/(2*p))
            r = 1-delta/(2*p)
            check(sum(new) == r == 1-(1-p)*(1-q), "mass")
            check(sum(w*i for w, i in zip(new, (0, 1, 1, 2))) == 2*p*r, "drift")
            check(new[-1]*(2-2*p)**2 > r/5, "variance")
            check(all(0 <= x <= y for x, y in zip(old, new)), "domination")
    print("Drift-preserving pair-law checks passed.")


def difference_checks():
    # Compare (unnormalised) autocorrelations on Z/3^k at every residue.
    # This proves the claimed finite orientation products at ALL frequencies
    # in the small examples without evaluating trigonometric functions.
    total = 0
    for n, pairs, s in ((8, 3, 2), (12, 4, 3), (14, 6, 4)):
        groups = defaultdict(list)
        for word in product((0, 1), repeat=n):
            counts = tuple(word[i]+word[i+1] for i in range(0, 2*pairs, 2))
            key = counts, word[2*pairs:]
            c = 0
            for i, bit in enumerate(word):
                c = (1+2*bit)*c + bit*2**i
            m = 3**sum(word)
            groups[key].append(c*pow(2, -n-s, m) % m)
        for (counts, tail), zs in groups.items():
            total += 1
            m = 3**(sum(counts)+sum(tail))
            actual = Counter((x-y) % m for x in zs for y in zs)
            expected = Counter({0: 1})
            a = 0
            for j, b in enumerate(counts):
                if b == 1:
                    mod = 3**(a+1)
                    d = pow(2, 2*j-n-s, mod)*(m//mod)
                    nxt = Counter()
                    for x, mass in expected.items():
                        for y in (0, 0, d, -d):
                            nxt[(x+y) % m] += mass
                    expected = nxt
                a += b
            check(actual == expected, ("record autocorrelation", n, counts, tail))
    print(total, "record autocorrelations verified by exact residue histograms.")


def verify_run(path):
    # Recompute survivor masses independently by forward addition with J86
    # retained, then use upward-rounded bounds from the saved frequency scan.
    lines = path.read_text().splitlines()
    rows = [list(map(int, row.split())) for row in lines
            if len(row.split()) == 3 and row.split()[0].isdigit()]
    check([row[0] for row in rows] == list(range(39, 87)), "complete log")
    errs = {a: Q(err, 10**12) for a, err, omitted in rows}
    for n in range(504, 517):
        powers = [3**i for i in range(n+1)]
        law = survivor_masses(n)
        row = [1]
        for j in range(1, 87):
            row = [x+y for x, y in zip([0]+row, row+[0])]
            if j % 2 == 0:
                row = [v if passes(n, j, powers[k]) else 0 for k, v in enumerate(row)]
        masses = {}
        # A forward propagation separately from each initial count.
        for a, num in enumerate(row):
            if not num:
                continue
            live = [num]
            for j in range(87, n+1):
                live = [x+y for x, y in zip([0]+live, live+[0])]
                if j == 87 and n == 516:
                    continue
                height = 4096*(1+min(j, n-j))**2
                live = [v if (1 << j) < height*powers[a+i] else 0
                        for i, v in enumerate(live)]
            if sum(live):
                masses[a] = sum(live)
        count = sum(masses.values())
        check(law == {a: Q(num, count) for a, num in masses.items()}, ("masses", n))
        check(sum(m for a, m in law.items() if a > 73) < Q(126, 10**9),
              ("strict omitted mass", n))
        if n == 512:
            check(Q("6.06e-8") < Q(count, 2**512) < Q("6.08e-8"), "survivor fraction")
            print("512-step survivor count", count)
    report(survivor_masses(512), errs)
    for stop, tv in [(71, 244678), (73, 247065), (75, 266601), (78, 680906)]:
        check(16*max(e for a, e in errs.items() if a <= stop) <= Q(tv, 10**9),
              ("displayed TV", stop))
    check(Q(116852, 10**12) < Q(2, 10**7) and Q(247065, 10**9) < Q(1, 4000),
          "headline")
    check(16*Q(15259372, 10**12) == Q("0.000244149952") and
          4096*Q(15259372, 10**12) < Q("0.062503"), "two means")
    # Bound 5-H(V|O) by the mean secant bound, including the extreme cells.
    def deficit(a):
        delta = 32*errs[a]
        if delta >= 1:
            return 5
        return min(5, delta**2/(2*Q("0.693")*(1-delta**2)))
    loss = sum(m*deficit(a) for a, m in survivor_masses(512).items())
    check(loss <= Q("0.00000017203236") < Q("1.721e-7"), "entropy deficit")
    print("Upper bound on 5-H(V|O) in 1e-14 bits", -(-loss*10**14//1))
    print("Forward survivor counts and all displayed numerical bounds passed.")


if __name__ == "__main__":
    analytic_constants()
    change_of_law()
    difference_checks()
    check_lifts()
    if len(sys.argv) > 1:
        verify_run(Path(sys.argv[1]))
