import Cycles.Runs
import Cycles.Bound

/-!
# The bound on K for a cycle with m runs

Stage B of `MCYCLES_PLAN.md`. `MeasureHyp` is mmusson/collatz's `gap_all59`
(`papers-lean/irrationality-measure-log2-3/CycleLenPoly59.lean`), word for word: a lower bound
`2^L - 3^k ≥ 2^L / (2^172 k^58)`. Here it is a hypothesis; stage E discharges it.

Let `x` be the least member of a nontrivial cycle of length `p`, with `K` odd members and `m`
runs.

* `least_lt`: if `2 m ≤ x`, then `x < 2^173 m K^58`. Corollary 5 with `N = x` says that
  `2^p / 3^K ≤ (1 + 1/x)^m`, so `2^p - 3^K` is small, and the measure says it is not too small.
  `(1 + 1/x)^m ≤ 1 + 2m/x` comes from `bern`: `(x + 1)^m (x - m) ≤ x^(m+1)`.
* `oddCount_lt`: Lemma 7 with `ρ = 65/41` gives `2^(K 41^(m-1)) ≤ (x + 1)^(E_m)`, and with
  `x + 1 ≤ 2^173 m K^58 < 2^(173 + a + 58 b)` (`m ≤ 2^a`, `K < 2^b`) that fails once
  `24 E_m (173 + a + 58 b) ≤ 24 K 41^(m-1)`, where `24 E_m = 65^m - 41^m` (`E_65_41`).
  A certificate at one `K₁`, with 58 bits to spare, covers every `K ≥ K₁` (`doubling`):
  if it holds at `K` with `b`, it holds at `2K` and `2K + 1` with `b + 1`.
-/

namespace Cycles

open Terras

/-- mmusson/collatz's `gap_all59`: for `0 < k` and `3^k < 2^L`,
`2^L ≤ 2^172 k^58 (2^L - 3^k)`. -/
def MeasureHyp : Prop :=
  ∀ k L : ℕ, 0 < k → 3 ^ k < 2 ^ L → 2 ^ L ≤ 2 ^ 172 * k ^ 58 * (2 ^ L - 3 ^ k)

lemma one_le_oddCount {x p : ℕ} (hp : 0 < p) (hx : x % 2 = 1) : 1 ≤ oddCount p x := by
  have h := oddCount_add x 1 (p - 1)
  rw [show 1 + (p - 1) = p by omega] at h
  have h1 := oddCount_succ 0 x
  simp only [zero_add, oddCount_zero, Function.iterate_zero, id] at h1
  omega

/-- A cycle with an odd member has `3^K < 2^p`: `2^p x = 3^K x + g` with `g ≥ K ≥ 1`. -/
lemma three_pow_lt {x p : ℕ} (hper : T^[p] x = x) (hK : 1 ≤ oddCount p x) :
    3 ^ oddCount p x < 2 ^ p := by
  have ha : 2 ^ p * x = 3 ^ oddCount p x * x + gOf p x := by
    have := affine x p
    rwa [hper] at this
  have hg := oddCount_le_gOf p x
  have : 3 ^ oddCount p x * x < 2 ^ p * x := by omega
  exact Nat.lt_of_mul_lt_mul_right this

/-- `(x + 1)^m (x - m) ≤ x^(m+1)`, without subtraction. -/
lemma bern (x : ℕ) : ∀ m, (x + 1) ^ m * x ≤ x ^ (m + 1) + m * (x + 1) ^ m
  | 0 => by simp
  | m + 1 => by
    have ih := bern x m
    have hle : x ^ (m + 1) ≤ (x + 1) ^ (m + 1) := Nat.pow_le_pow_left (by omega) _
    calc (x + 1) ^ (m + 1) * x = (x + 1) * ((x + 1) ^ m * x) := by ring
      _ ≤ (x + 1) * (x ^ (m + 1) + m * (x + 1) ^ m) := Nat.mul_le_mul_left _ ih
      _ = x ^ (m + 2) + x ^ (m + 1) + m * (x + 1) ^ (m + 1) := by ring
      _ ≤ x ^ (m + 2) + (x + 1) ^ (m + 1) + m * (x + 1) ^ (m + 1) := by omega
      _ = x ^ (m + 1 + 1) + (m + 1) * (x + 1) ^ (m + 1) := by ring

/-- **The least member is small.** With the measure, the least member `x` of a cycle with `m`
runs and `K` odd members has `x < 2^173 m K^58`, provided `2 m ≤ x`. -/
theorem least_lt (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) (h2m : 2 * runs p x ≤ x) :
    x < 2 ^ 173 * runs p x * oddCount p x ^ 58 := by
  have hK := one_le_oddCount hp (least_odd hx hmin)
  have hm1 := one_le_runs hx hp hper hmin
  have hlt := three_pow_lt hper hK
  have h5 := cor5 hx hper hmin
  have hmeas := hM _ _ (by omega) hlt
  have hb := bern x (runs p x)
  set m := runs p x
  set K := oddCount p x
  obtain ⟨D, hD⟩ : ∃ D, 2 ^ p = 3 ^ K + D := ⟨2 ^ p - 3 ^ K, by omega⟩
  rw [hD, Nat.add_sub_cancel_left] at hmeas
  rw [hD] at h5
  have hD1 : 1 ≤ D := by omega
  have hxm : x ^ m ≤ (x + 1) ^ m := Nat.pow_le_pow_left (by omega) m
  obtain ⟨W, hW⟩ : ∃ W, (x + 1) ^ m = x ^ m + W := ⟨(x + 1) ^ m - x ^ m, by omega⟩
  rw [hW] at h5 hb
  rw [pow_succ] at hb
  have hXm : 0 < x ^ m := pow_pos hx m
  set C := 2 ^ 172 * K ^ 58
  set Xm := x ^ m
  set P3 := 3 ^ K
  have h1 : Xm * D ≤ W * P3 := by nlinarith
  have h4 : W * x ≤ m * (Xm + W) := by nlinarith
  have hCm : 0 < C * m * (Xm + W) :=
    Nat.mul_pos (Nat.mul_pos (by positivity) hm1) (by omega)
  have key : x * Xm * (P3 + D) < C * m * (Xm + W) * (P3 + D) := by
    calc x * Xm * (P3 + D) ≤ x * Xm * (C * D) := Nat.mul_le_mul_left _ hmeas
      _ = C * x * (Xm * D) := by ring
      _ ≤ C * x * (W * P3) := Nat.mul_le_mul_left _ h1
      _ = C * P3 * (W * x) := by ring
      _ ≤ C * P3 * (m * (Xm + W)) := Nat.mul_le_mul_left _ h4
      _ = C * m * (Xm + W) * P3 := by ring
      _ < C * m * (Xm + W) * (P3 + D) := Nat.mul_lt_mul_of_pos_left (by omega) hCm
  have key2 : x * Xm < C * m * (Xm + W) := Nat.lt_of_mul_lt_mul_right key
  -- `2 m ≤ x` gives `W ≤ Xm`, i.e. `(x + 1)^m ≤ 2 x^m`
  have h6 : W ≤ Xm := by
    have h2 : m * (2 * W) ≤ m * (Xm + W) := by
      calc m * (2 * W) = W * (2 * m) := by ring
        _ ≤ W * x := Nat.mul_le_mul_left _ h2m
        _ ≤ m * (Xm + W) := h4
    have := Nat.le_of_mul_le_mul_left h2 hm1
    omega
  have key3 : x * Xm < (2 ^ 173 * m * K ^ 58) * Xm := by
    calc x * Xm < C * m * (Xm + W) := key2
      _ ≤ C * m * (2 * Xm) := Nat.mul_le_mul_left _ (by omega)
      _ = (2 ^ 173 * m * K ^ 58) * Xm := by ring
  exact Nat.lt_of_mul_lt_mul_right key3

/-! ### The bound on K -/

lemma E_mul (P Q m : ℕ) : (E P Q m : ℤ) * (P - Q) = (P : ℤ) ^ m - (Q : ℤ) ^ m := by
  unfold E
  push_cast
  exact geom_sum₂_mul (P : ℤ) Q m

/-- `24 E_m = 65^m - 41^m`. -/
lemma E_65_41 (m : ℕ) : E 65 41 m * 24 = 65 ^ m - 41 ^ m := by
  have h := E_mul 65 41 m
  have hle : 41 ^ m ≤ 65 ^ m := Nat.pow_le_pow_left (by norm_num) m
  zify [hle]
  push_cast at h
  linear_combination h

/-- **Doubling.** If `A (c + 58 + 58 b) ≤ 24 K₁ Q` and `K₁ < 2^b`, then every `K ≥ K₁` has some
`b'` with `K < 2^b'` and `A (c + 58 b') ≤ 24 K Q`. -/
theorem doubling {A Q c b K1 : ℕ} (hc58 : 58 ≤ c) (hK1 : 0 < K1) (hb : K1 < 2 ^ b)
    (hcert : A * (c + 58 + 58 * b) ≤ 24 * K1 * Q) :
    ∀ K, K1 ≤ K → ∃ b', K < 2 ^ b' ∧ A * (c + 58 * b') ≤ 24 * K * Q := by
  intro K
  induction K using Nat.strong_induction_on with
  | _ K ih =>
  intro hK
  by_cases h2 : K < 2 * K1
  · refine ⟨b + 1, by rw [pow_succ]; omega, ?_⟩
    calc A * (c + 58 * (b + 1)) = A * (c + 58 + 58 * b) := by ring
      _ ≤ 24 * K1 * Q := hcert
      _ ≤ 24 * K * Q := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hK)
  · obtain ⟨b0, hb0, hc0⟩ := ih (K / 2) (by omega) (by omega)
    refine ⟨b0 + 1, by rw [pow_succ]; omega, ?_⟩
    have h58 : A * 58 ≤ A * (c + 58 * b0) := Nat.mul_le_mul_left _ (by omega)
    have hK2 : 2 * (K / 2) ≤ K := Nat.mul_div_le K 2
    calc A * (c + 58 * (b0 + 1)) = A * (c + 58 * b0) + A * 58 := by ring
      _ ≤ 24 * (K / 2) * Q + 24 * (K / 2) * Q := by omega
      _ = 24 * (2 * (K / 2)) * Q := by ring
      _ ≤ 24 * K * Q := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hK2)

/-- **The bound on K.** With the measure, let `x` be the least member of a cycle with `m` runs,
`2 m ≤ x` and `m ≤ 2^a`. If `0 < K₁ < 2^b` and
`(65^m - 41^m)(231 + a + 58 b) ≤ 24 K₁ 41^(m-1)`, the cycle has fewer than `K₁` odd members. -/
theorem oddCount_lt (hM : MeasureHyp) {x p m a b K1 : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hper : T^[p] x = x) (hmin : ∀ i, x ≤ T^[i] x) (hm : runs p x = m) (h2m : 2 * m ≤ x)
    (ha : m ≤ 2 ^ a) (hb : K1 < 2 ^ b)
    (hcert : (65 ^ m - 41 ^ m) * (231 + a + 58 * b) ≤ 24 * K1 * 41 ^ (m - 1)) :
    oddCount p x < K1 := by
  have hm1 : 1 ≤ m := hm ▸ one_le_runs hx hp hper hmin
  have h4165 : 41 ^ m < 65 ^ m := Nat.pow_lt_pow_left (by norm_num) (by omega)
  have hK1 : 0 < K1 := by
    rcases Nat.eq_zero_or_pos K1 with h0 | h0
    · have hpos : 0 < (65 ^ m - 41 ^ m) * (231 + a + 58 * b) := Nat.mul_pos (by omega) (by omega)
      have hz : 24 * K1 * 41 ^ (m - 1) = 0 := by rw [h0]; ring
      omega
    · exact h0
  by_contra hge
  push Not at hge
  obtain ⟨b', hb', hc'⟩ := doubling (A := 65 ^ m - 41 ^ m) (Q := 41 ^ (m - 1)) (c := 173 + a)
    (by omega) hK1 hb (by rw [show 173 + a + 58 = 231 + a by omega]; exact hcert) _ hge
  have hx' := least_lt hM hx hp hper hmin (hm ▸ h2m)
  have h7 := lemma7_65_41 hx hp hper hmin
  rw [hm] at hx' h7
  set K := oddCount p x
  have hE := E_65_41 m
  have hE1 : 1 ≤ E 65 41 m := by omega
  have hX : x + 1 < 2 ^ (173 + a + 58 * b') := by
    have hK58 : K ^ 58 < (2 ^ b') ^ 58 := Nat.pow_lt_pow_left hb' (by norm_num)
    calc x + 1 ≤ 2 ^ 173 * m * K ^ 58 := hx'
      _ ≤ 2 ^ 173 * 2 ^ a * K ^ 58 := by gcongr
      _ < 2 ^ 173 * 2 ^ a * (2 ^ b') ^ 58 := Nat.mul_lt_mul_of_pos_left hK58 (by positivity)
      _ = 2 ^ (173 + a + 58 * b') := by rw [← pow_mul, ← pow_add, ← pow_add, mul_comm b' 58]
  have hlt : 2 ^ (K * 41 ^ (m - 1)) < 2 ^ ((173 + a + 58 * b') * E 65 41 m) := by
    calc 2 ^ (K * 41 ^ (m - 1)) ≤ (x + 1) ^ E 65 41 m := h7
      _ < (2 ^ (173 + a + 58 * b')) ^ E 65 41 m := Nat.pow_lt_pow_left hX (by omega)
      _ = 2 ^ ((173 + a + 58 * b') * E 65 41 m) := by rw [← pow_mul]
  have hexp : (173 + a + 58 * b') * E 65 41 m ≤ K * 41 ^ (m - 1) := by
    rw [← hE] at hc'
    have h24 : 24 * ((173 + a + 58 * b') * E 65 41 m) ≤ 24 * (K * 41 ^ (m - 1)) := by
      calc 24 * ((173 + a + 58 * b') * E 65 41 m)
          = E 65 41 m * 24 * (173 + a + 58 * b') := by ring
        _ ≤ 24 * K * 41 ^ (m - 1) := hc'
        _ = 24 * (K * 41 ^ (m - 1)) := by ring
    omega
  exact absurd (Nat.pow_le_pow_right (by norm_num) hexp) (not_le.mpr hlt)

/-- The bound at `m = 82`, as a check: fewer than `183,897,420,366,515,572,281 ≈ 1.84·10²⁰` odd
members, the least `K₁` that passes the certificate (`python3 -m cycles.lean_mcycle_sizes`). -/
example (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) (hm : runs p x = 82) (h2m : 164 ≤ x) :
    oddCount p x < 183897420366515572281 :=
  oddCount_lt hM hx hp hper hmin hm h2m (a := 7) (b := 68) (by norm_num) (by norm_num)
    (by decide)

end Cycles
