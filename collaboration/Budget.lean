import Cycles.Quads

/-!
# An arbitrary full-cycle budget

A n h bounds the odd count in n runs after a start strictly below 2^h.
The cycle may have fewer than n runs. No monotonicity of A is needed.
-/
namespace CycleBudget
open Cycles Terras Real Finset

def Valid (y n h : ℕ) (A : ℕ → ℕ → ℕ) : Prop :=
  ∀ a, start y a < 2^h → (∑ i ∈ range n, klen y (a+i)) ≤ A n h

theorem cycle_le {y p n : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ n) (a : ℕ) :
    oddCount p y ≤ ∑ i ∈ range n, klen y (a+i) := by
  have sp := start_period hy hp hc he
  have per : ∀ i, (klen y (i+runs p y):ℝ) = klen y i := by
    intro i
    simp only [klen,sp]
  have hs := sum_shift_period (x:=fun j => (klen y j:ℝ)) (m:=runs p y) per a
  simp only [← Nat.cast_sum, sum_klen hy hp hc he] at hs
  have e : ∑ i ∈ range (runs p y), klen y (a+i) = oddCount p y := by exact_mod_cast hs
  rw [← e]
  exact sum_le_sum_of_subset_of_nonneg (range_mono hn) (fun _ _ _ => Nat.zero_le _)

theorem oddCount_lt_of_budget {y p n top : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ n)
    (A : ℕ → ℕ → ℕ) (h : ℕ) (ha : Valid y n h A)
    (hs : ∃ a, start y a < 2^h) (hcut : A n h < top) : oddCount p y < top := by
  obtain ⟨a,hs⟩ := hs
  exact lt_of_le_of_lt ((cycle_le hy hp hc he hn a).trans (ha a hs)) hcut

/-- One step down a staircase. The start bound need only hold in [lo,hi). -/
theorem descend {y p n lo hi : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ n)
    (A : ℕ → ℕ → ℕ) (h : ℕ) (ha : Valid y n h A) (hcut : A n h < lo)
    (hhi : oddCount p y < hi)
    (hs : lo ≤ oddCount p y → oddCount p y < hi → ∃ a, start y a < 2^h) :
    oddCount p y < lo := by
  by_contra! hge
  exact (not_lt_of_ge hge)
    (oddCount_lt_of_budget hy hp hc he hn A h ha (hs hge hhi) hcut)

/-- Forward form. A single inequality at n suffices, without prefix checks. -/
theorem gap_of_budget {y p n K : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ n)
    (A : ℕ → ℕ → ℕ) (h : ℕ) (ha : Valid y n h A)
    (hcut : A n h < K) (hk : K ≤ oddCount p y) :
    (p:ℝ)*log 2 - (oddCount p y:ℝ)*log 3 ≤ (n:ℝ)/2^h := by
  have high (i : ℕ) : 2^h ≤ start y i := by
    by_contra! hs
    exact (not_lt_of_ge hk)
      (oddCount_lt_of_budget hy hp hc he hn A h ha ⟨i,hs⟩ hcut)
  apply (lam_le_sum_g hy hp hc he).trans
  calc
    _ ≤ ∑ _i ∈ range (runs p y), 1/(2:ℝ)^h :=
      sum_le_sum fun i _ => (gterm_le_inv hy _).trans
        (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast high i))
    _ = (runs p y:ℝ)/2^h := by
      rw [sum_const,card_range,nsmul_eq_mul,← div_eq_mul_one_div]
    _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hn) (by positivity)

#print axioms oddCount_lt_of_budget
#print axioms descend
#print axioms gap_of_budget
end CycleBudget
