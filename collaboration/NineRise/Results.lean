import NineRise.Cycle
import NineRise.SevenData

/-! Separate computation of the listed walks from exhaustiveness.
Each census is a one-way membership obligation. Neither is assumed as an axiom. -/
namespace NineRise
open Cycles Terras RunBridge Suffix Finset Trade Real
set_option maxRecDepth 40000
set_option maxHeartbeats 12000000
set_option exponentiation.threshold 40000


def SevenCover : Prop :=
  ∀ x : ℕ, x%2 = 1 → x < 2^46 → 59 < RunBridge.count 7 x → x ∈ sevenStarts

theorem seven_of_cover (h : SevenCover) : Seven := by
  intro x hx hB h7
  have e := List.all_eq_true.mp below x (h x hx hB h7)
  rw [descends, decide_eq_true_eq, Escape.walk_eq] at e
  by_contra! hnt
  have hu : Unreachable (2^38-1) x :=
    unreachable_of_reaches_one (by omega) reach_38 hnt
  have := hu.floor (2^9)
  omega

theorem runs_ge_105_of_covers (seven : SevenCover) (nine : Cover)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 105 ≤ runs p x :=
  runs_ge_105_of_searches (seven_of_cover seven) nine hx hp hc hnt

theorem runs_ge_106_of_covers (seven : SevenCover) (nine : Cover) (c : NextRise.complete329)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 106 ≤ runs p x :=
  runs_ge_106_of_searches (seven_of_cover seven) nine c hx hp hc hnt

#print axioms seven_of_cover
#print axioms runs_ge_105_of_covers
#print axioms runs_ge_106_of_covers
end NineRise
