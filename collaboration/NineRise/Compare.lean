import NineRise.Layers

/-! The determinant-one comparisons for n = s + 69. The common upper
bound 105 on n is used only where rounding up is harmless. -/
namespace NineRise
open Cycles Terras RunBridge Suffix Finset Trade Real
set_option maxRecDepth 40000
set_option maxHeartbeats 12000000
set_option exponentiation.threshold 40000

open ShapeStep

def D (s j : ℕ) := 59 + shift74 s (j-7)
def A (s j : ℕ) := 47 + shift74 s (j-3)
def cheaper (s : ℕ) (f : ℕ → ℕ) (j : ℕ) := min (f j) (shift74 s j)

variable {y p s : ℕ}

theorem splitCases (hy : y%2=1) (hu : Unreachable (2^38-1) y)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hm : 98 ≤ runs p y) (hn : runs p y ≤ s+69) (hs : 33 ≤ s) (ht : s ≤ 36)
    (E : Envelope y 46 (D s)) :
    72057431991 ≤ oddCount p y ∨ p = 10439860591 ∧ oddCount p y = 6586818670 := by
  have hN : 1024 ≤ 2^38 := by decide
  have h16 : 16 ≤ 2^38 := by decide
  have hn' : runs p y ≤ 105 := by omega
  have hodd := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨hl,hu2,hl3,hh⟩ := log_two_three_55
  have k0 := sharpen hy hp hc he hN hu hn' hodd E
    0 272500658 171928773 357638239 225644606 rfl (by decide +kernel)
  have h0 := sharp_gap (d:=62) hy hp hc he h16 hu (Nat.two_pow_pos 46)
    (by omega) hn' k0 (cap E (by interval_cases s <;> decide +kernel))
  have shapes : 72057431991 ≤ oddCount p y ∨
      ∃ r : ℕ, 1 ≤ r ∧ r < 10 ∧ p = r*10439860591 ∧ oddCount p y = r*6586818670 := by
    refine jump_or_multiple (A:=10439860591) (B:=6586818670)
      (C:=103768467013) (D:=65470613321) (R:=10)
      (by decide +kernel) (by decide +kernel) hodd ?_ (sub_pos.mpr hg) ?_
    · unfold gap; push_cast; linarith only [hu2,hl3]
    rw [show arcCharge (105-62) = 8472 by decide +kernel] at h0
    unfold gap; norm_num at h0 ⊢; linarith only [hl,hh,h0]
  rcases shapes with big | ⟨r,h1,h10,ep,ek⟩
  · exact Or.inl big
  by_cases hr : r=1
  · subst r; simp only [one_mul] at ep ek; exact Or.inr ⟨ep,ek⟩
  have hK : D s (s+62) + D s ((s+69)/2) < oddCount p y := by
    have test : D s (s+62) + D s ((s+69)/2) < 2*6586818670 := by
      interval_cases s <;> decide +kernel
    omega
  have g := cut_gap (d:=s+62) hy hp hc he h16 hu hn (by omega) E hK
  rw [show s+69-(s+62)=7 by omega, show arcCharge 7 = 1488 by decide +kernel, ek,ep] at g
  have bound : (↑(s+62:ℕ):ℝ) ≤ 98 := by exact_mod_cast (show s+62 ≤ 98 by omega)
  have v : (278/100:ℝ) / 2^38 < 10439860591 * log 2 - 6586818670 * log 3 := by
    linarith only [hl,hh]
  have two : (2:ℝ) ≤ r := by exact_mod_cast (show 2 ≤ r by omega)
  have gv := mul_le_mul_of_nonneg_right two (by linarith only [v] :
    0 ≤ (10439860591:ℝ) * log 2 - 6586818670 * log 3)
  norm_num at g bound
  exfalso
  linarith only [v,gv,g,bound]

theorem cheaperEnv {B : ℕ} {f : ℕ → ℕ} (e : Envelope y B f) (b : B ≤ 74)
    (Z : Envelope y 74 (shift74 s)) : Envelope y B (cheaper s f) := by
  intro i j h
  exact le_min (e i j h) (Z i j (h.trans_le (Nat.pow_le_pow_right (by decide) b)))

theorem single (seven : Seven) (nine : Cover) (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ s+69)
    (hs : 33 ≤ s) (ht : s ≤ 36) (Z : Envelope y 74 (shift74 s))
    (E : Envelope y 46 (D s)) (F : Envelope y 49 (A s))
    (ep : p = 10439860591) (ek : oddCount p y = 6586818670) : False := by
  have Z64 : Envelope y 64 (shift74 s) := fun i j h => Z i j (h.trans (by decide))
  have z := landed (t:=13) hy hp hc he hn ep le_rfl Z64 (by omega)
    (by rw [ek]; interval_cases s <;> decide +kernel)
  have a := landed (t:=10) hy hp hc he hn ep (by decide : 49 ≤ 64)
    (cheaperEnv F (by decide) Z) (by omega) (by rw [ek]; interval_cases s <;> decide +kernel)
  have d := landed (t:=6) hy hp hc he hn ep (by decide : 46 ≤ 64)
    (cheaperEnv E (by decide) Z) (by omega) (by rw [ek]; interval_cases s <;> decide +kernel)
  have j := clearSix seven nine hy hu hp hc he hm hn (by omega) Z ep ek d
  have g := singleGap hy hu hp hc he hm (by omega) j d a z
  rw [ek,ep] at g
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  unfold gap at g
  norm_num at g
  linarith only [hl,hh,g]
end NineRise
