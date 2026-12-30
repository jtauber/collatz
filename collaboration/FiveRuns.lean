import QuadRuns

/-!
# Five successive odd runs with fractional cutoff: elimination, congruence, and growth bounds

Extends `QuadRuns.lean` from 4 to 5 consecutive odd runs and generalizes the height cutoff
from `2 ^ B` to `C * 2 ^ B` (with `C ≤ 3 ^ c3`, covering both `C = 1, c3 = 0` and
`C = 9, c3 = 2` for `RunBridge.FiveCut : x < 9 * 2 ^ 119`). Exposes the exact odd quotient
`r` (`start y j + 1 = 2 ^ k * r`) so sparse congruence hits can recover `start y j` uniquely
when `T < 2 ^ E`.
-/
namespace FiveRuns
open Cycles Terras TripleRuns QuadRuns
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 512

/-- Eliminate all four intermediate starts while retaining all four even-run lengths. -/
theorem eliminate5 {k m1 m2 m3 l1 l2 l3 l4 r s1 s2 s3 t1 t2 t3 t4 : ℕ}
    (h1 : 3 ^ k * r = 2 ^ l1 * t1 + 1) (ht1 : t1 + 1 = 2 ^ m1 * s1)
    (h2 : 3 ^ m1 * s1 = 2 ^ l2 * t2 + 1) (ht2 : t2 + 1 = 2 ^ m2 * s2)
    (h3 : 3 ^ m2 * s2 = 2 ^ l3 * t3 + 1) (ht3 : t3 + 1 = 2 ^ m3 * s3)
    (h4 : 3 ^ m3 * s3 = 2 ^ l4 * t4 + 1) :
    3 ^ (k + m1 + m2 + m3) * r + 3 ^ (m1 + m2 + m3) * 2 ^ l1 +
        3 ^ (m2 + m3) * 2 ^ (l1 + m1 + l2) +
        3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2 + l3) +
        2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) =
      3 ^ (m1 + m2 + m3) + 3 ^ (m2 + m3) * 2 ^ (l1 + m1) +
        3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2) +
        2 ^ (l1 + m1 + l2 + m2 + l3 + m3) +
        2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) * (t4 + 1) := by
  have he4 := QuadRuns.eliminate4 h1 ht1 h2 ht2 h3
  calc
    3 ^ (k + m1 + m2 + m3) * r + 3 ^ (m1 + m2 + m3) * 2 ^ l1 +
        3 ^ (m2 + m3) * 2 ^ (l1 + m1 + l2) +
        3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2 + l3) +
        2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4)
        = 3 ^ m3 * (3 ^ (k + m1 + m2) * r + 3 ^ (m1 + m2) * 2 ^ l1 +
            3 ^ m2 * 2 ^ (l1 + m1 + l2) + 2 ^ (l1 + m1 + l2 + m2 + l3)) +
            2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) := by
              rw [pow_add 3 (k + m1 + m2) m3, pow_add 3 (m1 + m2) m3, pow_add 3 m2 m3]; ring
    _ = 3 ^ m3 * (3 ^ (m1 + m2) + 3 ^ m2 * 2 ^ (l1 + m1) + 2 ^ (l1 + m1 + l2 + m2) +
            2 ^ (l1 + m1 + l2 + m2 + l3) * (t3 + 1)) +
          2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) := by rw [he4]
    _ = 3 ^ (m1 + m2 + m3) + 3 ^ (m2 + m3) * 2 ^ (l1 + m1) +
          3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2) +
          2 ^ (l1 + m1 + l2 + m2 + l3 + m3) * (3 ^ m3 * s3) +
          2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) := by
            rw [ht3, pow_add 3 (m1 + m2) m3, pow_add 3 m2 m3,
                pow_add 2 (l1 + m1 + l2 + m2 + l3) m3]; ring
    _ = 3 ^ (m1 + m2 + m3) + 3 ^ (m2 + m3) * 2 ^ (l1 + m1) +
          3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2) +
          2 ^ (l1 + m1 + l2 + m2 + l3 + m3) +
          2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) * (t4 + 1) := by
            rw [h4, pow_add 2 (l1 + m1 + l2 + m2 + l3 + m3) l4]; ring

/-- Modular 5-run congruence modulo `2 ^ E` for any `E ≤ l1 + l2 + l3 + l4 + m1 + m2 + m3 + n`. -/
theorem residue5 {k m1 m2 m3 l1 l2 l3 l4 r s1 s2 s3 t1 t2 t3 t4 a E u0 u1 u2 u3 n : ℕ}
    (ha : a ≤ k) (hE : E ≤ l1 + l2 + l3 + l4 + m1 + m2 + m3 + n)
    (h1 : 3 ^ k * r = 2 ^ l1 * t1 + 1) (ht1 : t1 + 1 = 2 ^ m1 * s1)
    (h2 : 3 ^ m1 * s1 = 2 ^ l2 * t2 + 1) (ht2 : t2 + 1 = 2 ^ m2 * s2)
    (h3 : 3 ^ m2 * s2 = 2 ^ l3 * t3 + 1) (ht3 : t3 + 1 = 2 ^ m3 * s3)
    (h4 : 3 ^ m3 * s3 = 2 ^ l4 * t4 + 1) (hv : 2 ^ n ∣ t4 + 1)
    (hu0 : 3 ^ a * u0 ≡ 1 [MOD 2 ^ E])
    (hu1 : 3 ^ (a + m1) * u1 ≡ 2 ^ m1 [MOD 2 ^ E])
    (hu2 : 3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E])
    (hu3 : 3 ^ (a + m1 + m2 + m3) * u3 ≡ 2 ^ (m1 + m2 + m3) [MOD 2 ^ E]) :
    3 ^ (k - a) * r + u0 * 2 ^ l1 + u1 * 2 ^ (l1 + l2) +
        u2 * 2 ^ (l1 + l2 + l3) + u3 * 2 ^ (l1 + l2 + l3 + l4) ≡
      u0 + u1 * 2 ^ l1 + u2 * 2 ^ (l1 + l2) + u3 * 2 ^ (l1 + l2 + l3) [MOD 2 ^ E] := by
  have hdiv : 2 ^ E ∣ 2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) * (t4 + 1) := by
    apply dvd_trans
      (pow_dvd_pow 2 (show E ≤ (l1 + m1 + l2 + m2 + l3 + m3 + l4) + n by omega))
    rw [pow_add]
    exact Nat.mul_dvd_mul_left _ hv
  have eq := (Nat.modEq_zero_iff_dvd.mpr hdiv).add_left
    (3 ^ (m1 + m2 + m3) + 3 ^ (m2 + m3) * 2 ^ (l1 + m1) +
      3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2) + 2 ^ (l1 + m1 + l2 + m2 + l3 + m3))
  rw [← eliminate5 h1 ht1 h2 ht2 h3 ht3 h4, add_zero] at eq
  have hu0' : 3 ^ (a + m1 + m2 + m3) * u0 ≡ 3 ^ (m1 + m2 + m3) [MOD 2 ^ E] := by
    rw [show a + m1 + m2 + m3 = a + (m1 + m2 + m3) by omega, pow_add, mul_comm (3 ^ a), mul_assoc]
    simpa only [mul_one] using hu0.mul_left (3 ^ (m1 + m2 + m3))
  have hu1' : 3 ^ (a + m1 + m2 + m3) * u1 ≡ 3 ^ (m2 + m3) * 2 ^ m1 [MOD 2 ^ E] := by
    rw [show a + m1 + m2 + m3 = (a + m1) + (m2 + m3) by omega, pow_add,
        mul_comm (3 ^ (a + m1)), mul_assoc]
    exact hu1.mul_left (3 ^ (m2 + m3))
  have hu2' : 3 ^ (a + m1 + m2 + m3) * u2 ≡ 3 ^ m3 * 2 ^ (m1 + m2) [MOD 2 ^ E] := by
    rw [pow_add, mul_comm (3 ^ (a + m1 + m2)), mul_assoc]
    exact hu2.mul_left (3 ^ m3)
  have hz : 3 ^ (a + m1 + m2 + m3) * (3 ^ (k - a) * r) = 3 ^ (k + m1 + m2 + m3) * r := by
    rw [← mul_assoc, ← pow_add, show a + m1 + m2 + m3 + (k - a) = k + m1 + m2 + m3 by omega]
  have hL := ((((Nat.ModEq.refl (n := 2 ^ E) (3 ^ (k + m1 + m2 + m3) * r)).add
    (hu0'.mul_right (2 ^ l1))).add (hu1'.mul_right (2 ^ (l1 + l2)))).add
    (hu2'.mul_right (2 ^ (l1 + l2 + l3)))).add (hu3.mul_right (2 ^ (l1 + l2 + l3 + l4)))
  have hR := ((hu0'.add (hu1'.mul_right (2 ^ l1))).add
    (hu2'.mul_right (2 ^ (l1 + l2)))).add (hu3.mul_right (2 ^ (l1 + l2 + l3)))
  have he1 : 3 ^ (m2 + m3) * 2 ^ m1 * 2 ^ (l1 + l2) = 3 ^ (m2 + m3) * 2 ^ (l1 + m1 + l2) := by
    rw [mul_assoc, ← pow_add, show m1 + (l1 + l2) = l1 + m1 + l2 by omega]
  have he2 : 3 ^ m3 * 2 ^ (m1 + m2) * 2 ^ (l1 + l2 + l3) =
      3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2 + l3) := by
    rw [mul_assoc, ← pow_add, show m1 + m2 + (l1 + l2 + l3) = l1 + m1 + l2 + m2 + l3 by omega]
  have he3 : 2 ^ (m1 + m2 + m3) * 2 ^ (l1 + l2 + l3 + l4) =
      2 ^ (l1 + m1 + l2 + m2 + l3 + m3 + l4) := by
    rw [← pow_add,
        show m1 + m2 + m3 + (l1 + l2 + l3 + l4) = l1 + m1 + l2 + m2 + l3 + m3 + l4 by omega]
  have he4 : 3 ^ (m2 + m3) * 2 ^ m1 * 2 ^ l1 = 3 ^ (m2 + m3) * 2 ^ (l1 + m1) := by
    rw [mul_assoc, ← pow_add, add_comm m1 l1]
  have he5 : 3 ^ m3 * 2 ^ (m1 + m2) * 2 ^ (l1 + l2) = 3 ^ m3 * 2 ^ (l1 + m1 + l2 + m2) := by
    rw [mul_assoc, ← pow_add, show m1 + m2 + (l1 + l2) = l1 + m1 + l2 + m2 by omega]
  have he6 : 2 ^ (m1 + m2 + m3) * 2 ^ (l1 + l2 + l3) =
      2 ^ (l1 + m1 + l2 + m2 + l3 + m3) := by
    rw [← pow_add, show m1 + m2 + m3 + (l1 + l2 + l3) = l1 + m1 + l2 + m2 + l3 + m3 by omega]
  rw [he1, he2, he3] at hL
  rw [he4, he5, he6] at hR
  apply Nat.ModEq.cancel_left_of_coprime
    (show Nat.Coprime (2 ^ E) (3 ^ (a + m1 + m2 + m3)) from Nat.Coprime.pow _ _ (by decide))
  simp only [mul_add, hz, ← mul_assoc]
  exact hL.trans (eq.trans hR.symm)

private lemma two_pow_step_lt {l t X : ℕ} (ht : 1 ≤ t) (hX : 2 ^ l * t + 1 ≤ X) :
    2 ^ l * (t + 1) < 2 * X := by
  have h1 : 2 ^ l ≤ 2 ^ l * t := Nat.le_mul_of_pos_right _ ht
  rw [mul_add, mul_one]
  omega

/-- Necessary condition for five consecutive odd runs from `start y j < C * 2 ^ B`
(with `C ≤ 3 ^ c3`) to total at least `H`, with the first run length grouped in `[a, b]`.
Exposes the exact odd quotient `r` (`start y j + 1 = 2 ^ k * r`) so sparse congruence hits
can uniquely recover `start y j` whenever `T < 2 ^ E`. -/
theorem five_condition {y j C c3 B H a b : ℕ} (hy : y % 2 = 1)
    (hC : C ≤ 3 ^ c3) (hs : start y j < C * 2 ^ B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : H ≤ klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) + klen y (j + 4)) :
    let k := klen y j
    let m1 := klen y (j + 1)
    let m2 := klen y (j + 2)
    let m3 := klen y (j + 3)
    ∃ r q1 q2 q3 q4 : ℕ,
      r % 2 = 1 ∧ start y j + 1 = 2 ^ k * r ∧
      0 < 3 ^ (k - a) * r ∧ 3 ^ (k - a) * r ≤ C * 3 ^ (b - a) * 2 ^ (B - b) ∧
      1 ≤ q1 ∧ q1 < q2 ∧ q2 < q3 ∧ q3 < q4 ∧
      q1 + m1 ≤ (B - b) + (485 * (b + c3) + 305) / 306 ∧
      q2 + (m1 + m2) ≤ (B - b) + (485 * (b + c3 + m1) + 305) / 306 + 1 ∧
      q3 + (m1 + m2 + m3) ≤ (B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306 + 2 ∧
      q4 + (H - b) ≤ (B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306 + 3 ∧
      ∀ E u0 u1 u2 u3 : ℕ, E ≤ H - b + q4 →
        3 ^ a * u0 ≡ 1 [MOD 2 ^ E] →
        3 ^ (a + m1) * u1 ≡ 2 ^ m1 [MOD 2 ^ E] →
        3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E] →
        3 ^ (a + m1 + m2 + m3) * u3 ≡ 2 ^ (m1 + m2 + m3) [MOD 2 ^ E] →
        3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
          u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ E] := by
  dsimp only
  obtain ⟨-, r, l1, hl1, hr, h1⟩ := TripleRuns.data hy j
  obtain ⟨-, s1, l2, hl2, ht1, h2⟩ := TripleRuns.data hy (j + 1)
  obtain ⟨-, s2, l3, hl3, ht2, h3⟩ := TripleRuns.data hy (j + 2)
  obtain ⟨-, s3, l4, hl4, ht3, h4⟩ := TripleRuns.data hy (j + 3)
  obtain ⟨-, v, _, _, hv, -⟩ := TripleRuns.data hy (j + 4)
  rw [show j + 1 + 1 = j + 2 by omega] at h2
  rw [show j + 2 + 1 = j + 3 by omega] at h3
  rw [show j + 3 + 1 = j + 4 by omega] at h4
  set k := klen y j
  set m1 := klen y (j + 1)
  set m2 := klen y (j + 2)
  set m3 := klen y (j + 3)
  set n := klen y (j + 4)
  have hr_odd : r % 2 = 1 := by
    have he : 2 ^ l1 % 2 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self _ (by omega))
    have e := congrArg (fun x : ℕ => x % 2) h1
    rw [Nat.mul_mod, Nat.pow_mod 3, Nat.add_mod, Nat.mul_mod (2 ^ l1), he] at e
    simpa using e
  have hr0 : 0 < r := by omega
  have hs10 : 1 ≤ s1 := by
    by_contra! h; rw [show s1 = 0 by omega, mul_zero] at ht1; omega
  have hs20 : 1 ≤ s2 := by
    by_contra! h; rw [show s2 = 0 by omega, mul_zero] at ht2; omega
  have hs30 : 1 ≤ s3 := by
    by_contra! h; rw [show s3 = 0 by omega, mul_zero] at ht3; omega
  have hv0 : 1 ≤ v := by
    by_contra! h; rw [show v = 0 by omega, mul_zero] at hv; omega
  have ht1_pos : 1 ≤ start y (j + 1) := by have := start_odd hy (j + 1); omega
  have ht2_pos : 1 ≤ start y (j + 2) := by have := start_odd hy (j + 2); omega
  have ht3_pos : 1 ≤ start y (j + 3) := by have := start_odd hy (j + 3); omega
  have ht4_pos : 1 ≤ start y (j + 4) := by have := start_odd hy (j + 4); omega
  have hr' : r ≤ C * 2 ^ (B - k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [← hr, mul_left_comm, ← pow_add, Nat.add_sub_of_le (hb.trans hB)]
    exact hs
  have hC0_exact : 2 ^ l1 * start y (j + 1) + 1 ≤ C * 3 ^ b * 2 ^ (B - b) := by
    rw [← h1]
    calc
      3 ^ k * r ≤ 3 ^ k * (C * 2 ^ (B - k)) := Nat.mul_le_mul_left _ hr'
      _ = C * (3 ^ k * (2 ^ (b - k) * 2 ^ (B - b))) := by
        rw [← pow_add, show b - k + (B - b) = B - k by omega]; ring
      _ ≤ C * (3 ^ k * (3 ^ (b - k) * 2 ^ (B - b))) := by gcongr; norm_num
      _ = C * 3 ^ b * 2 ^ (B - b) := by
        rw [← mul_assoc (3 ^ k), ← pow_add, Nat.add_sub_of_le hb]; ring
  have hC0 : 2 ^ l1 * start y (j + 1) + 1 ≤ 3 ^ (b + c3) * 2 ^ (B - b) := by
    calc
      2 ^ l1 * start y (j + 1) + 1 ≤ C * 3 ^ b * 2 ^ (B - b) := hC0_exact
      _ ≤ 3 ^ c3 * 3 ^ b * 2 ^ (B - b) := by gcongr
      _ = 3 ^ (b + c3) * 2 ^ (B - b) := by rw [← pow_add, add_comm c3 b]
  -- (G1): 2^(l1 + m1) * s1 < 2 * C0
  have hG1_mul : 2 ^ (l1 + m1) * s1 < 2 * (3 ^ (b + c3) * 2 ^ (B - b)) := by
    rw [pow_add, mul_assoc, ← ht1]
    exact two_pow_step_lt ht1_pos hC0
  -- (G2): 2^(l1 + l2 + m1 + m2) * s2 < 4 * C0 * 3^m1
  have hG2_mul : 2 ^ (l1 + l2 + (m1 + m2)) * s2 < 4 * (3 ^ (b + c3 + m1) * 2 ^ (B - b)) := by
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
      _ < 2 * 3 ^ m1 * (2 * (3 ^ (b + c3) * 2 ^ (B - b))) :=
            Nat.mul_lt_mul_of_pos_left hG1_mul (by positivity)
      _ = 4 * (3 ^ (b + c3 + m1) * 2 ^ (B - b)) := by rw [pow_add]; ring
  -- (G3): 2^(l1 + l2 + l3 + m1 + m2 + m3) * s3 < 8 * C0 * 3^(m1 + m2)
  have hG3_mul :
      2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * s3 <
        8 * (3 ^ (b + c3 + (m1 + m2)) * 2 ^ (B - b)) := by
    have hstep3 : 2 ^ l3 * (start y (j + 3) + 1) < 2 * (3 ^ m2 * s2) :=
      two_pow_step_lt ht3_pos (h3 ▸ le_rfl)
    calc
      2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * s3
          = 2 ^ (l1 + l2 + (m1 + m2)) * (2 ^ l3 * (2 ^ m3 * s3)) := by
              rw [show l1 + l2 + l3 + (m1 + m2 + m3) =
                    (l1 + l2 + (m1 + m2)) + (l3 + m3) by omega,
                  pow_add, pow_add]; ring
      _ = 2 ^ (l1 + l2 + (m1 + m2)) * (2 ^ l3 * (start y (j + 3) + 1)) := by rw [← ht3]
      _ < 2 ^ (l1 + l2 + (m1 + m2)) * (2 * (3 ^ m2 * s2)) :=
            Nat.mul_lt_mul_of_pos_left hstep3 (Nat.two_pow_pos _)
      _ = 2 * 3 ^ m2 * (2 ^ (l1 + l2 + (m1 + m2)) * s2) := by ring
      _ < 2 * 3 ^ m2 * (4 * (3 ^ (b + c3 + m1) * 2 ^ (B - b))) :=
            Nat.mul_lt_mul_of_pos_left hG2_mul (by positivity)
      _ = 8 * (3 ^ (b + c3 + (m1 + m2)) * 2 ^ (B - b)) := by
            rw [show b + c3 + (m1 + m2) = (b + c3 + m1) + m2 by omega, pow_add]; ring
  -- (G4): 2^(l1 + l2 + l3 + l4 + m1 + m2 + m3 + n) * v < 16 * C0 * 3^(m1 + m2 + m3)
  have hG4_mul :
      2 ^ (l1 + l2 + l3 + l4 + (m1 + m2 + m3) + n) * v <
        16 * (3 ^ (b + c3 + (m1 + m2 + m3)) * 2 ^ (B - b)) := by
    have hstep4 : 2 ^ l4 * (start y (j + 4) + 1) < 2 * (3 ^ m3 * s3) :=
      two_pow_step_lt ht4_pos (h4 ▸ le_rfl)
    calc
      2 ^ (l1 + l2 + l3 + l4 + (m1 + m2 + m3) + n) * v
          = 2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * (2 ^ l4 * (2 ^ n * v)) := by
              rw [show l1 + l2 + l3 + l4 + (m1 + m2 + m3) + n =
                    (l1 + l2 + l3 + (m1 + m2 + m3)) + (l4 + n) by omega,
                  pow_add, pow_add]; ring
      _ = 2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * (2 ^ l4 * (start y (j + 4) + 1)) := by
            rw [← hv]
      _ < 2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * (2 * (3 ^ m3 * s3)) :=
            Nat.mul_lt_mul_of_pos_left hstep4 (Nat.two_pow_pos _)
      _ = 2 * 3 ^ m3 * (2 ^ (l1 + l2 + l3 + (m1 + m2 + m3)) * s3) := by ring
      _ < 2 * 3 ^ m3 * (8 * (3 ^ (b + c3 + (m1 + m2)) * 2 ^ (B - b))) :=
            Nat.mul_lt_mul_of_pos_left hG3_mul (by positivity)
      _ = 16 * (3 ^ (b + c3 + (m1 + m2 + m3)) * 2 ^ (B - b)) := by
            rw [show b + c3 + (m1 + m2 + m3) = (b + c3 + (m1 + m2)) + m3 by omega, pow_add]; ring
  have hlog : ∀ e : ℕ, 3 ^ e * 2 ^ (B - b) ≤ 2 ^ ((B - b) + (485 * e + 305) / 306) := by
    intro e
    rw [pow_add, mul_comm (2 ^ (B - b))]
    exact Nat.mul_le_mul_right _ (QuadRuns.pow_three_le_two_pow e)
  have hG1 : l1 + m1 ≤ (B - b) + (485 * (b + c3) + 305) / 306 := by
    have hlt : 2 ^ (l1 + m1) < 2 ^ ((B - b) + (485 * (b + c3) + 305) / 306 + 1) := by
      calc
        2 ^ (l1 + m1) ≤ 2 ^ (l1 + m1) * s1 := Nat.le_mul_of_pos_right _ hs10
        _ < 2 * (3 ^ (b + c3) * 2 ^ (B - b)) := hG1_mul
        _ ≤ 2 * 2 ^ ((B - b) + (485 * (b + c3) + 305) / 306) :=
            Nat.mul_le_mul_left 2 (hlog (b + c3))
        _ = 2 ^ ((B - b) + (485 * (b + c3) + 305) / 306 + 1) := by rw [pow_succ']
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  have hG2 : (l1 + l2) + (m1 + m2) ≤ (B - b) + (485 * (b + c3 + m1) + 305) / 306 + 1 := by
    have hlt : 2 ^ ((l1 + l2) + (m1 + m2)) <
        2 ^ ((B - b) + (485 * (b + c3 + m1) + 305) / 306 + 2) := by
      calc
        2 ^ ((l1 + l2) + (m1 + m2)) ≤ 2 ^ ((l1 + l2) + (m1 + m2)) * s2 :=
          Nat.le_mul_of_pos_right _ hs20
        _ < 4 * (3 ^ (b + c3 + m1) * 2 ^ (B - b)) := hG2_mul
        _ ≤ 4 * 2 ^ ((B - b) + (485 * (b + c3 + m1) + 305) / 306) :=
          Nat.mul_le_mul_left 4 (hlog (b + c3 + m1))
        _ = 2 ^ ((B - b) + (485 * (b + c3 + m1) + 305) / 306 + 2) := by rw [pow_add]; ring
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  have hG3 : (l1 + l2 + l3) + (m1 + m2 + m3) ≤
      (B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306 + 2 := by
    have hlt : 2 ^ ((l1 + l2 + l3) + (m1 + m2 + m3)) <
        2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306 + 3) := by
      calc
        2 ^ ((l1 + l2 + l3) + (m1 + m2 + m3)) ≤ 2 ^ ((l1 + l2 + l3) + (m1 + m2 + m3)) * s3 :=
          Nat.le_mul_of_pos_right _ hs30
        _ < 8 * (3 ^ (b + c3 + (m1 + m2)) * 2 ^ (B - b)) := hG3_mul
        _ ≤ 8 * 2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306) :=
          Nat.mul_le_mul_left 8 (hlog (b + c3 + (m1 + m2)))
        _ = 2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306 + 3) := by rw [pow_add]; ring
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  have hG4 : (l1 + l2 + l3 + l4) + (H - b) ≤
      (B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306 + 3 := by
    have hlt : 2 ^ ((l1 + l2 + l3 + l4) + (H - b)) <
        2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306 + 4) := by
      calc
        2 ^ ((l1 + l2 + l3 + l4) + (H - b))
            ≤ 2 ^ (l1 + l2 + l3 + l4 + (m1 + m2 + m3) + n) :=
              Nat.pow_le_pow_right (by decide) (by omega)
        _ ≤ 2 ^ (l1 + l2 + l3 + l4 + (m1 + m2 + m3) + n) * v :=
              Nat.le_mul_of_pos_right _ hv0
        _ < 16 * (3 ^ (b + c3 + (m1 + m2 + m3)) * 2 ^ (B - b)) := hG4_mul
        _ ≤ 16 * 2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306) :=
              Nat.mul_le_mul_left 16 (hlog (b + c3 + (m1 + m2 + m3)))
        _ = 2 ^ ((B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306 + 4) := by
              rw [pow_add]; ring
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt
    omega
  refine ⟨r, l1, l1 + l2, l1 + l2 + l3, l1 + l2 + l3 + l4, hr_odd, hr, by positivity, ?_,
    hl1, by omega, by omega, by omega, hG1, hG2, hG3, hG4, ?_⟩
  · calc
      3 ^ (k - a) * r ≤ 3 ^ (k - a) * (C * 2 ^ (B - k)) := Nat.mul_le_mul_left _ hr'
      _ = C * (3 ^ (k - a) * (2 ^ (b - k) * 2 ^ (B - b))) := by
        rw [← pow_add, show b - k + (B - b) = B - k by omega]; ring
      _ ≤ C * (3 ^ (k - a) * (3 ^ (b - k) * 2 ^ (B - b))) := by gcongr; norm_num
      _ = C * 3 ^ (b - a) * 2 ^ (B - b) := by
        rw [← mul_assoc (3 ^ (k - a)), ← pow_add, show k - a + (b - k) = b - a by omega]; ring
  · intro E u0 u1 u2 u3 hE hu0 hu1 hu2 hu3
    exact residue5 (n := n) ha (by omega) h1 ht1 h2 ht2 h3 ht3 h4 ⟨v, hv⟩ hu0 hu1 hu2 hu3

#print axioms eliminate5
#print axioms residue5
#print axioms five_condition
end FiveRuns
