import FewerShapes

/-!
Two thresholds at the same endpoint. The 67-run suffix is above 2^48,
and its last 63 runs are above 2^82. This saves enough to pass the
intermediate determinant step even when two low positions remain.
-/
namespace Suffix
open Cycles Terras Real Finset TripleCheck
set_option maxHeartbeats 20000000
set_option maxRecDepth 10000

theorem tier_gap {y p N n d U K b V : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y) (hU : 0 < U) (hV : 0 < V)
    (hm : 0 < runs p y) (hn : runs p y ≤ n) (hK : K ≤ oddCount p y)
    (capV : ∀ a j : ℕ, 0 < j → j ≤ b → start y a < V →
      n * (∑ i ∈ range j, klen y (a+i)) < j*K)
    (cap : ∀ a j : ℕ, 0 < j → j ≤ d → start y a < U →
      n * (∑ i ∈ range j, klen y (a+i)) < j*K) :
    (p : ℝ)*log 2 - (oddCount p y : ℝ)*log 3 ≤
      (↑(d-b : ℕ) : ℝ)/U + (b : ℝ)/V + (arcCharge (n-d) : ℝ)/(324*N) := by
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
  have high {W r : ℕ}
      (bound : ∀ a j : ℕ, 0 < j → j ≤ r → start y a < W →
        n * (∑ i ∈ range j, klen y (a+i)) < j*K)
      (i : ℕ) (hi : i < w) (hj : w-i ≤ r) : W ≤ start y (a+i) := by
    by_contra! h
    have hh := bound (a+i) (w-i) (by omega) hj h
    have hv := av (w-i) (by omega)
    rw [show t-(w-i) = a+i by unfold a; omega] at hv
    simp only [k, ← Nat.cast_sum, sum_klen hy hp hc he] at hv
    have hv' : (w-i) * oddCount p y ≤ m * ∑ l ∈ range (w-i), klen y (a+i+l) := by
      exact_mod_cast hv
    exact (not_lt_of_ge ((Nat.mul_le_mul_left _ hK).trans
      (hv'.trans (Nat.mul_le_mul_right _ hn)))) hh
  have gp : ∀ j, gterm y (j+m) = gterm y j := fun j => by
    simp only [gterm, klen, m, sp]
  let l := w-b
  have slice {W r u v : ℕ} (hW : 0 < W) (hv : v ≤ r)
      (hs : ∀ i < v, W ≤ start y (a+(u+i))) :
      ∑ i ∈ range v, gterm y (a+(u+i)) ≤ (r:ℝ)/W := by
    calc
      _ ≤ ∑ _i ∈ range v, 1/(W : ℝ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast hs i (mem_range.mp hi)))
      _ = (v : ℝ)/W := by rw [sum_const, card_range, nsmul_eq_mul, ← div_eq_mul_one_div]
      _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hv) (by positivity)
  have hwg : ∑ i ∈ range w, gterm y (a+i) ≤
      (↑(d-b : ℕ):ℝ)/U + (b:ℝ)/V := by
    have e := sum_range_add (fun i => gterm y (a+i)) l (w-l)
    rw [Nat.add_sub_of_le (by unfold l; omega)] at e
    rw [e]
    have left := slice (u:=0) (v:=l) (r:=d-b) hU (by unfold l; omega)
      (fun i hi => high cap _ (by unfold l at hi; omega) (by omega))
    simp only [zero_add] at left
    exact add_le_add left (slice hV (by unfold l; omega)
      (fun i hi => high capV _ (by omega) (by unfold l; omega)))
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
#print axioms tier_gap

/-- A nontrivial cycle with at most 69 runs has a single possible shape. -/
theorem one_shape {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 69) :
    p = 10439860591 ∧ oddCount p x = 6586818670 := by
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  let y := T^[a] x
  have hc : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hu : Unreachable (2^38-1) y := (unreachable_of_reaches_one hx reach_38 hnt).shift a
  have hy0 : 0 < y := hu.1
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hr : runs p y ≤ 69 := by
    unfold y
    rwa [runs_rotate hcyc a]
  have hm := one_le_runs hy0 hp hc hmin
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows rows38 (v:=[(1226406,8)]) (joinRow more38_1 rfl)
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  rw [← oddCount_rotate hcyc a]
  change p = 10439860591 ∧ oddCount p y = 6586818670
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  rcases ShapeStep.at_start_four hy hp hc he hu (by omega) with hk | ⟨r,h1,h4,ep,ek⟩
  · -- The first mediant has scaled gap 1.51482. Two low positions cost 1.5.
    have hgap := tier_gap (d:=67) (b:=63) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) (Nat.two_pow_pos 82) hm hr hk
      (cap_of_table hy hN hu (restart table) (by decide +kernel)) (cap env (by decide +kernel))
    have hodd := one_le_oddCount hp hy
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
    have hg := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at hg
    have k1 : 137528045312 ≤ oddCount p y := by
      obtain ⟨_,u2,l3,_⟩ := log_brackets
      refine determinant_step (A:=114208327604) (B:=72057431991) (C:=103768467013)
        (D:=65470613321) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
        (sub_pos.mpr hg) ?_
      rw [show arcCharge (69-67) = 486 by decide +kernel] at hgap
      norm_num at hgap ⊢
      linarith only [hgap,hl,hh]
    have k2 := sharpen hy hp hc he hN hu hr k1 env
      69 217976794617 137528045312 1193652440098 753110839881
      (by decide +kernel) (by decide +kernel)
    have k3 := advance hy hp hc he hN hu hr k2 (restart table)
      69 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
      (by decide +kernel) (by decide +kernel)
    have hyN : 2^38 ≤ y := by
      have := hu.floor 0
      simp only [Function.iterate_zero_apply] at this
      omega
    have top := oddCount_lt (K1:=4640282259296926456) (a:=7) (b:=63)
      measureHyp hy0 hp hc hmin rfl (by omega) (by omega) (by decide +kernel)
      (cert_of_le hr hm (by decide +kernel))
    omega
  · by_cases h : r = 1
    · subst r
      exact ⟨by omega,by omega⟩
    exfalso
    have hk : 2*6586818670 ≤ oddCount p y := by omega
    have hg := sharp_gap (d:=64) hy hp hc he (by omega : 16 ≤ 2^38) hu (Nat.two_pow_pos 48)
      hm hr hk (cap env (by decide +kernel))
    rw [ek,ep,show arcCharge (69-64) = 1100 by decide +kernel] at hg
    have hr' : r = 2 ∨ r = 3 ∨ r = 4 := by omega
    rcases hr' with rfl | rfl | rfl <;> norm_num at hg <;> linarith only [hl,hh,hg]

#print axioms one_shape
end Suffix
