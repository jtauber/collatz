import Tall

/-! Factoring into sixteenths keeps the exponents small even beyond 100M bits. -/
namespace Suffix.Huge
set_option maxHeartbeats 6000000

def power (b n : ℕ) := (b^(n/16))^16*b^(n%16)

theorem power_eq (b n : ℕ) : power b n = b^n := by
  rw [power,← pow_mul,← pow_add,show n/16*16+n%16=n by omega]

def inv (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv z D j
   let M := power 2 (min D (2 ^ (j+1)))
   u * (M+2-((z &&& (M-1))*u &&& (M-1))) &&& (M-1)

theorem inv_eq (z D i : ℕ) : inv z D i = inv3 z D i := by
  induction i with
  | zero => rfl
  | succ i ih => simp only [inv,inv3,power_eq,ih]

def mask (D w u v : Nat) : Nat → Nat
 | 0 => power 2 D-1
 | i+1 =>
   let c := (u <<< (w-i)) &&& (power 2 D-1)
   mask D w u v i &&& (if v.testBit i then c else power 2 D-1-c)

theorem mask_eq (D w u v i : ℕ) : mask D w u v i = live D w u v i := by
  induction i with
  | zero => simp only [mask,live,power_eq]
  | succ i ih => simp only [mask,live,power_eq,ih]

def fast (B H G j : Nat) : Bool :=
 let a := j*B/G+1
 let b := (j+1)*B/G
 let D := H-b
 let M := power 2 D
 let T := power 3 (b-a) * power 2 (B-b)
 let z := power 3 a
 let u := inv z D (D.log2+1)
 let w := D-(bitGuess (b-a)+(B-b))
 let X := u / power 2 (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < power 2 (D-w) ∧ 1<X) &&
     mask D w u X (min 36 w) == 0 && mask D w u (X-1) (min 36 w) == 0)


/-- If 36 bit comparisons leave no shifts, there is nothing to check
in the remaining bits, even when the growth test requires a wide gap. -/
theorem finishMask {D w u v i j : ℕ} (h : i ≤ j) (hm : live D w u v i = 0) :
    live D w u v j = 0 := by
  induction j, h using Nat.le_induction with
  | base => exact hm
  | succ j _ ih => simp [live,ih]

theorem sound {B H G j : ℕ} (ht : fast B H G j = true) : ok B H G j = true := by
  simp only [fast,ok,power_eq,inv_eq,mask_eq,Nat.shiftLeft_eq,Nat.shiftRight_eq_div_pow,
    Bool.or_eq_true,Bool.and_eq_true] at ht ⊢
  rcases ht with h | ⟨h,hh⟩
  · exact Or.inl h
  refine Or.inr ⟨h,?_⟩
  by_cases hc : H - (j + 1) * B / G ≤ 256
  · rw [if_pos hc] at hh ⊢; exact hh
  rw [if_neg hc] at hh ⊢
  simp only [Bool.and_eq_true,beq_iff_eq] at hh ⊢
  exact ⟨⟨hh.1.1, finishMask (min_le_right _ _) hh.1.2⟩,
    finishMask (min_le_right _ _) hh.2⟩

theorem peel {B H G j : ℕ} (a : fast B H G j = true)
    (b : (List.range j).all (ok B H G) = true) :
    (List.range (j+1)).all (ok B H G) = true :=
  peelGroup (sound a) b
#print axioms sound
end Suffix.Huge
