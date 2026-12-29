import Cycles.Quads

/-!
# Isolate exceptional multiples in a determinant-one comparison

The hypothesis on the gap is relaxed by a factor R. Apart from multiples
of the upper vector, the same denominator jump still follows.
-/

namespace ShapeStep
open Cycles Real
set_option maxHeartbeats 2000000

noncomputable def gap (p K : ℕ) : ℝ := p*log 2 - K*log 3

theorem jump_or_multiple {A B C D p K R : ℕ}
    (hdet : A*D = B*C+1) (hwide : (R-1)*B ≤ D)
    (hK : 0 < K) (hl : gap C D < 0)
    (hg : 0 < gap p K) (hu : gap p K < (R:ℝ)*gap A B) :
    B+D ≤ K ∨ ∃ x : ℕ, 1 ≤ x ∧ x < R ∧ p = x*A ∧ K = x*B := by
  have ha : 0 < gap A B := by
    by_contra! h
    exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg R) h)) (hg.trans hu)
  have hx0 : K*C < p*D := by
    have hr : (K:ℝ)*C < p*D := by
      apply lt_of_mul_lt_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2)).le
      unfold gap at hl hg
      linarith only [mul_neg_of_pos_of_neg (show (0:ℝ) < K by exact_mod_cast hK) hl,
        mul_nonneg (Nat.cast_nonneg (α:=ℝ) D) hg.le]
    exact_mod_cast hr
  let x := p*D-K*C
  have hx : x+K*C = p*D := Nat.sub_add_cancel hx0.le
  have hx1 : 1 ≤ x := by omega
  have e : K*(A*D) = K*(B*C+1) := congrArg (fun t => K*t) hdet
  by_cases hy : p*B < K*A
  · left
    have h1 := Nat.mul_le_mul_right B (Nat.succ_le_of_lt hx0)
    have h2 := Nat.mul_le_mul_right D (Nat.succ_le_of_lt hy)
    nlinarith only [h1,h2,e]
  right
  let z := p*B-K*A
  have hz : z+K*A = p*B := Nat.sub_add_cancel (by omega)
  have e' : p*(A*D) = p*(B*C+1) := congrArg (fun t => p*t) hdet
  have xb : x*B = K+z*D := by
    nlinarith only [congrArg (fun t => t*B) hx, congrArg (fun t => t*D) hz,e]
  have xa : x*A = p+z*C := by
    nlinarith only [congrArg (fun t => t*A) hx, congrArg (fun t => t*C) hz,e']
  have gap_eq : (x:ℝ)*gap A B = gap p K + z*gap C D := by
    have h1 : (x:ℝ)*A = p+z*(C:ℝ) := by exact_mod_cast xa
    have h2 : (x:ℝ)*B = K+z*(D:ℝ) := by exact_mod_cast xb
    unfold gap
    rw [mul_sub, ← mul_assoc, ← mul_assoc, h1, h2]
    ring
  have hxR : x < R := by
    have hr : (x:ℝ) < R := by
      apply lt_of_mul_lt_mul_right _ ha.le
      linarith only [gap_eq, hu, mul_nonpos_of_nonneg_of_nonpos
        (Nat.cast_nonneg (α:=ℝ) z) hl.le]
    exact_mod_cast hr
  have hz0 : z = 0 := by
    by_contra! hn
    have hD : D ≤ z*D := Nat.le_mul_of_pos_left _ (by omega)
    have hB := (Nat.mul_le_mul_right B (show x ≤ R-1 by omega)).trans hwide
    omega
  rw [hz0,zero_mul,add_zero] at xb xa
  exact ⟨x,hx1,hxR,xa.symm,xb.symm⟩

/-- Plug in a finite family of exclusion proofs, one per remaining multiplier. -/
theorem jump_except {A B C D p K R : ℕ}
    (hdet : A*D = B*C+1) (hwide : (R-1)*B ≤ D)
    (hK : 0 < K) (hl : gap C D < 0)
    (hg : 0 < gap p K) (hu : gap p K < (R:ℝ)*gap A B)
    (kill : ∀ x : ℕ, 1 ≤ x → x < R → p = x*A → K = x*B → False) :
    B+D ≤ K := by
  rcases jump_or_multiple hdet hwide hK hl hg hu with h|⟨x,h1,hR,hp,hk⟩
  · exact h
  · exact (kill x h1 hR hp hk).elim

/-- Only six exceptional multiples if the other 27 runs are charged in quads. -/
theorem q21_seven {p K : ℕ} (hK : 0 < K) (hg : 0 < gap p K)
    (hbound : gap p K ≤ (61:ℝ)/2^49 + (quadCharge 27:ℝ)/(4*2^38)) :
    72057431991 ≤ K ∨ ∃ x : ℕ, 1 ≤ x ∧ x < 7 ∧
      p = x*10439860591 ∧ K = x*6586818670 := by
  obtain ⟨l2,u2,l3,u3⟩ := log_two_three_55
  refine jump_or_multiple (A:=10439860591) (B:=6586818670)
    (C:=103768467013) (D:=65470613321) (R:=7)
    (by decide +kernel) (by decide +kernel) hK ?_ hg ?_
  · unfold gap
    push_cast
    linarith only [u2,l3]
  · apply hbound.trans_lt
    rw [show quadCharge 27 = 76 by decide +kernel]
    unfold gap
    push_cast
    linarith only [l2,u3]

/-- The 48-run estimate is enough to start. The stronger estimate is needed
only once K reaches three times the exceptional denominator. -/
theorem q21_shapes {p K : ℕ} (hK : 0 < K) (hg : 0 < gap p K)
    (first : gap p K ≤ (48:ℝ)/2^49 + (quadCharge 40:ℝ)/(4*2^38))
    (second : 3*6586818670 ≤ K →
      gap p K ≤ (61:ℝ)/2^49 + (quadCharge 27:ℝ)/(4*2^38)) :
    72057431991 ≤ K ∨ ∃ x : ℕ, 1 ≤ x ∧ x ≤ 6 ∧
      p = x*10439860591 ∧ K = x*6586818670 := by
  by_cases hk : 3*6586818670 ≤ K
  · rcases q21_seven hK hg (second hk) with h|⟨x,h1,hx,hp,he⟩
    · exact Or.inl h
    · exact Or.inr ⟨x,h1,by omega,hp,he⟩
  obtain ⟨l2,u2,l3,u3⟩ := log_two_three_55
  have hl : gap 103768467013 65470613321 < 0 := by
    unfold gap
    push_cast
    linarith only [u2,l3]
  have hu : gap p K < (↑(10:ℕ):ℝ)*gap 10439860591 6586818670 := by
    apply first.trans_lt
    rw [show quadCharge 40 = 110 by decide +kernel]
    unfold gap
    push_cast
    linarith only [l2,u3]
  rcases jump_or_multiple (by decide +kernel) (by decide +kernel) hK hl hg hu with
    h|⟨x,h1,_,hp,hx⟩
  · exact Or.inl h
  · exact Or.inr ⟨x,h1,by omega,hp,hx⟩

#print axioms q21_shapes
#print axioms jump_except
#print axioms q21_seven
end ShapeStep
