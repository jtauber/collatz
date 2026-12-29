import Adaptive
import Charge

/-!
Arbitrary initial run bounds, combined with the alternating-reserve charge.
An envelope can start with one or several triples and then rejoin a pair table.
-/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 40000000
set_option maxRecDepth 10000

theorem sharp_gap {y p N n d U K : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y) (hU : 0 < U)
    (hm : 0 < runs p y) (hn : runs p y ≤ n) (hK : K ≤ oddCount p y)
    (cap : ∀ a j : ℕ, 0 < j → j ≤ d → start y a < U →
      n * (∑ i ∈ range j, klen y (a+i)) < j*K) :
    (p : ℝ)*log 2 - (oddCount p y : ℝ)*log 3 ≤
      (d : ℝ)/U + (arcCharge (n-d) : ℝ)/(324*N) := by
  have hN0 : 0 < N := by omega
  let m := runs p y
  let w := min m d
  change m ≤ n at hn
  have hw : w ≤ m := min_le_left _ _
  have hd : w ≤ d := min_le_right _ _
  have sp := start_period hy hp hc he
  let k := fun i => (klen y i : ℝ)
  have kp : ∀ i, k (i+m) = k i := fun i => by simp only [k, klen, m, sp]
  obtain ⟨t, ht, av⟩ := suffix_average hm kp
  change m ≤ t at ht
  let a := t-w
  have high (i : ℕ) (hi : i < w) : U ≤ start y (a+i) := by
    by_contra! h
    have hh := cap (a+i) (w-i) (by omega) (by omega) h
    have hv := av (w-i) (by omega)
    rw [show t-(w-i) = a+i by unfold a; omega] at hv
    simp only [k, ← Nat.cast_sum, sum_klen hy hp hc he] at hv
    have hv' : (w-i) * oddCount p y ≤ m * ∑ l ∈ range (w-i), klen y (a+i+l) := by
      exact_mod_cast hv
    exact (not_lt_of_ge ((Nat.mul_le_mul_left _ hK).trans
      (hv'.trans (Nat.mul_le_mul_right _ hn)))) hh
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
#print axioms sharp_gap

theorem sharp_compare {N U d Q G : ℕ} (hN : 0 < N) (hU : 0 < U)
    (hc : (d*(324*N)+U*Q)*10^55 < G*(U*(324*N))) :
    (d:ℝ)/U + (Q:ℝ)/(324*N) < (G:ℝ)/10^55 := by
  rw [div_add_div _ _ (by positivity) (by positivity),
    div_lt_div_iff₀ (by positivity) (by positivity)]
  exact_mod_cast hc


def Envelope (y B : ℕ) (f : ℕ → ℕ) : Prop :=
  ∀ a j : ℕ, start y a < 2^B → ∑ i ∈ range j, klen y (a+i) ≤ f j

theorem pair_tail {y N h : ℕ} {hs : List (ℕ × ℕ)} (hy : y%2=1)
    (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) (ht : tableOK h hs = true) :
    Envelope y (h/306) (fun j => arcBound j h hs) :=
  fun a j hs0 => arc_le hy hN hu j a h hs ht (height_of_lt hs0)

theorem prepend_to_height {y N B P C : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y)
    (h3 : ∀ {j}, start y j < 2^B → klen y j + klen y (j+1) + klen y (j+2) ≤ P)
    (hstep : 306*B+179*P ≤ C+915) (ht : ∀ a j, Height (start y a) C → ∑ i ∈ range j, klen y (a+i) ≤ f j) :
    Envelope y B (fun j => P+f (j-3)) := by
  intro a j hs
  have hk := h3 hs
  have sum3 : ∑ i ∈ range 3, klen y (a+i) ≤ P := by
    rw [sum_range_succ,sum_range_succ,sum_range_one,Nat.add_zero]
    exact hk
  by_cases hj : j ≤ 3
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (sum3.trans (Nat.le_add_right _ _))
  have hs0 : Height (start y a) (306*B) :=
    height_of_lt (by simpa using hs)
  have hn : (↑(306*B:ℕ):ℝ)+179*(klen y a+(klen y (a+1):ℝ)+klen y (a+2)) ≤
      (↑(C:ℕ):ℝ)+915 := by
    exact_mod_cast (show 306*B+179*(klen y a+klen y (a+1)+klen y (a+2)) ≤ C+915 by omega)
  have next : Height (start y (a+3)) (C) := by
    unfold Height at *
    linarith only [hs0, growth hy hN hu a, growth hy hN hu (a+1), growth hy hN hu (a+2),
      mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  have tail := ht (a+3) (j-3) next
  have e := sum_range_add (fun i => klen y (a+i)) 3 (j-3)
  rw [Nat.add_sub_of_le (by omega)] at e
  simp only [← Nat.add_assoc] at e
  rw [e]
  exact Nat.add_le_add sum3 tail

theorem prepend {y N B P C : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y)
    (h3 : ∀ {j}, start y j < 2^B → klen y j + klen y (j+1) + klen y (j+2) ≤ P)
    (hstep : 306*B+179*P ≤ 306*C+915) (ht : Envelope y C f) :
    Envelope y B (fun j => P+f (j-3)) := by
  exact prepend_to_height (C:=306*C) hy hN hu h3 hstep
    (fun a j hs => ht a j (height_pow hs le_rfl))

def testCap (n d K : ℕ) (f : ℕ → ℕ) : Bool :=
  (List.range d).all fun i => decide (n*f (i+1) < (i+1)*K)

theorem cap {y B n d K : ℕ} {f : ℕ → ℕ}
    (ht : Envelope y B f) (hc : testCap n d K f = true)
    (a j : ℕ) (hj : 0 < j) (hd : j ≤ d) (hs : start y a < 2^B) :
    n * (∑ i ∈ range j, klen y (a+i)) < j*K := by
  simp only [testCap, List.all_eq_true, List.mem_range, decide_eq_true_eq] at hc
  specialize hc (j-1) (by omega)
  rw [Nat.sub_add_cancel hj] at hc
  exact lt_of_le_of_lt (Nat.mul_le_mul_left n (ht a j hs)) hc
/-- One step replaces the known lower bound K by B+D. -/
theorem sharpen {y p N n K b : ℕ} {f : ℕ → ℕ}
    (hy : y % 2 = 1) (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) (hn : runs p y ≤ n)
    (hK : K ≤ oddCount p y) (ht : Envelope y b f) (d A B C D : ℕ)
    (hcap : testCap n d K f = true)
    (hcert : A*D = B*C+1 ∧ C*(low2+1) < D*low3 ∧ 0 < A ∧ B*(low3+1) < A*low2 ∧
      (d*(324*N)+2^b*arcCharge (n-d))*10^55 <
        (A*low2-B*(low3+1))*(2^b*(324*N))) :
    B+D ≤ oddCount p y := by
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega, pos_zero] at e
    omega
  have hK0 := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hK0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨h2,h2',h3,h3'⟩ := log_brackets
  obtain ⟨hdet,hl,hA,hAB,htest⟩ := hcert
  have hn0 : 0 < N := by omega
  have hU := Nat.two_pow_pos b
  refine determinant_step hdet hK0 (compare_lower h2' h3 hl) (sub_pos.mpr hg) ?_
  have hgap := sharp_gap hy hp hc he (by omega : 16 ≤ N) hu hU hm hn hK (cap ht hcap)
  exact lt_trans (hgap.trans_lt (sharp_compare hn0 hU htest)) (lam_lower h2 h3' hA hAB)

#print axioms prepend
#print axioms sharpen
end Suffix
