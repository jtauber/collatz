import Incoming
import LandingProfile

/-! A cut may be shifted by *any* number q of complete runs. This lets
a bound for a q-run landing replace the end of a much costlier forward
estimate, with no change to the charge calculation. -/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 10000000

theorem shifted_gap {q C y p N n d B : ℕ} {f : ℕ → ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y)
    (hn : runs p y ≤ n) (hdn : 2*n ≤ 3*d)
    (back : ∀ a : ℕ, start y (a+q) < 2^B →
      ∑ i ∈ range q, klen y (a+i) ≤ C)
     (env : Envelope y B f)
    (hK : C + f (d-q) + (C + f (n/2-q)) < oddCount p y) :
    (p : ℝ)*log 2 - (oddCount p y : ℝ)*log 3 ≤
      (d : ℝ)/↑(2^B:ℕ) + (arcCharge (n-d) : ℝ)/(324*N) := by
  have hN0 : 0 < N := by omega
  let U := 2^B
  have hU : 0 < U := Nat.two_pow_pos B
  let m := runs p y
  let w := min m d
  change m ≤ n at hn
  have hw : w ≤ m := min_le_left _ _
  have hd : w ≤ d := min_le_right _ _
  have sp := start_period hy hp hc he
  have kp : ∀ i, klen y (i+m) = klen y i := fun i => by simp only [klen, m, sp]
  rw [← sum_klen hy hp hc he] at hK
  have shifted (a j : ℕ) (hs : start y (a+q) < U) :
      ∑ i ∈ range j, klen y (a+i) ≤ C + f (j-q) := by
    have inc := back a hs
    by_cases hj : j ≤ q
    · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
        (inc.trans (Nat.le_add_right _ _))
    have tail := env (a+q) (j-q) hs
    have split := sum_range_add (fun i => klen y (a+i)) q (j-q)
    rw [Nat.add_sub_of_le (by omega : q ≤ j)] at split
    simp only [← Nat.add_assoc] at split
    rw [split]
    exact Nat.add_le_add inc tail
  obtain ⟨b,hb'⟩ := high_arc (s:=fun a => start y (a+q)) (f:=fun j => C+f (j-q))
    hn hdn kp shifted hK
  let a := b+q
  have high (i : ℕ) (hi : i < w) : U ≤ start y (a+i) := by
    rw [show a+i=b+i+q by unfold a; omega]
    exact hb' i hi
  have gp : ∀ j, gterm y (j+m) = gterm y j := fun j => by
    simp only [gterm, klen, m, sp]
  have hwg : ∑ i ∈ range w, gterm y (a+i) ≤ (d : ℝ)/U := by
    calc
      _ ≤ ∑ _i ∈ range w, 1/(U : ℝ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast high i (mem_range.mp hi)))
      _ = (w : ℝ)/U := by rw [sum_const, card_range, nsmul_eq_mul, ← div_eq_mul_one_div]
      _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hd) (by positivity)
  have hout := arcCharge_le hy hN hu (a+w) (m-w)
  have hq := arcCharge_mono (show m-w ≤ n-d by unfold w; omega)
  apply (lam_le_sum_g hy hp hc he).trans
  change ∑ i ∈ range m, gterm y i ≤ _
  rw [← sum_shift_period gp a]
  have hs := sum_range_add (fun j => gterm y (a+j)) w (m-w)
  rw [Nat.add_sub_of_le hw] at hs
  rw [hs]
  simp only [← Nat.add_assoc]
  exact add_le_add hwg (hout.trans (div_le_div_of_nonneg_right
    (by exact_mod_cast hq) (by positivity)))
#print axioms shifted_gap

end Suffix
