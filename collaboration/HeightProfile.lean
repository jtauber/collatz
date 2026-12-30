import FiveRoute
import Quad77

/- A 141-run implication using two landing heights below 77 bits in
place of a five-run count across the 122-bit interval. -/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

/-- Only the next valley height is prescribed. -/
def Lands122 (r U : ℕ) : Prop :=
  ∀ x : ℕ, x%2=1 → x < U → start x r < 2^122

/-- Height only on orbits that stay above the verified floor. -/
def LandsOn (r U : ℕ) : Prop :=
  ∀ x : ℕ, x%2=1 → x < U → Unreachable (2^71-1) x → start x r < 2^122

def highFive : List ℕ :=
  [2545415607685411241983, 12083317783574928687103, 13133243776800984806031,
   16375805296118719578111, 17973469459750926313471]

/-- Classifying the five exceptional inputs would suffice. -/
def Five74 : Prop :=
  ∀ x : ℕ, x%2=1 → x < 2^74 → 90 < count 5 x → x ∈ highFive

theorem highFive_check : highFive.all (fun x =>
    decide (x%2=1 ∧ x < 2^74 ∧ count 5 x=91 ∧ Escape.walk 10 x ≤ 2)) = true := by
  decide +kernel

theorem lands_of_five74 (data : Five74) : LandsOn 5 (2^74) := by
  intro x hx hs hu
  have hc : count 5 x ≤ 90 := by
    by_contra! h
    have test := highFive_check
    rw [List.all_eq_true] at test
    have ht := test x (data x hx hs h)
    rw [decide_eq_true_eq,Escape.walk_eq] at ht
    have lo := hu.floor (2^10)
    omega
  have hsum : ∑ i ∈ range 5, klen x (0+i) ≤ 90 := by
    rw [← count_eq hx,start_zero]
    exact hc
  have ht : Height (start x 0) (306*74) := by
    rw [start_zero]
    exact height_of_lt hs
  have he : (↑(∑ i ∈ range 5, klen x (0+i) : ℕ) : ℝ) ≤ 90 := by exact_mod_cast hsum
  have gr := grow hx (by decide : 1024 ≤ 2^71) hu 0 5
  have hh : Height (start x (0+5)) (306*122) := by
    unfold Height at *
    push_cast at ht he gr ⊢
    linarith only [ht,gr,mul_le_mul_of_nonneg_right he
      (Real.log_pos (by norm_num : (1:ℝ)<2)).le, Real.log_pos (by norm_num : (1:ℝ)<2)]
  exact height_pow hh le_rfl

private theorem restartAt (y a r : ℕ) :
    start (start y a) r = start y (a+r) := by
  induction r with
  | zero => rw [start_zero,Nat.add_zero]
  | succ r ih => rw [start_succ, ih, ← Nat.add_assoc, start_succ]

private theorem prefix_cost {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) {a : ℕ} (hs : start y a < 2^77) :
    ∑ i ∈ range 5, klen y (a+i) ≤ 300 := by
  have hc : ∑ i ∈ range 4, klen y (a+i) ≤ 97 := by
    rw [← count_eq hy]
    exact Quad77.upper _ (start_odd hy a) hs
  have hh : Height (start y (a+4)) (306*131) := by
    have ht : Height (start y a) (306*77) := height_of_lt hs
    have he : (↑(∑ i ∈ range 4, klen y (a+i) : ℕ) : ℝ) ≤ 97 := by exact_mod_cast hc
    unfold Height at *
    have gr := grow hy hN hu a 4
    push_cast at ht he gr ⊢
    linarith only [ht,gr,
      mul_le_mul_of_nonneg_right he (Real.log_pos (by norm_num : (1:ℝ)<2)).le,
      Real.log_pos (by norm_num : (1:ℝ)<2)]
  have lt : start y (a+4) < 2^131 := height_pow hh le_rfl
  obtain ⟨hk,hd,-⟩ := FullModulus.block_data hy (a+4)
  have last : klen y (a+4) ≤ 131 := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans lt)
  rw [show 5 = (4:ℕ)+1 by rfl,Finset.sum_range_succ]
  omega

private theorem landing_envelope {y N U r : ℕ} {w : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hr : r ≤ 5) (hU : U ≤ 2^77) (land : LandsOn r U)
    (floor71 : Unreachable (2^71-1) y)
    (tail : Envelope y 122 w) (a j : ℕ) (hs : start y a < U) :
    ∑ i ∈ range j, klen y (a+i) ≤ 300+w (j-r) := by
  have small : ∑ i ∈ range r, klen y (a+i) ≤ 300 :=
    (sum_le_sum_of_subset_of_nonneg (range_mono hr) (by intros; omega)).trans
      (prefix_cost hy hN hu (hs.trans_le hU))
  by_cases hj : j ≤ r
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (small.trans (Nat.le_add_right _ _))
  have hl := land _ (start_odd hy a) hs (floor71.shift (pos y a))
  rw [restartAt] at hl
  have hit := tail (a+r) (j-r) hl
  have split := sum_range_add (fun i => klen y (a+i)) r (j-r)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add small hit

/-- The same 125-bit row as in the older count route. We can
enter below 122 bits, and reuse the tail at 5582 for the last pass. -/
theorem landTail {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : Common) (rest : Envelope y 37692 t) :
    Envelope y 122 (fun j => 60729+t (j-41)) ∧
    Envelope y 5582 (fun j => 51420+t (j-12)) := by
  obtain ⟨h125,h203,h333,h532,h852,h1371,h2228,h3499,h5582,h8903,h14197,h22633⟩ := data
  have tail : Fine y (306*37692) _ := fun a j hs => rest a j (height_pow hs le_rfl)
  have e22633 := addFine (e:=6853387) hy hN hu h22633 (by decide)
    (by decide +kernel) tail
  have e14197 := addFine (e:=4307669) hy hN hu h14197 (by decide)
    (by decide +kernel) e22633
  have e8903 := addFine (e:=2710293) hy hN hu h8903 (by decide)
    (by decide +kernel) e14197
  have e5582 := addFine (e:=1708092) hy hN hu h5582 (by decide)
    (by decide +kernel) e8903
  have e3499 := addFine (e:=1065835) hy hN hu h3499 (by decide)
    (by decide +kernel) e5582
  have e2228 := addFine (e:=664716) hy hN hu h2228 (by decide)
    (by decide +kernel) e3499
  have e1371 := addFine (e:=416821) hy hN hu h1371 (by decide)
    (by decide +kernel) e2228
  have e852 := addFine (e:=260700) hy hN hu h852 (by decide)
    (by decide +kernel) e1371
  have e532 := addFine (e:=162754) hy hN hu h532 (by decide)
    (by decide +kernel) e852
  have e333 := addFine (e:=100608) hy hN hu h333 (by decide)
    (by decide +kernel) e532
  have e203 := addFine (e:=61911) hy hN hu h203 (by decide)
    (by decide +kernel) e333
  have e125 := addFine (e:=37355) hy hN hu h125 (by decide)
    (by decide +kernel) e203
  have w : Envelope y 122 _ := fun a j hs => e125 a j (height_of_lt
    (hs.trans_le (by decide : (2:ℕ)^122 ≤ 2^(37355/306))))
  have d : Envelope y 5582 _ := fun a j hs => e5582 a j (height_of_lt hs)
  exact ⟨by simpa only [← Nat.add_assoc, Nat.sub_sub] using w,
    by simpa only [← Nat.add_assoc, Nat.sub_sub] using d⟩

private def landPrice (j : ℕ) :=
  if j ≤ 135 then 7 else if j ≤ 138 then 7*2^42 else if j ≤ 139 then 2^46 else 7*2^45

private theorem landTests (y : ℕ) (hy : y%2=1) (hu : Unreachable (2^71-1) y)
    (data : Common) :
    ∃ g w d, Envelope y 77 g ∧ Envelope y 122 w ∧ Envelope y 5582 d ∧
      testCap 140 130 4640282259296926456 g = true ∧
      testCap 140 127 4640282259296926456 w = true ∧
      testCap 140 135 205632218873398596256 w = true ∧
      testCap 140 138 205632218873398596256 g = true ∧
      testCap 140 139 205632218873398596256 (fun j => 300+w (j-4)) = true ∧
      testCap 140 140 205632218873398596256 (fun j => 300+w (j-5)) = true ∧
      testCap 140 140 7941964418702608664581 w = true ∧
      d 140 < 5399617844913267584627353565 := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨W,D⟩ := landTail hy hN hu data (pair_tail hy hN hu afterFourteen)
  have G := Escape.prepend77 hy hN hu (fun a j hs => W a j (hs.trans
    (by decide : (2:ℕ)^119 < 2^122)))
  refine ⟨_,_,_,G,W,D,?_⟩
  decide +kernel

/-- Alternative 141 using Common plus two height certificates.
The five-run input interval now stops at 74 bits. -/
theorem runs_ge_141_on_floor (data : Common)
    (four : LandsOn 4 (7*2^73)) (five : LandsOn 5 (2^74))
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x := by
  let n : ℕ := 140
  have hi : n ≤ 140 := le_rfl
  have hN : 1024 ≤ 2^71 := by decide +kernel
  by_contra! h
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
  have hy0 : 0 < y := iterate_pos hx a
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hu : Unreachable (2^71-1) y := (unreachable_of_reaches_one hx hreach hnt).shift a
  have hn : runs p y ≤ n := by
    unfold y
    rw [runs_rotate hcyc a]
    exact Nat.le_of_lt_succ h
  have k0 := one_le_oddCount hp hy
  have hq := hp
  let q := p
  have hr := hn.trans hi
  obtain ⟨g,w,d,G,W,D,cg,cw,cw2,cg2,cf,cz,cw',cd⟩ := landTests y hy hu data
  have k1 := sharpen hy hp hc he hN hu hr k0 G
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    rfl (by decide +kernel)
  have hm : 0 < runs q y := by
    have e := pos_runs hy hq hc he
    by_contra! h0
    rw [show runs q y = 0 by omega,pos_zero] at e
    omega
  have hpow : (3:ℝ)^oddCount q y < 2^q := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow,Real.log_pow] at hg
  have k2 : 205632218873398596256 ≤ oddCount q y := by
    have gap1 := tier_gap (n:=140) (d:=130) (b:=127) hy hp hc he (by omega : 16 ≤ 2^71)
      hu (Nat.two_pow_pos 77) (Nat.two_pow_pos 122) hm hn k1 (cap W cw) (cap G cg)
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=123139092617126647266) (B:=77692117359936589403)
      (C:=202780263237295321099) (D:=127940101513462006853) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [show arcCharge (140-130) = 2038 by decide +kernel] at gap1
    norm_num at gap1 ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [gap1,hl,hh]
  have gap2 := profile_gap (n:=140) hy hp hc he hm hn k2
    (by decide : 0 < 7*2^119) landPrice (by
      intro a j hj hd hs
      unfold landPrice at hs
      split at hs
      · exact cap W cw2 a j hj (by omega) (by omega)
      split at hs
      · exact cap G cg2 a j hj (by omega) (by omega)
      split at hs
      · have val := landing_envelope hy hN hu (by decide : 4 ≤ 5)
          (by decide : 7*2^73 ≤ 2^77) four hu W a j (by omega)
        simp only [testCap,List.all_eq_true,List.mem_range,decide_eq_true_eq] at cf
        specialize cf (j-1) (by omega)
        rw [Nat.sub_add_cancel hj] at cf
        exact lt_of_le_of_lt (Nat.mul_le_mul_left _ val) cf
      · have Z : Envelope y 74 (fun j => 300+w (j-5)) :=
          landing_envelope hy hN hu le_rfl (by decide) five hu W
        exact cap Z cz a j hj hd (by omega))
  have k3 : 7941964418702608664581 ≤ oddCount q y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [show ∑ i ∈ range 140, landPrice (i+1) =
      135*7+3*(7*2^42)+2^46+7*2^45 by decide +kernel] at gap2
    norm_num at gap2 ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [gap2,hl,hh]
  have W119 : Envelope y 119 w := fun a j hs => W a j
    (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  have k4 : 5399617844913267584627353565 ≤ oddCount p y := by
    refine determinant_step (A:=3864812267597295609689840565) (B:=2438425051595107335801557824)
      (C:=4693379534815017050757210536) (D:=2961192793318160248825795741)
      (by decide +kernel) k0 (by push_cast; exact nextGap.2) (sub_pos.mpr hg) ?_
    have last := sharp_gap hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 119) hm hn k3 (cap W119 cw')
    rw [Nat.sub_self,show arcCharge 0 = 0 by decide +kernel] at last
    have hg' := nextGap.1
    norm_num at last hg' ⊢
    have nb : (n:ℝ) ≤ 140 := by exact_mod_cast hi
    linarith only [last,hg',nb]
  -- The coarse height bound starts one row too late. One trip around
  -- the cycle first reduces the odd count, then the least-start bound.
  have h2m : 2 * runs p y ≤ y := by
    have := hu.floor 0
    simp only [Function.iterate_zero_apply] at this
    omega
  have ht : oddCount p y < 2^107 := by
    exact oddCount_lt (a:=8) (b:=108) measureHyp hy0 hp hc hmin rfl h2m
      (by omega) (by decide +kernel) (cert_of_le hr hm (by decide +kernel))
  have height {b e : ℕ} (h : oddCount p y < 2^b)
      (he : 2^173*140*(2^b)^58 < 2^e) : start y 0 < 2^e := by
    rw [start_zero]
    have hleast := least_lt measureHyp hy0 hp hc hmin h2m
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left (2^173) hr)
      (Nat.pow_le_pow_left h.le 58)
    exact (hleast.trans_le hh).trans he
  have hcycle := CycleBudget.cycle_le hy hp hc he hn 0
  have B := pair_tail hy hN hu (restart afterTen)
  have C := pair_tail hy hN hu afterTen
  have ht' : oddCount p y < 2^94 :=
    lt_of_le_of_lt (hcycle.trans (B 0 n (height (e:=9322) ht (by decide +kernel))))
      (by decide +kernel)
  have low : oddCount p y < 2^93 := lt_of_le_of_lt (hcycle.trans (C 0 n
    (height (e:=5847) ht' (by decide +kernel)))) (by decide +kernel)
  have hs := height (b:=93) (e:=5582) low (by decide +kernel)
  exact (not_lt_of_ge k4) (lt_of_le_of_lt (hcycle.trans (D 0 n hs)) cd)

theorem runs_ge_141_of_heights (data : Common)
    (four : Lands122 4 (7*2^73)) (five : Lands122 5 (2^74))
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_on_floor data (fun x hx hs _ => four x hx hs) (fun x hx hs _ => five x hx hs)
    hx hp hcyc hreach hnt

theorem runs_ge_141_of_five74 (data : Common)
    (four : LandsOn 4 (7*2^73)) (five : Five74)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_on_floor data four (lands_of_five74 five) hx hp hcyc hreach hnt

#print axioms highFive_check
#print axioms runs_ge_141_of_five74
#print axioms runs_ge_141_of_heights
end RunBridge
