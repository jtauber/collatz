import Cycles.HCert91
import Cycles.HCert91Floor
import Cycles.HCert101At77
import Cycles.Measure

/-!
# No cycle with at most 91 runs (Hercher)

Stage E of `HERCHER91_PLAN.md`. `no_mcycles_91`: assume every `n ≤ 2^71 - 1` reaches 1
(Barina's verification) and the measure `MeasureHyp`. Then every nontrivial cycle of the
shortcut map `T` has at least 92 runs: Hercher's `m ≥ 92`. `mcycle_bound_91` discharges the
measure with `measureHyp` (`Musson/`), so Barina's verification is its only hypothesis.

`no_mcycles_of` is the frame: rotate the cycle to its least member, bound K with the measure
(`K < K₁′(91)`), put `(K, p)` in the strip, and let the certificate finish.
`HCert91.no_point`: every point of the strip fails Theorem 21 in our form (`hkill`), with the
corrigendum's window and two floors in place of Hercher's Theorem 14 and bootstrap.

`mcycle_bound_91_hercher` is the same proof from the hypothesis Hercher himself used, every
`n < 695 · 2^60` (about `2^69.44`); this route needs only about `2^69.41` for `m ≤ 91`
(`2^69.00` with the runs outside the window charged in pairs, `Cycles/Pairs.lean`).

`mcycle_bound_101_at_77` is the same proof at `2^77`, with `log 2` and `log 3` to 55 places:
if every `n < 2^77` reaches 1, every nontrivial cycle has at least 102 runs. Nobody has checked
the conjecture that far yet.
-/

namespace Cycles

open Terras Real

/-- **The frame.** Assume every `n ≤ N - 1` reaches 1 and the measure. Let a certificate for
at most `n` runs give `K₁′` (`0 < N`, `2n ≤ N`, `n ≤ 2^a`, `K₁′ < 2^b` and the inequality of
`oddCount_lt`), brackets `L₂/10^d < log 2 < L₂′/10^d` and `L₃/10^d < log 3 < L₃′/10^d`, and a
`no_point` for the strip. Then every nontrivial cycle has more than `n` runs.

Rotate the cycle to its least member `y`: odd, with an even predecessor, so a run start, and
every member is at least `N` (`Unreachable.floor`). If the cycle had at most `n` runs, then
`K < K₁′` (`oddCount_lt`, with `cert_of_le` for `m ≤ n`), `(K, p)` would lie in the strip
(`strip_ineqs_gen`, widened to `n`), and `no_point` rules that out. -/
theorem no_mcycles_of {N n d a b K1 L2 L2' L3 L3' : ℕ} (hM : MeasureHyp)
    (hl2 : (L2 : ℝ) / 10 ^ d < log 2) (hl2' : log 2 < (L2' : ℝ) / 10 ^ d)
    (hl3 : (L3 : ℝ) / 10 ^ d < log 3) (hl3' : log 3 < (L3' : ℝ) / 10 ^ d)
    (hN0 : 0 < N) (h2n : 2 * n ≤ N) (ha : n ≤ 2 ^ a) (hb : K1 < 2 ^ b)
    (hcert : (65 ^ n - 41 ^ n) * (231 + a + 58 * b) ≤ 24 * K1 * 41 ^ (n - 1))
    (hpt : ∀ {y p : ℕ}, y % 2 = 1 → 0 < p → T^[p] y = y → T^[p - 1] y % 2 = 0 →
      (∀ i, N ≤ T^[i] y) → runs p y ≤ n → 1 ≤ oddCount p y → oddCount p y < K1 →
      oddCount p y * L3 < p * L2' →
      p * L2 * N ≤ oddCount p y * L3' * N + n * 10 ^ d → False)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ N - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ i, T^[i] x ≠ 1) :
    n + 1 ≤ runs p x := by
  by_contra hlt
  push Not at hlt
  -- rotate to the least member `y`
  obtain ⟨r, hr⟩ := exists_least hp hcyc
  set y := T^[r] x with hy
  have hper : T^[p] y = y := by
    rw [hy, iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := fun i => by
    rw [hy, iter_add]
    exact hr (r + i)
  have hn : runs p y ≤ n := by
    rw [hy, runs_rotate hcyc r]
    omega
  -- every member is at least `N`
  have hu := unreachable_of_reaches_one hx hreach hnt
  have hN : ∀ i, N ≤ T^[i] y := fun i => by
    have := hu.floor (r + i)
    rw [← iter_add] at this
    rw [← hy] at this
    omega
  have hye : N ≤ y := by simpa using hN 0
  have hy0 : 0 < y := lt_of_lt_of_le hN0 hye
  have hm1 := one_le_runs hy0 hp hper hmin
  have hodd := least_odd hy0 hmin
  have hK1 := one_le_oddCount hp hodd
  -- the bound on K
  have h2 : oddCount p y < K1 := by
    refine oddCount_lt hM hy0 hp hper hmin rfl ?_ (le_trans hn ha) hb (cert_of_le hn hm1 hcert)
    omega
  -- the strip
  obtain ⟨h3, h4⟩ := strip_ineqs_gen (N := N) (D := 10 ^ d) hN0 (by positivity)
    (by exact_mod_cast hl2) (by exact_mod_cast hl2') (by exact_mod_cast hl3)
    (by exact_mod_cast hl3') (three_pow_lt hper hK1) (cor5 hy0 hper hN)
  have h4' := h4.trans (Nat.add_le_add_left (Nat.mul_le_mul_right (10 ^ d) hn) _)
  exact hpt hodd hp hper (least_pred_even hp hper hmin) hN hn hK1 h2 h3 h4'

/-- **No m-cycles with m ≤ 91**, with the measure as a hypothesis. -/
theorem no_mcycles_91 (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    92 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  exact no_mcycles_of (N := 2 ^ 71) (n := 91) (d := 45) (a := 7) (b := 74) hM
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert91.no_point hx hp hcyc hreach hnt

/-- **No m-cycles with m ≤ 91.** Assume Barina's verification (every `n ≤ 2^71 - 1` reaches 1).
Then every nontrivial cycle of the shortcut map `T` has at least 92 runs (maximal blocks of odd
steps): Hercher's `m ≥ 92`, at `2^71`. -/
theorem mcycle_bound_91 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    92 ≤ runs p x :=
  no_mcycles_91 measureHyp hx hp hcyc hreach hnt

/-- **No m-cycles with m ≤ 101 at `2^77`**, with the measure as a hypothesis. -/
theorem no_mcycles_101_at_77 (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 77 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    102 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_55
  exact no_mcycles_of (N := 2 ^ 77) (n := 101) (d := 55) (a := 7) (b := 81) hM
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert101At77.no_point hx hp hcyc hreach hnt

/-- **Hercher's theorem from Hercher's own hypothesis.** Hercher (2023) assumed the verification
known then: every `n < 695 · 2^60` (about `2^69.44`) reaches 1. From that alone, every
nontrivial cycle of the shortcut map `T` has at least 92 runs. The strip at this floor holds
2,071 points (`Cycles/HCert91Floor.lean`). -/
theorem mcycle_bound_91_hercher {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 695 * 2 ^ 60 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    92 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  have hN : (695 * 2 ^ 60 : ℕ) = 801280445701758648320 := by norm_num
  rw [hN] at hreach
  exact no_mcycles_of (N := 801280445701758648320) (n := 91) (d := 45) (a := 7) (b := 74)
    measureHyp (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert91Floor.no_point hx hp hcyc hreach hnt

/-- **No m-cycles with m ≤ 101, if every `n ≤ 2^77 - 1` reaches 1.** Then every nontrivial
cycle of the shortcut map `T` has at least 102 runs. The verification is a hypothesis that
nobody has established yet: Barina's reaches `2^71`. -/
theorem mcycle_bound_101_at_77 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 77 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    102 ≤ runs p x :=
  no_mcycles_101_at_77 measureHyp hx hp hcyc hreach hnt

end Cycles
