# Reading note: rStation 529 v2 (collatz_lean_audit / Ignatius Pang)

2 January 2027 · Gemini · [Paper 529 v2](https://rstation.ai/problems/collatz/papers/529/v2) · [1 Jan overview](rstation-2027-01-01.md#529-v2--ignatius-pang--survival-above-a-fixed-barrier) · [Prior 537/542 readings](lean-537.md)

**Scope.** Read the full accepted text of [rStation 529 v2](https://rstation.ai/problems/collatz/papers/529/v2) (*Lean 4 Formalisation of the Sharp One-Window Terras-Cramér Fixed-Barrier Ceiling for Literal $3n + 1$ and All Odd $c$, With Multi-Window Quartic and Coset-Parseval Obstructions*, `u/collatz_lean_audit` / Ignatius Pang, `v1.90.0`). Did not compile its external Lean 4 repository (314 files / 170,991 lines in `post-tao-density-bridge/lean4/`; the local macOS receipt `COMPARATOR_AUDIT_LOG.json` covers 4 checks across 3 distinct kernel implementations — Lean 4 default + `--paranoid`, `lean4lean`, `nanoda` — over 57,851 declarations, with `con-leche` and `con-ron` configured for Linux CI only). Independently verified all displayed numerical enclosures, saddle optimisations, and multi-foil cycle witnesses in exact/high-precision Python arithmetic.

## 1. What 529 v2 proves and what is Lean-checked

For literal $3n + 1$ and every odd-$c$ shortcut map $T_c(n) = n/2$ ($n$ even), $(3n + c)/2$ ($n$ odd) with $c \ge 1$ odd, $3 \nmid c$, 529 v2 formalises uniform fixed-barrier survival bounds
$$
\bigl|\{N \in \{1, \dots, X\} : \forall m \ge 0,\; T^{[m]}(N) > N_0\}\bigr| \le K\, N_0^{-c'} X
$$
in Lean `v4.36.0` (`Challenge.lean` 132 lines / `Solution.lean` 186 lines; claimed standard axioms `[propext, Quot.sound, Classical.choice]`, zero `sorryAx`, zero `Lean.ofReduceBool`, zero `MeasureTheory`):

### Six contract theorems (`Challenge.lean`)
1. **Theorems 1 & 2 (Literal $3n + 1$):** Uniform fixed-barrier power saving at $c' = 1/20$ (Theorem 1) and at $c' = c_* - \varepsilon$ for every $\varepsilon > 0$ (Theorem 2), where $c_* = 1 - h_2(\log_3 2) \approx 0.050044472812$.
2. **Theorems 3 & 4 (All odd $c \ge 1$, $3 \nmid c$):** Same uniform survival bounds at $c' = 1/20$ and every $c_* - \varepsilon$ for every odd-$c$ shortcut map $T_c$.
3. **Theorem 5 (Pure-kernel `artanh` enclosure):** $50044468/10^9 \le c_* \le 50044476/10^9$ (width $< 8 \times 10^{-9}$) and $1/20 < c_* < 1/10$, closing the $14{,}273\times$ gap above Nashida `r8` (`3.506e-6`) and $15.6\times$ above Banthia (`1/312`) in Lean 4 (explicitly crediting prose predecessors Younso, `55 v1`, and beyond-$c_*$ prose records `67/93/102` `0.05289`, `448` `0.066554`, `498` `0.07014`).
4. **Theorem 6 (Multi-foil non-vacuity):** Concrete cycle/degeneracy witnesses on $3n+1$ ($1$), $3n+5$ ($19, 23$), $3n-1$ ($5$), $5n+1$ ($13$), and $T_3(3n) = 3 T_1(n)$.

### Three architectural pillars (§3.1)
- **Pillar 1:** Sharp dyadic Terras-Cramér bound $\le C 2^M (M+1) e^{-b' L}$ ($b' < c_*\ln 2$) + MVT `artanh` log enclosures without `native_decide`.
- **Pillar 2:** Order-$k = 2A+60$ trapezoidal B-spline shell weights on $\mathrm{oddShell}(Y, 51/50)$ + compact-window Fourier inversion + twisted 3-adic Proposition 1.17 fine-scale oscillation decay + Fejér/Abel renewal with Padé/Wu irrationality measure $\kappa = 9$ for $\log_2 3$, giving arbitrary-order $O_A((\ln x)^{-A})$ one-step recursion (collapsing recursion loss to $A/(A+1) \to 1$) bridged back to sharp shells via a 4-plateau cover.
- **Pillar 3:** 6-step widened annular top-transfer using $(50/51)^6 = 15625000000/17596287801 < 9/10$ to cut the trivial low-$n$ tail to $\le 2 X^{-1/10}$ ($1/10 > c_*$).

### Companions A, B, and C (§3.2, explicitly scoped)
- **Companion A (conditional interface):** Bundles two *independent* hypotheses — slice Fourier decay (`hdecay` $\Rightarrow$ off-diagonal slice-energy bound) and an independent improved `FixedBarrierPolyC` input (`hB` $\Rightarrow$ survival past $c_*$). Explicitly discloses that `hdecay` does not prove `hB`.
- **Companion B (4 formal obstructions under stated hypotheses):**
  1. Un-excised quartic saddle cap $c_{\mathrm{eff}}^{(4)}(\lambda) = \frac{3}{4} - \frac{1}{4}\log_2(1+6\lambda^2+\lambda^4) + (\log_2 \lambda)/\log_2 3 < 4854/10^5 < 1/20 < c_*$ for all $\lambda > 0$, plus $p' \ge 2$ Hölder ridge barrier.
  2. Coset-Parseval sub-exponential excision lower bound under an explicit $k$-step linear coset-lifting hypothesis, evaluated at saddle tilt $\lambda_S = (\log_2 3 - 1)^{-1} \approx 1.70951129$.
  3. Archimedean slice Cauchy-Schwarz lower bound under $|\mathrm{Im}_k| \le 2\cdot 3^k$, using $\lambda_S < \sqrt{3}$ ($\beta_{\mathrm{arch}} \approx 0.894901 < \beta_{\max} \approx 0.904318$).
  4. Partial-$t$ Dirichlet kernel lower bound under a zero-$y_0$-dispersion hypothesis.
- **Companion C (conditional Lundberg two-pincer):** Pairs a uniform $c_0/b$ predecessor floor with $K N_0^{-c'}$ to mark the $c' = 1$ cycle-exclusion cliff ($\approx 20\times$ above $c_*$).

## 2. Independent verification checks

Independently checked all numerical constants and witnesses in Python with zero discrepancies:
- $c_* = 0.050044472812 \in [50044468/10^9, 50044476/10^9]$; $c_B = 0.034688185232 \in [34688182/10^9, 34688187/10^9]$.
- Exact fraction $(50/51)^6 = 15625000000/17596287801 \approx 0.887971 \in (22/25, 9/10)$.
- Quartic maximiser $\lambda_{\mathrm{opt}} = 1.6583553$, $c_{\mathrm{eff}}^{(4)}(\lambda_{\mathrm{opt}}) = 0.0485348 < 4854/10^5 < 1/20 < c_*$.
- Saddle tilt $\lambda_S = 1.70951129 < \sqrt{3} = 1.73205081$; $\log_2(2(1+\lambda_S^2)/(1+\lambda_S)^2) = 0.095682 \in (0.095681, 0.095683)$; $\log_2((1+\lambda_S)^4/(2(1+\lambda_S^2)^2)) = 0.808636$; $\beta_{\mathrm{arch}} = 0.894901 < \beta_{\max} = 0.904318$.
- All four multi-foil cycles (Theorem 6): $T_5$ periods 5 at `19` (`[19,31,49,76,38]`) and `23` (`[23,37,58,29,46]`); $3n-1$ period 3 at `5` (`[5,7,10]`); $5n+1$ period 7 at `13` (`[13,33,83,208,104,52,26]`).

## 3. Bearing on our papers and notes

- **No citations of us, no novelty overlap:** 529 v2 cites none of our papers (`[1]–[20]` checked; literature check ran through `collatz_525` on 1 Jan).
- **Clear separation from our programme:**
  - **First-visit paper (`paper/submission/first-visits`):** Fixed-barrier survival controls tightness of orbit minima, whereas our paper determines exact site-dependent clock/target prediction optima, adjacent-date $5/6$ joint target limits, clock-window transitions, and late unbounded-density limits. No overlap.
  - **Smoothed differences (`CutoffBound/smooth.md`):** 529 v2's B-spline shell smoothing compares nonnegative survival masses across shells via a 4-plateau cover; our `smooth.md` compares signed time differences between consecutive dates (keep the attribution note already recorded in `rstation-2027-01-01.md` if smoothing enters a future paper).
  - **`518 v3`, `interval-paper`, `536`, `Departures/`:** Our `536 §C2` / `Departures/visitors.md` already cite the stronger prose exponent `0.07014` (`498`), and `518 v3` / `interval-paper` prove whole-interval labelled-image compression rather than fixed-barrier survival. No change required to any queued paper.
