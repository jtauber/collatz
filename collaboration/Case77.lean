import No76

/-!
Extending the 96-bit search to the next run count. The algebra of the
filter and the bound on the short landing are unchanged. The main changes
are the pair table, the 72 high starts and the lower index of 18.
-/
namespace Suffix
open Cycles Terras Real Finset TripleCheck
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem one_shape_77 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 77) :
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
  have hr : runs p y ≤ 77 := by
    unfold y
    rwa [runs_rotate hcyc a]
  have hm := one_le_runs hy0 hp hc hmin
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  rw [← oddCount_rotate hcyc a]
  change p = 10439860591 ∧ oddCount p y = 6586818670
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  rcases ShapeStep.at_start_three hy hp hc he hu (by omega) with hk | ⟨r,h1,h4,ep,ek⟩
  · -- The first mediant has scaled gap 1.51482. Two low positions cost 1.5.
    have hgap := tier_gap (d:=75) (b:=63) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) (Nat.two_pow_pos 134) hm hr hk
      (cap_of_table hy hN hu (restart (restart table)) (by decide +kernel)) (cap env (by decide +kernel))
    have hodd := one_le_oddCount hp hy
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
    have hg := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at hg
    have k1 : 137528045312 ≤ oddCount p y := by
      obtain ⟨_,u2,l3,_⟩ := log_brackets
      refine determinant_step (A:=114208327604) (B:=72057431991) (C:=103768467013)
        (D:=65470613321) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
        (sub_pos.mpr hg) ?_
      rw [show arcCharge (77-75) = 486 by decide +kernel] at hgap
      norm_num at hgap ⊢
      linarith only [hgap,hl,hh]
    have k2 := sharpen hy hp hc he hN hu hr k1 env
      77 217976794617 137528045312 1193652440098 753110839881
      (by decide +kernel) (by decide +kernel)
    have r2 := restart (restart table)
    have middle := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
      (by decide +kernel) (pair_tail hy hN hu r2)
    have k3 := sharpen hy hp hc he hN hu hr k2 middle
      77 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
      (by decide +kernel) (by decide +kernel)
    have k4 := advance hy hp hc he hN hu hr k3 r2
      77 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
      (by decide +kernel) (by decide +kernel)
    have hyN : 2^38 ≤ y := by
      have := hu.floor 0
      simp only [Function.iterate_zero_apply] at this
      omega
    have top := oddCount_lt (K1:=870121826425948596728844073) (a:=7) (b:=90)
      measureHyp hy0 hp hc hmin rfl (by omega) (by omega) (by decide +kernel)
      (cert_of_le hr hm (by decide +kernel))
    omega
  · by_cases h : r = 1
    · subst r
      exact ⟨by omega,by omega⟩
    exfalso
    have hk : 2*6586818670 ≤ oddCount p y := by omega
    have hg := sharp_gap (d:=69) hy hp hc he (by omega : 16 ≤ 2^38) hu (Nat.two_pow_pos 48)
      hm hr hk (cap env (by decide +kernel))
    rw [ek,ep,show arcCharge (77-69) = 1650 by decide +kernel] at hg
    have hr' : r = 2 ∨ r = 3 := by omega
    rcases hr' with rfl | rfl <;> norm_num at hg <;> linarith only [hl,hh,hg]

#print axioms one_shape_77

/-- The extra high run leaves the same five-run complement as before. -/
theorem case77 {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 77) :
    p = 10439860591 ∧ oddCount p y = 6586818670 ∧
    ∃ j, 12079086 ≤ klen y j ∧ klen y (j+1) < 51 ∧
      2^64 ≤ start y (j+1) ∧ start y (j+2) < 2^45 := by
  have hy0 : 0 < y := by omega
  obtain ⟨ep,ek⟩ := one_shape_77 hy0 hp hc hnt hn.le
  have hu := unreachable_of_reaches_one hy0 reach_38 hnt
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have tail := pair_tail hy hN hu (restart (restart (restart (extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)))))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have sp (i : ℕ) : start y (i+77) = start y i := by
    simpa only [hn] using start_period hy hp hc he i
  have kp (i : ℕ) : klen y (i+77) = klen y i := by simp only [klen,sp]
  have gp (i : ℕ) : gterm y (i+77) = gterm y i := by simp only [gterm,klen,sp]
  have obtain_high {f : ℕ → ℕ} (ef : Envelope y 48 f)
      (test : 2644 + f 71 + (2644 + f 37) < 6586818670) :
      ∃ a : ℕ, ∀ i < 72, 2^48 ≤ start y (a+i) := by
    have shifted (a j : ℕ) (hs : start y (a+1) < 2^48) :
        ∑ i ∈ range j, klen y (a+i) ≤ 2644+f (j-1) := by
      cases j with
      | zero => simp
      | succ j =>
        have first := Descent.short_landing hy hp hc ep.le (lt_trans hs (by decide))
        have rest := ef (a+1) j hs
        rw [Nat.add_comm j 1,sum_range_add,sum_range_one,Nat.add_zero,Nat.add_sub_cancel_left]
        simp only [← Nat.add_assoc]
        exact Nat.add_le_add (by omega) rest
    have hsum := sum_klen hy hp hc he
    rw [hn,ek] at hsum
    obtain ⟨b,hb⟩ := high_arc (s:=fun a => start y (a+1)) (d:=72) (n:=77)
      (f:=fun j => 2644+f (j-1)) le_rfl (by decide) kp shifted (by rw [hsum]; exact test)
    refine ⟨b+1, fun i hi => ?_⟩
    rw [show b+1+i=b+i+1 by omega]
    exact hb i hi
  obtain ⟨a,hs⟩ := obtain_high env (by decide +kernel)
  let G := fun b v => ∑ i ∈ range v, gterm y (b+i)
  have gs (b u v : ℕ) : G b (u+v) = G b u + G (b+u) v := by
    unfold G
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have high : G a 72 ≤ (72:ℝ)/2^48 := by
    calc
      _ ≤ ∑ _i ∈ range 72, 1/((2:ℝ)^48) := sum_le_sum fun i hi =>
        (gterm_le_inv hy _).trans (one_div_le_one_div_of_le (by positivity)
          (by exact_mod_cast hs i (mem_range.mp hi)))
      _ = _ := by rw [sum_const,card_range,nsmul_eq_mul]; norm_num
  have one (b : ℕ) (h : 2^45 ≤ start y b) : G b 1 ≤ (1:ℝ)/2^45 := by
    simp only [G,sum_range_one,Nat.add_zero]
    exact (gterm_le_inv hy b).trans (one_div_le_one_div_of_le (by positivity)
      (by exact_mod_cast h))
  have four (b : ℕ) : G b 4 ≤ (874:ℝ)/(324*2^38) := by
    have t := arcCharge_le hy (by omega : 16 ≤ 2^38) hu b 4
    rw [show arcCharge 4 = 874 by decide +kernel] at t
    norm_num [G] at t ⊢
    exact t
  have hg := lam_le_sum_g hy hp hc he
  rw [hn,← sum_shift_period gp a,ek,ep] at hg
  change _ ≤ G a 77 at hg
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  have hi : start y (a+72) < 2^45 := by
    by_contra! h
    rw [show 77=72+(1+4) by rfl,gs,gs] at hg
    norm_num at hg
    linarith only [hg,hl,hh,high,one (a+72) h,four (a+72+1)]
  have hj : start y (a+76) < 2^45 := by
    by_contra! h
    rw [show 77=72+(4+1) by rfl,gs,gs,show a+72+4=a+76 by omega] at hg
    norm_num at hg
    linarith only [hg,hl,hh,high,four (a+72),one (a+76) h]
  let b := a+76
  have ht : start y (b+71+2) < 2^45 := by
    rw [show b+71+2=a+72+77 by unfold b; omega,sp]
    exact hi
  have hk := BitLanding.landing51 (j:=b+71+1) hy hp hc ep.le ht
  let S := fun u v => ∑ i ∈ range v, klen y (u+i)
  have total : S b 77 = 6586818670 := by
    have e := sum_range_add (klen y) b 77
    rw [add_comm b 77,sum_range_add] at e
    simp only [show ∀ i, klen y (77+i) = klen y i from fun i => by rw [add_comm,kp]] at e
    have h := sum_klen hy hp hc he
    rw [hn,ek] at h
    unfold S
    omega
  have h71 : S b 71 ≤ 6574739233 :=
    (env b 71 (lt_trans hj (by decide))).trans (by decide +kernel)
  have h4 : S (b+71+2) 4 ≤ 301 :=
    (env _ 4 (lt_trans ht (by decide))).trans (by decide +kernel)
  have split (u v w : ℕ) : S u (v+w) = S u v + S (u+v) w := by
    unfold S
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have h2 : S (b+71) 2 = klen y (b+71)+klen y (b+71+1) := by
    simp [S,sum_range_succ]
  rw [show 77=71+(2+4) by rfl,split,split,h2] at total
  have big : 12079086 ≤ klen y (b+71) := by omega
  refine ⟨ep,ek,b+71,big,hk,?_,ht⟩
  by_contra! h
  have := Descent.short_landing hy hp hc ep.le h
  omega

#print axioms case77
/-- The long first run requires many halvings before the small landing. -/
theorem shift_min77 {k m l d r s u t : ℕ} (hk : 12079086 ≤ k)
    (hr : 1 ≤ r) (ht : t < 2^45) (h1 : 3^k*r = 2^l*u+1)
    (hs : u+1 = 2^m*s) (h2 : 3^m*s = 2^d*t+1) :
    19144854 ≤ l+d := by
  have comp : 3^k ≤ 2^(l+d+45) := by
    calc
      _ ≤ 3^k*r := Nat.le_mul_of_pos_right _ hr
      _ = 2^l*u+1 := h1
      _ ≤ 2^l*(u+1) := by rw [mul_add,mul_one]; have := Nat.two_pow_pos l; omega
      _ = 2^l*(2^m*s) := by rw [hs]
      _ ≤ 2^l*(3^m*s) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
        (Nat.pow_le_pow_left (by decide : 2 ≤ 3) m))
      _ = 2^l*(2^d*t+1) := by rw [h2]
      _ ≤ 2^l*(2^d*2^45) := Nat.mul_le_mul_left _ (Nat.mul_lt_mul_of_pos_left ht (Nat.two_pow_pos d))
      _ = _ := by rw [← pow_add, ← pow_add, Nat.add_assoc]
  have hlog := Real.log_le_log (by positivity : (0:ℝ) < 3^k)
    (by exact_mod_cast comp : (3:ℝ)^k ≤ 2^(l+d+45))
  rw [Real.log_pow,Real.log_pow] at hlog
  obtain ⟨_,hu,hv,_⟩ := log_two_three_55
  by_contra! h
  have left := mul_le_mul_of_nonneg_right (show (12079086:ℝ) ≤ k by exact_mod_cast hk)
    (Real.log_nonneg (by norm_num : (1:ℝ) ≤ 3))
  have right := mul_le_mul_of_nonneg_right
    (show ((l+d+45:ℕ):ℝ) ≤ 19144898 by exact_mod_cast (show l+d+45 ≤ 19144898 by omega))
    (Real.log_nonneg (by norm_num : (1:ℝ) ≤ 2))
  linarith only [left,right,hlog,hu,hv]

/-- Necessary conditions only. Here k,m count odd steps and l,d count
the following even steps. The small final landing is t. -/
theorem necessary77 {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 77) :
    ∃ k m l d r t : ℕ, 12079086 ≤ k ∧ 1 ≤ m ∧ m < 51 ∧
      1 ≤ l ∧ l < 10439860591 ∧ 20 ≤ d ∧ d < 10439860591 ∧
      19144854 ≤ l+d ∧ l+d ≤ 3853041846 ∧
      1 ≤ r ∧ t%2=1 ∧ 2^38 ≤ t ∧ t < 2^45 ∧
      3^m ∣ 2^d*t+1 ∧ 3^(k+m)*r + 3^m*2^l = 3^m + 2^(l+m) + 2^(l+m+d)*t := by
  obtain ⟨ep,ek,j,hk,hm,huge,ht⟩ := case77 hy hp hc he hnt hn
  obtain ⟨_,r,l,hl,hr,h1⟩ := TripleRuns.data hy j
  obtain ⟨hm0,s,d,_,hs,h2⟩ := TripleRuns.data hy (j+1)
  have total := two_cost (n:=75) hy hp hc he hn (even_cost hy hr h1) (even_cost hy hs h2)
  rw [ek,ep] at total
  have hu := unreachable_of_reaches_one (by omega : 0 < y) reach_38 hnt
  have hf := start_floor hu (j+2)
  have hr0 : 1 ≤ r := by
    by_contra! h
    rw [show r=0 by omega,mul_zero] at hr
    omega
  have hd : 20 ≤ d := by
    by_contra! h
    have le := Nat.mul_le_mul (Nat.pow_le_pow_right (by decide : 0<2) (show d ≤ 19 by omega))
      (show start y (j+2) ≤ 2^45-1 by omega)
    have hsm := Nat.mul_le_mul_right s (Nat.pow_le_pow_left (by decide : 2 ≤ 3) (klen y (j+1)))
    rw [h2,← hs,show j+1+1=j+2 by rfl] at hsm
    omega
  have eq := TripleRuns.eliminate h1 hs h2
  rw [mul_add _ (start y (j+1+1)) 1,mul_one,← add_assoc] at eq
  exact ⟨klen y j,klen y (j+1),l,d,r,start y (j+2),hk,hm0,hm,hl,by omega,hd,by omega,
    shift_min77 hk hr0 ht h1 hs h2,by omega,hr0,start_odd hy _,by omega,ht,⟨s,h2.symm⟩,Nat.add_right_cancel eq⟩

#print axioms necessary77
end Suffix

namespace LandingFilter
open Cycles Terras

/-- Only 3,657 dictionary entries are needed for every stream. -/
theorem match77 {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 77) :
    ∃ m i b : ℕ, 1 ≤ m ∧ m < 51 ∧ 1 ≤ i ∧ i < 3675*1048576-20 ∧
      18 ≤ b ∧ b ≤ 3674 ∧ wordHit m i b := by
  obtain ⟨k,m,l,d,r,t,hk,hm,hm',hl,_,hd,_,hlo,hhi,_,_,_,ht,_,eq⟩ :=
    Suffix.necessary77 hy hp hc he hnt hn
  let b := (l+d)/1048576
  have hb : 18 ≤ b ∧ b ≤ 3674 := by unfold b; omega
  have hq : b*1048576 ≤ l+d := by unfold b; omega
  have hr : l+d-b*1048576 < 1048576 := by unfold b; omega
  refine ⟨m,3674*1048576+l-b*1048576,b,hm,hm',by omega,by omega,hb.1,hb.2,?_⟩
  exact hit (by omega : 661800 ≤ k) hq (by omega : b*1048576 ≤ 3674*1048576)
    hr.le ht precision eq

#print axioms match77
end LandingFilter

namespace Suffix
open Cycles Terras LandingFilter
/-- The extended search includes every entry of the earlier dictionary. -/
def NoWord77 : Prop :=
  ∀ m i b : ℕ, 1 ≤ m → m < 51 → 1 ≤ i → i < 3675*1048576-20 →
    18 ≤ b → b ≤ 3674 → ¬ wordHit m i b

/-- This conditional statement connects the exact ranges of search96.c with EXTEND77
to arbitrary starting points, including those inside a run. -/
theorem runs_ge_78_if_extended_clear (clear : NoWord77)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 78 ≤ runs p x := by
  by_contra! h
  have hn : runs p x = 77 := by
    have := runs_ge_77_at_38 hx hp hc hnt
    omega
  obtain ⟨a, ha⟩ := exists_least hp hc
  let y := T^[a] x
  have hper : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hy : y%2=1 := least_odd (iterate_pos hx a) hmin
  have he := least_pred_even hp hper hmin
  have hnt' : ∀ i, T^[i] y ≠ 1 := by
    intro i
    unfold y
    rw [iter_add]
    exact hnt (a+i)
  obtain ⟨m,i,b,h1,h2,h3,h4,h5,h6,match'⟩ :=
    match77 hy hp hper he hnt' ((runs_rotate hc a).trans hn)
  exact clear m i b h1 h2 h3 h4 h5 h6 match'

#print axioms runs_ge_78_if_extended_clear

end Suffix
