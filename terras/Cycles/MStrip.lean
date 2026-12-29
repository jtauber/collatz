import Cycles.KBound
import Cycles.Logs

/-!
# The strip and the kills

Stage C of `MCYCLES_PLAN.md` (S6–S8), the generic half; the certificates themselves are
generated (`python3 -m cycles.lean_mcert`, into `Cycles/MCert82.lean`).

Write `Λ = p log 2 - K log 3` for a cycle of length `p` with `K` odd members and `m` runs.

* `lam_le`: Corollary 5 with a lower bound `N` on the members gives `Λ ≤ m / N`.
* `strip_ineqs`: with `N = 2^71` (Barina) and `log_two_three_45`, `(K, p)` lies in the strip
  `K ℓ₃⁻ < p ℓ₂⁺` and `p ℓ₂⁻ 2^71 ≤ K ℓ₃⁺ 2^71 + m 10^45`, where `ℓ⁻/10^45 < log < ℓ⁺/10^45`.
  Both are inequalities between integers. With `K < K₁` the strip holds finitely many points,
  listed by a generated lemma.
* `kill`: a listed point `(K₀, p₀)` is ruled out for every cycle with at most `n` runs by a
  number `s` with `n 10^45 < 2^s (p₀ ℓ₂⁻ - K₀ ℓ₃⁺)` and `s (65^n - 41^n) < 24 K₀ 41^(n-1)`.
  The first says `Λ > n / 2^s`, so Corollary 5 with `N = x` (the least member) gives `x < 2^s`;
  then Lemma 7 says `K₀ 41^(m-1) ≤ s E_m`, which the second contradicts. Monotonicity in `m`
  (`A_mono`) lets one check at `n` cover every `m ≤ n`.
-/

namespace Cycles

open Terras Real

/-- Corollary 5 in logarithms: if `N^m 2^p ≤ (N + 1)^m 3^K` then
`p log 2 - K log 3 ≤ m log (1 + 1/N) ≤ m / N`. -/
lemma lam_le {N m p K : ℕ} (hN : 0 < N) (h : N ^ m * 2 ^ p ≤ (N + 1) ^ m * 3 ^ K) :
    (p : ℝ) * log 2 - K * log 3 ≤ m / N := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hR : (N : ℝ) ^ m * 2 ^ p ≤ ((N : ℝ) + 1) ^ m * 3 ^ K := by exact_mod_cast h
  have hl := Real.log_le_log (by positivity) hR
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow, Real.log_pow, Real.log_pow] at hl
  have hq : log ((N : ℝ) + 1) - log N ≤ 1 / N := by
    rw [← Real.log_div (by positivity) hNr.ne']
    have h1 := Real.log_le_sub_one_of_pos (show (0 : ℝ) < ((N : ℝ) + 1) / N by positivity)
    have h2 : ((N : ℝ) + 1) / N - 1 = 1 / N := by field_simp; ring
    linarith
  have := mul_le_mul_of_nonneg_left hq (Nat.cast_nonneg (α := ℝ) m)
  rw [mul_one_div] at this
  linarith

/-- **The strip.** A cycle whose members are all at least `2^71`, with `3^K < 2^p`, satisfies two
integer inequalities built from `log_two_three_45`. -/
theorem strip_ineqs {m p K : ℕ} (hlt : 3 ^ K < 2 ^ p)
    (h5 : (2 ^ 71) ^ m * 2 ^ p ≤ (2 ^ 71 + 1) ^ m * 3 ^ K) :
    K * 1098612288668109691395245236922525704647490557 <
        p * 693147180559945309417232121458176568075500135 ∧
      p * 693147180559945309417232121458176568075500134 * 2 ^ 71 ≤
        K * 1098612288668109691395245236922525704647490558 * 2 ^ 71 + m * 10 ^ 45 := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  have hp0 : (0 : ℝ) ≤ p := Nat.cast_nonneg p
  have e2a := mul_le_mul_of_nonneg_left l2a.le hp0
  have e2b := mul_le_mul_of_nonneg_left l2b.le hp0
  have e3a := mul_le_mul_of_nonneg_left l3a.le hK0
  have e3b := mul_le_mul_of_nonneg_left l3b.le hK0
  constructor
  · have hlog : (K : ℝ) * log 3 < p * log 2 := by
      have := Real.log_lt_log (by positivity) (show ((3 : ℝ) ^ K) < 2 ^ p by exact_mod_cast hlt)
      rwa [Real.log_pow, Real.log_pow] at this
    have : (K : ℝ) * 1098612288668109691395245236922525704647490557 <
        p * 693147180559945309417232121458176568075500135 := by linarith
    exact_mod_cast this
  · have hlam := lam_le (N := 2 ^ 71) (by positivity) h5
    push_cast at hlam
    have : (p : ℝ) * 693147180559945309417232121458176568075500134 * 2 ^ 71 ≤
        K * 1098612288668109691395245236922525704647490558 * 2 ^ 71 + m * 10 ^ 45 := by
      linarith
    exact_mod_cast this

/-- **The strip**, for any floor `N` on the members and any decimal brackets
`a₂/D < log 2 < b₂/D`, `a₃/D < log 3 < b₃/D`: `K a₃ < p b₂` and `p a₂ N ≤ K b₃ N + m D`. -/
theorem strip_ineqs_gen {m p K N D a2 b2 a3 b3 : ℕ} (hN : 0 < N) (hD : 0 < D)
    (l2a : (a2 : ℝ) / D < log 2) (l2b : log 2 < (b2 : ℝ) / D)
    (l3a : (a3 : ℝ) / D < log 3) (l3b : log 3 < (b3 : ℝ) / D)
    (hlt : 3 ^ K < 2 ^ p) (h5 : N ^ m * 2 ^ p ≤ (N + 1) ^ m * 3 ^ K) :
    K * a3 < p * b2 ∧ p * a2 * N ≤ K * b3 * N + m * D := by
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rw [div_lt_iff₀ hDr] at l2a l3a
  rw [lt_div_iff₀ hDr] at l2b l3b
  have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  have hp0 : (0 : ℝ) ≤ p := Nat.cast_nonneg p
  constructor
  · have hlog : (K : ℝ) * log 3 < p * log 2 := by
      have := Real.log_lt_log (by positivity) (show ((3 : ℝ) ^ K) < 2 ^ p by exact_mod_cast hlt)
      rwa [Real.log_pow, Real.log_pow] at this
    have e1 : (K : ℝ) * a3 ≤ K * (log 3 * D) := mul_le_mul_of_nonneg_left l3a.le hK0
    have e2 : (p : ℝ) * (log 2 * D) ≤ p * b2 := mul_le_mul_of_nonneg_left l2b.le hp0
    have e3 : (K : ℝ) * log 3 * D < p * log 2 * D := mul_lt_mul_of_pos_right hlog hDr
    have : (K : ℝ) * a3 < p * b2 := by nlinarith
    exact_mod_cast this
  · have hlam := lam_le hN h5
    have e0 : ((p : ℝ) * log 2 - K * log 3) * N ≤ m := by
      have := mul_le_mul_of_nonneg_right hlam hNr.le
      rwa [div_mul_cancel₀ _ hNr.ne'] at this
    have e1 : (p : ℝ) * a2 ≤ p * (log 2 * D) := mul_le_mul_of_nonneg_left l2a.le hp0
    have e2 : (K : ℝ) * (log 3 * D) ≤ K * b3 := mul_le_mul_of_nonneg_left l3b.le hK0
    have e3 : ((p : ℝ) * log 2 - K * log 3) * N * D ≤ m * D := mul_le_mul_of_nonneg_right e0 hDr.le
    have e4 : (p : ℝ) * a2 * N ≤ p * (log 2 * D) * N := mul_le_mul_of_nonneg_right e1 hNr.le
    have e5 : (K : ℝ) * (log 3 * D) * N ≤ K * b3 * N := mul_le_mul_of_nonneg_right e2 hNr.le
    have : (p : ℝ) * a2 * N ≤ K * b3 * N + m * D := by nlinarith
    exact_mod_cast this

/-- `(65^m - 41^m) 41^(n-m) ≤ 65^n - 41^n` for `m ≤ n`: `D′` grows with `m`. -/
lemma A_mono {m n : ℕ} (h : m ≤ n) : (65 ^ m - 41 ^ m) * 41 ^ (n - m) ≤ 65 ^ n - 41 ^ n := by
  have h1 : 41 ^ (n - m) ≤ 65 ^ (n - m) := Nat.pow_le_pow_left (by norm_num) _
  have e1 : 41 ^ m * 41 ^ (n - m) = 41 ^ n := by rw [← pow_add, Nat.add_sub_cancel' h]
  have e2 : 65 ^ m * 65 ^ (n - m) = 65 ^ n := by rw [← pow_add, Nat.add_sub_cancel' h]
  rw [Nat.sub_mul, e1]
  apply Nat.sub_le_sub_right
  calc 65 ^ m * 41 ^ (n - m) ≤ 65 ^ m * 65 ^ (n - m) := Nat.mul_le_mul_left _ h1
    _ = 65 ^ n := e2

/-- **A kill.** No cycle with at most `n` runs has `K₀` odd members and length `p₀`, given a
certificate `s`. -/
theorem kill {x p n K0 p0 s : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) (hn : runs p x ≤ n) (hK : oddCount p x = K0) (hpp : p = p0)
    (c0 : K0 * 1098612288668109691395245236922525704647490558 <
      p0 * 693147180559945309417232121458176568075500134)
    (c1 : n * 10 ^ 45 < 2 ^ s * (p0 * 693147180559945309417232121458176568075500134 -
      K0 * 1098612288668109691395245236922525704647490558))
    (c2 : s * (65 ^ n - 41 ^ n) < 24 * K0 * 41 ^ (n - 1)) : False := by
  have hm1 := one_le_runs hx hp hper hmin
  have h5 := cor5 hx hper hmin
  have h7 := lemma7_65_41 hx hp hper hmin
  set m := runs p x
  have hlam := lam_le hx h5
  rw [hK, hpp] at hlam
  rw [hK] at h7
  obtain ⟨l2a, -, -, l3b⟩ := log_two_three_45
  -- the least member is below `2^s`
  have hxs : x < 2 ^ s := by
    have hxr : (0 : ℝ) < x := by exact_mod_cast hx
    set D := p0 * 693147180559945309417232121458176568075500134 -
      K0 * 1098612288668109691395245236922525704647490558 with hDdef
    have hD : (D : ℝ) = p0 * 693147180559945309417232121458176568075500134 -
        K0 * 1098612288668109691395245236922525704647490558 := by
      rw [hDdef, Nat.cast_sub c0.le]
      push_cast
      ring
    have hDpos : (0 : ℝ) < D := by
      have : 0 < D := Nat.sub_pos_of_lt c0
      exact_mod_cast this
    have hlo : (D : ℝ) / 10 ^ 45 ≤ p0 * log 2 - K0 * log 3 := by
      rw [hD]
      have := mul_le_mul_of_nonneg_left l2a.le (Nat.cast_nonneg (α := ℝ) p0)
      have := mul_le_mul_of_nonneg_left l3b.le (Nat.cast_nonneg (α := ℝ) K0)
      linarith
    have h1 : (x : ℝ) * ((D : ℝ) / 10 ^ 45) ≤ m := by
      have := mul_le_mul_of_nonneg_left (hlo.trans hlam) hxr.le
      rwa [mul_div_cancel₀ _ hxr.ne'] at this
    have hc1 : (n : ℝ) * 10 ^ 45 < 2 ^ s * D := by exact_mod_cast c1
    have hmn : (m : ℝ) ≤ n := by exact_mod_cast hn
    have h2 : (x : ℝ) * D < 2 ^ s * D := by
      have : (x : ℝ) * D = (x * ((D : ℝ) / 10 ^ 45)) * 10 ^ 45 := by field_simp
      rw [this]
      nlinarith
    have : (x : ℝ) < 2 ^ s := lt_of_mul_lt_mul_right h2 hDpos.le
    exact_mod_cast this
  -- Lemma 7: `K₀ 41^(m-1) ≤ s E_m`
  have hE : K0 * 41 ^ (m - 1) ≤ s * E 65 41 m := by
    have : 2 ^ (K0 * 41 ^ (m - 1)) ≤ 2 ^ (s * E 65 41 m) := by
      calc 2 ^ (K0 * 41 ^ (m - 1)) ≤ (x + 1) ^ E 65 41 m := h7
        _ ≤ (2 ^ s) ^ E 65 41 m := Nat.pow_le_pow_left hxs _
        _ = 2 ^ (s * E 65 41 m) := by rw [← pow_mul]
    exact (Nat.pow_le_pow_iff_right (by norm_num)).mp this
  have hA := A_mono hn
  have hE24 := E_65_41 m
  have h41 : 41 ^ (m - 1) * 41 ^ (n - m) = 41 ^ (n - 1) := by
    rw [← pow_add]
    congr 1
    omega
  have : 24 * K0 * 41 ^ (n - 1) ≤ s * (65 ^ n - 41 ^ n) := by
    calc 24 * K0 * 41 ^ (n - 1) = 24 * (K0 * 41 ^ (m - 1)) * 41 ^ (n - m) := by
          rw [← h41]; ring
      _ ≤ 24 * (s * E 65 41 m) * 41 ^ (n - m) := by gcongr
      _ = s * ((E 65 41 m * 24) * 41 ^ (n - m)) := by ring
      _ = s * ((65 ^ m - 41 ^ m) * 41 ^ (n - m)) := by rw [hE24]
      _ ≤ s * (65 ^ n - 41 ^ n) := Nat.mul_le_mul_left _ hA
  exact absurd this (not_le.mpr c2)

end Cycles
