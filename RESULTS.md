# Cycle-length bounds for the Collatz problem, reproduced

Status as of 2026-12-29. Code: `cycles/` (Python, standard library only) and `tsum-rs/`
(Rust, no dependencies); tests: `python3 -m unittest discover -s tests -v` (44 tests, about 40 s).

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

**m-cycles: Barina's 2⁷¹ does not move the m ≥ 92 bound.** At X₀ = 2⁷¹ − 1 exactly one
candidate survives for m = 92:

    K = 205,632,218,873,398,596,256   L = 120,287,136,981,023,372,109

K is the convergent denominator q₄₃ of log₂3. The m = 93, 94, … survivors start with its
multiples. A cycle with these K and L would need Σ T(nᵢ) ≥ 0.63/X₀. A cycle with one local
minimum just above X₀ and near-maximal growth is consistent with all the published inequalities,
so only more verification or a new idea removes it.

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

At X₀ = 2⁷¹ − 1 and m = 91, K₁ is 2.61·10²¹ with Rhin, 1.21·10²² with `lean59` and 4.75·10²⁰ with
`leangap`. All three reach the same partial quotient (A = 55) and the same K₂ = 2.14·10²⁰. For
every m ≤ 107 the candidates and survivors are identical; K₂ differs only at m = 10–14, where there
are no candidates. SdW's m ≤ 68 at 5·2⁶⁰ and Hercher's m ≤ 91 at 695·2⁶⁰ also come out the same.
So the m-cycle bounds need no transcendence theory beyond what is already proved in Lean.

**m ≤ 82 in Lean.** SdW's own tests (Cor. 5, Lemma 7) reach m ≤ 82 at 2⁷¹, and that part is now
proved in Lean (`terras/Cycles/`, plan and details in `terras/MCYCLES_PLAN.md`):

> If every n ≤ 2⁷¹ − 1 reaches 1, then every nontrivial cycle has at least **83** runs
> (`Cycles.mcycle_bound`, only Lean's standard axioms).

The steps: Cor. 5 in the product form N^m·2^(K+L) ≤ (N+1)^m·3^K with N = 2⁷¹; Lemma 7 with the
rational ρ = 65/41 in place of log₂3; `gap_all59` with a doubling certificate to get
K < 183,897,420,366,515,572,281; log 2 and log 3 to 45 places. One lattice strip, at m = 82, covers
every m ≤ 82, and it holds 10 points (K, K+L). At each one, Cor. 5 puts the least member below
2^s (s from 72 to 75), and Lemma 7 needs it larger. The certificate is generated by
`cycles/lean_mcert.py` and checked by the kernel with `decide`. Hercher's results would carry it to
m ≤ 91: the strip of his Cor. 17 is empty for 83 ≤ m ≤ 86, and his Thm 21 removes the candidates
for 87 ≤ m ≤ 91. Neither is in Lean yet.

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
  The m-cycle results do not depend on it: bounds proved in Lean give the same search, and m ≤ 82
  is proved in Lean with one of them (§2).
- The verification bounds X₀ (Barina; Oliveira e Silva).
- The statements of Hercher's Thms 14, 21 (with corrigendum), 27 and Lemma 9, and of SdW's
  Lemmas 4–16. The code implements their statements and does not re-prove them. (Lemma 9, and
  the window that Thm 27 gives at X₀ = 2⁷¹ − 1, are proved in Lean in `terras/Cycles/`; see §5.
  So are SdW's Cor. 5 and Lemma 7; see §2.)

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
  Padé approximants. It also checks every n < 293,601,280 in the kernel, and has the Simons–de Weger
  method at a verified range of 2²⁴ and Hercher's merge lemma. Its proof of the bound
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
and only Lean's standard axioms. c = 0.54174 is out of reach this way: its 6.2·10¹⁰ nodes would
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
