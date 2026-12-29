# Plan: no m-cycles with m ≤ 91 (Hercher), in Lean

Status: done. `Cycles.mcycle_bound_91` is proved (only the standard axioms), the docs and the
site describe it, and the same proof gives m ≤ 101 at 2⁷⁷ (last section). It follows
[MCYCLES_PLAN.md](MCYCLES_PLAN.md) (m ≤ 82, done) and reuses most of it. The numbers below come
from `python3 -m cycles.lean_hercher_sizes`
(repository root), which uses only exact integer arithmetic, and from Hercher's paper and its
corrigendum (J. Integer Seq. 26 (2023), Article 23.3.5).

## Goal

    hreach : ∀ n, 1 ≤ n → n ≤ 2^71 - 1 → ∃ i, T^[i] n = 1        -- Barina, as before
    hcyc   : T^[p] x = x,  0 < x,  0 < p,  hnt : ∀ a, T^[a] x ≠ 1
    ⊢ 92 ≤ runs p x

This is Hercher's main theorem (no m-cycles with m ≤ 91), at Barina's 2⁷¹ instead of his
695·2⁶⁰. As far as we know, our `mcycle_bound` (83 ≤ runs) is the best m-cycle bound in Lean
today; the next best is mmusson/collatz's 18 runs (`MRuns.lean`).

## What Hercher does

Hercher's T(nᵢ) is the sum of 1/n over the climb from the minimum nᵢ (not our map `T`).

- **Remark 7, Lemma 8:** T(nᵢ) < 3/nᵢ; a climb of k odd steps starts at n ≥ 2ᵏ − 1.
- **Lemma 9 (merge), Lemma 11, Corollary 13, Theorem 14:** a case analysis showing that the
  average T(nᵢ) over consecutive minima is below (97/54)/X₀. This is where Lemma 9 is used.
- **Theorem 16:** 3Λ < Σᵢ T(nᵢ), with Λ = p log 2 − K log 3.
- **Corollary 17:** Σᵢ T(nᵢ) ≤ (97/54)·m/X₀, a 40% improvement on Corollary 5.
- **Lemma 20:** nᵢ₊₁ < nᵢ^δ, δ = log₂ 3 (Simons–de Weger's argument).
- **Theorem 21:** some window of m₂ consecutive climbs carries at least (m₂/m)·K odd steps.
  With Lemmas 8 and 20 its run starts are large: the first one is at least 2ᵛ − 1, with
  v = (m₂/m)·K·(δ − 1)/(δ^{m₂} − 1). Theorem 14 bounds the other m − m₂ climbs.
- **Corrigendum:** the window bound in the proof of Theorem 21 was wrong (found by Xinjun
  Wang). It is repaired by taking the window that maximizes Σ log₂(nᵢ + 1) and a convexity
  argument.
- **Theorem 23:** a bootstrap. Theorem 21 plus continued fractions (his Lemma 22) raise the
  lower bound on K seven times, to K > 7.94·10²¹, above Simons and de Weger's K₂(91) ≈ 2.2·10²⁰.

## Why this route

The m ≤ 82 proof already has every ingredient except the window. Four simplifications keep
it that way:

- **No bootstrap and no Lemma 16.** As for m ≤ 82: K < K₁′(91) ≈ 1.26·10²² from the Lean
  measure and Lemma 7 (`oddCount_lt`), then one lattice strip, every point killed. (Hercher's
  bootstrap stops at 7.94·10²¹, which is below K₁′(91), so it needs Simons and de Weger's K₂.)
- **No Theorem 14, Corollary 13, Lemma 9 or Corollary 17.** Outside the window, Corollary 5's
  1/X₀ per climb is enough. Against Theorem 14's (97/54)/(3X₀) this costs 0.3 to 0.5 bits,
  and the smallest margin stays 1.42 bits. Hercher's whole case analysis drops out.
- **No convexity.** The corrigendum's maximization is replaced by an elementary *two-floor
  lemma* (S4 below): in the window the smallest log₂(start + 1) is at least v, and if it is
  below c·v, with c = (1 + ρ)/2, then every other one is at least c·v. That gives
  Σ_window 1/start ≤ 1/(2ᵛ − 1) + (m₂ − 1)/(2^{cv} − 1), weaker than the corrigendum's
  (2ᵛ − 1)^δ but enough.
- **Rational ρ, whole bits.** Lemma 20 with ρ = 485/306 (3³⁰⁶ < 2⁴⁸⁵) in place of δ, and floors
  2ᵃ with whole a. With ρ = 65/41 the smallest margin would be 0.62 bits. Bits rounded to 1/16
  change nothing.

The window itself is essential. With the whole cycle as the only window (Simons–de Weger's
Lemma 7 with the two floors), 10 points survive at n = 91. With the window but one floor v for
every start in it, one point survives (q₄₃).

## Numbers (n = 91, ρ = 485/306)

| | |
|---|---|
| K₁′(91) (`oddCount_lt`, ρ = 65/41) | 12,602,459,488,003,089,449,209 (a = 7, b = 74) |
| strip (`strip_ineqs`, 45-place logs) | convergents 42 and 43 (q = 127,940,101,513,462,006,853 and 205,632,218,873,398,596,256); a ∈ [−11, 1], 13 values, at most 62 b each; 707 points |
| kills | all 707; smallest margin 1.42 bits, at K = 77,692,117,359,936,589,403 (m₂ = 88) |
| window sizes | m₂ = 91 (the whole cycle) for 697 points; 82, 86, 87, 88, 89 (3), 90 (3) for the other 10 |
| logs | the existing 45 places suffice (the prototype passes at 45) |
| check at n = 92 | 1,147 points, one survivor: K = q₄₃ = 205,632,218,873,398,596,256, the m = 92 candidate of RESULTS.md §1 |

## One strip for every m ≤ 91

Each point (K, p) gets a window size m₂ ≤ n = 91. For a cycle with m ≤ n runs, use the window
size min(m₂, m):

- **m ≥ m₂:** v grows as m shrinks (v = (m₂/m)K/G(m₂)), and the outside term (m − m₂)/2⁷¹ shrinks.
- **m < m₂:** use the whole cycle. K/G(m) ≥ (m₂/n)K/G(m₂), and there is no outside term.

Either way the bound for m is at most the bound computed at n. So, as for m ≤ 82, one
certificate at n = 91 covers every m ≤ 91, and it also covers m ≤ 82 again.

## Statements

Notation: a cycle with K odd members and m runs, rotated to start at a run start. Its run
starts are s₀, s₁, …, s_{m−1}, extended periodically (s_{j+m} = s_j). Run j has k_j odd steps.
Write x_j = log(s_j + 1) and G(r) = 1 + ρ + ⋯ + ρ^{r−1}.

**S1. Run starts as a sequence.** Define `start y j`, the j-th run start from a run start `y`,
with its odd-step count k_j and block length, and prove:
- the block positions τ_j satisfy `T^[τ_j] y = start y j`, `runs τ_j y = j` and
  `oddCount τ_j y = Σ_{i<j} k_i`;
- for a cycle with m runs, τ_m = p, so `start y (j + m) = start y j` and Σ_{j<m} k_j = K;
- 2^{k_j} ≤ s_j + 1 (Lemma 8: `two_pow_dvd_of_odd_run`);
- x_{j+1} ≤ ρ·x_j (Lemma 20: `run_log`);
- s_j ≥ 2⁷¹ (`Unreachable.floor`).

This is the main new bookkeeping. `run_segment` already walks the runs one at a time, but it
doesn't expose them as a sequence.

**S2. Corollary 5 per run.** Λ ≤ Σ_{j<m} log(1 + 1/s_j). `cor5_step` already charges the
factor (T z + 1)/T z at each step entering a run, and then weakens it to (N + 1)/N. Keep the
run's own start in place of N.

**S3. Window lemma** (pure; a periodic real sequence x with period m, 1 ≤ m₂ < m). There is an
s with Σ_{j<m₂} x_{s+j} ≥ (m₂/m)·Σ_{j<m} x_j and x_{s−1} ≤ x_{s+m₂−1}. Take the window with the
largest sum: the average gives the first part, and maximality against the window shifted back
by one gives the second. With x_{j+1} ≤ ρx_j this closes the window cyclically:
x_s ≤ ρ·x_{s+m₂−1}. (This is the corrigendum's choice of window. For m₂ = m the closure is
S1's periodicity.)

**S4. Two-floor lemma** (pure). Let y₀, …, y_{r−1} ≥ 0 with y_{j+1} ≤ ρy_j, y₀ ≤ ρy_{r−1},
ρ ≥ 1 and Σ y_j ≥ v·G(r). Then every y_j ≥ v, and either every y_j ≥ cv or all but one are,
with c = (1 + ρ)/2.

Proof:
- Rotate so that y₀ is the least. The chain gives y_j ≤ ρʲy₀, so v·G(r) ≤ Σ y_j ≤ y₀·G(r).
- For d ≥ 1, chaining from y₀ for j < d and from y_d for j ≥ d gives
  v·G(r) ≤ y₀G(d) + y_dG(r − d).
- If y₀ < cv, this gives y_d > v(ρᵈ − (ρᵈ − 1)/(2G(r − d))) ≥ v(ρᵈ + 1)/2 ≥ cv.

**S5. Theorem 21, our form.** Assume a cycle with m ≤ n runs whose members are all ≥ 2⁷¹, and
1 ≤ m₂ ≤ n. Let a₁ and a₂ satisfy

    m₂·K·Q^{m₂−1} ≥ a₁·n·E(m₂)    and    m₂·K·Q^{m₂−1}·(P + Q) ≥ 2Q·a₂·n·E(m₂)

with ρ = P/Q, E as in `Runs.lean`, a₁ ≤ v and a₂ ≤ cv. Then

    Λ ≤ (n − m₂)/2⁷¹ + 1/(2^{a₁} − 1) + (m₂ − 1)/(2^{a₂} − 1).

The proof applies S2, splits the sum into the window and the rest, applies S3 and S4 to
x_j/log 2 inside the window (with Σ x_j ≥ K log 2 from S1), and uses the floor outside. It
also contains the monotonicity in m above.

**S6. Certificate.** The strip, with `strip_ineqs` at n = 91 and K < K₁′(91), plus one kill per
point. A kill is the integer form of S5 against Λ ≥ (p·L2LO − K·L3HI)/10⁴⁵, where a₁ and a₂ are
computed by floor division and m₂ = 91 unless the point is one of the 11 listed exceptions.
`decide +kernel` checks it. The seven E(m₂), about 10²⁴⁰ each, are literals checked once.

**S7. Final theorem.** `mcycle_bound_91 : 92 ≤ runs p x`, with Barina's verification as its
only hypothesis and the measure from `Musson/`, as `mcycle_bound` has.

## Size and cost

- **Kills:** 707 points, each a handful of multiplications of numbers up to about 10²⁷⁰.
  Cheap in the kernel.
- **Strip:** about 70 times the 10 points at m ≤ 82. `MCert82.strip` runs `interval_cases` over
  every point. Instead, prove one lemma per value of a (13 in all): `linarith` gives the range
  of b, and `decide +kernel` checks every b in it through a Bool function. Fallback: a verified
  enumerator.
- **Proof work:** S1 is the largest, comparable to `Runs.lean` (411 lines). S3 and S4 are
  self-contained real-number lemmas, perhaps 200–300 lines together. S5 is assembly.

## Stages

1. **A. Run starts.** S1 and S2 in `Cycles/Climbs.lean`. *Done:* `start_period`, `sum_klen`,
   `klen_log`, `start_log`, `start_floor`, `cor5_runs` and `lam_le_sum_inv` (S2 in the form
   Λ ≤ Σ 1/s_j, the form the kill inequality uses), 328 lines.
2. **B. Window and two floors.** S3 and S4 in `Cycles/Block.lean`. These are pure lemmas,
   independent of A, so B can run alongside A. *Done:* `max_window`, `window_close`,
   `two_floors` (S4 with the exceptional term named), `window_two_floors` (S3 and S4 together)
   and `sum_le_one_plus_rest`, 271 lines. S4's second floor is proved by contradiction from
   c(G(d) + G(r − d)) ≤ G(r), which is simpler than the sketch above.
3. **C. Theorem 21.** S5 and the monotonicity in m, in `Cycles/Thm21.lean`. *Done:* `thm21`
   (for any ρ = P/Q ≥ log₂ 3 and floor N; the window size min(m₂, m) gives the monotonicity
   in m inside the proof) and `hkill`, its integer form at ρ = 485/306 and N = 2⁷¹ (now any floor N > 0).
4. **D. Certificate.** A generator `cycles/lean_hcert.py` (from `lean_hercher_sizes.py`) writes
   `Cycles/HCert91.lean`. Tests: every point at n = 91 is killed; n = 92 leaves exactly q₄₃;
   the generated file is current. *Done,* in a different shape from S6: `Thm21.lean` has the
   kill as a computation (`hok` tries one window size with floor divisions for a₁ and a₂, capped
   at 1024; `hsearch` tries m₂ = n, n − 1, …), proved sound once (`hsearch_sound`). The
   generated file has one lemma per row of the strip (13 rows, a ∈ [−11, 1]), each
   `∀ i < len, hsearch 91 (K₀ + i q₄₃) (p₀ + i p₄₃) 91 = true` by `decide +kernel`. No list of
   points and no exception table: 697 points pass at m₂ = 91, the other 10 at 82–90. The file
   builds in about 2 seconds. A further test checks the 707 points against
   `strip_points`.
5. **E. Final theorem.** `Cycles/Hercher.lean`: `mcycle_bound_91`, plus an axiom check.
   *Done:* `no_mcycles_91` (with `MeasureHyp`) and `mcycle_bound_91` (Barina's verification
   only); `#print axioms` gives `propext`, `Classical.choice`, `Quot.sound`.
6. **F. Docs.** terras/README.md, RESULTS.md, the site's Lean and m-cycles pages, the papers
   table (Hercher's row), and a redeploy. Credit Hercher, and Xinjun Wang for the corrigendum.
   *Done* locally (the redeploy waits): the four docs, the papers table, `certainty.md`,
   `index.md` and the module diagram. The generated file is now 210 lines (a `search`
   abbreviation per certificate, and the kill takes the floor and log brackets).

## Risks

- **S1's bookkeeping.** Proving τ_m = p from `runs p y = m` means showing that runs are entered
  exactly at the block ends. Stage A of the m ≤ 82 plan had the same kind of risk, and
  `Runs.lean` already has the pieces (`first_run`, `runs_first`, `run_segment`).
- **Margin.** The closest kill has 1.42 bits to spare (0.62 with ρ = 65/41). The prototype
  checks the exact integer inequalities that Lean will check, so no rounding is hidden; but S4
  must be proved as stated, since a weaker second floor would eat into that margin.
- **Strip scale.** About 70 times the points of the m ≤ 82 certificate (see Size and cost);
  per-a lemmas or a verified enumerator keep it in hand.
- **Faithfulness.** The proof follows Hercher's Theorem 21 and the corrigendum's window, but
  not his Theorem 14 or bootstrap. The docs should say so, as they do for the m ≤ 82 proof's
  departures from Simons and de Weger.

## After the proof: why m = 92 is out of reach at 2⁷¹, and what 2⁷⁷ gives

At n = 92 the one survivor is K = q₄₃ = 205,632,218,873,398,596,256, the convergent itself,
where Λ = 8.90·10⁻²³ ≈ 2^(−73.25). The proof bounds Λ by Σ 1/s_j over the climb starts, and
each climb start outside the window is only known to be at least 2⁷¹, so a window that leaves
out even one run costs 2^(−71) > Λ; the whole cycle as the window gets only a₁ = 47. Sharper
floors inside the window do not help: the two-floor proof in fact gives
y_(a+d) ≥ v G(r)/(G(d) + G(r − d)) for the term d places after the smallest, and with the 2⁷¹
floor everywhere the bound at q₄₃ is still 2^(−70.88).

More verification does help. The kill now takes the floor (any N > 0) and the log brackets as
parameters (`hkill`, `hok`, `hsearch` in `Cycles/Thm21.lean`; `strip_ineqs_gen` in
`Cycles/MStrip.lean`; `log_two_three_55` in `Cycles/Logs.lean`), and `cycles/lean_hcert.py`
takes `--e` or `--floor`, and `--digits`. `Cycles.mcycle_bound_101_at_77` proves that if every n < 2⁷⁷
reaches 1, every nontrivial cycle has at least 102 runs (`Cycles/HCert101At77.lean`: 1,329
points, about 4 seconds). The thresholds of this route, bisected with the Python mirror and
80-place logs: m ≤ 92 at 2^74.26, 93 at 2^74.84, 95 at 2^75.58, 101 at 2^76.71, 102 at 2^81.06
(`python3 -m cycles.lean_hcert --thresholds 92-102`).
That is 0.4 to 0.65 bits more than the full search of `RESULTS.md` up to m = 101 (Hercher's
Theorem 14 and bootstrap are what the route leaves out), and the same at 102. Theorem 14's charge
for the runs outside the window is nearly all of the gap: with it (`--thresholds … --cor17`)
the route matches the full search from m = 93 on, and at m = 92 rounding the floors to whole
bits costs the rest (`--real-floors`; RESULTS.md has the table).
