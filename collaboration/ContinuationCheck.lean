import Top2pCap
import EscapeCore

/- A high count in the first three runs can determine the input exactly.
For each admissible pair k,m and clipped shifts q,l the modulus has
strictly more than B-k bits of range. Test a property of that input.
The property may look arbitrarily far beyond the first triple. -/
namespace Continuation
open RunBridge Suffix.Escape

def scan (B H L k m : ℕ) (accept : ℕ → Bool) : Bool :=
  let p := H+L-k
  let M := 2^p
  let u := FullModulus.inverse (3^k) p (p.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) p (p.log2+1)*2^m)%M
  decide (u < M ∧ c < M ∧ 3^k*u%M = 1%M ∧ 3^(k+m)*c%M = 2^m%M) &&
    (List.range (p-1)).all fun j =>
      let q := j+2
      let R := 2^(H+min q L-k)
      let base := u+(M-c)*2^q
      (List.range (if q=p then q else q-1)).all fun i =>
        let r := (base+(c+M-u)*2^(i+1))%R
        decide (2^B < 2^k*r) || accept (2^k*r-1)

def first (B H L P : ℕ) (accept : ℕ → Bool) (i : ℕ) : Bool :=
  (List.range (P-(i+1))).all fun j => scan B H L (i+1) (j+1) accept

def winners (x : ℕ) : Prop := x = 101003068178431 ∨ x = 202006136356863

def walk710 (x : ℕ) := walk 1 (walk 2 (walk 6 (walk 7 (walk 9 x))))

def family : List ℕ :=
  [101003068178431,151504602267647,202006136356863,227256903401471,
   303009204535295,340885355102207,454513806802943,511328032653311]

/-- Coordinatewise upper bounds for the first and second triples. -/
def frontier (a b : ℕ) : Prop :=
  (a ≤ 50 ∧ b ≤ 17) ∨ (a ≤ 52 ∧ b ≤ 16) ∨
  (a ≤ 53 ∧ b ≤ 15) ∨ (a ≤ 60 ∧ b ≤ 12)

instance (a b : ℕ) : Decidable (frontier a b) := by unfold frontier; infer_instance

def inspect (x : ℕ) : Bool :=
  let a := count 3 x
  let b := count 6 x
  decide (b ≤ 72 ∧ b ≤ a+17 ∧
    (a = 60 ↔ x = 101003068178431 ∨ x = 202006136356863) ∧
    (b = 72 ↔ a = 60) ∧
    (b = a+17 ↔ x = 426778719944703) ∧ walk710 x ≤ 2 ∧
    frontier a (b-a) ∧
    (54 ≤ a ∧ 68 ≤ b ↔ valley (valley x) = 10894187986304368639) ∧
    (valley (valley x) = 10894187986304368639 ↔ x ∈ family))

def trial := first 49 48 14 56 inspect

end Continuation
