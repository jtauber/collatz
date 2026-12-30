import ShiftedGap
import No77

/-! A common last step for all envelopes at the 38-bit floor. No
finite search outside the kernel enters this reduction. -/
namespace Suffix
open Cycles Terras Real Finset ShapeStep
set_option maxHeartbeats 30000000
set_option maxRecDepth 10000

abbrev BaseTests (n : ℕ) (f g : ℕ → ℕ) : Prop :=
  testCap n (n-2) 72057431991 f = true ∧
  testCap n (n-16) 72057431991 g = true ∧
  testCap n n 137528045312 f = true ∧
  testCap n n (137528045312 + 753110839881) g = true ∧
  testCap n (n-8) (2*6586818670) f = true

/-- Only the first exceptional multiple needs the fine structure of the
small starts. Supply its exclusion separately from the other tests. -/
theorem finishFlexible {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 16 ≤ n) (hi : n ≤ 97)
    (build : ∀ y : ℕ, y%2=1 → Unreachable (2^38-1) y →
      ∃ f g, Envelope y 48 f ∧ Envelope y 77 g ∧ BaseTests n f g ∧
        (T^[p] y = y → T^[p-1] y % 2 = 0 → (∀ i, T^[i] y ≠ 1) →
          runs p y ≤ n → p = 10439860591 → oddCount p y = 6586818670 → False)) :
    n+1 ≤ runs p x := by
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
  have hu : Unreachable (2^38-1) y := (unreachable_of_reaches_one hx reach_38 hnt).shift a
  have hy0 : 0 < y := hu.1
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hn : runs p y ≤ n := by
    unfold y
    rw [runs_rotate hcyc a]
    omega
  have hr := hn.trans hi
  have hm := one_le_runs hy0 hp hc hmin
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨f,g,F,G,⟨cf,cg,cf',cg',ct⟩,first⟩ := build y hy hu
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have hodd := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨hl,hu2,hl3,hh⟩ := log_two_three_55
  have k0 := advance hy hp hc he hN hu hr hodd table
    0 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have h0 := sharp_gap (d:=60) hy hp hc he (by omega : 16 ≤ 2^38) hu
    (Nat.two_pow_pos 49) hm hr k0 (cap_of_table hy hN hu table (by decide +kernel))
  have shapes : 72057431991 ≤ oddCount p y ∨
      ∃ r : ℕ, 1 ≤ r ∧ r < 9 ∧ p = r*10439860591 ∧ oddCount p y = r*6586818670 := by
    refine jump_or_multiple (A:=10439860591) (B:=6586818670)
      (C:=103768467013) (D:=65470613321) (R:=9)
      (by decide +kernel) (by decide +kernel) hodd ?_ (sub_pos.mpr hg) ?_
    · unfold gap
      push_cast
      linarith only [hu2,hl3]
    rw [show arcCharge (97-60) = 7308 by decide +kernel] at h0
    unfold gap
    norm_num at h0 ⊢
    linarith only [hl,hh,h0]
  rcases shapes with hk | ⟨r,h1,h7,ep,ek⟩
  · have hgap := tier_gap (d:=n-2) (b:=n-16) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) (Nat.two_pow_pos 77) hm hn hk (cap G cg) (cap F cf)
    have k1 : 137528045312 ≤ oddCount p y := by
      obtain ⟨_,u2,l3,_⟩ := log_brackets
      refine determinant_step (A:=114208327604) (B:=72057431991) (C:=103768467013)
        (D:=65470613321) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
        (sub_pos.mpr hg) ?_
      rw [show n-2-(n-16)=14 by omega,show n-(n-2)=2 by omega,
        show arcCharge 2 = 486 by decide +kernel] at hgap
      have nb : (↑(n-16:ℕ) : ℝ) ≤ 81 := by exact_mod_cast (show n-16 ≤ 81 by omega)
      norm_num at hgap ⊢
      linarith only [hgap,hl,hh,nb]
    have k2 := sharpen hy hp hc he hN hu hn k1 F
      n 217976794617 137528045312 1193652440098 753110839881 cf' (by
        rw [Nat.sub_self]
        refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
        exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (Nat.add_le_add_right
          (Nat.mul_le_mul_right _ hi) _)) (by decide +kernel))
    have r1 := restart table
    have r2 := restart r1
    have k3 := sharpen hy hp hc he hN hu hn k2 G
      n 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673 cg' (by
        rw [Nat.sub_self]
        refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
        exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (Nat.add_le_add_right
          (Nat.mul_le_mul_right _ hi) _)) (by decide +kernel))
    have k4 := advance hy hp hc he hN hu hr k3 r2
      97 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
      (by decide +kernel) (by decide +kernel)
    have hyN : 2^38 ≤ y := by
      have := hu.floor 0
      simp only [Function.iterate_zero_apply] at this
      omega
    have top := oddCount_lt (K1:=870121826425948596728844073) (a:=7) (b:=90)
      measureHyp hy0 hp hc hmin rfl (by omega) (by omega) (by decide +kernel)
      (cert_of_le hr hm (by decide +kernel))
    omega
  · by_cases hr1 : r = 1
    · subst r
      simp only [one_mul] at ep ek
      have ny : ∀ i, T^[i] y ≠ 1 := by
        intro i
        unfold y
        rw [iter_add]
        exact hnt _
      exact first hc he ny hn ep ek
    have hk : 2*6586818670 ≤ oddCount p y := by omega
    have ha := sharp_gap (d:=n-8) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) hm hn hk (cap F ct)
    rw [ek,ep,show n-(n-8)=8 by omega,show arcCharge 8 = 1650 by decide +kernel] at ha
    have nb : (↑(n-8:ℕ) : ℝ) ≤ 89 := by exact_mod_cast (show n-8 ≤ 89 by omega)
    have hr' : r = 2 ∨ r = 3 ∨ r = 4 ∨ r = 5 ∨ r = 6 ∨ r = 7 ∨ r = 8 := by omega
    rcases hr' with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num at ha <;>
      linarith only [hl,hh,ha,nb]

abbrev PassWith (C n : ℕ) (f g : ℕ → ℕ) : Prop :=
  testCap n (n-2) 72057431991 f = true ∧
  testCap n (n-16) 72057431991 g = true ∧
  testCap n n 137528045312 f = true ∧
  testCap n n (137528045312 + 753110839881) g = true ∧
  testCap n (n-8) (2*6586818670) f = true ∧
  C + f (n-4-1) + (C + f (n/2-1)) < 6586818670

def Pass38 (n : ℕ) (f g : ℕ → ℕ) := PassWith 49 n f g

theorem finishWith {x p n B C : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 16 ≤ n) (hi : n ≤ 96)
    (mode : (B=48 ∧ C=49 ∧ n ≤ 91) ∨ (B=49 ∧ C=2644))
    (build : ∀ y : ℕ, y%2=1 → Unreachable (2^38-1) y →
      ∃ f g, Envelope y B f ∧ Envelope y 77 g ∧ PassWith C n f g) : n+1 ≤ runs p x := by
  refine finishFlexible (n:=n) hx hp hcyc hnt lo (by omega) ?_
  intro y hy hu
  obtain ⟨f,g,FB,G,cf,cg,cf',cg',ct,ca⟩ := build y hy hu
  have F : Envelope y 48 f := fun a j hs => FB a j
    (hs.trans_le (Nat.pow_le_pow_right (by decide) (by omega)))
  refine ⟨f,g,F,G,⟨cf,cg,cf',cg',ct⟩,?_⟩
  intro hc he ny hn ep ek
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  rcases mode with ⟨rfl,rfl,h91⟩ | ⟨rfl,rfl⟩
  · have back (j : ℕ) (hs : start y (j+1) < 2^48) :
        ∑ i ∈ range 1, klen y (j+i) ≤ 49 := by
      rw [sum_range_one,Nat.add_zero]
      exact Nat.le_of_lt_succ (LandingProfile.incoming (by decide)
        LandingProfile.safe50 hy hp hc ny ep.le hs)
    have hd := shifted_gap (d:=n-4) (q:=1) (C:=49) hy hp hc he (by omega : 16 ≤ 2^38)
      hu hn (by omega) back F (by rw [ek]; exact ca)
    rw [ek,ep,show n-(n-4)=4 by omega,show arcCharge 4 = 874 by decide +kernel] at hd
    have nb : (↑(n-4:ℕ) : ℝ) ≤ 87 := by exact_mod_cast (show n-4 ≤ 87 by omega)
    norm_num at hd
    linarith only [hd,hl,hh,nb]
  · have hd := incoming_gap (d:=n-4) hy hp hc he (by omega : 16 ≤ 2^38)
      hu hn (by omega) ep.le (by decide : 49 ≤ 64) FB (by rw [ek]; exact ca)
    rw [ek,ep,show n-(n-4)=4 by omega,show arcCharge 4 = 874 by decide +kernel] at hd
    have nb : (↑(n-4:ℕ) : ℝ) ≤ 92 := by exact_mod_cast (show n-4 ≤ 92 by omega)
    norm_num at hd
    linarith only [hd,hl,hh,nb]

theorem finish38 {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 16 ≤ n) (hi : n ≤ 91)
    (build : ∀ y : ℕ, y%2=1 → Unreachable (2^38-1) y →
      ∃ f g, Envelope y 48 f ∧ Envelope y 81 g ∧ Pass38 n f g) : n+1 ≤ runs p x := by
  refine finishWith (B:=48) (C:=49) (n:=n) hx hp hcyc hnt lo (by omega)
    (.inl ⟨rfl,rfl,hi⟩) ?_
  intro y hy hu
  obtain ⟨f,g,F,G,test⟩ := build y hy hu
  exact ⟨f,g,F,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^77 < 2^81)),test⟩

#print axioms finishFlexible
#print axioms finish38
end Suffix
