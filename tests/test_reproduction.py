"""Regression tests: every published number we reproduce.

Run:  python3 -m unittest discover -s tests -v
"""

import json
import os
import subprocess
import unittest
from fractions import Fraction

from cycles import sdw
from cycles.all_cycles import X0_needed, cycle_bound, eliahou_lengths, staircase
from cycles.cf import convergents, delta_cf, min_denominator_above_delta, simplest_between, strip_points
from cycles.chain import one_cycles_up_to, solve_chain
from cycles.mcycles import TESTS_ALL, TESTS_SDW, hercher_bootstrap, search
from cycles import lean_hcert, lean_mcert, lean_sieve
from cycles.numbers import LN2, I, delta, precision, set_precision
from cycles.steiner import steiner
from cycles.all_cycles import eps_linear
from cycles.tsum import Prover, push_bits
from cycles.variants import (MAPS, Map, approximation_kind, census, eliahou_bound, one_circuit_range,
                             product_formula_holds, stopping_stats, stopping_time_counts,
                             stopping_time_histogram)

SDW_X0 = 5 * 2**60  # Simons-de Weger (2010)
HERCHER_X0 = 695 * 2**60  # Hercher (2023)
BARINA_X0 = 2**71 - 1  # Barina (2025): all n < 2^71 verified
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUST_BIN = os.path.join(ROOT, "tsum-rs", "target", "release", "tsum")
TREE_BIN = os.path.join(ROOT, "tsum-rs", "target", "release", "tree")
C_TARGET = Fraction(27087, 50000)  # 0.54174


def setUpModule():
    set_precision(500)


class ContinuedFraction(unittest.TestCase):
    def test_partial_quotients(self):
        self.assertEqual(delta_cf()[:21], [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15])

    def test_sdw_corollary2_denominators(self):
        q = [c[1] for c in convergents()]
        self.assertEqual((q[19], q[20], q[21]), (397573379, 6189245291, 6586818670))

    def test_simplest_between(self):
        self.assertEqual(simplest_between(Fraction(1, 3), Fraction(1, 2)), Fraction(2, 5))

    def test_strip_points_brute_force(self):
        import math

        dl, _ = delta().fractions()
        Q, eta = 200000, Fraction(1, 5000)
        got = sorted(strip_points(Q, I(eta)))
        want = [(q, math.ceil(q * dl)) for q in range(1, Q + 1) if 0 < math.ceil(q * dl) - q * dl < eta]
        self.assertEqual(got, want)


class AllCycles(unittest.TestCase):
    def test_eliahou_1993(self):
        b = cycle_bound(2**40, "eliahou")
        self.assertEqual((b.K, b.length), (10781274, 17087915))
        self.assertTrue(b.exact)

    def test_eliahou_structure(self):
        # every permitted length is 301994a + 17087915b + 85137581c, b>=1, ac=0
        def rep(n):
            for c in range(n // 85137581 + 1):
                for b in range(1, (n - 85137581 * c) // 17087915 + 1):
                    r = n - 85137581 * c - 17087915 * b
                    if r % 301994 == 0 and (c == 0 or r == 0):
                        return True
            return False

        lengths = eliahou_lengths(2**40, 200_000_000)
        self.assertEqual(lengths[0], (17087915, 10781274))
        self.assertTrue(all(rep(p) for p, _ in lengths))

    def test_hercher_all_m(self):
        # Hercher 2023, Table 1 last line: "for all m: K > 7.20e10" (X0 = 695*2^60)
        b = cycle_bound(HERCHER_X0, "eliahou")
        self.assertEqual((b.K, b.length), (72057431991, 114208327604))

    def test_barina_2_71(self):
        # Barina's 2^71 alone (with Eliahou or Hercher Thm 27) does not pass the next step
        for meth in ("eliahou", "hercher27"):
            self.assertEqual(cycle_bound(BARINA_X0, meth).K, 72057431991)

    def test_hercher_remark_28(self):
        # K > 1.375e11 needs X0 >= 3781*2^60 (trivial) or 2836*2^60 (Theorem 27)
        self.assertEqual(int(float(X0_needed(137_500_000_000)) / 2**60) + 1, 3781)
        self.assertEqual(int(float(X0_needed(137_500_000_000, Fraction(3, 4))) / 2**60) + 1, 2836)

    def test_k_roadmap(self):
        """RESULTS.md, roadmap for K: log2 of the verification each step needs."""
        from math import log2
        table = {137528045312: (71.88, 71.47, 71.00), 890638885193: (75.43, 75.02, 74.55),
                 1643749725074: (78.33, 77.92, 77.45)}
        for K, row in table.items():
            for c, want in zip((Fraction(1), Fraction(3, 4), Fraction(27087, 50000)), row):
                self.assertAlmostEqual(log2(float(X0_needed(K, c).hi)), want, places=2)

    def test_k_at_77(self):
        """Cycles.cycle_bound_at_77: the 3/4 window at 2^77 - 1 gives K >= 890,638,885,193."""
        b = cycle_bound(2**77 - 1, "hercher27")
        self.assertEqual((b.K, b.length), (890638885193, 1411629234715))

    def test_climb_identity(self):
        """RESULTS.md: Lambda = sum over climbs of log(1 + (1 - (2/3)^k)/s), exactly, on the
        cycles of T through 1, -5 and -17."""
        from math import log

        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        for x0 in (1, -5, -17):
            cyc, y = [x0], T(x0)
            while y != x0:
                cyc.append(y)
                y = T(y)
            K = sum(v % 2 for v in cyc)
            lam = len(cyc) * log(2) - K * log(3)
            tot = 0.0
            for i, v in enumerate(cyc):
                if v % 2 == 1 and cyc[i - 1] % 2 == 0:
                    k, w = 0, v
                    while w % 2 == 1:
                        k, w = k + 1, T(w)
                    tot += log(1 + (1 - (2 / 3) ** k) / v)
            self.assertAlmostEqual(lam, tot, places=12)

    def test_k_uncond_31_33_36(self):
        """Cycles.cycle_bound_uncond_31, _33 and _36 (not in the default build): K >= 79,335 at
        2^31 - 1 and K >= 190,537 at 2^33 - 1 and 2^36 - 1, with their Farey neighbours."""
        for e, a, b, c, d in ((31, 50508, 31867, 75235, 47468),
                              (33, 176251, 111202, 125743, 79335),
                              (36, 176251, 111202, 125743, 79335)):
            bd = cycle_bound(2**e - 1, "hercher27")
            self.assertEqual((bd.K, bd.length, b * c - a * d), (b + d, a + c, 1))

    def test_k_uncond(self):
        """Cycles.cycle_bound_uncond: the 3/4 window at 2^28 - 1, the kernel's own check, gives
        K >= 47,468 and length >= 75,235 (Farey neighbours 50508/31867 and 24727/15601)."""
        b = cycle_bound(2**28 - 1, "hercher27")
        self.assertEqual((b.K, b.length), (47468, 75235))
        self.assertEqual((31867 + 15601, 50508 + 24727, 31867 * 24727 - 50508 * 15601),
                         (47468, 75235, 1))

    def test_staircase(self):
        qs = [q for _, q, _ in staircase(Fraction(2), 45)]
        self.assertIn(72057431991, qs)
        self.assertEqual(qs[qs.index(72057431991) + 1], 137528045312)


class SimonsDeWeger(unittest.TestCase):
    def test_K1(self):
        self.assertTrue(4.8180e15 < sdw.K1(63, SDW_X0) < 4.8182e15)

    def test_K2_constant_1_4784(self):
        k2 = I(sdw.K2(91, SDW_X0)) / (I(91) * delta() ** 91)
        self.assertTrue(1.4783 < float(k2) < 1.4785)

    def test_champions(self):
        self.assertEqual(sdw.n_and_A(64, SDW_X0), (218, 55))
        self.assertEqual(sdw.n_and_A(512, SDW_X0), (230, 100))

    def test_corollary_11(self):
        self.assertEqual(sdw.lemma10_lower(6, SDW_X0), 267118416222671843)
        self.assertEqual(sdw.lemma10_lower(29, SDW_X0), 6234549927241963)

    def test_lemma18_primitive_counts(self):
        from math import gcd

        published = {75: 0, 76: 3, 77: 4, 78: 6, 79: 9, 81: 19, 82: 33}
        for m, n in published.items():
            r = search(m, SDW_X0, TESTS_SDW)
            prim = [c for c in r.survivors if gcd(c.K, c.K + c.L) == 1]
            self.assertEqual(len(prim), n, m)
        r76 = search(76, SDW_X0, TESTS_SDW)
        self.assertEqual(
            [c.K for c in r76.survivors], [117972833293231014, 124207383220472977, 130441933147714940]
        )


class Hercher(unittest.TestCase):
    def test_bootstrap_m91(self):
        steps = hercher_bootstrap(91, HERCHER_X0, 7 * 10**11, max_steps=7)
        self.assertEqual([s.m2 for s in steps], [47, 67, 77, 82, 86, 88, 91])
        self.assertTrue(7.94e21 < steps[-1].K_out < 7.95e21)
        self.assertGreater(steps[-1].K_out, sdw.K2(91, HERCHER_X0))

    def test_direct_search_boundary(self):
        self.assertTrue(search(91, HERCHER_X0).excluded)
        self.assertFalse(search(92, HERCHER_X0).excluded)

    def test_barina_m92_obstruction_is_q43(self):
        r = search(92, BARINA_X0)
        q43 = convergents()[43][1]
        self.assertEqual([c.K for c in r.survivors], [q43])

    def test_theorem27_by_computer(self):
        self.assertTrue(Prover(BARINA_X0, Fraction(3, 4)).prove())


class LeanMeasure(unittest.TestCase):
    """Rhin's bound can be replaced by bounds proved in Lean (mmusson/collatz):
    K1 changes, but K2 and the whole m-cycle search at 2^71 do not."""

    def test_K1_changes(self):
        self.assertTrue(2.610e21 < sdw.K1(91, BARINA_X0, "rhin") < 2.612e21)
        self.assertTrue(1.205e22 < sdw.K1(91, BARINA_X0, "lean59") < 1.206e22)
        self.assertTrue(4.754e20 < sdw.K1(91, BARINA_X0, "leangap") < 4.756e20)

    def test_same_search_at_2_71(self):
        def key(r):
            return r.Kmax, [(c.K, c.L, c.alive) for c in r.candidates]

        for m in (40, 68, 87, 91, 92):
            ref = key(search(m, BARINA_X0))
            for measure in ("lean59", "leangap"):
                self.assertEqual(key(search(m, BARINA_X0, measure=measure)), ref, (m, measure))

    def test_boundaries_at_2_71(self):
        self.assertTrue(search(91, BARINA_X0, measure="leangap").excluded)
        q43 = convergents()[43][1]
        self.assertEqual([c.K for c in search(92, BARINA_X0, measure="leangap").survivors], [q43])
        # Simons-de Weger's own tests reach m <= 82
        self.assertTrue(search(82, BARINA_X0, TESTS_SDW, measure="leangap").excluded)
        self.assertFalse(search(83, BARINA_X0, TESTS_SDW, measure="leangap").excluded)

    def test_leangap_range(self):
        sdw.K1(230, BARINA_X0, "leangap")
        with self.assertRaises(ValueError):
            sdw.K1(240, BARINA_X0, "leangap")


class LeanMCert(unittest.TestCase):
    """cycles/lean_mcert.py: the strip certificate for at most 82 runs
    (terras/Cycles/MCert82.lean)."""

    def setUp(self):
        self.prec = precision()

    def tearDown(self):
        set_precision(self.prec)

    def test_82(self):
        g = lean_mcert.generate(82)
        self.assertEqual(g["K1"], 183897420366515572281)
        pts = sorted((K, p) for _, _, K, p, _, _ in g["points"])
        self.assertEqual(len(pts), 10)
        self.assertTrue(all(ok for *_, ok in g["points"]))
        eta = I(Fraction(82, 2**71)) / LN2()
        self.assertEqual(pts, sorted(strip_points(g["K1"] - 1, eta)))

    def test_83_has_a_survivor(self):
        g = lean_mcert.generate(83)
        self.assertEqual(sum(not ok for *_, ok in g["points"]), 1)

    def test_generated_file_is_current(self):
        path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles", "MCert82.lean")
        with open(path) as f:
            self.assertEqual(f.read(), lean_mcert.lean(lean_mcert.generate(82)))


class LeanHCert(unittest.TestCase):
    """cycles/lean_hcert.py: the strip certificate for at most 91 runs, Hercher's way
    (terras/Cycles/HCert91.lean), and for at most 101 runs at 2^77 (HCert101At77.lean)."""

    def setUp(self):
        self.prec = precision()

    def tearDown(self):
        set_precision(self.prec)

    def test_91(self):
        g = lean_hcert.generate(91)
        self.assertEqual(g["K1"], 12602459488003089449209)
        self.assertEqual(len(g["points"]), 707)
        self.assertEqual(g["survivors"], [])
        eta = I(Fraction(91, 2**71)) / LN2()
        pts = sorted((K, p) for K, p, _ in g["points"])
        self.assertEqual(pts, sorted(strip_points(g["K1"] - 1, eta)))

    def test_92_leaves_q43(self):
        g = lean_hcert.generate(92)
        self.assertEqual(g["survivors"], [(205632218873398596256, 325919355854421968365)])

    def test_generated_file_is_current(self):
        path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles", "HCert91.lean")
        with open(path) as f:
            self.assertEqual(f.read(), lean_hcert.lean(lean_hcert.generate(91)))

    def test_101_at_77(self):
        """At 2^77, with the logs to 55 places, the same check reaches m <= 101."""
        g = lean_hcert.generate(101, 77, 55)
        self.assertEqual(g["K1"], 1377295911446394663468310)
        self.assertEqual(len(g["points"]), 1329)
        self.assertEqual(g["survivors"], [])
        eta = I(Fraction(101, 2**77)) / LN2()
        pts = sorted((K, p) for K, p, _ in g["points"])
        self.assertEqual(pts, sorted(strip_points(g["K1"] - 1, eta)))

    def test_102_at_77_leaves_q45(self):
        g = lean_hcert.generate(102, 77, 55)
        self.assertEqual(g["survivors"], [(31150961018190238869556, 49373105075258054570781)])

    def test_threshold_92(self):
        """The Lean route needs a verification up to 2^74.26 for m <= 92 (RESULTS.md)."""
        def floor(t):
            return int(Fraction(2) ** int(t) * Fraction(2 ** (t - int(t))))
        self.assertEqual(lean_hcert.generate(92, digits=80, floor=floor(74.27))["survivors"], [])
        self.assertEqual(lean_hcert.generate(92, digits=80, floor=floor(74.25))["survivors"],
                         [(205632218873398596256, 325919355854421968365)])

    def test_variants(self):
        """Where the Lean route's extra verification goes (RESULTS.md): with Hercher's charge
        outside the window (Theorem 14), m <= 93 needs 2^74.42, as the full search does; with
        real floors, m <= 92 needs 2^73.89. The plain variant is hok."""
        def floor(t):
            return int(Fraction(2) ** int(t) * Fraction(2 ** (t - int(t))))
        q43 = [(205632218873398596256, 325919355854421968365)]
        cor17 = lean_hcert.variant_ok(cor17=True)
        self.assertEqual(lean_hcert.generate(93, digits=80, floor=floor(74.43), ok=cor17)
                         ["survivors"], [])
        self.assertNotEqual(lean_hcert.generate(93, digits=80, floor=floor(74.41), ok=cor17)
                            ["survivors"], [])
        real = lean_hcert.variant_ok(real=True)
        self.assertEqual(lean_hcert.generate(92, digits=80, floor=floor(73.90), ok=real)
                         ["survivors"], [])
        self.assertEqual(lean_hcert.generate(92, digits=80, floor=floor(73.87), ok=real)
                         ["survivors"], q43)
        plain = lean_hcert.generate(92, ok=lean_hcert.variant_ok())
        self.assertEqual(plain["points"], lean_hcert.generate(92)["points"])

    def test_fractional_floor_certificate(self):
        """With 45-place logs a floor of 2^74.3 is enough for m <= 92, and the certificate
        names the floor as a literal and keeps to 100 characters a line."""
        N = 23255660452608980549632  # about 2^74.3
        g = lean_hcert.generate(92, digits=45, floor=N)
        self.assertEqual(g["survivors"], [])
        text = lean_hcert.lean(g)
        self.assertIn(f"hsearch {N} 45 ", text)
        self.assertIn(f"(hN : ∀ i, {N} ≤ T^[i] y)", text)
        self.assertIn("namespace Cycles.HCert92Floor", text)
        self.assertLessEqual(max(len(line) for line in text.splitlines()), 100)

    def test_generated_file_at_28_is_current(self):
        """Cycles/PCert30At28.lean, for mcycle_bound_uncond: with pairs, 583 points, none
        survive; without pairs one does, and at m = 31 the floor 2^28 is not enough."""
        g = lean_hcert.generate(30, 28, 45, pairs=True)
        self.assertEqual((len(g["points"]), g["survivors"]), (583, []))
        path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles",
                            "PCert30At28.lean")
        with open(path) as f:
            self.assertEqual(f.read(), lean_hcert.lean(g))
        self.assertEqual(lean_hcert.generate(30, 28, 45)["survivors"], [(10781274, 17087915)])
        self.assertNotEqual(lean_hcert.generate(31, 28, 45, pairs=True)["survivors"], [])

    def test_pair_bound(self):
        """Cycles/Pairs.lean, pair_le: two consecutive runs cost g(s) + g(s') <= 3/(2N), with
        g(s) = (1 - (2/3)^k)/s, for every odd s < 2^14 and the largest floor N its run
        allows (s, s' >= N, and s >= 2N + 1 after two or more halvings, F2); and the charge
        for R runs is never more than R/N."""
        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

        def climb(n):
            k = 0
            while n % 2 == 1:
                n, k = T(n), k + 1
            return k, n

        for s in range(1, 2**14, 2):
            k, y = climb(s)
            fall = 0
            while y % 2 == 0:
                y, fall = T(y), fall + 1
            k2, _ = climb(y)
            g = (1 - Fraction(2, 3) ** k) / s + (1 - Fraction(2, 3) ** k2) / y
            nmax = min(s, y) if fall == 1 else min(y, (s - 1) // 2)
            if nmax >= 1:
                self.assertLessEqual(g, Fraction(3, 2 * nmax), s)
        self.assertTrue(all(lean_hcert.pair_charge(r) <= 2 * r for r in range(1000)))
        self.assertEqual([lean_hcert.pair_charge(r) for r in range(5)], [0, 2, 3, 5, 6])

    def test_quad_bound(self):
        """Cycles/Quads.lean, quad_le: four consecutive runs cost at most 11/(4N), for the runs
        from every odd s < 2^13 and the largest floor N they allow (every start at least N, and
        at least 2N + 1 before two or more halvings); quad_charge is monotone and never more
        than two pairs."""
        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

        def run(s):  # (climb, fall, next start) of the run from odd s
            k, n = 0, s
            while n % 2 == 1:
                n, k = T(n), k + 1
            fall = 0
            while n % 2 == 0:
                n, fall = T(n), fall + 1
            return k, fall, n

        worst = Fraction(0)
        for s in range(1, 2**13, 2):
            starts, cost, nmax = [], Fraction(0), None
            x = s
            for _ in range(4):
                k, fall, nxt = run(x)
                cost += (1 - Fraction(2, 3) ** k) / x
                cap = x if fall == 1 else (x - 1) // 2
                nmax = cap if nmax is None else min(nmax, cap)
                x = nxt
                if x == 1:
                    break
            if x == 1 or nmax < 1:
                continue
            self.assertLessEqual(cost, Fraction(11, 4 * nmax), s)
            worst = max(worst, cost * nmax)
        self.assertGreater(worst, 2)  # the bound is not vacuous on these runs
        q = [lean_hcert.quad_charge(r) for r in range(200)]
        self.assertEqual(q[:9], [0, 4, 6, 10, 11, 15, 17, 21, 22])
        self.assertTrue(all(a <= b for a, b in zip(q, q[1:])))
        self.assertTrue(all(lean_hcert.quad_charge(r) <= 2 * lean_hcert.pair_charge(r)
                            for r in range(200)))

    def test_worst_runs(self):
        """RESULTS.md, "No charge gets further": with the block equation exact, the worst R runs
        cost (97R + 65)/162 or (97R + 49)/162 (in 1/N), under Theorem 14 and quad_charge; with
        only its bound, four runs reach 73/27, and an odd number of runs from 19 on more than
        Theorem 14."""
        for R in range(1, 7):  # chain = R - 1: every break point
            w = lean_hcert.worst_charge(R)
            self.assertAlmostEqual(lean_hcert.worst_runs(R, chain=max(1, R - 1)), float(w), places=9)
            self.assertLess(w, Fraction(97 * R + 73, 162))
            self.assertLessEqual(w, Fraction(lean_hcert.quad_charge(R), 4))
        self.assertAlmostEqual(lean_hcert.worst_runs(4, exact=False), 73 / 27, places=9)
        relaxed = lean_hcert.worst_runs(19, exact=False, kmax=10, grid=50, chain=1)
        self.assertAlmostEqual(relaxed, (65 * 19 + 43) / 108, places=9)
        self.assertGreater(relaxed, (97 * 19 + 73) / 162)

    def test_thresholds(self):
        """lean_hcert.threshold: the least multiple of 0.01 bits that suffices (each fails 0.01
        lower), without pairs as in terras/README.md, with pairs as in RESULTS.md, and with
        quads as in RESULTS.md and on the climbs chart."""
        for n, lo, hi, t in ((35, 30, 40, 33.62), (41, 36, 40, 37.53), (91, 60, 72, 69.41),
                             (92, 71, 90, 74.26), (102, 80, 82, 81.06)):
            self.assertAlmostEqual(lean_hcert.threshold(n, lo=lo, hi=hi), t, places=6)
        for n, lo, hi, t in ((31, 26, 30, 28.31), (41, 36, 40, 37.11), (43, 36, 40, 38.11),
                             (92, 71, 76, 73.84)):
            self.assertAlmostEqual(lean_hcert.threshold(n, lo=lo, hi=hi, ok=lean_hcert.hokP), t,
                                   places=6)
        for n, lo, hi, t in ((31, 26, 30, 28.21), (43, 36, 40, 37.99), (44, 36, 40, 38.44)):
            self.assertAlmostEqual(lean_hcert.threshold(n, lo=lo, hi=hi, ok=lean_hcert.hokQ), t,
                                   places=6)

    def test_generated_files_at_classic_floors_are_current(self):
        """Cycles/HCert91Floor.lean (mcycle_bound_91_hercher, every member at least 695 * 2^60,
        Hercher's own verification bound) and HCert77Floor.lean (mcycle_bound_sdw, 5 * 2^60,
        Simons and de Weger's): 2,071 and 334 points, none survive; at 5 * 2^60 one more run
        is too many."""
        for n, floor, pts in ((91, 695 * 2**60, 2071), (77, 5 * 2**60, 334)):
            g = lean_hcert.generate(n, 71, 45, floor=floor)
            self.assertEqual((len(g["points"]), g["survivors"]), (pts, []))
            path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles",
                                f"HCert{n}Floor.lean")
            with open(path) as f:
                self.assertEqual(f.read(), lean_hcert.lean(g))
        self.assertEqual(lean_hcert.generate(78, 71, 45, floor=5 * 2**60)["survivors"],
                         [(397560349370386783, 630118245525664765)])

    def test_classic_k_bounds(self):
        """Cycles/Classic.lean: the K bounds at Eliahou's 2^40 and Hercher's 695 * 2^60, with
        the 3/4 window, and the Farey neighbours that cycle_bound_eliahou uses."""
        for X0, K, length in ((2**40 - 1, 10781274, 17087915),
                              (695 * 2**60 - 1, 72057431991, 114208327604)):
            b = cycle_bound(X0, "hercher27")
            self.assertEqual((b.K, b.length), (K, length))
        a, b, c, d = 16785921, 10590737, 301994, 190537
        self.assertEqual((b * c - a * d, a + c, b + d), (1, 17087915, 10781274))
        self.assertTrue(Fraction(a, b) < Fraction(17087915, 10781274) < Fraction(c, d))
        lo, hi = delta().fractions()
        self.assertTrue(Fraction(a, b) < lo)  # hA of cycle_bound_eliahou
        # cycle_bound_hercher's neighbours: det 1, the lower one below log2 3
        a, b, c, d = 103768467013, 65470613321, 10439860591, 6586818670
        self.assertEqual((b * c - a * d, a + c, b + d), (1, 114208327604, 72057431991))
        self.assertTrue(Fraction(a, b) < lo)
        self.assertTrue(hi + Fraction(eps_linear(695 * 2**60 - 1, Fraction(3, 4)).hi)
                        < Fraction(c, d))
        # eliahou_lengths: the rays v3 < log2 3 < v2 < window < v1, two cones of determinant
        # -1 in this orientation (1 in the other)
        v1, v2, v3 = (301994, 190537), (17087915, 10781274), (85137581, 53715833)
        det = lambda u, v: u[0] * v[1] - u[1] * v[0]
        self.assertEqual((det(v2, v1), det(v3, v2)), (-1, -1))
        eps = eps_linear(2**40 - 1, Fraction(3, 4))
        self.assertTrue(Fraction(*v3) < lo and hi < Fraction(*v2))
        self.assertTrue(Fraction(*v2) < lo + Fraction(eps.lo))
        self.assertTrue(hi + Fraction(eps.hi) < Fraction(*v1))

    def test_generated_files_beyond_28_are_current(self):
        """Cycles/HCert34At31.lean, HCert40At36.lean and QCert43At38.lean (not in the default
        build; the last with quads): 565, 365 and 408 points, none survive; one more run is too
        many for the floor. At 2^38 pairs alone stop at m <= 42."""
        for n, e, pts, quads in ((34, 31, 565, False), (40, 36, 365, False), (43, 38, 408, True)):
            g = lean_hcert.generate(n, e, 45, quads=quads)
            self.assertEqual((len(g["points"]), g["survivors"]), (pts, []))
            path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles",
                                f"{'Q' if quads else 'H'}Cert{n}At{e}.lean")
            with open(path) as f:
                self.assertEqual(f.read(), lean_hcert.lean(g))
            self.assertNotEqual(lean_hcert.generate(n + 1, e, 45, quads=quads)["survivors"], [])
        self.assertEqual(lean_hcert.generate(43, 38, 45, pairs=True)["survivors"],
                         [(6586818670, 10439860591)])

    def test_sieve_files_are_current(self):
        """Cycles/Sieve28/ and Cycles/Reach28.lean (default build), and the checks to 2^31,
        2^33, 2^36 and 2^38 (not), from cycles/lean_sieve.py."""
        d = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles")
        for e, s, n, est, chunk in ((28, 8, 16, 20, 0), (31, 13, 36, 20, 40),
                                    (33, 15, 72, 20, 10), (36, 17, 144, 25, 100),
                                    (38, 19, 576, 27, 100)):
            files = lean_sieve.generate(e, s, n, 200, est, chunk)
            self.assertEqual(len(files), n + 1)
            for rel, text in files.items():
                with open(os.path.join(d, rel)) as f:
                    self.assertEqual(f.read(), text, rel)
            # and no stray parts left from an earlier split
            on_disk = {f"Sieve{e}/{x}" for x in os.listdir(os.path.join(d, f"Sieve{e}"))}
            self.assertEqual(on_disk, {rel for rel in files if rel.startswith(f"Sieve{e}/")})

    def test_jump_table(self):
        """Cycles.tab8 in Cycles/Reach.lean: entry a < 256, 26 bits from bit 26 a, is
        T^8(a) + 2^13 3^o (Lean checks this too, entK_spec)."""
        import re

        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        tab = 0
        for a in range(256):
            v, o = a, 0
            for _ in range(8):
                o, v = o + v % 2, T(v)
            tab |= (v | 3 ** o << 13) << (26 * a)
        path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles", "Reach.lean")
        with open(path) as f:
            lit = re.search(r"def tab8 : ℕ :=\s*(\d+)", f.read()).group(1)
        self.assertEqual(int(lit), tab)

    def test_residue_tree(self):
        """The residue tree of Cycles/Reach.lean, carrying (r, 2^j, T^j(r), 3^o) down one step a
        level, keeps exactly the classes r = 3 mod 4 mod 2^16 that no step i <= 16 settles
        (T^i(r) < r and 3^o(i) <= 2^i), and each kept r < 2^16 then drops within 1000 steps."""
        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

        def settled(r, j):
            v, o = r, 0
            for i in range(1, j + 1):
                o += v % 2
                v = T(v)
                if v < r and 3 ** o <= 2 ** i:
                    return True
            return False
        level = [(3, 4, 8, 9)]
        for _ in range(14):
            level = [c for r, pw, v, P in level if not lean_sieve.drops((r, pw, v, P))
                     for c in (lean_sieve.kid(r, pw, v, P), lean_sieve.kid(r + pw, pw, v + P, P))]
        kept = sorted(r for r, pw, v, P in level if not lean_sieve.drops((r, pw, v, P)))
        self.assertEqual(kept, [r for r in range(3, 2**16, 4) if not settled(r, 16)])
        self.assertEqual(len(kept), 2114)
        self.assertEqual(lean_sieve.survivors((3, 4, 8, 9), 18), 27328)
        for r, pw, v, P in level:
            j = 0
            while v >= r:
                v, j = T(v), j + 1
            self.assertLess(j, 1000)

    # Skipped when the tree walker isn't built, unless REQUIRE_TSUM_RS is set.
    @unittest.skipUnless(os.path.exists(TREE_BIN) or os.environ.get("REQUIRE_TSUM_RS"),
                         "tsum-rs not built (cargo build --release in tsum-rs/)")
    def test_tree_walker(self):
        """tsum-rs/src/bin/tree.rs walks the tree of Cycles/Reach.lean as a Python walk does at
        2^20, and gives the figures the docs quote at 2^28 (the fuel, 200 jumps, is ample)."""
        def T(n):
            return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        nodes = leaves = steps = most = jumps = 0
        stack = [(3, 4, 8, 9)]
        while stack:
            r, pw, v, P = stack.pop()
            nodes += 1
            if pw == 2**20:
                if r <= v:
                    w, s = v, 0
                    while w >= r:
                        w, s = T(w), s + 1
                    w, j = v, 0
                    while True:
                        for _ in range(8):
                            w = T(w)
                        j += 1
                        if w < r:
                            break
                    leaves, steps, most, jumps = leaves + 1, steps + s, max(most, s), max(jumps, j)
            elif not lean_sieve.drops((r, pw, v, P)):
                stack += [lean_sieve.kid(r, pw, v, P), lean_sieve.kid(r + pw, pw, v + P, P)]

        def walk(e):
            out = subprocess.run([TREE_BIN, str(e)], capture_output=True, text=True, check=True)
            f = dict(w.split("=") for w in out.stdout.replace("(", "").replace(")", "").split())
            return tuple(int(f[k]) for k in ("nodes", "leaves", "steps", "max_steps", "max_jumps"))
        self.assertEqual(walk(20), (nodes, leaves, steps, most, jumps))
        self.assertEqual(leaves, 27328)
        self.assertEqual(walk(28), (8054215, 3524586, 59245588, 367, 47))

    def test_climbs_diagram(self):
        """site/diagrams/climbs.svgn: for a sample of n, the step to n + 1 climbs is where the
        check first passes, to 0.01 bits. For the Lean route (with quads), the strip at m <= n
        (80-place logs) has no survivors; for Hercher's full method (cycles/mcycles.py, every
        published test, the Lean-proved measure), m = n has none, at n where it sets the
        running maximum."""
        import re
        path = os.path.join(os.path.dirname(__file__), "..", "site", "diagrams", "climbs.svgn")
        with open(path) as f:
            recs = [(float(b), int(a), int(h)) for b, a, h in re.findall(
                r'bits="([\d.]+)" Lean="(\d+)" Hercher="(\d+)"', f.read())]

        def step(i, n):  # the least bits at which series i reaches n + 1 climbs
            return min(r[0] for r in recs if r[i] >= n + 1)

        def floor(t):
            return int(Fraction(2) ** int(t) * Fraction(2 ** (t - int(t))))

        def lean_ok(n, t):
            return not lean_hcert.generate(n, digits=80, floor=floor(t), quads=True)["survivors"]

        def hercher_ok(n, t):
            return not search(n, floor(t) - 1, TESTS_ALL, measure="leangap").survivors
        for n in (29, 30, 34, 35, 40, 41, 42, 91, 92):
            t = step(1, n)
            self.assertTrue(lean_ok(n, t), n)
            self.assertFalse(lean_ok(n, t - 0.01), n)
        for n in (30, 35, 41, 42, 77, 91, 92):
            t = step(2, n)
            self.assertTrue(hercher_ok(n, t), n)
            self.assertFalse(hercher_ok(n, t - 0.01), n)
        for n in (30, 42):  # n sets the running maximum: every smaller m passes there too
            t = step(2, n)
            self.assertTrue(all(hercher_ok(m, t) for m in range(19, n)), n)

    def test_generated_file_at_77_is_current(self):
        path = os.path.join(os.path.dirname(__file__), "..", "terras", "Cycles",
                            "HCert101At77.lean")
        with open(path) as f:
            self.assertEqual(f.read(), lean_hcert.lean(lean_hcert.generate(101, 77, 55)))


class BlockProver(unittest.TestCase):
    """cycles/tsum.py (reference) and tsum-rs (port): sum T(n_i) <= c K / X0."""

    # (nodes, evals, leaf hash) of the reference implementation at X0 = 2^71 - 1
    REF = {
        Fraction(7, 10): (5701, 36489, 0x1CF2AC82B06828FC),
        Fraction(17, 25): (82663, 552531, 0x9D3AB934C39D7DC3),
    }

    def test_residues_brute_force(self):
        def parity(n, N):
            out = []
            for _ in range(N):
                out.append(n & 1)
                n = (3 * n + 1) // 2 if n & 1 else n // 2
            return out

        for k in range(1, 6):
            for l in range(1, 6):
                for t in (0, 1):
                    N, res, *_ = push_bits(0, 0, 0, 1, 0, False, False, k, l, t)
                    self.assertEqual(parity(res, N), [1] * k + [0] * l + [1] * t)

    def test_reference_counts(self):
        for c, (nodes, evals, h) in self.REF.items():
            P = Prover(BARINA_X0, c)
            self.assertTrue(P.prove())
            self.assertEqual((P.stats.nodes, P.stats.evals, P.stats.leaf_hash), (nodes, evals, h))
            self.assertLessEqual(P.stats.worst, float(c))

    def test_past_the_cap_mode(self):
        # with the residue cap lowered to 74 bits the search follows the trajectory of the
        # residue's integer instead of refining; it must make exactly the same decisions
        c = Fraction(17, 25)
        P = Prover(BARINA_X0, c, ncap=74)
        self.assertTrue(P.prove())
        self.assertEqual(P.stats.max_bits, 74)
        self.assertEqual((P.stats.nodes, P.stats.evals, P.stats.leaf_hash), self.REF[c])

    # Skipped when the Rust prover isn't built, unless REQUIRE_TSUM_RS is set, so the cross-check
    # can't silently stop running.
    @unittest.skipUnless(os.path.exists(RUST_BIN) or os.environ.get("REQUIRE_TSUM_RS"),
                         "tsum-rs not built (cargo build --release in tsum-rs/)")
    def test_rust_port_matches_reference(self):
        cases = [(c, f, "112") for c in self.REF for f in ("1", "1000")] + [(Fraction(17, 25), "1000", "74")]
        for c, frontier, ncap in cases:
            out = subprocess.run(
                [RUST_BIN, "--x0", str(BARINA_X0), "--c", f"{c.numerator}/{c.denominator}",
                 "--frontier", frontier, "--ncap", ncap, "--quiet"],
                capture_output=True, text=True, check=True,
            ).stdout
            d = json.loads(out)
            self.assertTrue(d["proved"])
            self.assertEqual((d["nodes"], d["evals"], int(d["leaf_hash"], 16)), self.REF[c])

    def test_target_constant(self):
        # c = 0.54174 at X0 = 2^71 - 1 forces K >= 137,528,045,312 (rigorous intervals)
        frac, exact = min_denominator_above_delta(eps_linear(BARINA_X0, C_TARGET))
        self.assertTrue(exact)
        self.assertEqual((frac.denominator, frac.numerator), (137528045312, 217976794617))

    def test_full_run_result(self):
        path = os.path.join(ROOT, "results", "tsum_X0_2_71_c_0.54174.json")
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            self.skipTest("full run not present")
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        self.assertEqual((d["x0"], d["c"]), (str(BARINA_X0), "27087/50000"))
        self.assertTrue(d["proved"])
        self.assertLessEqual(d["worst"], float(C_TARGET))
        self.assertEqual((d["nodes"], d["evals"], d["leaf_hash"]), (61781920256, 477791096292, "0x43a03603285829fb"))


class Steiner(unittest.TestCase):
    def test_no_nontrivial_one_cycles(self):
        r = steiner(search_to=1000)
        self.assertEqual(r["K_max_from_Rhin"], 96)
        self.assertEqual(r["solutions"], [(1, 1, 1)])

    def test_chain(self):
        self.assertEqual(solve_chain([1], [1]), [1])
        self.assertEqual(solve_chain([1, 1], [1, 1]), [1, 1])
        self.assertIsNone(solve_chain([2], [1]))


KNOWN_CYCLE_MINIMA = {"3n+1": [1], "3n-1": [1, 5, 17], "5n+1": [1, 13, 17], "5n-1": [1]}


def rational_cycles(m: Map, max_len: int) -> set:
    """Every cycle with at most max_len members, from the fixed point of each parity word
    (Boehm-Sontacchi): x_N = (a^K x_0 + E)/2^N, so x_0 = E/(2^N - a^K)."""
    found = set()
    for N in range(1, max_len + 1):
        for w in range(1 << N):
            A, E = 1, 0
            for i in range(N):
                if w >> i & 1:
                    A, E = A * m.a, E * m.a + m.d * (1 << i)
            D = (1 << N) - A
            if E % D or E // D < 1:
                continue
            x = x0 = E // D
            for i in range(N):  # the word must really be x0's parity vector
                if x & 1 != w >> i & 1:
                    break
                x = m.T(x)
            else:
                orbit = [x0]
                while (y := m.T(orbit[-1])) != x0:
                    orbit.append(y)
                found.add(min(orbit))
    return found


class Variants(unittest.TestCase):
    def test_census_finds_known_cycles(self):
        for name, m in MAPS.items():
            cen = census(m, 10**4)
            self.assertEqual([c.min for c in cen.cycles], KNOWN_CYCLE_MINIMA[name], name)
            self.assertTrue(all(product_formula_holds(m, c) for c in cen.cycles))
            self.assertGreater(cen.K_bound, 100)
            if m.a == 3:
                self.assertEqual(cen.excluded, [])  # every other n <= X0 drops below itself

    def test_census_against_rational_cycles(self):
        for name, m in MAPS.items():
            cen = census(m, 10**4)
            short = {c.min for c in cen.cycles if c.N <= 14}
            self.assertEqual(short, rational_cycles(m, 14), name)

    def test_eliahou_agrees_with_3n_plus_1_code(self):
        for X0 in (10**5, BARINA_X0):
            f = eliahou_bound(Map(3, 1), X0)
            b = cycle_bound(X0, "eliahou")
            self.assertEqual((f.denominator, f.numerator), (b.K, b.length))

    def test_eliahou_bound_is_attained_by_known_cycles(self):
        cases = {"3n-1": [(5, 2, 3), (17, 7, 11)], "5n+1": [(13, 3, 7), (17, 3, 7)]}
        for name, cs in cases.items():
            m = MAPS[name]
            for x, K, N in cs:
                f = eliahou_bound(m, x - 1)
                self.assertEqual((f.denominator, f.numerator), (K, N), (name, x))

    def test_cycles_sit_at_good_approximations(self):
        self.assertEqual(approximation_kind(MAPS["3n-1"], 11, 7), "semiconvergent")
        self.assertEqual(approximation_kind(MAPS["3n-1"], 3, 2), "convergent")
        self.assertEqual(approximation_kind(MAPS["5n+1"], 5, 2), "semiconvergent")
        self.assertEqual(approximation_kind(MAPS["5n+1"], 7, 3), "convergent")
        self.assertEqual(approximation_kind(MAPS["5n+1"], 9, 4), "semiconvergent")  # (2 + 7)/(1 + 3)
        self.assertEqual(approximation_kind(MAPS["5n+1"], 12, 5), "other")

    def test_one_circuits(self):
        expect = {"3n+1": [(1, 1, 1)], "3n-1": [(1, 1, 0), (5, 2, 1)],
                  "5n+1": [(1, 2, 3), (13, 3, 4)], "5n-1": [(1, 1, 1)]}
        for name, m in MAPS.items():
            cr = one_circuit_range(m, 10**40)
            self.assertEqual([(c.min, c.K, c.L) for c in cr.circuits], expect[name], name)
            self.assertGreater(cr.Q, 10**40)
            self.assertLess(cr.K_searched, 150)

    def test_stopping_counts_brute_force(self):
        # coefficient stopping time read off each residue's parity vector directly
        for a in (3, 5):
            k = 14
            first, alive = stopping_time_counts(a, k)
            m = Map(a, 1)
            cnt = [0] * (k + 1)
            for r in range(1 << k):
                x, o = r + (1 << 60), 0
                for j in range(1, k + 1):
                    o += x & 1
                    x = m.T(x)
                    if a**o < 2**j:
                        cnt[j] += 1
                        break
            # a class mod 2^j holds 2^(k-j) residues mod 2^k
            self.assertEqual(cnt, [f << (k - j) for j, f in enumerate(first)], a)
            self.assertEqual(sum(cnt) + alive[k], 1 << k)

    def test_stopping_time_histogram_exact(self):
        for name, m in MAPS.items():
            s = stopping_stats(m.a, 40)
            h = stopping_time_histogram(m, 1 << 12, 1 << 13, 60)
            for j in range(1, 13):
                self.assertEqual(h["hist"][j], s.first[j] << (12 - j), (name, j))

    def test_sigma_equals_tau_except_5n_plus_1_cycle_minima(self):
        for name, m in MAPS.items():
            h = stopping_time_histogram(m, 2, 1 << 12, 200)
            self.assertEqual(h["mismatch"], [13, 17] if name == "5n+1" else [], name)

    def test_stopping_constants(self):
        s3 = stopping_stats(3, 1000)
        self.assertEqual(s3.p_finite, (1, 1))
        lo, hi = s3.mean
        self.assertTrue(lo <= Fraction("3.49265185218645") <= hi and hi - lo < Fraction(1, 10**13))
        s5 = stopping_stats(5, 2500)
        lo, hi = s5.p_finite
        self.assertTrue(lo <= Fraction("0.82397421543788") <= hi and hi - lo < Fraction(1, 10**8))


if __name__ == "__main__":
    unittest.main()
