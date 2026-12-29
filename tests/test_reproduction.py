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
from cycles.mcycles import TESTS_SDW, hercher_bootstrap, search
from cycles import lean_mcert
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
        d = json.load(open(path))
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
