# Cycle-length bounds for the Collatz problem, reproduced

Status as of 2026-12-28. Code: `cycles/` (Python, standard library only) and `tsum-rs/`
(Rust, no dependencies); tests: `python3 -m unittest discover -s tests -v` (27 tests, about 15 s).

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
| Hercher Cor 29 | computer-assisted K > 1.375·10¹¹ (5 weeks of an unpublished C++ program) | **re-proved independently** at X₀ = 2⁷¹ − 1 with c = 0.54174 (6.18·10¹⁰ cases, 29 min); see §5 | ✓ |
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
- The verification bounds X₀ (Barina; Oliveira e Silva).
- The statements of Hercher's Thms 14, 21 (with corrigendum), 27 and Lemma 9, and of SdW's
  Lemmas 4–16. The code implements their statements and does not re-prove them.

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

For comparison, Hercher needed 5 weeks on 8 cores for c ≈ 0.406 (X₀ = 1536·2⁶⁰). The smaller
X₀ makes his tree much larger: by his own Remark 30, time grows about 1.5% per 2⁶⁰ step.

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
