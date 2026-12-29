import Cycles.Quads

/-!
# A limit of the single-threshold comparison at a 38-bit floor

This is a theorem about a proof method, not about the existence of a cycle.
It deliberately relaxes the row test. A pair may be charged as little as
ceil(h/306), even if no residue test would permit such a small charge.
-/
namespace PairBarrier
open Cycles Real
set_option maxHeartbeats 2000000

/-- j pairs, initial height numerator h and total budget A. -/
inductive Plan : ℕ → ℕ → ℕ → Prop
  | nil (h) : Plan 0 h 0
  | step {j h P A : ℕ} (hp : (h+305)/306 ≤ P)
      (tail : Plan j (h+179*P-610) A) : Plan (j+1) h (P+A)

/-- Replacing a pair by two single steps still satisfies the relaxation. -/
theorem singles (h : ℕ) (hh : 1224 ≤ h) :
    (h+305)/306 ≤ h/306 + (h+179*(h/306)-305)/306 ∧
    h+179*(h/306)-305+179*((h+179*(h/306)-305)/306)-305 =
      h+179*(h/306+(h+179*(h/306)-305)/306)-610 := by omega

def ideal : ℕ → ℕ → ℕ
  | 0, _ => 0
  | j+1, h =>
    let P := (h+305)/306
    P + ideal j (h+179*P-610)

theorem ideal_le {j h A : ℕ} (plan : Plan j h A) {b : ℕ} (hb : b ≤ h) :
    ideal j b ≤ A := by
  induction plan generalizing b with
  | nil => simp [ideal]
  | @step j h P A hp tail ih =>
    rw [ideal]
    exact Nat.add_le_add (by omega) (ih (by omega))

/-- The gap of the upper convergent with denominator 6586818670 is below 3/N. -/
theorem gap21 :
    (10439860591:ℝ)*log 2 - 6586818670*log 3 < 3/2^38 := by
  obtain ⟨-,hu,hl,-⟩ := log_two_three_55
  linarith only [hu,hl]

/-- At least 84 high starts are needed to get below 3/N. Even the cheapest
42 pairs starting at height 43 cost 17222719045, more than the denominator.
The last inequality is the prefix requirement at j = 84. -/
theorem impossible38 {n d h K : ℕ} (hn : 88 ≤ n) (hk : K ≤ 6586818670)
    (gap : (d:ℝ)/2^(h/306) + (quadCharge (n-d):ℝ)/(4*2^38) ≤
      10439860591*log 2 - 6586818670*log 3)
    (budget : 84 ≤ d → ∃ A, Plan 42 h A ∧ n*A < 84*K) : False := by
  have bound := gap.trans_lt gap21
  have hd : 84 ≤ d := by
    by_contra! hsmall
    have hc : 15 ≤ quadCharge (n-d) := by
      exact le_trans (show 15 ≤ quadCharge 5 by decide +kernel)
        (quadCharge_mono (by omega))
    have hc' : (15:ℝ) ≤ quadCharge (n-d) := by exact_mod_cast hc
    have hpos : (0:ℝ) ≤ (d:ℝ)/2^(h/306) := by positivity
    linarith only [bound,hc',hpos]
  have hh : 306*43 ≤ h := by
    by_contra! hlow
    have hx : (2:ℝ)^(h/306) ≤ 2^42 := pow_le_pow_right₀ (by norm_num) (by omega)
    have hd' : (84:ℝ) ≤ d := by exact_mod_cast hd
    have h1 : (84:ℝ)/2^42 ≤ (d:ℝ)/2^(h/306) :=
      (div_le_div_of_nonneg_right hd' (by positivity : (0:ℝ) ≤ 2^42)).trans
        (div_le_div_of_nonneg_left (by positivity) (by positivity) hx)
    have hpos : (0:ℝ) ≤ (quadCharge (n-d):ℝ)/(4*2^38) := by positivity
    linarith only [bound,h1,hpos]
  obtain ⟨A,hplan,ha⟩ := budget hd
  have hi := ideal_le hplan hh
  rw [show ideal 42 (306*43) = 17222719045 by decide +kernel] at hi
  have hm := Nat.mul_le_mul_right A hn
  omega

#print axioms impossible38
end PairBarrier
