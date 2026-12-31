import Std

/-!
Symbolic identities from Appendix A of the Sharma paper.
For the centred increment +u or -d with masses d/(u+d) and u/(u+d),
clear the denominator before comparing the two sides. Each pair step
uses two independent copies. The forward walk has (u,d) = (β,1) and the
reverse walk has (u,d) = (1,β). The polynomial identities need no order.
-/
namespace OneBit.WalkDrift
open Lean.Grind
variable {R : Type} [CommRing R]

def H (a c : R) := a*c*(c^2-a^2)
def P (u d a c : R) := a*c*(c-a)*(a+c-(u-d))
def J (a c : R) := a*c^5-a^5*c

def pairStep (u d a c : R) (F : R → R → R) : R :=
  d*d * F (a+u) (c+u) + d*u * F (a+u) (c-d) +
  u*d * F (a-d) (c+u) + u*u * F (a-d) (c-d)

theorem shiftedCube (u d a : R) :
    d*(a+u)^3 + u*(a-d)^3 = (u+d)*(a^3 + 3*u*d*a + u*d*(u-d)) := by
  grind

theorem quartic (u d a c : R) :
    pairStep u d a c H = (u+d)^2 * (H a c + u*d*(u-d)*(a-c)) := by
  unfold pairStep H
  grind

theorem harmonic (u d a c : R) :
    pairStep u d a c (P u d) = (u+d)^2 * P u d a c := by
  unfold pairStep P
  grind

theorem factorSix (a c : R) : J a c = H a c * (a^2+c^2) := by
  unfold J H
  grind

theorem sixth (u d a c : R) :
    pairStep u d a c J = (u+d)^2 *
      (J a c + 10*u*d*H a c + 10*u*d*(u-d)*a*c*(c-a)
             + u*d*(u-d)*(u^2+d^2)*(a-c)) := by
  unfold pairStep H J
  grind

#print axioms shiftedCube
#print axioms quartic
#print axioms harmonic
#print axioms factorSix
#print axioms sixth
end OneBit.WalkDrift
