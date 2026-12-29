import Envelopes

/-!
Two cuts instead of the average-suffix argument.

If every d consecutive starts contain a low one and 3d ≥ 2m, two low
starts suffice to split m cyclic positions into arcs of length at most d.
Only one arc can be longer than half a period. No monotonicity of the
envelope is required, since a shorter arc can be padded with extra terms.
-/
namespace Suffix
open Cycles Terras Finset Real

theorem two_cuts {m d : ℕ} (hm : d < m) (hd : 2*m ≤ 3*d)
    (low : ℕ → Prop) (dense : ∀ a : ℕ, ∃ i < d, low (a+i)) :
    ∃ a j : ℕ, low a ∧ low (a+j) ∧ m-d ≤ j ∧ j ≤ d := by
  classical
  obtain ⟨a, _, ha⟩ := dense 0
  rw [zero_add] at ha
  let L := m-d
  have some : ∃ h, L ≤ h ∧ low (a+h) := by
    obtain ⟨i,_,hi⟩ := dense (a+L)
    rw [add_assoc] at hi
    exact ⟨L+i,by omega,hi⟩
  let h := Nat.find some
  have hh : L ≤ h ∧ low (a+h) := Nat.find_spec some
  by_cases small : h ≤ d
  · exact ⟨a,h,ha,hh.2,hh.1,small⟩
  obtain ⟨i,hi,hl⟩ := dense (a+(h-d))
  rw [add_assoc] at hl
  let b := h-d+i
  have hb : b < h := by unfold b; omega
  have hb' : b < L := by
    by_contra! hle
    exact (not_le_of_gt hb) (Nat.find_min' some ⟨hle,hl⟩)
  refine ⟨a+b,h-b,hl,?_,by unfold b L at *; omega,by unfold b; omega⟩
  rw [add_assoc,Nat.add_sub_of_le hb.le]
  exact hh.2

theorem high_arc {m n d U : ℕ} {s k f : ℕ → ℕ} (hn : m ≤ n) (hd : 2*n ≤ 3*d)
    (per : ∀ i, k (i+m) = k i)
    (bound : ∀ a j, s a < U → ∑ i ∈ range j, k (a+i) ≤ f j)
    (big : f d + f (n/2) < ∑ i ∈ range m, k i) :
    ∃ a : ℕ, ∀ i < min m d, U ≤ s (a+i) := by
  by_contra! dense
  have pad (a j t : ℕ) (ha : s a < U) (hj : j ≤ t) :
      ∑ i ∈ range j, k (a+i) ≤ f t :=
    (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans (bound a t ha)
  have shifted (a : ℕ) : ∑ i ∈ range m, k (a+i) = ∑ i ∈ range m, k i := by
    have e := sum_range_add k a m
    rw [add_comm a m, sum_range_add] at e
    simp only [show ∀ i, k (m+i) = k i from fun i => by rw [add_comm,per]] at e
    omega
  by_cases h : m ≤ d
  · obtain ⟨a,_,ha⟩ := dense 0
    rw [zero_add] at ha
    rw [← shifted a] at big
    exact (not_lt_of_ge ((pad a m d ha h).trans (Nat.le_add_right _ _))) big
  rw [show min m d = d by omega] at dense
  obtain ⟨a,j,ha,hj,hl,hu⟩ := two_cuts (by omega : d < m) (by omega) (fun i => s i < U) dense
  rw [← shifted a] at big
  have e := sum_range_add (fun i => k (a+i)) j (m-j)
  rw [Nat.add_sub_of_le (by omega)] at e
  simp only [← Nat.add_assoc] at e
  rw [e] at big
  by_cases left : j ≤ n/2
  · rw [add_comm (f d)] at big
    exact (not_lt_of_ge (Nat.add_le_add (pad a j _ ha left) (pad (a+j) (m-j) _ hj (by omega)))) big
  exact (not_lt_of_ge (Nat.add_le_add (pad a j _ ha hu) (pad (a+j) (m-j) _ hj (by omega)))) big

theorem cut_gap {y p N n d B : ℕ} {f : ℕ → ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y)
    (hn : runs p y ≤ n) (hdn : 2*n ≤ 3*d)
    (env : Envelope y B f) (hK : f d + f (n/2) < oddCount p y) :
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
  obtain ⟨a,high⟩ := high_arc (s:=start y) hn hdn kp env hK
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
#print axioms cut_gap

end Suffix
