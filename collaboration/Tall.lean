import ExtraRows

/-!
Large pair rows with factored powers. This evaluator agrees exactly with
the original Boolean test. Breaking an exponent into four equal parts
and a remainder keeps the individual power operations small.
-/
namespace Suffix.Tall
set_option maxHeartbeats 6000000

def power (b n : ℕ) := (b^(n/4))^4*b^(n%4)

theorem power_eq (b n : ℕ) : power b n = b^n := by
  rw [power,← pow_mul,← pow_add,show n/4*4+n%4=n by omega]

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

def test (B H G j : Nat) : Bool :=
 let a := j*B/G+1
 let b := (j+1)*B/G
 let D := H-b
 let M := power 2 D
 let T := 3^(b-a) * power 2 (B-b)
 let z := power 3 a
 let u := inv z D (D.log2+1)
 let w := D-(bitGuess (b-a)+(B-b))
 let X := u / power 2 (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < power 2 (D-w) ∧ 1<X) &&
     mask D w u X w == 0 && mask D w u (X-1) w == 0)

theorem test_eq (B H G j : ℕ) : test B H G j = ok B H G j := by
  simp only [test,ok,power_eq,inv_eq,mask_eq,Nat.shiftLeft_eq,Nat.shiftRight_eq_div_pow]

theorem peel {B H G j : ℕ} (a : test B H G j = true)
    (b : (List.range j).all (ok B H G) = true) :
    (List.range (j+1)).all (ok B H G) = true :=
  peelGroup ((test_eq _ _ _ _).symm.trans a) b
#print axioms test_eq
end Suffix.Tall
