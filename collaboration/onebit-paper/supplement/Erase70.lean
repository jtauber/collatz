import Std

/-! Date 70. Check the erasure certificate, conditional on the supplied
histograms. The positive-word counts and source joins are outside Lean. -/
namespace OneBit.Erase70

abbrev Bin := Fin 8
abbrev Hist := Bin → Int

def full : Hist := fun j => [
  (22771946692201393 : Int),22771946838702641,22771946787050741,22771946703209336,
  22771946725542141,22771946830258658,22771946700182894,22771946714580392][j.val]!
def root : Hist := fun j => [
  (16647583413168418 : Int),16647583397664687,16647583396925278,16647583420256057,
  16647583425826406,16647583363124696,16647583366057799,16647583362753731][j.val]!
def erased18 : Hist := fun j => [
  (11686661 : Int),11682522,11680156,11684868,
  11681409,11681076,11679125,11682516][j.val]!
def erased17 : Hist := fun j => [
  (72818720 : Int),72805775,72802177,72812747,
  72796926,72794412,72802718,72814673][j.val]!

def fillOne : Hist := fun j => [
  (71536090 : Int),46606168,104207393,173673825,
  46606168,46606168,46606168,46606168][j.val]!
def fillThree : Hist := fun j => [
  (139849335 : Int),36376956,76576226,36376959,
  184137804,36376956,36376956,36376956][j.val]!

def label (j : Nat) : Int :=
  let r := j % 8
  if r == 0 || r == 2 || r == 4 || r == 5 then 1 else -1

/-- False for width one, true for width three. The stride is 3^45 modulo 8. -/
def f (w : Bool) (i j : Bin) : Int :=
  let d := i.val + 8 - j.val
  label (3*d) + (if w then label (3*(d+1)) + label (3*(d+2)) else 0)

def sum8 (h : Hist) := h 0 + h 1 + h 2 + h 3 + h 4 + h 5 + h 6 + h 7
def vote (h : Hist) (w : Bool) (i : Bin) : Int := sum8 (fun j => h j * f w i j)
def fixed (w : Bool) (i : Bin) := vote (fun j => full j - erased18 j) w i
def add (w : Bool) (i : Bin) : List Bin → Int
  | [] => 0
  | j :: js => f w i j + add w i js

theorem row_one : ∀ j : Bin, f false 2 j - f false 3 j + f false 7 j ≤ 1 := by
  decide +kernel
theorem row_three : ∀ j : Bin, f true 1 j + f true 2 j + 2*f true 6 j ≤ 2 := by
  decide +kernel

theorem bounds (xs : List Bin) :
    add false 2 xs - add false 3 xs + add false 7 xs ≤ (xs.length : Int) ∧
    add true 1 xs + add true 2 xs + 2*add true 6 xs ≤ 2*(xs.length : Int) := by
  induction xs with
  | nil => decide
  | cons j xs ih =>
    have h₁ := row_one j
    have h₃ := row_three j
    simp only [add, List.length_cons]
    omega

theorem data :
    sum8 erased18 = 93458333 ∧
    fixed false 2 - fixed false 3 + fixed false 7 = -209557681 ∧
    fixed true 1 + fixed true 2 + 2*fixed true 6 = -582817070 ∧
    0 < vote root false 2 ∧ vote root false 3 < 0 ∧ 0 < vote root false 7 ∧
    0 < vote root true 1 ∧ 0 < vote root true 2 ∧ 0 < vote root true 6 := by
  decide +kernel

def Win (w : Bool) (xs : List Bin) :=
  ∃ i : Bin, (0 < vote root w i ∧ fixed w i + add w i xs < 0) ∨
             (vote root w i < 0 ∧ 0 < fixed w i + add w i xs)

/-- Each erased history may choose its own phase, with no restriction on the list. -/
theorem robust (xs : List Bin) (mass : (xs.length : Int) = sum8 erased18) :
    Win false xs ∧ Win true xs := by
  obtain ⟨len, v, w, a, b, c, d, e, f6⟩ := data
  obtain ⟨s,t⟩ := bounds xs
  constructor
  · by_cases h : fixed false 2 + add false 2 xs < 0
    · exact ⟨2, Or.inl ⟨a,h⟩⟩
    by_cases h' : 0 < fixed false 3 + add false 3 xs
    · exact ⟨3, Or.inr ⟨b,h'⟩⟩
    exact ⟨7, Or.inl ⟨c, by omega⟩⟩
  · by_cases h : fixed true 1 + add true 1 xs < 0
    · exact ⟨1, Or.inl ⟨d,h⟩⟩
    by_cases h' : fixed true 2 + add true 2 xs < 0
    · exact ⟨2, Or.inl ⟨e,h'⟩⟩
    exact ⟨6, Or.inl ⟨f6, by omega⟩⟩

set_option maxHeartbeats 1500000 in
theorem block17 :
    sum8 erased17 = 582448148 ∧
    ∀ w : Bool, let g := if w then fillThree else fillOne
                sum8 g = sum8 erased17 ∧ ∀ i : Bin, 0 ≤ g i ∧
                0 ≤ vote root w i * vote (fun j => full j - erased17 j + g j) w i := by
  decide +kernel

#print axioms robust
#print axioms block17
end OneBit.Erase70
