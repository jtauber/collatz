import Incompatibility

namespace Continuation
open RunBridge

def nextThree (x : ℕ) := count 6 x - count 3 x

theorem tradeoff {x : ℕ} (hx : x%2=1) (hs : x < 2^49) (h : 48 ≤ count 3 x) :
    count 3 x + 2*nextThree x ≤ 84 := by
  obtain ⟨_,_,_,_,_,_,bounds,_⟩ := after_large hx hs h
  unfold frontier at bounds
  unfold nextThree
  omega

def score (u v : ℝ) (x : ℕ) := u * count 3 x + v * nextThree x

/-- Two inputs suffice to optimise every nonnegative linear functional.
The two other Pareto points are on or below the segment joining these. -/
theorem optimum (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    IsGreatest {s : ℝ | ∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ 48 ≤ count 3 x ∧ score u v x = s}
      (max (50*u+17*v) (60*u+12*v)) := by
  constructor
  · rcases le_total (50*u+17*v) (60*u+12*v) with h|h
    · rw [max_eq_right h]
      refine ⟨101003068178431,by decide,by decide,by decide +kernel,?_⟩
      rw [score,show count 3 101003068178431 = 60 by decide +kernel,
        show nextThree 101003068178431 = 12 by decide +kernel]
      push_cast
      ring
    · rw [max_eq_left h]
      refine ⟨426778719944703,by decide,by decide,by decide +kernel,?_⟩
      rw [score,show count 3 426778719944703 = 50 by decide +kernel,
        show nextThree 426778719944703 = 17 by decide +kernel]
      push_cast
      ring
  · rintro _ ⟨x,hx,hs,h,rfl⟩
    obtain ⟨_,_,_,_,_,_,bounds,_⟩ := after_large hx hs h
    have top (a b : ℕ) (ha : count 3 x ≤ a) (hb : nextThree x ≤ b) :
        score u v x ≤ u*a + v*b :=
      add_le_add (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr ha) hu)
        (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hb) hv)
    have h1 := le_max_left (50*u+17*v) (60*u+12*v)
    have h2 := le_max_right (50*u+17*v) (60*u+12*v)
    rcases bounds with ⟨a,b⟩|⟨a,b⟩|⟨a,b⟩|⟨a,b⟩ <;>
      have ht := top _ _ a b <;> push_cast at ht <;> linarith only [ht,h1,h2,hv]

#print axioms optimum
#print axioms tradeoff
end Continuation
