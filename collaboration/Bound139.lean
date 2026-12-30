import ProfileGap
import Fine
import NextGap
import Budget

/-! A suffix that is too long for the 77-bit test is still expensive
enough to pass the 74-bit test. It costs just one such charge. -/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 12000

def charge138 (j : ℕ) : ℕ := if j ≤ 134 then 1 else if j ≤ 137 then 2^42 else 2^45

theorem charge138_sum :
    ∑ i ∈ range 138, charge138 (i+1) = 134 + 3*2^42 + 2^45 := by
  decide +kernel

def profilePrice (n j : ℕ) : ℕ := if j ≤ n-4 then 1 else if j ≤ n-1 then 2^42 else 2^45

/-- All input from the forward searches. The last two tests cost only
one comparison each since the entire cycle fits in n runs. -/
def ProfileTest (n : ℕ) (z g w b c : ℕ → ℕ)
    (goal : ℕ := 5399617844913267584627353565) : Prop :=
  testCap n (n-9) 4640282259296926456 g = true ∧
  testCap n n 205632218873398596256 z = true ∧
  testCap n (n-1) 205632218873398596256 g = true ∧
  testCap n (n-4) 205632218873398596256 w = true ∧
  testCap n n 7941964418702608664581 w = true ∧
  b n < 2^94 ∧ c n < goal

def Profile (y n : ℕ) : Prop :=
  ∃ z g w b c, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
    Envelope y 9322 b ∧ Envelope y 5847 c ∧ ProfileTest n z g w b c

/-- A third pass is available when the second only gives 93 bits.
At this precision the least start fits below 2^5582. -/
def StagedProfile (y n : ℕ) : Prop :=
  ∃ z g w b c goal, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
    Envelope y 9322 b ∧ Envelope y 5847 c ∧ ProfileTest n z g w b c goal ∧
    (goal ≤ 5399617844913267584627353565 ∨
      goal ≤ 2^93 ∧ ∃ d, Envelope y 5582 d ∧ d n < 5399617844913267584627353565)

/-- A proof independent of the source of the five forward envelopes. -/
theorem finishStaged {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 9 ≤ n) (hi : n ≤ 140)
    (sum : ∑ i ∈ range n, profilePrice n (i+1) ≤ 136+3*2^42+2^45)
    (build : ∀ y, y%2=1 → Unreachable (2^71-1) y → StagedProfile y n) :
    n+1 ≤ runs p x := by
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
    omega
  have k0 := one_le_oddCount hp hy
  have hq := hp
  let q := p
  have hr := hn.trans hi
  obtain ⟨z,g,w,b,c,goal,Z,G,W,B,C,⟨cg,cz,cg',cw,cw',cb,cc⟩,lastPass⟩ := build y hy hu
  have k1 := sharpen hy hp hc he hN hu hr k0 G
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    rfl (by decide +kernel)
  have k2 := sharpen hy hp hc he hN hu hn k1 G
    (n-9) 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    cg (by
      rw [show n-(n-9)=9 by omega]
      refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
      exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (Nat.add_le_add_right
        (Nat.mul_le_mul_right _ (show n-9 ≤ 131 by omega)) _)) (by decide +kernel))
  have hm : 0 < runs q y := by
    have e := pos_runs hy hq hc he
    by_contra! h0
    rw [show runs q y = 0 by omega,pos_zero] at e
    omega
  have hgap := profile_gap hy hp hc he hm hn k2 (Nat.two_pow_pos 119) (profilePrice n) (by
    intro a j hj hd hs
    unfold profilePrice at hs
    split at hs
    · rw [one_mul] at hs
      exact cap W cw a j hj (by omega) hs
    split at hs
    · exact cap G cg' a j hj (by omega) (by omega)
    · exact cap Z cz a j hj hd (by omega))
  have hpow : (3:ℝ)^oddCount q y < 2^q := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow,Real.log_pow] at hg
  have k3 : 7941964418702608664581 ≤ oddCount q y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    have hgap := hgap.trans (div_le_div_of_nonneg_right
      (Nat.cast_le (α:=ℝ) |>.mpr sum) (by positivity))
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  have k4 : 5399617844913267584627353565 ≤ oddCount p y := by
    refine determinant_step (A:=3864812267597295609689840565) (B:=2438425051595107335801557824)
      (C:=4693379534815017050757210536) (D:=2961192793318160248825795741)
      (by decide +kernel) k0 (by push_cast; exact nextGap.2) (sub_pos.mpr hg) ?_
    have last := sharp_gap hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 119) hm hn k3 (cap W cw')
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
  have ht' : oddCount p y < 2^94 :=
    lt_of_le_of_lt (hcycle.trans (B 0 n (height (e:=9322) ht (by decide +kernel)))) cb
  have low := lt_of_le_of_lt (hcycle.trans (C 0 n
    (height (e:=5847) ht' (by decide +kernel)))) cc
  apply not_lt_of_ge k4
  rcases lastPass with direct | ⟨step,d,D,cd⟩
  · exact low.trans_le direct
  · have hs := height (b:=93) (e:=5582) (low.trans_le step) (by decide +kernel)
    exact lt_of_le_of_lt (hcycle.trans (D 0 n hs)) cd

theorem finishProfile {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 9 ≤ n) (hi : n ≤ 139)
    (sum : ∑ i ∈ range n, profilePrice n (i+1) ≤ 135+3*2^42+2^45)
    (build : ∀ y, y%2=1 → Unreachable (2^71-1) y → Profile y n) :
    n+1 ≤ runs p x := by
  refine finishStaged (n:=n) hx hp hcyc hreach hnt lo (by omega)
    (sum.trans (by decide +kernel)) ?_
  intro y hy hu
  obtain ⟨z,g,w,b,c,Z,G,W,B,C,checks⟩ := build y hy hu
  exact ⟨z,g,w,b,c,_,Z,G,W,B,C,checks,.inl le_rfl⟩

theorem runs_ge_139_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x := by
  refine finishProfile (n:=138) hx hp hcyc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨z,g,w,Z,G,W,⟨cg,cz,cg',cw,cw'⟩,_⟩ := fineChecks hy hN hu data small
  have more := rows32
  have r3 := restart (restart (restart more))
  have r10 := restart (restart (restart (restart (restart (restart (restart r3))))))
  exact ⟨_,_,_,_,_,Z,G,W,pair_tail hy hN hu (restart r10),pair_tail hy hN hu r10,
    cg,cz,cg',cw,cw',by decide +kernel,by decide +kernel⟩

#print axioms finishStaged
#print axioms finishProfile
#print axioms runs_ge_139_of_caps
end RunBridge
