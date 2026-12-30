import StridePair

/-! A pair of rows whose strides are commensurable. One inverse at the
larger precision supplies both rows, even when the second stride is a
multiple of the first. -/
namespace Suffix.Stride
open ScalePair
set_option maxHeartbeats 15000000

def seeded (t H G u : ℕ) : Bool :=
  let z := power 3 (t-1)
  decide (0 < t ∧ 2 ≤ G ∧ G*t < H ∧ 485*t ≤ 306*(H-1-G*t) ∧
    z < power 2 (bitGuess (t-1))) &&
  scan t H G (3*u) (G-1) 1 u

theorem seeded_sound {t H G u : ℕ} (hu : u < 2^(cut t H 1))
    (hi : 3^(t+1)*u ≡ 1 [MOD 2^(cut t H 1)]) (h : seeded t H G u = true) :
    row (G*t) H G = true := by
  have hp := h
  simp only [seeded, Bool.and_eq_true, decide_eq_true_eq] at hp
  obtain ⟨⟨ht,hg,hh,_⟩,_⟩ := hp
  have hd : 0 < cut t H 1 := Nat.sub_pos_of_lt ((Nat.mul_le_mul_right t hg).trans_lt hh)
  have he : power 3 (t-1)*9 = 3^(t+1) := by
    rw [power_eq,show (9:ℕ) = 3^2 by decide, ← pow_add, show t-1+2=t+1 by omega]
  apply sound
  unfold check
  dsimp only
  rw [he, inv_eq, canonical hd hu hi]
  exact h

def joint (t m H G J F : ℕ) : Bool :=
  let a := cut t H 1
  let b := cut ((m+1)*t) J 1
  let D := max a b
  let u := inv (power 3 (t+1)) D (D.log2+1)
  let v := (3*u)^m * u
  decide (0 < D) &&
    seeded t H G (u &&& (power 2 a - 1)) &&
    seeded ((m+1)*t) J F (v &&& (power 2 b - 1))

/-- The factor 3 removes the extra 1 in the exponent t+1 each time. -/
theorem multiple {t D u : ℕ} (h : 3^(t+1)*u ≡ 1 [MOD 2^D]) (m : ℕ) :
    3^((m+1)*t+1) * ((3*u)^m * u) ≡ 1 [MOD 2^D] := by
  have h' := h.pow (m+1)
  rw [one_pow, mul_pow, ← pow_mul] at h'
  rw [mul_pow, mul_assoc (3^m), ← pow_succ, ← mul_assoc, ← pow_add,
    show (m+1)*t+1+m=(t+1)*(m+1) by ring]
  exact h'

theorem joint_sound {t m H G J F : ℕ} (h : joint t m H G J F = true) :
    row (G*t) H G = true ∧ row (F*((m+1)*t)) J F = true := by
  simp only [joint,power_eq,inv_eq,Nat.and_two_pow_sub_one_eq_mod,Bool.and_eq_true,
    decide_eq_true_eq] at h
  obtain ⟨⟨hd,h₁⟩,h₂⟩ := h
  let a := cut t H 1
  let b := cut ((m+1)*t) J 1
  let D := max a b
  have ho : (3:ℕ)^(t+1) ≡ 1 [MOD 2] := by
    simpa only [one_pow] using (show (3:ℕ) ≡ 1 [MOD 2] by decide).pow (t+1)
  have hi := inverse ho hd (D.log2+1)
  rw [min_eq_left (show D ≤ 2^(D.log2+1) from Nat.lt_log2_self.le)] at hi
  have ha : 2^a ∣ (2:ℕ)^D := pow_dvd_pow _ (le_max_left _ _)
  have hb : 2^b ∣ (2:ℕ)^D := pow_dvd_pow _ (le_max_right _ _)
  refine ⟨seeded_sound (Nat.mod_lt _ (Nat.two_pow_pos _)) ?_ h₁,
    seeded_sound (Nat.mod_lt _ (Nat.two_pow_pos _)) ?_ h₂⟩
  · exact ((Nat.mod_modEq _ _).mul_left _).trans (hi.of_dvd ha)
  · exact ((Nat.mod_modEq _ _).mul_left _).trans ((multiple hi m).of_dvd hb)

#print axioms joint_sound
end Suffix.Stride
