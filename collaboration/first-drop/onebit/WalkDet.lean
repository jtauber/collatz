import Std

/-!
The free-endpoint determinant of equation (4), for arbitrary time- and
state-dependent edge weights. State i is the number of upward steps so far.
Edge weights are indexed by the number of subsequent steps. Set the weight
of an edge crossing the wall to zero. A surviving edge stays at i or goes
to i+1. This covers any finite segment of the shifted binary lattice.
-/
namespace OneBit.WalkDet
open Lean.Grind
variable {R : Type} [CommRing R]

abbrev Edge (R : Type) := Nat → Nat → R

def run (p q : Edge R) (f : Nat → R) : Nat → Nat → R
  | 0, i => f i
  | t+1, i => p t i * run p q f t i + q t i * run p q f t (i+1)

def pair (p q : Edge R) (F : Nat → Nat → R) : Nat → Nat → Nat → R
  | 0, i, j => if i < j then F i j else 0
  | t+1, i, j =>
    if i < j then
      p t i * p t j * pair p q F t i j +
      p t i * q t j * pair p q F t i (j+1) +
      q t i * p t j * pair p q F t (i+1) j +
      q t i * q t j * pair p q F t (i+1) (j+1)
    else 0

def det (f g : Nat → R) (i j : Nat) := f i * g j - g i * f j

/-- All meeting paths cancel. Equality is included to handle a collision. -/
theorem cancel (p q : Edge R) (f g : Nat → R) (t i j : Nat) (le : i ≤ j) :
    det (run p q f t) (run p q g t) i j = pair p q (det f g) t i j := by
  induction t generalizing i j with
  | zero =>
    by_cases h : i < j
    · simp [pair, run, h, det]
    · have eq : i = j := by omega
      subst j
      simp [pair, det]
      grind
  | succ t ih =>
    rw [pair]
    split
    · rw [← ih i j le, ← ih i (j+1) (by omega),
          ← ih (i+1) j (by omega), ← ih (i+1) (j+1) (by omega)]
      simp only [det, run]
      grind
    · have eq : i = j := by omega
      subst j
      unfold det
      grind

theorem pair_sub (p q : Edge R) (f g : Nat → Nat → R) (t i j : Nat) :
    pair p q (fun a b => f a b - g a b) t i j =
      pair p q f t i j - pair p q g t i j := by
  induction t generalizing i j with
  | zero => simp only [pair]; split <;> grind
  | succ t ih =>
    simp only [pair, ih]
    split <;> grind

def pin (z i : Nat) : R := if i=z then 1 else 0

/-- The first sum pins the lower endpoint at z, the subtracted sum the upper.
There is no sign assumption on the terminal function. -/
theorem free_endpoint (p q : Edge R) (g : Nat → R) (t i j z : Nat) (le : i ≤ j) :
    run p q (pin z) t i * run p q g t j - run p q g t i * run p q (pin z) t j =
      pair p q (fun a b => if a=z then g b else 0) t i j -
      pair p q (fun a b => if b=z then g a else 0) t i j := by
  rw [← pair_sub]
  have h : det (pin z) g = fun a b =>
      (if a=z then g b else 0) - (if b=z then g a else 0) := by
    funext a b
    unfold det pin
    split <;> split <;> grind
  rw [← h]
  exact cancel p q (pin z) g t i j le

/-- A harmonic terminal weight propagates to the prescribed initial weight. -/
theorem harmonic_run (p q : Edge R) (h : Nat → Nat → R)
    (step : ∀ t i, h (t+1) i = p t i * h t i + q t i * h t (i+1))
    (t i : Nat) : run p q (h 0) t i = h t i := by
  induction t generalizing i with
  | zero => rfl
  | succ t ih => rw [run, ih, ih, ← step]

/-- Equation (4) with the propagated harmonic weight on the left. -/
theorem identity_four (p q : Edge R) (h : Nat → Nat → R)
    (step : ∀ t i, h (t+1) i = p t i * h t i + q t i * h t (i+1))
    (t i j z : Nat) (le : i ≤ j) :
    run p q (pin z) t i * h t j - h t i * run p q (pin z) t j =
      pair p q (fun a b => if a=z then h 0 b else 0) t i j -
      pair p q (fun a b => if b=z then h 0 a else 0) t i j := by
  have H := free_endpoint p q (h 0) t i j z le
  rw [harmonic_run p q h step t j, harmonic_run p q h step t i] at H
  exact H

#print axioms identity_four
#print axioms cancel
#print axioms free_endpoint
#print axioms harmonic_run
end OneBit.WalkDet
