import Triples

/-!
# Four successive odd runs: elimination, congruence, and integer growth bounds

Extends `Triples.lean` from 3 to 4 consecutive odd runs. No floor and no
periodicity are required. `quad_condition` produces the exact modular congruence
and the three integer growth bounds `(G1)–(G3)` (via `3^306 ≤ 2^485`) checked by
`QuadRectCheck`.
-/
namespace QuadRuns
open Cycles Terras TripleRuns
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 512

/-- Eliminate all three intermediate starts while retaining all three even-run lengths. -/
theorem eliminate4 {k m1 m2 l1 l2 l3 r s1 s2 t1 t2 t3 : ℕ}
    (h1 : 3 ^ k * r = 2 ^ l1 * t1 + 1) (ht1 : t1 + 1 = 2 ^ m1 * s1)
    (h2 : 3 ^ m1 * s1 = 2 ^ l2 * t2 + 1) (ht2 : t2 + 1 = 2 ^ m2 * s2)
    (h3 : 3 ^ m2 * s2 = 2 ^ l3 * t3 + 1) :
    3 ^ (k + m1 + m2) * r + 3 ^ (m1 + m2) * 2 ^ l1 +
        3 ^ m2 * 2 ^ (l1 + m1 + l2) + 2 ^ (l1 + m1 + l2 + m2 + l3) =
      3 ^ (m1 + m2) + 3 ^ m2 * 2 ^ (l1 + m1) + 2 ^ (l1 + m1 + l2 + m2) +
        2 ^ (l1 + m1 + l2 + m2 + l3) * (t3 + 1) := by
  have he3 := TripleRuns.eliminate h1 ht1 h2
  calc
    3 ^ (k + m1 + m2) * r + 3 ^ (m1 + m2) * 2 ^ l1 +
        3 ^ m2 * 2 ^ (l1 + m1 + l2) + 2 ^ (l1 + m1 + l2 + m2 + l3)
        = 3 ^ m2 * (3 ^ (k + m1) * r + 3 ^ m1 * 2 ^ l1 + 2 ^ (l1 + m1 + l2)) +
            2 ^ (l1 + m1 + l2 + m2 + l3) := by
              rw [pow_add 3 (k + m1) m2, pow_add 3 m1 m2]; ring
    _ = 3 ^ m2 * (3 ^ m1 + 2 ^ (l1 + m1) + 2 ^ (l1 + m1 + l2) * (t2 + 1)) +
          2 ^ (l1 + m1 + l2 + m2 + l3) := by rw [he3]
    _ = 3 ^ (m1 + m2) + 3 ^ m2 * 2 ^ (l1 + m1) +
          2 ^ (l1 + m1 + l2 + m2) * (3 ^ m2 * s2) + 2 ^ (l1 + m1 + l2 + m2 + l3) := by
            rw [ht2, pow_add 3 m1 m2, pow_add 2 (l1 + m1 + l2) m2]; ring
    _ = 3 ^ (m1 + m2) + 3 ^ m2 * 2 ^ (l1 + m1) + 2 ^ (l1 + m1 + l2 + m2) +
          2 ^ (l1 + m1 + l2 + m2 + l3) * (t3 + 1) := by
            rw [h3, pow_add 2 (l1 + m1 + l2 + m2) l3]; ring

/-- Modular 4-run congruence modulo `2^E` for any `E ≤ l1 + l2 + l3 + m1 + m2 + n`. -/
theorem residue4 {k m1 m2 l1 l2 l3 r s1 s2 t1 t2 t3 a E u0 u1 u2 n : ℕ}
    (ha : a ≤ k) (hE : E ≤ l1 + l2 + l3 + m1 + m2 + n)
    (h1 : 3 ^ k * r = 2 ^ l1 * t1 + 1) (ht1 : t1 + 1 = 2 ^ m1 * s1)
    (h2 : 3 ^ m1 * s1 = 2 ^ l2 * t2 + 1) (ht2 : t2 + 1 = 2 ^ m2 * s2)
    (h3 : 3 ^ m2 * s2 = 2 ^ l3 * t3 + 1) (hv : 2 ^ n ∣ t3 + 1)
    (hu0 : 3 ^ a * u0 ≡ 1 [MOD 2 ^ E])
    (hu1 : 3 ^ (a + m1) * u1 ≡ 2 ^ m1 [MOD 2 ^ E])
    (hu2 : 3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E]) :
    3 ^ (k - a) * r + u0 * 2 ^ l1 + u1 * 2 ^ (l1 + l2) + u2 * 2 ^ (l1 + l2 + l3) ≡
      u0 + u1 * 2 ^ l1 + u2 * 2 ^ (l1 + l2) [MOD 2 ^ E] := by
  have hdiv : 2 ^ E ∣ 2 ^ (l1 + m1 + l2 + m2 + l3) * (t3 + 1) := by
    apply dvd_trans (pow_dvd_pow 2 (show E ≤ (l1 + m1 + l2 + m2 + l3) + n by omega))
    rw [pow_add]
    exact Nat.mul_dvd_mul_left _ hv
  have eq := (Nat.modEq_zero_iff_dvd.mpr hdiv).add_left
    (3 ^ (m1 + m2) + 3 ^ m2 * 2 ^ (l1 + m1) + 2 ^ (l1 + m1 + l2 + m2))
  rw [← eliminate4 h1 ht1 h2 ht2 h3, add_zero] at eq
  have hu0' : 3 ^ (a + m1 + m2) * u0 ≡ 3 ^ (m1 + m2) [MOD 2 ^ E] := by
    rw [show a + m1 + m2 = a + (m1 + m2) by omega, pow_add, mul_comm (3 ^ a), mul_assoc]
    simpa only [mul_one] using hu0.mul_left (3 ^ (m1 + m2))
  have hu1' : 3 ^ (a + m1 + m2) * u1 ≡ 3 ^ m2 * 2 ^ m1 [MOD 2 ^ E] := by
    rw [pow_add, mul_comm (3 ^ (a + m1)), mul_assoc]
    exact hu1.mul_left (3 ^ m2)
  have hz : 3 ^ (a + m1 + m2) * (3 ^ (k - a) * r) = 3 ^ (k + m1 + m2) * r := by
    rw [← mul_assoc, ← pow_add, show a + m1 + m2 + (k - a) = k + m1 + m2 by omega]
  have hL := (((Nat.ModEq.refl (n := 2 ^ E) (3 ^ (k + m1 + m2) * r)).add
    (hu0'.mul_right (2 ^ l1))).add (hu1'.mul_right (2 ^ (l1 + l2)))).add
    (hu2.mul_right (2 ^ (l1 + l2 + l3)))
  have hR := (hu0'.add (hu1'.mul_right (2 ^ l1))).add (hu2.mul_right (2 ^ (l1 + l2)))
  have he1 : 3 ^ m2 * 2 ^ m1 * 2 ^ (l1 + l2) = 3 ^ m2 * 2 ^ (l1 + m1 + l2) := by
    rw [mul_assoc, ← pow_add, show m1 + (l1 + l2) = l1 + m1 + l2 by omega]
  have he2 : 2 ^ (m1 + m2) * 2 ^ (l1 + l2 + l3) = 2 ^ (l1 + m1 + l2 + m2 + l3) := by
    rw [← pow_add, show m1 + m2 + (l1 + l2 + l3) = l1 + m1 + l2 + m2 + l3 by omega]
  have he3 : 3 ^ m2 * 2 ^ m1 * 2 ^ l1 = 3 ^ m2 * 2 ^ (l1 + m1) := by
    rw [mul_assoc, ← pow_add, add_comm m1 l1]
  have he4 : 2 ^ (m1 + m2) * 2 ^ (l1 + l2) = 2 ^ (l1 + m1 + l2 + m2) := by
    rw [← pow_add, show m1 + m2 + (l1 + l2) = l1 + m1 + l2 + m2 by omega]
  rw [he1, he2] at hL
  rw [he3, he4] at hR
  apply Nat.ModEq.cancel_left_of_coprime
    (show Nat.Coprime (2 ^ E) (3 ^ (a + m1 + m2)) from Nat.Coprime.pow _ _ (by decide))
  simp only [mul_add, hz, ← mul_assoc]
  exact hL.trans (eq.trans hR.symm)

private lemma three_pow_306_le : (3 : ℕ) ^ 306 ≤ 2 ^ 485 := by decide +kernel

/-- Exact integer bound `3^b ≤ 2^⌈485b/306⌉` from `3^306 ≤ 2^485`. -/
theorem pow_three_le_two_pow (b : ℕ) : 3 ^ b ≤ 2 ^ ((485 * b + 305) / 306) := by
  set e := (485 * b + 305) / 306
  have hle : 485 * b ≤ 306 * e := by omega
  have hpow : (3 ^ b) ^ 306 ≤ (2 ^ e) ^ 306 := by
    calc
      (3 ^ b) ^ 306 = (3 ^ 306) ^ b := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≤ (2 ^ 485) ^ b := Nat.pow_le_pow_left three_pow_306_le b
      _ = 2 ^ (485 * b) := by rw [← pow_mul]
      _ ≤ 2 ^ (306 * e) := Nat.pow_le_pow_right (by decide) hle
      _ = (2 ^ e) ^ 306 := by rw [mul_comm 306 e, pow_mul]
  exact (Nat.pow_le_pow_iff_left (by decide : 306 ≠ 0)).mp hpow

private lemma two_pow_step_lt {l t X : ℕ} (ht : 1 ≤ t) (hX : 2 ^ l * t + 1 ≤ X) :
    2 ^ l * (t + 1) < 2 * X := by
  have h1 : 2 ^ l ≤ 2 ^ l * t := Nat.le_mul_of_pos_right _ ht
  rw [mul_add, mul_one]
  omega

/-- Necessary condition for four consecutive odd runs from `start y j < 2^B`
to total at least `H`, with the first length grouped in `[a, b]`. -/
theorem quad_condition {y j B H a b L : ℕ} (hy : y % 2 = 1) (hs : start y j < 2 ^ B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : H ≤ klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3)) :
    let m1 := klen y (j + 1)
    let m2 := klen y (j + 2)
    ∃ z q1 q2 q3 : ℕ, 0 < z ∧ z ≤ 3 ^ (b - a) * 2 ^ (B - b) ∧
      1 ≤ q1 ∧ q1 < q2 ∧ q2 < q3 ∧
      q1 + m1 ≤ (B - b) + (485 * b + 305) / 306 ∧
      q2 + (m1 + m2) ≤ (B - b) + (485 * (b + m1) + 305) / 306 + 1 ∧
      q3 + (H - b) ≤ (B - b) + (485 * (b + (m1 + m2)) + 305) / 306 + 2 ∧
      ∀ E u0 u1 u2 : ℕ, E ≤ H - b + min q3 L →
        3 ^ a * u0 ≡ 1 [MOD 2 ^ E] →
        3 ^ (a + m1) * u1 ≡ 2 ^ m1 [MOD 2 ^ E] →
        3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E] →
        z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
          u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ E] := by
  dsimp only
  obtain ⟨-, r, l1, hl1, hr, h1⟩ := TripleRuns.data hy j
  obtain ⟨-, s1, l2, hl2, ht1, h2⟩ := TripleRuns.data hy (j + 1)
  obtain ⟨-, s2, l3, hl3, ht2, h3⟩ := TripleRuns.data hy (j + 2)
  obtain ⟨-, v, _, _, hv, -⟩ := TripleRuns.data hy (j + 3)
  rw [show j + 1 + 1 = j + 2 by omega] at h2
  rw [show j + 2 + 1 = j + 3 by omega] at h3
  set k := klen y j
  set m1 := klen y (j + 1)
  set m2 := klen y (j + 2)
  set n := klen y (j + 3)
  have hr0 : 0 < r := by
    by_contra! h; rw [Nat.eq_zero_of_le_zero h, mul_zero] at hr; omega
  have hs10 : 1 ≤ s1 := by
    by_contra! h; rw [show s1 = 0 by omega, mul_zero] at ht1; omega
  have hs20 : 1 ≤ s2 := by
    by_contra! h; rw [show s2 = 0 by omega, mul_zero] at ht2; omega
  have hv0 : 1 ≤ v := by
    by_contra! h; rw [show v = 0 by omega, mul_zero] at hv; omega
  have ht1_pos : 1 ≤ start y (j + 1) := by have := start_odd hy (j + 1); omega
  have ht2_pos : 1 ≤ start y (j + 2) := by have := start_odd hy (j + 2); omega
  have ht3_pos : 1 ≤ start y (j + 3) := by have := start_odd hy (j + 3); omega
  have hr' : r ≤ 2 ^ (B - k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [← hr, ← pow_add, Nat.add_sub_of_le (hb.trans hB)]
    exact hs
  have hC0 : 2 ^ l1 * start y (j + 1) + 1 ≤ 3 ^ b * 2 ^ (B - b) := by
    rw [← h1]
    calc
      3 ^ k * r ≤ 3 ^ k * 2 ^ (B - k) := Nat.mul_le_mul_left _ hr'
      _ = 3 ^ k * (2 ^ (b - k) * 2 ^ (B - b)) := by
        rw [← pow_add, show b - k + (B - b) = B - k by omega]
      _ ≤ 3 ^ k * (3 ^ (b - k) * 2 ^ (B - b)) := by gcongr; norm_num
      _ = 3 ^ b * 2 ^ (B - b) := by rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hb]
  -- (G1): 2^(l1 + m1) * s1 < 2 * C0
  have hG1_mul : 2 ^ (l1 + m1) * s1 < 2 * (3 ^ b * 2 ^ (B - b)) := by
    rw [pow_add, mul_assoc, ← ht1]
    exact two_pow_step_lt ht1_pos hC0
  -- (G2): 2^(l1 + l2 + m1 + m2) * s2 < 4 * C0 * 3^m1
  have hG2_mul : 2 ^ (l1 + l2 + (m1 + m2)) * s2 < 4 * (3 ^ (b + m1) * 2 ^ (B - b)) := by
    have hstep2 : 2 ^ l2 * (start y (j + 2) + 1) < 2 * (3 ^ m1 * s1) :=
      two_pow_step_lt ht2_pos (h2 ▸ le_rfl)
    calc
      2 ^ (l1 + l2 + (m1 + m2)) * s2
          = 2 ^ (l1 + m1) * (2 ^ l2 * (2 ^ m2 * s2)) := by
              rw [show l1 + l2 + (m1 + m2) = (l1 + m1) + (l2 + m2) by omega,
                  pow_add, pow_add]; ring
      _ = 2 ^ (l1 + m1) * (2 ^ l2 * (start y (j + 2) + 1)) := by rw [← ht2]
      _ < 2 ^ (l1 + m1) * (2 * (3 ^ m1 * s1)) :=
            Nat.mul_lt_mul_of_pos_left hstep2 (Nat.two_pow_pos _)
      _ = 2 * 3 ^ m1 * (2 ^ (l1 + m1) * s1) := by ring
      _ < 2 * 3 ^ m1 * (2 * (3 ^ b * 2 ^ (B - b))) :=
            Nat.mul_lt_mul_of_pos_left hG1_mul (by positivity)
      _ = 4 * (3 ^ (b + m1) * 2 ^ (B - b)) := by rw [pow_add]; ring
  -- (G3): 2^(l1 + l2 + l3 + m1 + m2 + n) * v < 8 * C0 * 3^(m1 + m2)
  have hG3_mul :
      2 ^ (l1 + l2 + l3 + (m1 + m2) + n) * v < 8 * (3 ^ (b + (m1 + m2)) * 2 ^ (B - b)) := by
    have hstep3 : 2 ^ l3 * (start y (j + 3) + 1) < 2 * (3 ^ m2 * s2) :=
      two_pow_step_lt ht3_pos (h3 ▸ le_rfl)
    calc
      2 ^ (l1 + l2 + l3 + (m1 + m2) + n) * v
          = 2 ^ (l1 + l2 + (m1 + m2)) * (2 ^ l3 * (2 ^ n * v)) := by
              rw [show l1 + l2 + l3 + (m1 + m2) + n =
                    (l1 + l2 + (m1 + m2)) + (l3 + n) by omega,
                  pow_add, pow_add]; ring
      _ = 2 ^ (l1 + l2 + (m1 + m2)) * (2 ^ l3 * (start y (j + 3) + 1)) := by rw [← hv]
      _ < 2 ^ (l1 + l2 + (m1 + m2)) * (2 * (3 ^ m2 * s2)) :=
            Nat.mul_lt_mul_of_pos_left hstep3 (Nat.two_pow_pos _)
      _ = 2 * 3 ^ m2 * (2 ^ (l1 + l2 + (m1 + m2)) * s2) := by ring
      _ < 2 * 3 ^ m2 * (4 * (3 ^ (b + m1) * 2 ^ (B - b))) :=
            Nat.mul_lt_mul_of_pos_left hG2_mul (by positivity)
      _ = 8 * (3 ^ (b + (m1 + m2)) * 2 ^ (B - b)) := by
            rw [show b + (m1 + m2) = (b + m1) + m2 by omega, pow_add]; ring
  have hlog : ∀ e : ℕ, 3 ^ e * 2 ^ (B - b) ≤ 2 ^ ((B - b) + (485 * e + 305) / 306) := by
    intro e
    rw [pow_add, mul_comm (2 ^ (B - b))]
    exact Nat.mul_le_mul_right _ (pow_three_le_two_pow e)
  have hG1 : l1 + m1 ≤ (B - b) + (485 * b + 305) / 306 := by
    have hlt : 2 ^ (l1 + m1) < 2 ^ ((B - b) + (485 * b + 305) / 306 + 1) := by
      calc
        2 ^ (l1 + m1) ≤ 2 ^ (l1 + m1) * s1 := Nat.le_mul_of_pos_right _ hs10
        _ < 2 * (3 ^ b * 2 ^ (B - b)) := hG1_mul
        _ ≤ 2 * 2 ^ ((B - b) + (485 * b + 305) / 306) := Nat.mul_le_mul_left 2 (hlog b)
        _ = 2 ^ ((B - b) + (485 * b + 305) / 306 + 1) := by rw [pow_succ']
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  have hG2 : (l1 + l2) + (m1 + m2) ≤ (B - b) + (485 * (b + m1) + 305) / 306 + 1 := by
    have hlt : 2 ^ ((l1 + l2) + (m1 + m2)) <
        2 ^ ((B - b) + (485 * (b + m1) + 305) / 306 + 2) := by
      calc
        2 ^ ((l1 + l2) + (m1 + m2)) ≤ 2 ^ ((l1 + l2) + (m1 + m2)) * s2 :=
          Nat.le_mul_of_pos_right _ hs20
        _ < 4 * (3 ^ (b + m1) * 2 ^ (B - b)) := hG2_mul
        _ ≤ 4 * 2 ^ ((B - b) + (485 * (b + m1) + 305) / 306) :=
          Nat.mul_le_mul_left 4 (hlog (b + m1))
        _ = 2 ^ ((B - b) + (485 * (b + m1) + 305) / 306 + 2) := by
          rw [pow_add]; ring
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  have hG3 : (l1 + l2 + l3) + (H - b) ≤ (B - b) + (485 * (b + (m1 + m2)) + 305) / 306 + 2 := by
    have hlt : 2 ^ ((l1 + l2 + l3) + (H - b)) <
        2 ^ ((B - b) + (485 * (b + (m1 + m2)) + 305) / 306 + 3) := by
      calc
        2 ^ ((l1 + l2 + l3) + (H - b))
            ≤ 2 ^ (l1 + l2 + l3 + (m1 + m2) + n) :=
              Nat.pow_le_pow_right (by decide) (by omega)
        _ ≤ 2 ^ (l1 + l2 + l3 + (m1 + m2) + n) * v :=
              Nat.le_mul_of_pos_right _ hv0
        _ < 8 * (3 ^ (b + (m1 + m2)) * 2 ^ (B - b)) := hG3_mul
        _ ≤ 8 * 2 ^ ((B - b) + (485 * (b + (m1 + m2)) + 305) / 306) :=
              Nat.mul_le_mul_left 8 (hlog (b + (m1 + m2)))
        _ = 2 ^ ((B - b) + (485 * (b + (m1 + m2)) + 305) / 306 + 3) := by
              rw [pow_add]; ring
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  refine ⟨3 ^ (k - a) * r, l1, l1 + l2, l1 + l2 + l3, by positivity, ?_,
    hl1, by omega, by omega, hG1, hG2, hG3, ?_⟩
  · calc
      3 ^ (k - a) * r ≤ 3 ^ (k - a) * 2 ^ (B - k) := Nat.mul_le_mul_left _ hr'
      _ = 3 ^ (k - a) * (2 ^ (b - k) * 2 ^ (B - b)) := by
        rw [← pow_add, show b - k + (B - b) = B - k by omega]
      _ ≤ 3 ^ (k - a) * (3 ^ (b - k) * 2 ^ (B - b)) := by gcongr; norm_num
      _ = 3 ^ (b - a) * 2 ^ (B - b) := by
        rw [← mul_assoc, ← pow_add, show k - a + (b - k) = b - a by omega]
  · intro E u0 u1 u2 hE hu0 hu1 hu2
    exact residue4 (n := n) ha (by omega) h1 ht1 h2 ht2 h3 ⟨v, hv⟩ hu0 hu1 hu2

#print axioms eliminate4
#print axioms residue4
#print axioms quad_condition
end QuadRuns
