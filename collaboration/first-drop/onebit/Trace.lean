import Std

/-! The second bit of any product with an odd factor detects a jump by
two. Three such tests recover the forecast phase, or two with parity. -/
namespace OneBit.Trace

def second (s : Int) : Int := (s / 2) % 2

theorem jump (a t : Int) (odd : t % 2 = 1) (d : Int)
    (allowed : d = -2 ∨ d = 0 ∨ d = 2) :
    second ((a+d)*t) = second (a*t) ↔ d = 0 := by
  rw [Int.add_mul]
  unfold second
  rcases allowed with e | e | e <;> subst d <;> omega

/-- Drop label, as a Boolean, at a terminal state. -/
def label (j : Nat) : Bool :=
  let r := j%8
  r == 0 || r == 2 || r == 4 || r == 5

def test (g j i : Nat) : Bool :=
  let w := if g == 1 then 3 else 1
  label (g*(j+i)) != label (g*(j+i+w))

def code (g j : Nat) : Bool × Bool × Bool :=
  (test g j 0, test g j 1, test g j 4)

def shortCode (g j : Nat) : Bool × Bool × Bool :=
  (test g j 0, test g j 1, j%2 == 1)

theorem injective :
    ∀ g : Fin 4, g.val = 1 ∨ g.val = 3 →
    ∀ i j : Fin 8, code g.val i.val = code g.val j.val → i = j := by
  decide +kernel

theorem injective_low :
    ∀ g : Fin 4, g.val = 1 ∨ g.val = 3 →
    ∀ i j : Fin 8, shortCode g.val i.val = shortCode g.val j.val → i = j := by
  decide +kernel

#print axioms jump
#print axioms injective
#print axioms injective_low
end OneBit.Trace
