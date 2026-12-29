# Cycle-length bounds for the Collatz problem, reproduced

> This file records the reproduction of the published bounds and the work that followed, up to
> Hercher's m ≤ 91 in Lean. For the current Lean bounds on climbs, see the Results table in the
> [README](README.md) and the [status on the site](https://jtauber.github.io/collatz/), with its
> [history](https://jtauber.github.io/collatz/history/).

Status as of 2026-12-29. Code: `cycles/` (Python, standard library only) and `tsum-rs/`
(Rust, no dependencies); tests: `python3 -m unittest discover -s tests -v` (71 tests, about 40 s).

Map: T(n) = n/2 (n even), (3n+1)/2 (n odd). A cycle has **K odd** and **L even**
members, so its length is K+L (in the plain 3n+1 map it is 2K+L). δ = log₂3.
X₀ means every cycle member is > X₀, from computer verification.

## 1. What was reproduced

| Source | Claim | Our computation | |
|---|---|---|---|
| Eliahou 1993 | X₀ = 2⁴⁰ ⇒ length ≥ 17,087,915 | K ≥ 10,781,274, K+L ≥ 17,087,915 | exact |
| Eliahou 1993 | lengths have the form 301994a + 17087915b + 85137581c (b ≥ 1, ac = 0) | true for every permitted length ≤ 4·10⁸ | ✓ |
| Simons–de Weger 2010, Cor. 2/11 | Crandall-type lower bounds on K (table of q_n) | all rows checked match | exact |
| SdW Lemma 14/16 | K < K₁(m), K < K₂(m) = k₂(m)·m·δᵐ; k₂(91) = 1.4784 | K₁(63) < 4.8181·10¹⁵, k₂(91) = 1.4784, champions n(m)/A(m) = 218/55, 230/100, 330/964, 528/2436 | exact |
| SdW Lemma 18 | candidate counts for 76 ≤ m ≤ 90 | identical for every m except m = 80 (13 vs 12, see §3) | ✓ |
| Hercher 2023, Table 1 | X₀ = 695·2⁶⁰ ⇒ K > 7.20·10¹⁰ for all cycles | K ≥ 72,057,431,991, K+L ≥ 114,208,327,604 | exact |
| Hercher Remark 28 | K > 1.375·10¹¹ needs X₀ ≥ 3781·2⁶⁰ (or 2836·2⁶⁰ with Thm 27) | 3780.39·2⁶⁰ and 2835.29·2⁶⁰ | exact |
| Hercher Thm 23 | no m-cycles for m ≤ 91 (bootstrap m₂ = 47, 67, 77, 82, 86, 88, 91; K → 7.94·10²¹) | identical sequence, final K ≥ 7.942·10²¹ > K₂(91) = 2.14·10²⁰ | exact |
| Hercher Thm 27 | Σ T(nᵢ) ≤ (3/4)·K/X₀ (hand proof) | proved by automated case search (6 nodes, 16 leaf cases) | ✓ |
| Hercher Cor 29 | computer-assisted K > 1.375·10¹¹ (5 weeks of an unpublished C++ program) | **re-proved independently** at X₀ = 2⁷¹ − 1 with c = 0.54174 (6.18·10¹⁰ nodes, 29 min); see §5 | ✓ |
| Steiner 1977 | no nontrivial 1-cycles | Rhin ⇒ K ≤ 96; exact integer search to K = 5000 finds only {1,2} | ✓ |

The m-cycle exclusion is also re-derived independently of Hercher's bootstrap. For each m, the
code lists every lattice point (K, K+L) with K < K₂(m) and checks each against SdW Cor. 5 and
Lemma 7 and Hercher Cor. 17, Thm 21 and Thm 27, using interval arithmetic. At X₀ = 695·2⁶⁰
every m ≤ 91 is excluded and m = 92 is the first with survivors. That is Hercher's boundary.

## 2. New computations

**The current all-cycles bound.** Barina (2025) verified every n < 2⁷¹, so X₀ = 2⁷¹ − 1.
Eliahou's method, and Hercher's Thm 27, still give only K ≥ 72,057,431,991 at this X₀, because
2⁷¹ = 2048·2⁶⁰ < 2836·2⁶⁰. Hercher's computer-assisted Corollary 29 needs only X₀ ≥ 1536·2⁶⁰,
so combining the two published results already implies the next step. We re-proved the step
with our own case search (§5), without relying on Hercher's program:

> every nontrivial cycle has **K ≥ 137,528,045,312** odd members, length **K+L ≥ 217,976,794,617**
> (3n+1 map: ≥ 355,504,839,929).

The next step on the staircase (K ≥ 890,638,885,193) would need Σ T ≤ 0.046·K/X₀ at 2⁷¹.
That is far below anything these methods reach.

**Roadmap for K: verification needed per step.** More verification moves the staircase
cheaply. With Farey neighbours a/b < log₂ 3 < e/d, the step to K ≥ b + d needs the window
p/K ≤ log₂ 3 + c/(3 X₀ ln 2) to exclude e/d, so X₀ > c/(3 ln 2 (e/d − log₂ 3))
(`cycles.all_cycles.X0_needed(K, c)`):

| K ≥ | c = 1 (Eliahou) | c = 3/4 (Thm 27; 3 nodes in Lean) | c = 0.54174 (our prover) |
|---|---|---|---|
| 72,057,431,991 | 2^67.56 | 2^67.14 | 2^66.67 |
| 137,528,045,312 | 2^71.88 | 2^71.47 | 2^71.00 |
| 890,638,885,193 | 2^75.43 | 2^75.02 | 2^74.55 |
| 1,643,749,725,074 | 2^78.33 | 2^77.92 | 2^77.45 |
| 2,396,860,564,955 | 2^79.46 | 2^79.04 | 2^78.57 |
| 3,149,971,404,836 | 2^80.29 | 2^79.87 | 2^79.40 |

Each halving of c is worth one bit of verification (the window is c/(3X₀)), so c = 3/4 is
0.42 bits from c = 1 and the prover's 0.54174 is 0.88 bits. A verification to 2^71.47 would
make the prover's K ≥ 137,528,045,312 a three-node kernel check, and at 2⁷⁷ Lean already
proves K ≥ 890,638,885,193 that way (`Cycles.cycle_bound_at_77`, §5).

**m-cycles: Barina's 2⁷¹ does not move the m ≥ 92 bound.** At X₀ = 2⁷¹ − 1 exactly one
candidate survives for m = 92:

    K = 205,632,218,873,398,596,256   L = 120,287,136,981,023,372,109

K is the convergent denominator q₄₃ of log₂3. The m = 93, 94, … survivors start with its
multiples. A cycle with these K and L would need Σ T(nᵢ) ≥ 0.63/X₀. A cycle with one local
minimum just above X₀ and near-maximal growth is consistent with all the published inequalities,
so only more verification or a new idea removes it.

**Per climb, exactly.** The odd members of one climb, s, T(s), …, of k odd steps, multiply out
telescopically: (3n + 1)/(3n) = 2T(n)/(3n), so the climb's share of Λ = Σ log(1 + 1/(3n)) is
log((2/3)^k T^k(s)/s) with T^k(s) = (3/2)^k (s + 1) − 1. Hence, for any cycle with an even member,

    Λ = Σ over climbs log(1 + (1 − (2/3)^k)/s),

exactly (checked on the cycles through 1, −5 and −17 in `tests/`). Corollary 5 per climb
(`lam_le_sum_inv`) is the bound log(1 + x) ≤ x of this, with the factor 1 − (2/3)^k dropped.
Every term is positive, so one climb alone gives s > (1 − (2/3)^k)/(e^Λ − 1). For q₄₃
(Λ = 2^−73.25) every climb start must exceed 2^71.67 if k = 1, 2^72.40 if k = 2, 2^73.05 if
k = 5 and 2^73.25 once k ≥ 20. Each of these is above 2⁷¹, so a verification to 2⁷¹ contradicts
none of them. One climb of one odd step from just above 2^71.7 uses up all of Λ but 2^−78.6, and
the other 91 climbs can start above 2^79, where they cost less than that, while Lemma 20 still
lets them grow enough to carry K (with 4.5% to spare). So no inequality about one climb at a time
removes q₄₃ at 2⁷¹; a verification to about 2^73.9 (the full search) does.

**Roadmap: verification needed per m**, using only the published lemmas. These are float
estimates; the starred rows were re-checked rigorously by the full interval search.

| verified up to X₀ | m-cycles excluded for | hardest candidate |
|---|---|---|
| 2⁷¹ (Barina 2025) | m ≤ 91 | K = q₄₃ ≈ 2.06·10²⁰ |
| 2^73.87 ★ | m ≤ 92 | q₄₃ |
| 2^74.42 / 2^74.76 / 2^75.04 | m ≤ 93 / 94 / 95 | q₄₃ |
| 2^76.07 ★ | m ≤ 101 | q₄₃ |
| 2^81.05 | m ≤ 102 | K ≈ 3.115·10²² |

Angeltveit (arXiv 2602.10466, 2026) estimates that 2⁷⁷ is reachable with resources like
Barina's. That would give **no m-cycles for m ≤ 101** with no new theory. The next wall is at
about 2⁸¹.

**m-cycles without Rhin's bound.** Rhin's bound (SdW Lemma 12) is used only to get the first
upper bound K₁(m) (Lemma 14). Lemma 16 then cuts it down to K₂(m) with the continued fraction of
log₂3, and the search uses only K₂. Two bounds proved in Lean in
[mmusson/collatz](https://github.com/mmusson/collatz) (`papers-lean/`, commit f4f7e3d) can replace
Rhin's (`run_mcycles --measure`, `sdw.MEASURES`). The proof of the first is vendored into
`terras/Musson/` and built here:
- `lean59`: 2^(K+L) ≤ 2^172·K^58·(2^(K+L) − 3^K) for every K (`gap_all59`). Behind it is the
  irrationality measure |log₂3 − p/q| ≥ q^(−59) for q ≥ 2^167 (`irrMeasHyp_59`).
- `leangap`: 2^(K+L) ≤ 2^170·(2^(K+L) − 3^K) for K < 3.15·10^50 (`gapBelow_K1big`), with
  `linFormHyp_58` to rule out K ≥ 2^167. It applies for m up to about 230.

At X₀ = 2⁷¹ − 1 and m = 91, K₁ is 2.61·10²¹ with Rhin, 1.21·10²² with `lean59` and 4.75·10²⁰
with `leangap`. All three reach the same partial quotient (A = 55) and the same K₂ = 2.14·10²⁰.
For every m ≤ 107 the candidates and survivors are identical; K₂ differs only at m = 10–14,
where there are no candidates. SdW's m ≤ 75 at 5·2⁶⁰ (their revised version) and Hercher's m ≤
91 at 695·2⁶⁰ also come out the same. So the m-cycle bounds need no transcendence theory beyond
what is already proved in Lean.

**m ≤ 82 in Lean.** SdW's own tests (Cor. 5, Lemma 7) reach m ≤ 82 at 2⁷¹, and that part is now
proved in Lean (`terras/Cycles/`, plan and details in `terras/MCYCLES_PLAN.md`):

> If every n ≤ 2⁷¹ − 1 reaches 1, then every nontrivial cycle has at least **83** runs
> (`Cycles.mcycle_bound`, only Lean's standard axioms).

The steps: Cor. 5 in the product form N^m·2^(K+L) ≤ (N+1)^m·3^K with N = 2⁷¹; Lemma 7 with the
rational ρ = 65/41 in place of log₂3; `gap_all59` with a doubling certificate to get
K < 183,897,420,366,515,572,281; log 2 and log 3 to 45 places. One lattice strip, at m = 82, covers
every m ≤ 82, and it holds 10 points (K, K+L). At each one, Cor. 5 puts the least member below
2^s (s from 72 to 75), and Lemma 7 needs it larger. The certificate is generated by
`cycles/lean_mcert.py` and checked by the kernel with `decide`.

**m ≤ 91 in Lean.** Hercher's Theorem 21 is now in Lean too (`terras/Cycles/Thm21.lean`, plan in
`terras/HERCHER91_PLAN.md`):

> If every n ≤ 2⁷¹ − 1 reaches 1, then every nontrivial cycle has at least **92** runs
> (`Cycles.mcycle_bound_91`, only Lean's standard axioms).

The route is simpler than Hercher's: no Theorem 14, Corollary 17 or bootstrap. Corollary 5,
taken one run at a time, bounds Λ by Σ 1/s_j over the run starts. The window with the largest
sum (the corrigendum's) gets two floors from a new lemma in place of the corrigendum's convexity
argument: every run start in it has log₂(s+1) ≥ v, and all but one ≥ (1+ρ)v/2, with ρ = 485/306.
The runs outside the window get the floor 2⁷¹. One strip at m = 91, K < K₁′(91) =
12,602,459,488,003,089,449,209, covers every m ≤ 91 and holds 707 points; each one passes the
integer kill, 697 of them with the whole cycle as the window. The tightest is
K = 77,692,117,359,936,589,403, with 1.0 bit to spare at the window size Lean tries first that
works (m₂ = 89; 1.4 bits at the best one, m₂ = 88). At
m = 92 the same check leaves exactly the point K = q₄₃, the m = 92 candidate of §1. The
certificate is generated by `cycles/lean_hcert.py` and checked row by row with `decide +kernel`
in about 2 seconds.

**The classic bounds from their own hypotheses.** Each paper assumed the verification known at
the time, all of it below Barina's 2⁷¹. The same Lean proofs run from those smaller floors, so
each paper's theorem is proved in Lean from its own hypothesis (`terras/Cycles/Classic.lean`,
and `mcycle_bound_91_hercher` in `Hercher.lean`; only Lean's standard axioms):

| paper | assumed: every n below | its result | Lean, from the same hypothesis |
|---|---|---|---|
| Eliahou 1993 | 2⁴⁰ | length ≥ 17,087,915, of the form 301994a + 17087915b + 85137581c | K ≥ 10,781,274 and length ≥ 17,087,915 (`cycle_bound_eliahou`); the form (`eliahou_lengths`) |
| Simons–de Weger, revised 2010 | 5·2⁶⁰ ≈ 2^62.32 | no m-cycles with m ≤ 75 | at least 78 runs (`mcycle_bound_sdw`) |
| Hercher 2023 | 695·2⁶⁰ ≈ 2^69.44 | K > 7.20·10¹⁰; no m-cycles with m ≤ 91 | K ≥ 72,057,431,991 (`cycle_bound_hercher`); at least 92 runs (`mcycle_bound_91_hercher`) |

The K bounds take the 3/4 window (`check` at the floor, a second each) and the Farey neighbours
of the bound: 16785921/10590737 and 301994/190537 for Eliahou's 17087915/10781274, and the same
neighbours as `cycle_bound` for Hercher's. For Eliahou's form of the lengths (b ≥ 1, ac = 0, and
K = 190537a + 10781274b + 53715833c), the window puts (p, K) strictly between the rays through
(85137581, 53715833), below log₂ 3, and (301994, 190537), above the window; the ray through
(17087915, 10781274) cuts that cone into two of determinant 1, so the coordinates are whole
numbers (`window_cone`). The m bounds take Hercher's Theorem 21 at the floor. At 695·2⁶⁰ the
strip for m ≤ 91 holds 2,071 points in 35 rows (`Cycles/HCert91Floor.lean`); the route needs
only 2^69.41 there. At 5·2⁶⁰ the strip for m ≤ 77 holds 334 points (`Cycles/HCert77Floor.lean`),
and at m = 78 one point survives (K = 397,560,349,370,386,783), so Theorem 21 takes Simons and
de Weger's own verification two climbs past their 75 (their 2005 version proved m ≤ 68 from a
smaller verification).

**And at 2⁷⁷, conditionally.** The Lean kill takes the floor and the log precision as
parameters. With log 2 and log 3 to 55 places:

> If every n ≤ 2⁷⁷ − 1 reaches 1, then every nontrivial cycle has at least **102** runs
> (`Cycles.mcycle_bound_101_at_77`, only Lean's standard axioms).

Nobody has verified the conjecture that far yet; Angeltveit (2026) estimates that 2⁷⁷ is
within reach. The strip at m = 101 (K < K₁′(101) = 1,377,295,911,446,394,663,468,310) holds
1,329 points, all killed; at m = 102 the check leaves q₄₅ = 31,150,961,018,190,238,869,556.
How much verification each m needs by this route, as the least multiple of 0.01 bits that
suffices, bisected with the Python mirror of the kill (`hok`) and logs to 80 places
(`python3 -m cycles.lean_hcert --thresholds 92-102`, about a minute), next to the m-cycle
roadmap above:

| no m-cycles for | full search (m-cycle roadmap) | Lean route (Thm 21, two floors) |
|---|---|---|
| m ≤ 92 | 2^73.87 | 2^74.26 |
| m ≤ 93 | 2^74.42 | 2^74.84 |
| m ≤ 94 | 2^74.76 | 2^75.26 |
| m ≤ 95 | 2^75.04 | 2^75.58 |
| m ≤ 96 … 100 | | 2^75.84 … 2^76.58 |
| m ≤ 101 | 2^76.07 | 2^76.71 (in Lean at 2⁷⁷) |
| m ≤ 102 | 2^81.05 | 2^81.06 |

The Lean route, without Hercher's Theorem 14 and bootstrap, needs 0.4 to 0.65 bits more up to
m = 101, and the same for m = 102. The point that sets the threshold up to 101 is q₄₃: the
runs outside the window add (n − m₂)/N, which must stay below Λ(q₄₃) = 2^(−73.25), while the
window's floors a₁, a₂ are rounded down to whole bits (at 2⁷⁴, m = 92 misses by a quarter of a
bit). The floor N need not be a power of 2: `hkill` and `no_mcycles_of` take any N > 0, and
`python3 -m cycles.lean_hcert --n 92 --floor N` writes the certificate (a scratch one at
N = ⌊2^74.3⌋, 118 points, checks in Lean in a few seconds).

Where the gap goes. `--thresholds` takes two refinements that the Lean proof does not have
(`variant_ok`): `--cor17` charges the runs outside the window (97(n − m₂) + 73)/(162N) in all
(1/N when m₂ = n − 1) in place of (n − m₂)/N, as Hercher's Theorem 21 does (that term comes from
his Theorem 14, the bound behind Corollary 17); `--real-floors` uses 2^v in place of 2^⌊v⌋,
with interval arithmetic. Each is a sound bound, and each column is the least multiple of 0.01
bits that suffices (the full search's column, from the roadmap, is rounded to the nearest; at
m = 102 both routes need 2^81.0515):

| no m-cycles for | Lean route | `--cor17` | `--real-floors` | both | full search | `--pairs` (in Lean) | `--quads` (in Lean) |
|---|---|---|---|---|---|---|---|
| m ≤ 92 | 2^74.26 | 2^73.98 | 2^73.88 | 2^73.88 | 2^73.87 | 2^73.84 | 2^73.84 |
| m ≤ 93 | 2^74.84 | 2^74.42 | 2^74.84 | 2^74.42 | 2^74.42 | 2^74.58 | 2^74.58 |
| m ≤ 94 | 2^75.26 | 2^74.76 | 2^75.26 | 2^74.76 | 2^74.76 | 2^74.84 | 2^74.71 |
| m ≤ 95 | 2^75.58 | 2^75.04 | 2^75.58 | 2^75.04 | 2^75.04 | 2^75.26 | 2^75.16 |
| m ≤ 101 | 2^76.71 | 2^76.07 | 2^76.71 | 2^76.07 | 2^76.07 | 2^76.34 | 2^76.26 |

So from m = 93 on, Theorem 14 is the whole gap and rounding the floors costs nothing. At m = 92
the gap is 0.39 bits: real floors alone close it, and Theorem 14 alone takes 0.28 of it. With
both, the route is within 0.01 bits of the full search, so near the threshold Theorem 21 is the
only test that matters. Pairs of runs (below), which are proved in Lean, take 0.26 to 0.42 bits
of the gap from m = 92 to 101; at m = 92 they need less than the full search. Four runs at a time
take up to 0.13 bits more, and at m = 94 need less than the full search too.

Below m = 92 the picture is the same. Bisected the same way for every m from 19 to 102, the full
search (`cycles/mcycles.py`, every test, the Lean-proved measure) never needs more verification
than the Lean route without pairs, and on average 0.43 bits less up to m = 91 (at most 1.04, at
m = 69). At the kernel's own floors that is one climb at 2²⁸ (31 against 30) and one at 2³⁸ (43
against 42), both from Hercher's Theorem 14, and none at 2³¹ or 2³⁶; pairs of runs (below) win
both back, and four runs at a time one more at 2³⁸ (44 against 43). `site/diagrams/climbs.svgn`
draws the Lean route with four runs at a time and the full search
(`python3 -m cycles.lean_hcert --thresholds 19-102 --from 20 --quads` and `python3 -m
cycles.run_mcycles --thresholds 19-102 --measure leangap`, half a minute and four minutes), and
`test_climbs_diagram` checks a sample of their steps.

**Pairs of runs.** The route charges each run outside its window 1/N, Corollary 5's bound for a
run. Kept whole, Corollary 5 is exact: Λ = Σ log(1 + (1 − (2/3)^k)/s) over the runs, with s the
run's start and k its odd steps. Two consecutive runs then cost at most 3/(2N) once every n < N
reaches 1 (`Cycles/Pairs.lean`, `pair_le`). A fall of two or more halvings puts the run's start
at 2N + 1 or above (Hercher's Lemma 9, `Cycles/Floor.lean`). After a single halving the next start
s′ has 2s′ + 1 = (3/2)^k (s + 1): for k = 1 the run costs 1/(3s) ≤ 1/(2N), and for k ≥ 2 the
pair costs at most (1 + (2/3)^k)/N ≤ (13/9)/N. So R consecutive runs cost at most
(3⌊R/2⌋ + 2 (R mod 2))/(2N) (`arc_le`, `thm21_pairs`); Hercher's Theorem 14 charges
(97R + 73)/(162N), less from three runs on but more for two. With pairs (`lean_hcert --pairs`)
the route needs 0.31 bits less on average for m from 19 to 102 (at most 0.42), and 0.13 bits more
than the full search; for ten values of m it needs less than the full search, for instance
2^73.84 against 2^73.87 for m ≤ 92 and 2^59.54 against 2^59.68 for m ≤ 77. At the kernel's own
floors pairs gain exactly the climbs that Theorem 14 gives the full search: 31 at 2²⁸ (583
points, `Cycles/PCert30At28.lean`) and 43 at 2³⁸. At 2³¹, 2³³, 2³⁶ and the published floors they
change nothing.

**Four runs at a time.** Four consecutive runs cost at most 11/(4N) (`Cycles/Quads.lean`,
`quad_le`), against 3/N for two pairs and about 2.85/N from Theorem 14. Write a = 1/s for a
run's start and u = (2/3)^k. Each run halves twice or more, so a ≤ 1/(2N), or halves once, so
the next start has a′ ≤ 2u·a. That is all the proof uses: two runs cost (1 − u)a + a′ ≤ 3/(2N),
or 5/(4N) when a′ ≤ 1/(2N); three runs after a single halving cost at most a + 5/(4N); and four
runs at most 11/(4N), splitting on how the second run falls. The bound is close to the truth. A
search over run patterns (large N) puts the worst four runs at (3/2 + 97/81)/N ≈ 2.698/N, a run
from 2N, a climb of four from N, a long fall from about 2.53N and a run from N, and the worst
R runs at (97R + 65)/(162N) for odd R and (97R + 49)/(162N) for even R (checked to R = 7):
Theorem 14's (97R + 73)/(162N) is nearly tight. With quads (`lean_hcert --quads`) the route
needs 0.06 bits less than with pairs on average (at most 0.13), 0.07 bits more than the full
search on average, and less than it for 23 values of m. At the kernel's floors it changes one
thing: m ≤ 43 needs 2^37.99, so the check to 2³⁸ gives 44 climbs (408 points,
`Cycles/QCert43At38.lean`), one more than the full search, which needs 2^38.04.

**No charge gets further.** The search above uses the block equation exactly: a run that halves
once fixes the next start, s′ = (s + 1)/(2u) − 1/2. With only the inequality a′ ≤ 2u·a, a climb
of three from N could be followed by a run from 2N, and four runs could cost 73/(27N) ≈ 2.704/N,
more than the search finds; R runs could cost (65R + 43)/(108N) for odd R, more than Theorem 14
charges from R = 19 on. A dynamic program over the exact model, with starts on a fine grid and
at every break point (`lean_hcert.worst_runs`, `test_worst_runs`), gives the search's worst case
to R = 7. Charging (97R + 65)/(162N) would take another 0.095 bits off on average (at most 0.2),
but it gains no climb at the kernel's floors or the published ones, and no charge can. The point
that keeps 32 climbs from 2²⁸ (K = 10,781,274) and the one that keeps 45 from 2³⁸ (K =
6,586,818,670) both come closest with a window that leaves five runs outside: 3.245/N and
2.783/N to spend, where the worst five runs cost 550/(162N) ≈ 3.395/N. A window one run longer
is charged 154/N and 16/N, because its floor 2^a1 falls below N; capping each of its runs at 1/N
still leaves less than the worst four runs need. Real floors change nothing at either point (at
m2 = 26 and 39 the window costs 0.03/N and nothing). Beyond 44 climbs at 2³⁸, this route needs a
longer check, not a sharper charge.

**With no hypothesis.** The same Lean route at a floor that the kernel checks itself.
`Cycles/Reach.lean` refines the classes n ≡ 3 (mod 4) into a binary tree of residue classes r
mod 2^j, each carrying the affine form T^j(r + 2^j m) = v + 3^o m of its first j steps, and a
class is done as soon as v < r and 3^o ≤ 2^j (every member drops at step j). Below 2²⁸ only
3,524,586 of the 2²⁶ classes reach single numbers; each of those runs on until it drops (the
longest needs 367 more steps), eight steps at a time from a 256-entry table that the kernel
checks (T⁸(a + 256m) = T⁸(a) + 3^o m). The kernel checks the tree below 2²⁸ in 16 parallel files
(`Cycles/Sieve28/`, from `python3 -m cycles.lean_sieve`): about 290 CPU seconds, half a minute
on 18 cores. Below 2²⁰ it takes under a second, where running every n ≡ 3 (mod 4) to a value
below itself took 50 seconds. Strong induction gives `Cycles.reach_28`: every n < 2²⁸ reaches 1.

Then `Cycles.mcycle_bound_uncond`: every nontrivial cycle has at least 31 runs (583 points at m
≤ 30 with pairs, `Cycles/PCert30At28.lean`), and `Cycles.cycle_bound_uncond`: K ≥ 47,468 and
length ≥ 75,235 (the 3/4 window at 2²⁸ − 1), the bound mmusson/collatz proves another way (§4).
Both assume nothing. Longer checks, outside the default build, give more (`lake build
Cycles.Uncond31`, `Cycles.Uncond33`, `Cycles.Uncond36`, `Cycles.Uncond38`):

| check below | files | kernel time | on 18 cores | runs ≥ | strip | K ≥ | length ≥ |
|---|---|---|---|---|---|---|---|
| 2²⁸ (default) | 16 | 290 s | half a minute | 31 | 583 points | 47,468 | 75,235 |
| 2³¹ | 36 | 28 min | 2 min | 35 | 565 points | 79,335 | 125,743 |
| 2³³ | 72 | 97 min | 6 min | 35 | (as at 2³¹) | 190,537 | 301,994 |
| 2³⁶ | 144 | 11.6 h | 41 min | 41 | 365 points | 190,537 | 301,994 |
| 2³⁸ | 576 | 37.5 h | 2.2 h | 44 | 408 points (quads) | 190,537 | 301,994 |

The Farey neighbours are 50508/31867 with 24727/15601 at 2²⁸, with 75235/47468 at 2³¹, and
176251/111202 with 125743/79335 beyond. The tree's work grows about 1.8 times with each doubling
of the range: below 2³⁸ it has 4,170,426,979 nodes and 1,934,757,182 single numbers that run on,
at most 64 of the fuel's 200 jumps (`tsum-rs/src/bin/tree.rs` walks the same tree natively in
three and a half minutes). With quads the Lean route needs a verification to 2^24.3 for m ≤ 19,
2^27.76 for m ≤ 30, 2^28.21 for m ≤ 31, 2^29.65 for m ≤ 34, 2^33.62 for m ≤ 35, 2^35.53 for m ≤
40, 2^37.11 for m ≤ 41, 2^37.85 for m ≤ 42, 2^37.99 for m ≤ 43 and 2^38.44 for m ≤ 44. The full
search (`run_mcycles --measure leangap`) stops at the same m at 2²⁸, 2³¹, 2³³ and 2³⁶, and one m
sooner at 2³⁸, 2^29.65 and 2^37.11. The K bound stays at 190,537 from 2^32.33 to 2^39.43, where
it rises to 10,781,274. As far as we know, these m-cycle bounds are the first in Lean with no
hypothesis beyond two runs, and K ≥ 190,537 is the largest K bound with no hypothesis in Lean.

**What did not help.** Lemma 7 of Simons and de Weger, which the m ≤ 82 proof uses and the
Theorem 21 route does not, removes none of that route's survivors at 2²⁸, 2³¹, 2³³, 2³⁶ or 2³⁸.
A third of the numbers that run on at the leaves are ≡ 2 (mod 3), so each is T of the smaller
odd number (2n − 1)/3 and strong induction covers it; skipping them would save a third of the
leaves' steps (at 2³³, `tree.rs` counts 27,564,411 of the 82,694,966 leaves and 467,361,663 of
their 1,402,038,813 steps), so perhaps a sixth of the kernel's work: not enough to bring
anything new in reach. The next step of K, 10,781,274, needs a check to 2⁴⁰, about 120 CPU hours
at the measured growth; the check to 2³⁸ took 37.5 h of kernel time, for three more climbs with
quads (44). A check to 2³⁹, about 70 CPU hours, would give 47 climbs: m ≤ 46 needs 2^38.92, and
`lean_hcert --n 46 --e 39 --quads` leaves none of its 906 points.

## 3. Discrepancies found in the literature (minor)

1. **SdW Lemma 18 counts only primitive lattice points**, i.e. gcd(K, K+L) = 1. Nothing appears
   to rule out a cycle with gcd(K, K+L) > 1. For example, for m = 77 the point
   K = 260,883,866,295,429,880 = 2·130,441,933,147,714,940 also satisfies Cor. 5 and Lemma 7, and
   their Theorem 3(c) does not list it. It needs X₀ ≥ 18.6·2⁶⁰ to fall, which today's X₀ easily
   exceeds, so nothing downstream changes. The code includes non-primitive points.
2. **SdW Lemma 18(c), m = 80:** we find 13 primitive candidates, not 12. Their largest K
   (1,049,770,015,108,961,483) and their "falls when X₀ ≥ 458·2⁶⁰" value match ours. Apart from
   that largest one (Λ is 0.98 of the Lemma 7 bound, and it survives), every candidate is far
   from the test boundaries, so this is most likely a typo.
3. **SdW Lemma 18(c)/Thm 3(d):** the stated lower bound K ≥ 1.1173·10¹⁷ (K = 111,738,283,365,989,051)
   for 78 ≤ m ≤ 90 is valid but not sharp. That point violates Cor. 5 for every m ≤ 100. The
   smallest surviving K is 117,972,833,293,231,014.

## 4. What is proved here and what is taken from the literature

Taken as inputs (not re-proved):
- Rhin's linear-forms bound Λ ≥ H^(−13.3), used as SdW Lemma 12. This is the transcendence input.
  The m-cycle results do not depend on it: bounds proved in Lean give the same search, and m ≤ 91
  is proved in Lean with one of them (§2).
- The verification bounds X₀ (Barina; Oliveira e Silva).
- The statements of Hercher's Thms 14, 21 (with corrigendum), 27 and Lemma 9, and of SdW's
  Lemmas 4–16. The code implements their statements and does not re-prove them. (Lemma 9, and
  the window that Thm 27 gives at X₀ = 2⁷¹ − 1, are proved in Lean in `terras/Cycles/`; see §5.
  So are SdW's Cor. 5 and Lemma 7, and Hercher's Thm 21 in a form of our own; see §2.)

Rigour of the computations:
- Every comparison in the bounds and searches uses interval arithmetic with directed rounding
  (`cycles/numbers.py`). Decimal ln and exp are correctly rounded.
- The lattice enumeration returns a superset of the solutions, and each point is then re-tested.
- The block case search (`cycles/tsum.py`, ported to `tsum-rs/`) uses IEEE doubles, not
  intervals. Every accepted inequality is an upper bound computed with relative error below
  10⁻¹³ and must hold with a relative margin of 10⁻⁹. Lower bounds on n₀ are shrunk by 10⁻¹²
  before rounding down. The residues mod 2^N are exact integers, and the Rust build has overflow
  checks on. The Python and Rust versions make bit-identical decisions: node count, evaluation
  count and a hash over every accepted case agree, which the tests check.
- The roadmap thresholds are float estimates; the starred rows were confirmed rigorously.

Other formal work, found after this was done (on GitHub; descriptions from their source, not
built here, except for the part of mmusson/collatz vendored into `terras/Musson/`):
- Terras's theorem had already been proved in Lean twice, about a month before `terras/`:
  [bohemian-miser/solve-collatz](https://github.com/bohemian-miser/solve-collatz) `Collatz/Known/TerrasDensity.lean` (27 Nov 2026,
  Lean 4 core) and [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) `LeanPool/Collatz/Terras.lean` (1 Dec 2026,
  Mathlib; the same project's `Korec.lean` proves Korec's theorem).
- Eliahou's bound with the verified range as a hypothesis is in Lean in solve-collatz
  (`Collatz/Known/BarinaCycleBounds.lean`, 29 Nov 2026). At 2⁶⁸, and so at 2⁷¹, it gives the
  K ≥ 72,057,431,991 and N ≥ 114,208,327,604 of §1.
- [mmusson/collatz](https://github.com/mmusson/collatz) `papers-lean/` (Mathlib) proves Steiner's
  theorem, and Simons's on 2-cycles, with no hypothesis (`FewRunsUncond.lean`). In place of Baker's
  theory it proves an irrationality measure |log₂ 3 − p/q| ≥ q^(−59) for q ≥ 2^167 from Hata–Rhin-type
  Padé approximants. It also checks every n < 293,601,280 in the kernel, and from that proves
  K ≥ 47,468 and length ≥ 75,235 with no hypothesis (`Crandall.lean`); `Cycles.cycle_bound_uncond`
  reaches the same bound from our own check below 2²⁸ (§2). It has the Simons–de Weger
  method at a verified range of 2²⁴ (at least 18 runs or at least 225,644,606 odd steps,
  `MRuns.lean`) and Hercher's merge lemma. Its proof of the bound
  2^(K+L) ≤ 2^172·K^58·(2^(K+L) − 3^K) (`gap_all59`, about 4,500 lines) is vendored into
  `terras/Musson/` (Apache-2.0) and ported to our Mathlib with two small edits; `Cycles.mcycle_bound`
  uses it (§2).
- A per-paper table of what is in Lean is on the site's references page.

## 5. Independent proof of Corollary 29 at 2⁷¹

**Claim.** With X₀ = 2⁷¹ − 1 (Barina), every nontrivial cycle satisfies
Σ T(nᵢ) ≤ 0.54174·K/X₀. By Hercher's Theorem 16, (K+L)/K then lies in (δ, δ + ε) with
ε = 0.54174/(3 ln 2 · X₀). Interval arithmetic shows that the fraction with the smallest
denominator in that window is 217,976,794,617 / 137,528,045,312. Hence K ≥ 137,528,045,312.
The largest constant that works is c = 0.5417437…

**Method.** The case search (`cycles/tsum.py`, ported to `tsum-rs/`) proves that from any local
minimum, some leading block of runs has Σ T(n_r) ≤ c·Σ k_r/X₀. Hercher's Thm 27 argument then
gives the bound over the whole cycle. The search uses:
- (F1) every minimum is > X₀ (Barina), including the one after the block;
- (F2) l ≥ 2 ⇒ n ≥ 2X₀ + 3 (Hercher Lemma 9);
- (F3) the parity pattern fixes n₀ mod 2^N. Every leading sub-block is re-tested whenever deeper
  runs fix the residue more precisely (the idea in Hercher's Cor 29 proof).
- Past 112 bits the search follows the actual trajectory of the residue's integer: a deviation
  forces n₀ ≥ residue + 2¹¹². This is exact, and with a lowered cap it makes the same decisions
  as continuing to refine the residue (tested).

**The run** (18 threads on a loaded Mac; `results/tsum_X0_2_71_c_0.54174.json`):

| c at X₀ = 2⁷¹ − 1 | result | nodes | time |
|---|---|---|---|
| 0.75 (Hercher Thm 27) | proved | 6 | instant |
| 0.66 | proved | 1.09·10⁶ | 0.3 s |
| 0.62 | proved | 7.77·10⁷ | 2.3 s |
| 0.58 | proved | 2.90·10⁹ | 162 s |
| **0.54174 = 27087/50000** | **proved** | **6.18·10¹⁰** (4.78·10¹¹ tests, 2.08·10¹¹ accepted cases) | **29 min** |

Details of the c = 0.54174 run:
- The deepest case has 48 runs, and the residue cap of 112 bits was reached.
- The largest accepted ratio is 0.5417399995. That is the margin c/(1 + 10⁻⁹) at work.
- 80% of the nodes lie at 60–69 parity bits. These are runs of small k with l = 1 that keep the
  minima just above X₀. Only the residue argument at about log₂(X₀/c) ≈ 72 bits closes them.
- The hash over all accepted cases is `0x43a03603285829fb`. Any rerun must reproduce it.

**Trust.**
- The Python reference and the Rust port make bit-identical decisions. Node count, evaluation
  count and the leaf hash agree for every c we compared, with and without the residue cap.
- The full c = 0.54174 run is only feasible in Rust. Its rigor rests on the float-margin
  argument in §4 and the facts (F1)–(F3).
- The block argument and Theorem 16 are Hercher's (proofs in his paper; not re-proved here).

**In Lean** (`terras/Cycles/`, see `terras/README.md`). The checker is re-implemented with exact
integers: a segment of t steps with o odd ones, from n₀, is good when 3·X₀·g ≤ c·o·3^o·n₀, where
2^t·T^t(n₀) = 3^o·n₀ + g. Lean proves it sound, with (F1)–(F3) and Lemma 9 proved from the
verification hypothesis, and proves the window p·log 2 ≤ K·(log 3 + c/(3X₀)) from it by a
pigeonhole argument in place of the block argument. The tree has the same node counts as
`tsum.py` at c = 7/10, 17/25 and 0.66 (5,701, 82,663 and 1,092,945). Lean's kernel runs it at
c = 3/4 (3 nodes) and, split into 111 checks of at most 10,000 nodes, at c = 0.66 (5 to 6.5 min
on 18 cores). With log 2 and log 3 proved to 30 places and a Farey step, `Cycles.cycle_bound`
proves K ≥ 72,057,431,991 and N ≥ 114,208,327,604, with Barina's verification as a hypothesis
and only Lean's standard axioms. At 2⁷⁷ the window at c = 3/4 already reaches the next step:
`Cycles.cycle_bound_at_77` proves that if every n ≤ 2⁷⁷ − 1 reaches 1, then K ≥ 890,638,885,193
and N ≥ 1,411,629,234,715 (the step needs X₀ ≥ 2^75.02 at c = 3/4, 2^75.43 at c = 1). c = 0.54174 is out of reach this way: its 6.2·10¹⁰ nodes would
take about 7 CPU-years in the kernel.

For comparison, Hercher needed 5 weeks on 8 cores for c ≈ 0.406 (X₀ = 1536·2⁶⁰). The smaller
X₀ makes his tree much larger: by his own Remark 30, time grows about 1.5% per 2⁶⁰ step.

## 6. The same methods on 3n−1, 5n+1 and 5n−1

Code: `cycles/variants.py`; run `python3 -m cycles.run_variants` (output in
`results/variants.{json,txt,log}`, 10 tests). The maps are T(n) = n/2 (n even),
(an + d)/2 (n odd). 3n−1 is 3n+1 on the negative integers (n ↦ −n), and 5n−1 is
5n+1 on the negative integers.

Why: these maps have cycles. A bound that is wrong, or proves more than it should, would
rule out cycles that exist. Running the same code on them tests it, and shows which
ingredient makes 3n+1 different.

**Cycles.** Multiplying T(n)/n around a cycle gives the exact product formula
2^N = ∏_{odd members} (a + d/nᵢ), with N = K + L. So cycles of the d > 0 maps have N/K just
*above* log₂a, and cycles of the d < 0 maps just *below* it.

The census iterates every odd n ≤ X₀ until one of three things happens:
- it drops below n, so n is not a cycle minimum;
- it returns to n, so the census has found a cycle;
- the excluded case: n could now only be the minimum of a cycle with K above the target.

The excluded case covers the 5n±1 orbits that keep growing. After s steps at x > 2ᵗn, a cycle
with minimum n has N ≥ s + t + 1, since each step at most halves. And N ≤ K·log₂(a + d/n) for
d > 0, or N < K·log₂a for d < 0. Members ≥ n also give an Eliahou bound of their own.

Cycles with every member above X₀ fall to Eliahou's bound at X₀. Everything in the first table
is rigorous and assumes no published verification:

| map | census of odd n ≤ X₀ | n excluded by the length argument | every other cycle has | first fraction not excluded |
|---|---|---|---|---|
| 3n+1 (control) | 10⁹ | 0 | K ≥ 47,468, N ≥ 75,235 | 75235/47468, semiconvergent above log₂3 |
| 3n−1 | 10⁹ | 0 | K ≥ 31,867, N ≥ 50,508 | 50508/31867, convergent below log₂3 |
| 5n+1 | 10⁷ | 1,760,445 (35.2%) | K ≥ 8,651 | 20087/8651, convergent above log₂5 |
| 5n−1 | 10⁷ | 1,760,237 (35.2%) | K ≥ 4,004 | 9297/4004, convergent below log₂5 |

| map | cycle (min … max) | K | L | circuits | N/K | parity from the minimum |
|---|---|---|---|---|---|---|
| 3n+1 | 1, 2 | 1 | 1 | 1 | 2/1 convergent | 10 |
| 3n−1 | 1 (fixed point) | 1 | 0 | 1 | 1/1 convergent | 1 |
| 3n−1 | 5 … 10 | 2 | 1 | 1 | 3/2 convergent | 110 |
| 3n−1 | 17 … 136 | 7 | 4 | 2 | 11/7 semiconvergent | 11110111000 |
| 5n+1 | 1 … 8 | 2 | 3 | 1 | 5/2 semiconvergent | 11000 |
| 5n+1 | 13 … 208 | 3 | 4 | 1 | 7/3 convergent | 1110000 |
| 5n+1 | 17 … 108 | 3 | 4 | 2 | 7/3 convergent | 1100100 |
| 5n−1 | 1, 2 | 1 | 1 | 1 | 2/1 convergent | 10 |

- **The bounds never rule out a real cycle, and they are sharp.** Take X₀ = min − 1 for each
  nontrivial known cycle. Eliahou's smallest denominator is then *exactly* that cycle's (K, N):
  (2, 3) and (7, 11) for 3n−1, (3, 7) twice for 5n+1. The method finds the real cycles as the
  first fractions it cannot exclude.
- **Cycles sit at the best rational approximations of log₂a, on the side the sign of d dictates.**
  Every known N/K is a convergent or semiconvergent: 1/1, 3/2, 11/7 below log₂3 = 1.58496…;
  5/2, 7/3 above log₂5 = 2.32193…; 2/1 below log₂5. The first fraction a census cannot exclude
  is again a convergent or semiconvergent on the right side (last column above). For 3n+1 none
  of these is close enough to be a cycle: the gap must be below about 1/(3 X₀ ln 2).
- **The census independently matches closed-form enumeration.** Solving x₀ = E/(2^N − a^K)
  for every parity word of length N ≤ 14 (Böhm–Sontacchi) gives exactly the cycles the census
  lists with N ≤ 14, for all four maps (test).
- **1-circuits (Steiner).** Exhaustive search for K ≤ 136 finds the following. Beyond that, the
  continued fraction excludes every K < 3.5·10⁴⁰ (log₂3) or < 2.1·10⁴⁰ (log₂5): a 1-circuit
  needs |N − K log₂a| < 3·2^−K.
  - 3n+1: only {1, 2}.
  - 3n−1: {1} and {5, 7, 10}. The 17-cycle is a 2-circuit.
  - 5n+1: {1, 3, 8, 4, 2} and the cycle at 13. The cycle at 17 is a 2-circuit.
  - 5n−1: only {1, 2}.

  For 3n+1, Steiner's theorem covers every K via Rhin's bound for log 3/log 2. We have no such
  bound coded for log 5/log 2.

**Stopping times.** Terras's bijection holds for every odd a and d: the parity vectors of the
residues mod 2^k are all 2^k words, each once. So the distribution of the coefficient
stopping time τ depends on a alone. τ is the first j with a^{o_j} < 2^j, where o_j counts the
odd steps among the first j. Exact counts up to j = 4000, plus a Chernoff tail bound, give:

| a | P(τ < ∞) | E[τ given τ < ∞] | 2^j·P(τ = j) for j = 1…14 |
|---|---|---|---|
| 3 | 1 (Terras) | 3.49265185218642 | 1, 1, 0, 1, 2, 0, 3, 7, 0, 12, 0, 30, 85, 0 |
| 5 | 0.823974215437878 ± 10⁻¹⁵ | 5.55996792728 ± 10⁻¹¹ | 1, 0, 1, 0, 2, 0, 5, 0, 0, 14, 0, 56, 0, 202 |
| 7 | 0.699248646904997 | 2.59328496251410 | 1, 0, 1, 0, 0, 2, 0, 0, 7, 0, 0, 30, 0, 0 |

- **d does not matter.** For n ∈ [2²⁰, 2²¹), the number of n with stopping time σ(n) = j is
  exactly 2^{20−j} times the count of words, for every j ≤ 20. This holds in all four maps.
- **σ = τ** for every 2 ≤ n < 2²² in all four maps, with two exceptions: 13 and 17 under 5n+1,
  its nontrivial cycle minima.
  - The exceptions are forced. For d > 0 the product formula says the coefficient walk of a
    cycle minimum has dropped by the end of the cycle, yet the orbit never goes below n.
  - So Terras's coefficient stopping time conjecture for 3n+1 (σ = τ for all n ≥ 2) would rule
    out nontrivial cycles.
  - The 3n−1 cycle minima 5 and 17 do not break it: for d < 0 the product is < 1, and
    σ = τ = ∞.
  - For 3n±1 the comparison uses a 5000-step cap and decides every n. The largest stopping
    times below 2²² are 224 for 3n+1 and 238 for 3n−1. The only n left open are the cycle
    minima 5 and 17 of 3n−1, which never drop.
  - For 5n±1 the cap is 200 steps, and n whose σ and τ both exceed it are not compared.
- **What makes 3 special.** The walk adds log₂a − 1 or −1 with equal odds, so it drifts down
  exactly when log₂a < 2, i.e. a < 4. For a = 5, the fraction of residue classes mod 2^k not
  yet dropped by step k falls only to 17.6%.
  - For 5n+1, σ ≥ τ, so for every k at least 17.6% of all integers (in density) stay above
    their starting value for k steps.
  - The census sees it: about 35% of odd n ≤ X₀ (twice 17.6%, since every even n drops at once)
    neither drop nor return.
  - This does not prove that any orbit diverges; as far as I know none has been proved to for
    5n+1.
- **The Lean proof's weight √3 is almost optimal.** In `terras/Terras/Tail.lean` the weight √3
  gives decay rate 0.034668 per step. The optimal Chernoff weight β/(1−β) = 1.7095 gives
  0.034688. That argument (ρ = (1+√a)/(2√2) < 1) works for a < 3.34. The general dichotomy is
  a < 4.

**What is proved here.**
- *Exact or rigorous:* the census (integer iteration), the Eliahou intervals (interval
  arithmetic), the bounds for excluded n, the 1-circuit range, the word counts, and the
  Chernoff tail brackets.
- *Empirical comparisons:* P(σ ≤ 200) in a window, which agrees with theory to about 10⁻⁴.
- The census bounds assume nothing beyond the code. In particular they assume no published
  verification.
- The full run takes 10–13 minutes on 16 processes. Most of it is the 5n±1 censuses, whose
  growing orbits run up to 20,736 steps.

## References

- S. Eliahou, *The 3x+1 problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. 118 (1993).
- J. Simons, B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1 problem*,
  Acta Arith. 117 (2005); revised v1.44 (2010): https://deweger.net/papers/[35a]SidW-3n+1-v1.44[2010].pdf
- C. Hercher, *There are no Collatz m-cycles with m ≤ 91*, J. Integer Seq. 26 (2023), Art. 23.3.5,
  and corrigendum: https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html
- D. Barina, *Improved verification limit for the convergence of the Collatz conjecture*,
  J. Supercomputing (2025): https://link.springer.com/article/10.1007/s11227-025-07337-0
- V. Angeltveit, *An improved algorithm for checking the Collatz conjecture for all n < 2^N*,
  arXiv:2602.10466 (2026).
- G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Progr. Math. 71 (1987).
- R. Steiner, *A theorem on the Syracuse problem*, Proc. 7th Manitoba Conf. (1977).
- R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976).
- C. Böhm, G. Sontacchi, *On the existence of cycles of given length in integer sequences like
  x_{n+1} = x_n/2 if x_n even, and x_{n+1} = 3x_n + 1 otherwise*, Atti Accad. Naz. Lincei 64 (1978).
