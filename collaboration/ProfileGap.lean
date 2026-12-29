import Envelopes

/-! Any nonnegative integer charge schedule can be used at one common
endpoint. Different suffix lengths may invoke different cap theorems. -/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 6000000

theorem profile_gap {y p n K D : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hm : 0 < runs p y) (hn : runs p y ≤ n) (hK : K ≤ oddCount p y)
    (hD : 0 < D) (price : ℕ → ℕ)
    (test : ∀ a j : ℕ, 0 < j → j ≤ n → price j * start y a < D →
      n * (∑ i ∈ range j, klen y (a+i)) < j*K) :
    (p:ℝ)*log 2 - (oddCount p y:ℝ)*log 3 ≤
      (↑(∑ i ∈ range n, price (i+1) : ℕ):ℝ)/D := by
  let m := runs p y
  have sp := start_period hy hp hc he
  let k := fun i => (klen y i : ℝ)
  have kp : ∀ j, k (j+m) = k j := fun j => by simp only [k,klen,m,sp]
  obtain ⟨t,ht,av⟩ := suffix_average hm kp
  have high (j : ℕ) (hj : 0 < j) (hle : j ≤ m) : D ≤ price j * start y (t-j) := by
    by_contra! h
    have hh := test _ _ hj (hle.trans hn) h
    have hv := av j hle
    simp only [k, ← Nat.cast_sum, sum_klen hy hp hc he] at hv
    have hw : j * oddCount p y ≤ m * ∑ i ∈ range j, klen y (t-j+i) := by
      exact_mod_cast hv
    exact (not_lt_of_ge ((Nat.mul_le_mul_left _ hK).trans
      (hw.trans (Nat.mul_le_mul_right _ hn)))) hh
  have gp : ∀ j, gterm y (j+m) = gterm y j := fun j => by simp only [gterm,klen,m,sp]
  apply (lam_le_sum_g hy hp hc he).trans
  change ∑ i ∈ range m, gterm y i ≤ _
  rw [← sum_shift_period gp (t-m), ← sum_range_reflect]
  have hsum : ∑ i ∈ range m, price (i+1) ≤ ∑ i ∈ range n, price (i+1) :=
    sum_le_sum_of_subset_of_nonneg (range_mono hn) (by intros; omega)
  refine le_trans ?_ (div_le_div_of_nonneg_right (Nat.cast_le.mpr hsum) (by positivity))
  rw [Nat.cast_sum,sum_div]
  refine sum_le_sum fun i hi => ?_
  have hi := mem_range.mp hi
  have pv := high (i+1) (by omega) (by omega)
  rw [show t-m+(m-1-i) = t-(i+1) by omega]
  have hs : 0 < start y (t-(i+1)) := by have := start_odd hy (t-(i+1)); omega
  apply (gterm_le_inv hy _).trans
  rw [div_le_div_iff₀ (by positivity) (by positivity),one_mul]
  exact_mod_cast pv

#print axioms profile_gap
end Suffix
