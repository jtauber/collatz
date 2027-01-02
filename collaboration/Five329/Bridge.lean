import Five329.Kernel
import RiseSource.Arithmetic
import RiseSource.Replay
import RiseSource.Normalize
import NextRise

/-!
# Soundness Proof for the `NextRise.complete329` Ping-Pong Bloom Certificate

Connects the zero-Mathlib kernel evaluators in `Five329.Kernel` directly to
`NextRise.complete329` (`∀ x, x % 2 = 1 → x < 2^329 → 356 < RunBridge.count 5 x → x ∈ NextRise.exceptions329`)
with zero `sorry`, zero `native_decide`, and standard axioms only.
-/

namespace Five329

open Collatz.FourRise

set_option maxRecDepth 4000
set_option exponentiation.threshold 1000

-- ===== 1. Bridge between RunBridge.count and Collatz.FourRise.steps =====

theorem count_eq_steps (r x : ℕ) : RunBridge.count r x = steps r x := by
  induction r generalizing x with
  | zero => rfl
  | succ r ih =>
    simp only [RunBridge.count, steps]
    have hr : RunBridge.rise x = rise x := rfl
    have hv : RunBridge.valley x = next x := rfl
    rw [hr, hv, ih]

-- ===== 2. Bitwise / arithmetic normalization helpers (strictly symbolic) =====

private theorem nat_shl (a b : ℕ) : Nat.shiftLeft a b = a * 2^b := by
  change a <<< b = a * 2^b; exact Nat.shiftLeft_eq a b
private theorem nat_shr (a b : ℕ) : Nat.shiftRight a b = a / 2^b := by
  change a >>> b = a / 2^b; exact Nat.shiftRight_eq_div_pow a b
private theorem nat_land_mod (a n : ℕ) : Nat.land a (2^n - 1) = a % 2^n := by
  change a &&& (2^n - 1) = a % 2^n; exact Nat.and_two_pow_sub_one_eq_mod a n
private theorem nat_land_shl_sub1 (a n : ℕ) :
    Nat.land a (Nat.sub (Nat.shiftLeft 1 n) 1) = a % 2^n := by
  rw [nat_shl, Nat.one_mul]; exact nat_land_mod a n
private theorem nat_add_eq (a b : ℕ) : Nat.add a b = a + b := rfl
private theorem nat_sub_eq (a b : ℕ) : Nat.sub a b = a - b := rfl
private theorem nat_mul_eq (a b : ℕ) : Nat.mul a b = a * b := rfl
private theorem nat_div_eq (a b : ℕ) : Nat.div a b = a / b := rfl
private theorem nat_mod_eq (a b : ℕ) : Nat.mod a b = a % b := rfl
private theorem nat_pow_eq (a b : ℕ) : Nat.pow a b = a ^ b := rfl

private theorem ble_eq_false {a b : ℕ} (h : b < a) : Nat.ble a b = false := by
  cases hb : Nat.ble a b with
  | false => rfl
  | true => exact False.elim (by have := Nat.le_of_ble_eq_true hb; omega)

private theorem twoN329_eq : twoN329 = 2^329 := by unfold twoN329; rw [nat_shl, Nat.one_mul]
private theorem twoNP_eq   : twoNP = 2^331 := by unfold twoNP; rw [nat_shl, Nat.one_mul]
private theorem maskNP_eq  : maskNP = 2^331 - 1 := by unfold maskNP; rw [twoNP_eq]; rfl
private theorem two333_eq  : two333 = 2^333 := by unfold two333; rw [nat_shl, Nat.one_mul]
private theorem mask333_eq : mask333 = 2^333 - 1 := by unfold mask333; rw [two333_eq]; rfl
private theorem twoK2_eq   : twoK2 = 2^356 := by unfold twoK2; rw [nat_shl, Nat.one_mul]
private theorem maskK2_eq  : maskK2 = 2^356 - 1 := by unfold maskK2; rw [twoK2_eq]; rfl
private theorem bit354_eq  : bit354 = 2^354 := by unfold bit354; rw [nat_shl, Nat.one_mul]
private theorem bit355_eq  : bit355 = 2^355 := by unfold bit355; rw [nat_shl, Nat.one_mul]
private theorem twoP_eq    : twoP = 2^686 := by unfold twoP; rw [nat_shl, Nat.one_mul]
private theorem maskP_eq   : maskP = 2^686 - 1 := by unfold maskP; rw [twoP_eq]; rfl
private theorem twoW_eq    : twoW = 2^35 := by unfold twoW; rw [nat_shl, Nat.one_mul]
private theorem maskW_eq   : maskW = 2^35 - 1 := by unfold maskW; rw [twoW_eq]; rfl
private theorem maskR_eq   : maskR = 2^321 - 1 := by unfold maskR; rw [nat_shl, Nat.one_mul]; rfl
private theorem twoW4_eq   : twoW4 = 2^39 := by unfold twoW4; rw [nat_shl, Nat.one_mul]
private theorem maskW4_eq  : maskW4 = 2^39 - 1 := by unfold maskW4; rw [twoW4_eq]; rfl
private theorem m62_eq     : m62 = 2^62 - 1 := by unfold m62; rw [nat_shl, Nat.one_mul]; rfl

private theorem land_maskNP (x : ℕ) : Nat.land x maskNP = x % 2^331 := by
  rw [maskNP_eq]; exact nat_land_mod x 331
private theorem land_mask333 (x : ℕ) : Nat.land x mask333 = x % 2^333 := by
  rw [mask333_eq]; exact nat_land_mod x 333
private theorem land_maskK2 (x : ℕ) : Nat.land x maskK2 = x % 2^356 := by
  rw [maskK2_eq]; exact nat_land_mod x 356
private theorem land_maskP (x : ℕ) : Nat.land x maskP = x % 2^686 := by
  rw [maskP_eq]; exact nat_land_mod x 686
private theorem land_maskW (x : ℕ) : Nat.land x maskW = x % 2^35 := by
  rw [maskW_eq]; exact nat_land_mod x 35
private theorem land_maskR (x : ℕ) : Nat.land x maskR = x % 2^321 := by
  rw [maskR_eq]; exact nat_land_mod x 321
private theorem land_maskW4 (x : ℕ) : Nat.land x maskW4 = x % 2^39 := by
  rw [maskW4_eq]; exact nat_land_mod x 39
private theorem land_m62 (x : ℕ) : Nat.land x m62 = x % 2^62 := by
  rw [m62_eq]; exact nat_land_mod x 62

private theorem pow_split (a b : ℕ) : (2 : ℕ)^(a + b) = 2^a * 2^b := pow_add 2 a b

private theorem add_sub_add_cancel {a b M : ℕ} (hb : b ≤ M) :
    a + M - b + b = a + M := by
  rw [Nat.sub_add_cancel (le_trans hb (Nat.le_add_left M a))]

private theorem add_sub_swap {a b M : ℕ} (hb : b ≤ M) :
    a + M - b = (M - b) + a := by
  have h1 : a + M - b + b = (M - b) + a + b := by
    rw [add_sub_add_cancel hb, Nat.add_right_comm, Nat.sub_add_cancel hb, Nat.add_comm]
  exact Nat.add_right_cancel h1

-- ===== 3. Inverse table soundness =====

theorem inverses_of_checkInv329 {inv : ℕ} (ok : checkInv329 inv = true) :
    Inverses 686 354 (getU inv) where
  small i _ := by
    unfold getU
    rw [land_maskP]
    exact Nat.mod_lt _ (Nat.two_pow_pos 686)
  inv i hi := by
    have h := every_at ok hi
    have heq := Nat.eq_of_beq_eq_true h
    rw [land_maskP, nat_shl, Nat.one_mul, nat_mul_eq, nat_pow_eq] at heq
    change (3^i * getU inv i) % 2^686 = 2^i % 2^686
    rw [heq, Nat.mod_eq_of_lt (Nat.pow_lt_pow_right (by decide) (by omega))]

-- ===== 4. T = 3 shift bound and restore5 soundness =====

theorem moved_lt_three {x z t : ℕ} (h : Dyadic.Moved x z t) (hx : x < 2^329) (ht : t ≤ 3) :
    z < 2^331 := by
  have hp : 0 < 2^t := Nat.two_pow_pos t
  have h3 : 3^t ≤ 4 * 2^t := by interval_cases t <;> decide
  have hle : z + 1 ≤ 2^331 := by
    apply Nat.le_of_mul_le_mul_left _ hp
    calc 2^t * (z + 1) = 3^t * (x + 1) := h.symm
      _ ≤ (4 * 2^t) * 2^329 := Nat.mul_le_mul h3 hx
      _ = 2^t * (2^2 * 2^329) := by ring
      _ = 2^t * 2^331 := by rw [← pow_add]
  exact Nat.lt_of_succ_le hle

private theorem retreat5 {x z t : ℕ} (h : Dyadic.Moved x z (t + 1)) :
    3 ∣ z + 1 ∧ Dyadic.Moved x (back5 z) t := by
  have h3 : 3 ∣ z + 1 := by
    apply ((show Nat.Coprime 3 2 by decide).pow_right (t + 1)).dvd_of_dvd_mul_left
    rw [← show 3^(t + 1) * (x + 1) = 2^(t + 1) * (z + 1) from h, pow_succ]
    exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  have hv := Nat.mul_div_cancel' h3
  have hz : 3 ≤ z + 1 := Nat.le_of_dvd (Nat.succ_pos z) h3
  have hq : 1 ≤ (z + 1) / 3 := Nat.div_pos hz (by decide)
  have hb : back5 z + 1 = 2 * ((z + 1) / 3) := by
    unfold back5
    change 2 * ((z + 1) / 3) - 1 + 1 = 2 * ((z + 1) / 3)
    omega
  refine ⟨h3, ?_⟩
  unfold Dyadic.Moved at h ⊢
  rw [pow_succ, pow_succ] at h
  rw [hb]
  apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < (3 : ℕ))
  calc 3 * (3^t * (x + 1)) = 3^t * 3 * (x + 1) := by ring
    _ = 2^t * 2 * (z + 1) := h
    _ = 3 * (2^t * (2 * ((z + 1) / 3))) := by
      conv_lhs => rw [← hv]
      ring

private theorem isExc329_sound {x : ℕ} (h : isExc329 x = true) :
    x ∈ NextRise.exceptions329 := by
  unfold isExc329 at h
  simp only [Bool.or_eq_true] at h
  rcases h with ((((h1 | h2) | h3) | h4) | h5) | h6
  · rw [Nat.eq_of_beq_eq_true h1]; simp [NextRise.exceptions329]
  · rw [Nat.eq_of_beq_eq_true h2]; simp [NextRise.exceptions329]
  · rw [Nat.eq_of_beq_eq_true h3]; simp [NextRise.exceptions329]
  · rw [Nat.eq_of_beq_eq_true h4]; simp [NextRise.exceptions329]
  · rw [Nat.eq_of_beq_eq_true h5]; simp [NextRise.exceptions329]
  · rw [Nat.eq_of_beq_eq_true h6]; simp [NextRise.exceptions329]

private theorem validStart202_sound {x : ℕ} (ho : x % 2 = 1) (hx : x < 2^329)
    (ok : validStart329 x = true) : steps 5 x ≤ 356 ∨ x ∈ NextRise.exceptions329 := by
  unfold validStart329 at ok
  simp only [Bool.or_eq_true] at ok
  rcases ok with ((hpar | hge) | hexc) | hrep
  · have h0 : x % 2 = 0 := by
      rw [← Nat.and_one_is_mod]
      exact Nat.eq_of_beq_eq_true hpar
    omega
  · have hle : 2^329 ≤ x := by
      rw [← twoN329_eq]
      exact Nat.le_of_ble_eq_true hge
    exact False.elim (hx.not_ge hle)
  · exact Or.inr (isExc329_sound hexc)
  · exact Or.inl (replay_sound hrep)

theorem restore5_sound {x z t T : ℕ} (ho : x % 2 = 1) (hx : x < 2^329)
    (h : Dyadic.Moved x z t) (ht : t ≤ T) (ok : restore5 T z = true) :
    steps 5 x ≤ 356 ∨ x ∈ NextRise.exceptions329 := by
  induction T generalizing z t with
  | zero =>
    obtain rfl : t = 0 := by omega
    have he : x = z := by simpa [Dyadic.Moved] using h
    subst z
    exact validStart202_sound ho hx ok
  | succ T ih =>
    rw [restore5, Bool.and_eq_true] at ok
    cases t with
    | zero =>
      have he : x = z := by simpa [Dyadic.Moved] using h
      subst z
      exact validStart202_sound ho hx ok.1
    | succ t =>
      obtain ⟨hd, hm⟩ := retreat5 h
      have hc := ok.2
      rw [show Nat.mod (Nat.add z 1) 3 = 0 from Nat.mod_eq_zero_of_dvd hd] at hc
      exact ih hm (by omega) hc

-- ===== 5. Three-block upper bound, four-block Cap 1 bound, and Cap 2 333 345 (s3 ≥ 12, s4 ≥ 20) =====

private theorem block_step_bound {x y a l m c : ℕ} (b : Block x y a l)
    (hx : x + 1 ≤ c * 2^m) (hm : a + 1 ≤ m) :
    y + 1 ≤ 3^a * c * 2^(m - (a + 1)) := by
  have h2l : 2 ≤ 2^l := by
    calc (2 : ℕ) = 2^1 := (pow_one 2).symm
      _ ≤ 2^l := Nat.pow_le_pow_right (by decide) b.down
  have h1 : 2^a + 2^(a + 1) * y ≤ 3^a * (x + 1) := by
    calc 2^a + 2^(a + 1) * y = 2^a * (1 + 2 * y) := by rw [pow_succ]; ring
      _ ≤ 2^a * (1 + 2^l * y) :=
          Nat.mul_le_mul_left _ (Nat.add_le_add_left (Nat.mul_le_mul_right y h2l) 1)
      _ = 3^a * (x + 1) := b.link.symm
  have h2 : 2^(a + 1) * (y + 1) < 2^(a + 1) * (3^a * c * 2^(m - (a + 1)) + 1) := by
    have hsplit : 2^m = 2^(a + 1) * 2^(m - (a + 1)) := by
      rw [← pow_add, Nat.add_sub_of_le hm]
    have hpow : 2^a < 2^(a + 1) := Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self a)
    have hmul : 3^a * (x + 1) ≤ 3^a * (c * 2^m) := Nat.mul_le_mul_left _ hx
    calc 2^(a + 1) * (y + 1) = (2^a + 2^(a + 1) * y) + 2^a := by rw [pow_succ]; ring
      _ < 3^a * (c * 2^m) + 2^(a + 1) := Nat.add_lt_add_of_le_of_lt (h1.trans hmul) hpow
      _ = 2^(a + 1) * (3^a * c * 2^(m - (a + 1)) + 1) := by rw [hsplit]; ring
  have hlt := Nat.lt_of_mul_lt_mul_left h2
  exact Nat.le_of_lt_succ hlt

private theorem pow32_small3 {s : ℕ} (hs : s ≤ 11) : 3^s * 2^(11 - s) < 2^18 := by
  interval_cases s <;> decide

theorem three_blocks_lt_333 {x0 x1 x2 x3 a1 l1 a2 l2 a3 l3 : ℕ}
    (hx : x0 < 2^329)
    (b1 : Block x0 x1 a1 l1) (b2 : Block x1 x2 a2 l2) (b3 : Block x2 x3 a3 l3)
    (hs : a1 + a2 + a3 ≤ 11) : x3 < 2^333 := by
  have h0 : x0 + 1 ≤ 1 * 2^329 := by rw [one_mul]; exact hx
  have h1 := block_step_bound b1 h0 (by omega)
  have h2 := block_step_bound b2 h1 (by omega)
  have h3 := block_step_bound b3 h2 (by omega)
  have hpow : 3^a3 * (3^a2 * (3^a1 * 1)) = 3^(a1 + a2 + a3) := by
    rw [pow_add, pow_add]; ring
  rw [hpow] at h3
  have hexp : 329 - (a1 + 1) - (a2 + 1) - (a3 + 1) = (11 - (a1 + a2 + a3)) + 315 := by omega
  rw [hexp, pow_add] at h3
  have hsmall : 3^(a1 + a2 + a3) * 2^(11 - (a1 + a2 + a3)) < 2^18 := pow32_small3 hs
  have hlt : x3 + 1 < 2^333 := by
    have hpow333 : (2 : ℕ)^333 = 2^18 * 2^315 := (pow_add 2 18 315).symm
    rw [hpow333]
    rw [← pow_add, pow_add 2, ← Nat.mul_assoc] at h3
    exact Nat.lt_of_le_of_lt h3 (Nat.mul_lt_mul_of_pos_right hsmall (Nat.two_pow_pos 315))
  exact Nat.lt_of_succ_lt hlt

private theorem pow32_small4 {s : ℕ} (hs : s ≤ 19) : 3^s * 2^(19 - s) < 2^31 := by
  interval_cases s <;> decide

theorem four_blocks_rise_lt_337 {x0 x1 x2 x3 x4 x5 a1 l1 a2 l2 a3 l3 a4 l4 a5 l5 : ℕ}
    (hx : x0 < 2^329)
    (b1 : Block x0 x1 a1 l1) (b2 : Block x1 x2 a2 l2)
    (b3 : Block x2 x3 a3 l3) (b4 : Block x3 x4 a4 l4) (b5 : Block x4 x5 a5 l5)
    (hs : a1 + a2 + a3 + a4 ≤ 19) : a5 < 337 := by
  have h0 : x0 + 1 ≤ 1 * 2^329 := by rw [one_mul]; exact hx
  have h1 := block_step_bound b1 h0 (by omega)
  have h2 := block_step_bound b2 h1 (by omega)
  have h3 := block_step_bound b3 h2 (by omega)
  have h4 := block_step_bound b4 h3 (by omega)
  have hpow : 3^a4 * (3^a3 * (3^a2 * (3^a1 * 1))) = 3^(a1 + a2 + a3 + a4) := by
    rw [pow_add, pow_add, pow_add]; ring
  rw [hpow] at h4
  have hexp : 329 - (a1 + 1) - (a2 + 1) - (a3 + 1) - (a4 + 1) =
      (19 - (a1 + a2 + a3 + a4)) + 306 := by omega
  rw [hexp, pow_add] at h4
  have hsmall : 3^(a1 + a2 + a3 + a4) * 2^(19 - (a1 + a2 + a3 + a4)) < 2^31 := pow32_small4 hs
  have hlt : x4 + 1 < 2^337 := by
    have hpow337 : (2 : ℕ)^337 = 2^31 * 2^306 := (pow_add 2 31 306).symm
    rw [hpow337]
    rw [← pow_add, pow_add 2, ← Nat.mul_assoc] at h4
    exact Nat.lt_of_le_of_lt h4 (Nat.mul_lt_mul_of_pos_right hsmall (Nat.two_pow_pos 306))
  have hdvd : 2^a5 ≤ x4 + 1 := Nat.le_of_dvd (Nat.succ_pos x4) b5.div
  have h2lt : 2^a5 < 2^337 := lt_of_le_of_lt hdvd hlt
  by_contra! hge
  have h2ge : 2^337 ≤ 2^a5 := Nat.pow_le_pow_right (by decide) hge
  exact h2lt.not_ge h2ge

private theorem validCap2_sound {y : ℕ} (ho : y % 2 = 1) (ok : validCap2 y = true) :
    steps 2 y ≤ 345 := by
  unfold validCap2 at ok
  rw [Bool.or_eq_true] at ok
  rcases ok with hpar | hrep
  · have h0 : y % 2 = 0 := by rw [← Nat.and_one_is_mod]; exact Nat.eq_of_beq_eq_true hpar
    omega
  · exact replay_sound hrep

private theorem checkCap2LoopL_at {oneA cnt sh j : ℕ}
    (ok : checkCap2LoopL oneA cnt sh = true) (hj : j < cnt) :
    validCap2 ((oneA + sh * 2^j) % 2^333) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkCap2LoopL, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [pow_zero, Nat.mul_one]
      have h1 := ok.1
      rw [land_mask333, nat_add_eq] at h1
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_mask333, nat_shl] at h
      have hmod : (oneA + (sh * 2^1) % 2^333 * 2^j) % 2^333 = (oneA + sh * 2^(j + 1)) % 2^333 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rwa [hmod] at h

private theorem pow_sub1_split {m k : ℕ} :
    2^(m + k) - 1 = 2^m * (2^k - 1) + (2^m - 1) := by
  apply Nat.add_right_cancel (m := 1)
  have h1 : 1 ≤ 2^(m + k) := Nat.one_le_two_pow
  have h2 : 1 ≤ 2^m := Nat.one_le_two_pow
  have h3 : 1 ≤ 2^k := Nat.one_le_two_pow
  rw [Nat.sub_add_cancel h1, Nat.add_assoc, Nat.sub_add_cancel h2, pow_add,
      ← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel h3]

private theorem modEq_686_sub1 {m : ℕ} (hm : m ≤ 686) :
    (2^686 - 1) ≡ (2^m - 1) [MOD 2^m] := by
  change (2^686 - 1) % 2^m = (2^m - 1) % 2^m
  have hsp : 2^686 - 1 = 2^m * (2^(686 - m) - 1) + (2^m - 1) := by
    have := pow_sub1_split (m := m) (k := 686 - m)
    rwa [Nat.add_sub_of_le hm] at this
  rw [hsp, Nat.mul_add_mod]

private theorem modEq_sub_pow {a m P : ℕ} (hm : m ≤ P) (ha : a ≤ 2^P) :
    2^P - a ≡ 2^m - a % 2^m [MOD 2^m] := by
  apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl a)
  rw [Nat.sub_add_cancel ha]
  have h1 : (2^m - a % 2^m) + a ≡ (2^m - a % 2^m) + a % 2^m [MOD 2^m] :=
    (Nat.mod_modEq a (2^m)).symm.add_left _
  rw [Nat.sub_add_cancel (Nat.mod_lt a (Nat.two_pow_pos m)).le] at h1
  exact (Nat.modEq_zero_iff_dvd.mpr (Nat.pow_dvd_pow 2 hm)).trans
    ((Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)).symm.trans h1.symm)

theorem cap2_333_sound {inv : ℕ} (tab : Inverses 686 354 (getU inv))
    (ok : checkCap2_333 inv = true) :
    ∀ y : ℕ, y % 2 = 1 → y < 2^333 → steps 2 y ≤ 345 := by
  intro y hy hlt
  obtain ⟨l1, b1, hy1⟩ := block hy
  obtain ⟨l2, b2, _⟩ := block hy1
  have hsteps : steps 2 y = rise y + rise (next y) := by simp [steps]
  rw [hsteps]
  by_cases hle : rise y + rise (next y) ≤ 345
  · exact hle
  exfalso
  have hgt : 346 ≤ rise y + rise (next y) := by omega
  unfold checkCap2_333 at ok
  rw [Bool.and_eq_true] at ok
  by_cases ha1 : 333 ≤ rise y
  · have hdvd : 2^333 ∣ y + 1 := (Nat.pow_dvd_pow 2 ha1).trans b1.div
    have hge' : 2^333 ≤ y + 1 := Nat.le_of_dvd (Nat.succ_pos y) hdvd
    have heq : y + 1 = 2^333 := le_antisymm hlt hge'
    have hy' : y = mask333 := by rw [mask333_eq, ← heq, Nat.add_sub_cancel]
    have hs := validCap2_sound hy (hy' ▸ ok.1)
    rw [hsteps] at hs; omega
  · have ha1_lt : rise y < 333 := by omega
    have ha1_pos : 0 < rise y := b1.up
    have hrow := every_at ok.2 (i := rise y - 1) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have ha1_eq : Nat.add (rise y - 1) 1 = rise y := by change (rise y - 1) + 1 = rise y; omega
    rw [ha1_eq] at hrow
    have hlow := tab.firstLow b1 (by omega)
    have hlow333 : y ≡ low 686 (getU inv (rise y)) l1 + 2^l1 * (getU inv (rise y) * (next y + 1))
        [MOD 2^333] := hlow.of_dvd (Nat.pow_dvd_pow 2 (by omega))
    have hdiv_u : 2^(rise y) ∣ getU inv (rise y) := tab.div (by omega) (by omega)
    by_cases hsum : 333 ≤ rise y + l1
    · have hd1 : 2^333 ∣ 2^l1 * getU inv (rise y) := by
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hsum).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv_u _)
      have hd2 : 2^333 ∣ 2^l1 * (2^686 - getU inv (rise y)) := by
        have hsub : 2^(rise y) ∣ 2^686 - getU inv (rise y) :=
          Nat.dvd_sub (Nat.pow_dvd_pow 2 (by omega)) hdiv_u
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hsum).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hsub _)
      have hd3 : 2^333 ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
        rw [← Nat.mul_assoc]; exact dvd_mul_of_dvd_left hd1 _
      have hm : y ≡ getU inv (rise y) % 2^333 + (2^333 - 1) [MOD 2^333] := by
        refine hlow333.trans ?_
        unfold low one
        rw [Nat.add_assoc]
        have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hd2 hd3)).add_left (getU inv (rise y) + (2^686 - 1))
        rw [Nat.add_zero] at h0
        exact h0.trans ((Nat.mod_modEq (getU inv (rise y)) (2^333)).symm.add (modEq_686_sub1 (m := 333) (by decide)))
      have hy_eq : y = (getU inv (rise y) % 2^333 + (2^333 - 1)) % 2^333 := by
        rw [Nat.ModEq] at hm; rwa [Nat.mod_eq_of_lt hlt] at hm
      have hok := hrow.1
      rw [land_mask333, land_mask333, mask333_eq, nat_add_eq, ← hy_eq] at hok
      have hs := validCap2_sound hy hok
      rw [hsteps] at hs; omega
    · have hl1_pos : 0 < l1 := b1.down
      have hd3 : 2^333 ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
        have h1 : 2^(rise y + rise (next y)) ∣ getU inv (rise y) * (next y + 1) := by
          rw [pow_add]; exact Nat.mul_dvd_mul hdiv_u b2.div
        have h2 : 2^(l1 + (rise y + rise (next y))) ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
          rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
        exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
      have hok := checkCap2LoopL_at hrow.2 (j := l1 - 1) (by change l1 - 1 < 332 - rise y; omega)
      rw [land_mask333, land_mask333, land_mask333, two333_eq, mask333_eq, nat_shl, nat_add_eq, nat_sub_eq] at hok
      have hsh : ((2^333 - getU inv (rise y) % 2^333) * 2^1) % 2^333 * 2^(l1 - 1) ≡
          2^l1 * (2^686 - getU inv (rise y)) [MOD 2^333] := by
        calc _ ≡ (2^333 - getU inv (rise y) % 2^333) * 2^1 * 2^(l1 - 1) [MOD 2^333] :=
              (Nat.mod_modEq _ _).mul_right _
          _ = 2^l1 * (2^333 - getU inv (rise y) % 2^333) := by
              rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
          _ ≡ 2^l1 * (2^686 - getU inv (rise y)) [MOD 2^333] :=
              (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.mul_left _
      have hm : y ≡ (getU inv (rise y) % 2^333 + (2^333 - 1)) % 2^333 +
          ((2^333 - getU inv (rise y) % 2^333) * 2^1) % 2^333 * 2^(l1 - 1) [MOD 2^333] := by
        refine hlow333.trans ?_
        have h0 := (Nat.modEq_zero_iff_dvd.mpr hd3).add_left (low 686 (getU inv (rise y)) l1)
        rw [Nat.add_zero] at h0
        refine h0.trans ?_
        unfold low one
        exact (((Nat.mod_modEq _ _).symm.add (modEq_686_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
      have hy_eq : y = ((getU inv (rise y) % 2^333 + (2^333 - 1)) % 2^333 +
          ((2^333 - getU inv (rise y) % 2^333) * 2^1) % 2^333 * 2^(l1 - 1)) % 2^333 := by
        rw [Nat.ModEq] at hm
        rwa [Nat.mod_eq_of_lt hlt] at hm
      have hs := validCap2_sound hy (hy_eq.symm ▸ hok)
      rw [hsteps] at hs; omega

-- ===== 6. Boundary Cases 0, 1a, 1b, 2 soundness =====

private theorem checkBoundLoop_at {oneA cnt sh j : ℕ}
    (ok : checkBoundLoop oneA cnt sh = true) (hj : j < cnt) :
    restore5 3 ((oneA + sh * 2^j) % 2^331) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkBoundLoop, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [pow_zero, Nat.mul_one]
      have h1 := ok.1
      rw [land_maskNP, nat_add_eq] at h1
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskNP, nat_shl] at h
      have hmod : (oneA + (sh * 2^1) % 2^331 * 2^j) % 2^331 = (oneA + sh * 2^(j + 1)) % 2^331 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rwa [hmod] at h

theorem boundary_sound {inv x' x1 x2 s1 l1 a2 l2 : ℕ}
    (tab : Inverses 686 354 (getU inv))
    (hx' : x' < 2^331)
    (hmod4 : (s1 - 1) % 4 = 0)
    (b1 : Block x' x1 s1 l1) (b2 : Block x1 x2 a2 l2)
    (hb01 : checkBoundary01 inv = true)
    (hb2 : PureDone (checkBoundary2Pair inv) 0 27390)
    (hbd : 331 ≤ s1 ∨ 331 ≤ s1 + l1 ∨ 331 ≤ s1 + a2 + l1 ∨ 331 ≤ s1 + a2 + (l1 + l2)) :
    restore5 3 x' = true := by
  unfold checkBoundary01 at hb01
  rw [Bool.and_eq_true] at hb01
  by_cases hs1 : 331 ≤ s1
  · have hdvd : 2^331 ∣ x' + 1 := (Nat.pow_dvd_pow 2 hs1).trans b1.div
    have hge : 2^331 ≤ x' + 1 := Nat.le_of_dvd (Nat.succ_pos x') hdvd
    have heq1 : x' + 1 = 2^331 := le_antisymm hx' hge
    have heq : x' = maskNP := by rw [maskNP_eq, ← heq1, Nat.add_sub_cancel]
    exact heq ▸ hb01.1
  have hs1_lt : s1 < 331 := by omega
  have hs1_pos : 0 < s1 := b1.up
  let i := (s1 - 1) / 4
  have hi_lt : i < 83 := by omega
  have hs1_eq : Nat.add 1 (Nat.mul 4 i) = s1 := by change 1 + 4 * i = s1; omega
  have hrow := every_at hb01.2 hi_lt
  simp only [valB_eq, Bool.and_eq_true] at hrow
  rw [hs1_eq] at hrow
  have hlow := (tab.firstLow b1 (by omega)).of_dvd (Nat.pow_dvd_pow 2 (by omega : 331 ≤ 686))
  have hdiv1 : 2^s1 ∣ getU inv s1 := tab.div (by omega) (by omega)
  by_cases hf1 : 331 ≤ s1 + l1
  · have hd1 : 2^331 ∣ 2^l1 * getU inv s1 := by
      rw [Nat.mul_comm]; exact (Nat.pow_dvd_pow 2 hf1).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv1 _)
    have hd2 : 2^331 ∣ 2^l1 * (2^686 - getU inv s1) := by
      have hsub : 2^s1 ∣ 2^686 - getU inv s1 := Nat.dvd_sub (Nat.pow_dvd_pow 2 (by omega)) hdiv1
      rw [Nat.mul_comm]; exact (Nat.pow_dvd_pow 2 hf1).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hsub _)
    have hd3 : 2^331 ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
      rw [← Nat.mul_assoc]; exact dvd_mul_of_dvd_left hd1 _
    have hm : x' ≡ getU inv s1 % 2^331 + (2^331 - 1) [MOD 2^331] := by
      refine hlow.trans ?_
      unfold low one
      rw [Nat.add_assoc]
      have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hd2 hd3)).add_left (getU inv s1 + (2^686 - 1))
      rw [Nat.add_zero] at h0
      exact h0.trans ((Nat.mod_modEq (getU inv s1) (2^331)).symm.add (modEq_686_sub1 (m := 331) (by decide)))
    have heq : x' = (getU inv s1 % 2^331 + (2^331 - 1)) % 2^331 := by
      rw [Nat.ModEq] at hm; rwa [Nat.mod_eq_of_lt hx'] at hm
    have hok := hrow.1
    rw [land_maskNP, land_maskNP, maskNP_eq, nat_add_eq, ← heq] at hok
    exact hok
  have hf1_lt : s1 + l1 < 331 := by omega
  have hl1_pos : 0 < l1 := b1.down
  by_cases hs2f1 : 331 ≤ s1 + a2 + l1
  · have hd3 : 2^331 ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
      have h1 : 2^(s1 + a2) ∣ getU inv s1 * (x1 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv1 b2.div
      have h2 : 2^(l1 + (s1 + a2)) ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
        rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
      exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
    have hok := checkBoundLoop_at hrow.2 (j := l1 - 1) (by change l1 - 1 < 330 - s1; omega)
    rw [land_maskNP, land_maskNP, land_maskNP, twoNP_eq, maskNP_eq, nat_shl, nat_add_eq, nat_sub_eq] at hok
    have hsh : ((2^331 - getU inv s1 % 2^331) * 2^1) % 2^331 * 2^(l1 - 1) ≡
        2^l1 * (2^686 - getU inv s1) [MOD 2^331] := by
      calc _ ≡ (2^331 - getU inv s1 % 2^331) * 2^1 * 2^(l1 - 1) [MOD 2^331] := (Nat.mod_modEq _ _).mul_right _
        _ = 2^l1 * (2^331 - getU inv s1 % 2^331) := by
            rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
        _ ≡ 2^l1 * (2^686 - getU inv s1) [MOD 2^331] :=
            (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.mul_left _
    have hm : x' ≡ (getU inv s1 % 2^331 + (2^331 - 1)) % 2^331 +
        ((2^331 - getU inv s1 % 2^331) * 2^1) % 2^331 * 2^(l1 - 1) [MOD 2^331] := by
      refine hlow.trans ?_
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hd3).add_left (low 686 (getU inv s1) l1)
      rw [Nat.add_zero] at h0
      refine h0.trans ?_
      unfold low one
      exact (((Nat.mod_modEq _ _).symm.add (modEq_686_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
    have heq : x' = ((getU inv s1 % 2^331 + (2^331 - 1)) % 2^331 +
        ((2^331 - getU inv s1 % 2^331) * 2^1) % 2^331 * 2^(l1 - 1)) % 2^331 := by
      rw [Nat.ModEq] at hm
      rwa [Nat.mod_eq_of_lt hx'] at hm
    exact heq.symm ▸ hok
  · have hs2f1_lt : s1 + a2 + l1 < 331 := by omega
    have hs2f2 : 331 ≤ s1 + a2 + (l1 + l2) := by omega
    let s2 := s1 + a2
    have hs2_lt : s2 < 330 := by omega
    have hidx_lt : i * 330 + s2 < 27390 := by omega
    have hpair := hb2 (i * 330 + s2) (Nat.zero_le _) hidx_lt
    unfold checkBoundary2Pair at hpair
    simp only [valB_eq] at hpair
    have hdiv_idx : Nat.div (i * 330 + s2) 330 = i := by
      change (i * 330 + s2) / 330 = i
      rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2_lt, Nat.add_zero]
    have hmod_idx : Nat.mod (i * 330 + s2) 330 = s2 := by
      change (i * 330 + s2) % 330 = s2
      rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2_lt]
    rw [hdiv_idx, hmod_idx, hs1_eq] at hpair
    have hble_f : Nat.ble s2 s1 = false := ble_eq_false (by have := b2.up; omega)
    rw [hble_f] at hpair
    simp only [Bool.false_eq_true, ↓reduceIte] at hpair
    have hok := checkBoundLoop_at hpair (j := l1 - 1) (by change l1 - 1 < 330 - s2; omega)
    rw [land_maskNP, land_maskNP, land_maskNP, land_maskNP, land_maskNP,
        twoNP_eq, maskNP_eq, nat_shl, nat_add_eq, nat_add_eq, nat_sub_eq] at hok
    have hsec := (tab.second b1 b2 (by omega)).of_dvd (Nat.pow_dvd_pow 2 (by omega : 331 ≤ 686))
    have hdiv2 : 2^s2 ∣ getU inv s2 := tab.div (by omega) (by omega)
    have hd_tail : 2^331 ∣ 2^(l1 + l2) * (getU inv s2 * x2) := by
      have h1 : 2^(s2 + (l1 + l2)) ∣ 2^(l1 + l2) * getU inv s2 := by
        rw [Nat.mul_comm, pow_add]; exact Nat.mul_dvd_mul_right hdiv2 _
      rw [← Nat.mul_assoc]
      exact (Nat.pow_dvd_pow 2 (by omega)).trans (dvd_mul_of_dvd_left h1 _)
    have hstep_mod : (getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331 ≡
        2^686 - getU inv s1 + getU inv s2 [MOD 2^331] := by
      refine (Nat.mod_modEq _ _).trans ?_
      rw [add_sub_swap (Nat.mod_lt _ (Nat.two_pow_pos 331)).le]
      exact (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.add (Nat.mod_modEq _ _)
    have hsh : ((getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331 * 2^1) % 2^331 * 2^(l1 - 1) ≡
        2^l1 * (2^686 - getU inv s1 + getU inv s2) [MOD 2^331] := by
      calc _ ≡ (getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331 * 2^1 * 2^(l1 - 1) [MOD 2^331] :=
            (Nat.mod_modEq _ _).mul_right _
        _ = 2^l1 * ((getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331) := by
            rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
        _ ≡ 2^l1 * (2^686 - getU inv s1 + getU inv s2) [MOD 2^331] := hstep_mod.mul_left _
    have hm : x' ≡ (getU inv s1 % 2^331 + (2^331 - 1)) % 2^331 +
        ((getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331 * 2^1) % 2^331 * 2^(l1 - 1)
        [MOD 2^331] := by
      refine hsec.trans ?_
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hd_tail).add_left (base 686 (getU inv s1) (getU inv s2) l1)
      rw [Nat.add_zero] at h0
      refine h0.trans ?_
      unfold base one
      exact (((Nat.mod_modEq _ _).symm.add (modEq_686_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
    have heq : x' = ((getU inv s1 % 2^331 + (2^331 - 1)) % 2^331 +
        ((getU inv s2 % 2^331 + 2^331 - getU inv s1 % 2^331) % 2^331 * 2^1) % 2^331 * 2^(l1 - 1)) % 2^331 := by
      change x' % 2^331 = _ at hm; rwa [Nat.mod_eq_of_lt hx'] at hm
    exact heq.symm ▸ hok

-- ===== 7. Key interval lemma =====

private theorem mod_div_pow_split {x m k : ℕ} :
    (x % 2^(m + k)) / 2^m = (x / 2^m) % 2^k := by
  have h1 : 2^(m + k) = 2^m * 2^k := pow_add 2 m k
  have hx := Nat.div_add_mod x (2^m)
  have ha := Nat.div_add_mod (x / 2^m) (2^k)
  have hsplit : x = (2^m * 2^k) * ((x / 2^m) / 2^k) + (2^m * ((x / 2^m) % 2^k) + x % 2^m) := by
    calc x = 2^m * (x / 2^m) + x % 2^m := hx.symm
      _ = 2^m * (2^k * ((x / 2^m) / 2^k) + (x / 2^m) % 2^k) + x % 2^m := by rw [ha]
      _ = (2^m * 2^k) * ((x / 2^m) / 2^k) + (2^m * ((x / 2^m) % 2^k) + x % 2^m) := by ring
  have hsmall : 2^m * ((x / 2^m) % 2^k) + x % 2^m < 2^m * 2^k := by
    have hlt1 : (x / 2^m) % 2^k + 1 ≤ 2^k := Nat.mod_lt _ (Nat.two_pow_pos k)
    have hlt2 : x % 2^m < 2^m := Nat.mod_lt _ (Nat.two_pow_pos m)
    calc 2^m * ((x / 2^m) % 2^k) + x % 2^m
        < 2^m * ((x / 2^m) % 2^k) + 2^m := Nat.add_lt_add_left hlt2 _
      _ = 2^m * ((x / 2^m) % 2^k + 1) := by ring
      _ ≤ 2^m * 2^k := Nat.mul_le_mul_left _ hlt1
  conv_lhs => rw [h1, hsplit]
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hsmall,
      Nat.mul_add_div (Nat.two_pow_pos m), Nat.div_eq_of_lt (Nat.mod_lt _ (Nat.two_pow_pos m)),
      Nat.add_zero]

theorem key_in_span {neg_hi q f2 : ℕ} (hq : q < 2^(331 - f2)) :
    ∃ j ≤ (neg_hi % 2^321 + (2^(331 - f2) - 1)) / 2^321,
      ((neg_hi + q) % 2^356) / 2^321 = (neg_hi / 2^321 + j) % 2^35 := by
  let j := (neg_hi % 2^321 + q) / 2^321
  refine ⟨j, Nat.div_le_div_right (Nat.add_le_add_left (Nat.le_sub_one_of_lt hq) _), ?_⟩
  have h356 : (356 : ℕ) = 321 + 35 := rfl
  rw [h356, mod_div_pow_split]
  congr 1
  have h1 := Nat.div_add_mod neg_hi (2^321)
  have h2 : neg_hi + q = 2^321 * (neg_hi / 2^321) + (neg_hi % 2^321 + q) := by
    rw [← Nat.add_assoc, h1]
  rw [h2, Nat.mul_add_div (Nat.two_pow_pos 321)]

-- ===== 8. Stage 1 Soundness =====

private theorem checkBloomSpan_at {b1 b2 b3 b4 b5 cnt k j : ℕ}
    (hk : k < 2^35) (ok : checkBloomSpan b1 b2 b3 b4 b5 cnt k = true) (hj : j < cnt) :
    active5Fast b1 b2 b3 b4 b5 ((k + j) % 2^35) = true := by
  induction cnt generalizing k j with
  | zero => omega
  | succ cnt ih =>
    rw [checkBloomSpan, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [Nat.add_zero, Nat.mod_eq_of_lt hk]
      exact ok.1
    | succ j =>
      have hk1 : Nat.land (Nat.add k 1) maskW < 2^35 := by
        rw [land_maskW]; exact Nat.mod_lt _ (Nat.two_pow_pos 35)
      have h := ih hk1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskW, nat_add_eq] at h
      have hm : ((k + 1) % 2^35 + j) % 2^35 = (k + (j + 1)) % 2^35 := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]; congr 1; omega
      rwa [hm] at h

private theorem checkStage1F2_at {b1 b2 b3 b4 b5 u2R cnt f2 bcur j : ℕ}
    (ok : checkStage1F2 b1 b2 b3 b4 b5 u2R cnt f2 bcur = true) (hj : j < cnt) :
    let f2' := f2 + j
    let bcur' := bcur / 2^j
    let neg_hi := (u2R + 2^356 - bcur' % 2^356) % 2^356
    let k_lo := neg_hi / 2^321
    let span := (neg_hi % 2^321 + (2^(331 - f2') - 1)) / 2^321
    ∀ t ≤ span, active5Fast b1 b2 b3 b4 b5 ((k_lo + t) % 2^35) = true := by
  induction cnt generalizing f2 bcur j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage1F2] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      dsimp only
      intro t ht
      have h1 := ok.1
      rw [twoK2_eq, land_maskK2, land_maskK2, land_maskR, nat_shr, nat_shr, nat_shl, Nat.one_mul,
          nat_add_eq, nat_add_eq, nat_add_eq, nat_sub_eq, nat_sub_eq, nat_sub_eq] at h1
      have hkl : (u2R + 2^356 - bcur % 2^356) % 2^356 / 2^321 < 2^35 := by
        have hlt : (u2R + 2^356 - bcur % 2^356) % 2^356 < 2^321 * 2^35 := by
          rw [← pow_add]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
        exact Nat.div_lt_of_lt_mul hlt
      rw [pow_zero, Nat.div_one] at ht ⊢
      exact checkBloomSpan_at hkl h1 (Nat.lt_succ_of_le ht)
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [nat_shr, Nat.div_div_eq_div_mul, nat_add_eq] at h
      have hpow : 2^1 * 2^j = 2^(j + 1) := by rw [← pow_add, show 1 + j = j + 1 by omega]
      have hf : f2 + 1 + j = f2 + (j + 1) := by omega
      rw [hpow, hf] at h
      exact h

private theorem checkStage1F1_at {b1 b2 b3 b4 b5 u2R oneA max_f2 cnt f1 shStep j : ℕ}
    (ok : checkStage1F1 b1 b2 b3 b4 b5 u2R oneA max_f2 cnt f1 shStep = true) (hj : j < cnt) :
    let f1' := f1 + j
    let base' := (oneA + shStep * 2^j) % 2^686
    checkStage1F2 b1 b2 b3 b4 b5 u2R (max_f2 - f1') (f1' + 1) (base' / 2^(f1' + 1)) = true := by
  induction cnt generalizing f1 shStep j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage1F1] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [land_maskP, nat_shr, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [Nat.add_zero, pow_zero, Nat.mul_one]
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskP, nat_shl, nat_add_eq] at h
      have hf : f1 + 1 + j = f1 + (j + 1) := by omega
      have hmod : (oneA + (shStep * 2^1) % 2^686 * 2^j) % 2^686 =
          (oneA + shStep * 2^(j + 1)) % 2^686 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rw [hf, hmod] at h
      exact h

/-- Canonical `base` mod `2^686` used by both Stage 1 and Stage 3. -/
def canonBase (inv s1 s2 f1 : ℕ) : ℕ :=
  let u1 := getU inv s1
  let u2 := getU inv s2
  let oneA := (u1 + (2^686 - 1)) % 2^686
  let stepZ := (u2 + 2^686 - u1) % 2^686
  (oneA + ((stepZ * 2^1) % 2^686) * 2^(f1 - 1)) % 2^686

theorem canonBase_modEq {inv s1 s2 f1 : ℕ} (tab : Inverses 686 354 (getU inv))
    (hs1 : s1 < 354) (hf1 : 1 ≤ f1) :
    canonBase inv s1 s2 f1 ≡ base 686 (getU inv s1) (getU inv s2) f1 [MOD 2^686] := by
  unfold canonBase base one
  have hu1 : getU inv s1 ≤ 2^686 := (tab.small s1 hs1).le
  refine (Nat.mod_modEq _ _).trans ?_
  apply Nat.ModEq.add (Nat.mod_modEq _ _)
  have h1 : (getU inv s2 + 2^686 - getU inv s1) % 2^686 * 2^1 % 2^686 * 2^(f1 - 1) ≡
      (getU inv s2 + 2^686 - getU inv s1) * 2^1 * 2^(f1 - 1) [MOD 2^686] := by
    refine ((Nat.mod_modEq _ _).mul_right _).trans ?_
    exact ((Nat.mod_modEq _ _).mul_right _).mul_right _
  refine h1.trans ?_
  have heq : (getU inv s2 + 2^686 - getU inv s1) * 2^1 * 2^(f1 - 1) =
      2^f1 * (2^686 - getU inv s1 + getU inv s2) := by
    rw [add_sub_swap hu1, Nat.mul_assoc, ← pow_add, show 1 + (f1 - 1) = f1 by omega, Nat.mul_comm]
  rw [heq]

theorem stage1_sound {inv : ℕ} {bl : Bloom5}
    (h1 : PureDone (checkStage1Pair inv bl) 0 27307)
    {i s2 f1 f2 q : ℕ}
    (_hi : i < 83) (hs12 : 1 + 4 * i < s2) (hs2 : s2 < 329)
    (hf1 : 1 ≤ f1) (hf12 : f1 < f2) (hf2 : f2 < 331 - s2)
    (hq : q < 2^(331 - f2)) :
    let s1 := 1 + 4 * i
    let b0 := canonBase inv s1 s2 f1
    let u2R := getU inv s2 % 2^356
    let neg_hi := (u2R + 2^356 - (b0 / 2^f2) % 2^356) % 2^356
    bl.active (((neg_hi + q) % 2^356) / 2^321) = true := by
  have hidx_lt : i * 329 + s2 < 27307 := by omega
  have hpair := h1 (i * 329 + s2) (Nat.zero_le _) hidx_lt
  unfold checkStage1Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (i * 329 + s2) 329 = i := by
    change (i * 329 + s2) / 329 = i
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2, Nat.add_zero]
  have hmod : Nat.mod (i * 329 + s2) 329 = s2 := by
    change (i * 329 + s2) % 329 = s2
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2]
  rw [hdiv, hmod] at hpair
  have hble1 : Nat.ble s2 (Nat.add 1 (Nat.mul 4 i)) = false :=
    ble_eq_false (by change 1 + 4 * i < s2; omega)
  have hble2 : Nat.ble (Nat.sub 330 s2) 1 = false :=
    ble_eq_false (by change 1 < 330 - s2; omega)
  rw [hble1, hble2] at hpair
  simp only [Bool.false_eq_true, ↓reduceIte] at hpair
  have hf1_ok := checkStage1F1_at hpair (j := f1 - 1) (by change f1 - 1 < 330 - s2 - 1; omega)
  have hf1_eq : 1 + (f1 - 1) = f1 := by omega
  have hbase_eq : (Nat.land (Nat.add (getU inv (Nat.add 1 (Nat.mul 4 i))) maskP) maskP +
      Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (getU inv s2) twoP)
        (getU inv (Nat.add 1 (Nat.mul 4 i)))) maskP) 1) maskP * 2^(f1 - 1)) % 2^686 =
      canonBase inv (1 + 4 * i) s2 f1 := by
    unfold canonBase
    rw [land_maskP, land_maskP, land_maskP, twoP_eq, maskP_eq, nat_shl]
    rfl
  rw [hf1_eq, hbase_eq] at hf1_ok
  have hf2_ok := checkStage1F2_at hf1_ok (j := f2 - (f1 + 1)) (by change f2 - (f1 + 1) < (330 - s2) - f1; omega)
  have hf2_eq : f1 + 1 + (f2 - (f1 + 1)) = f2 := by omega
  have hdiv2 : canonBase inv (1 + 4 * i) s2 f1 / 2^(f1 + 1) / 2^(f2 - (f1 + 1)) =
      canonBase inv (1 + 4 * i) s2 f1 / 2^f2 := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, hf2_eq]
  rw [hf2_eq, hdiv2, land_maskK2] at hf2_ok
  let neg_hi := (getU inv s2 % 2^356 + 2^356 - (canonBase inv (1 + 4 * i) s2 f1 / 2^f2) % 2^356) % 2^356
  obtain ⟨t, ht, hk_eq⟩ := key_in_span (neg_hi := neg_hi) hq
  have hact := hf2_ok t ht
  rw [active5Fast_eq] at hact
  change bl.active (((neg_hi + q) % 2^356) / 2^321) = true
  rw [hk_eq]
  exact hact

-- ===== 9. Stage 2 Soundness (4-guard-bit sweep + R-Cases A, B, C, D) =====

private theorem guard4_sound {A u4 f : ℕ} (hA : A < 2^356) (hf : f ≤ 317) :
    let rval := (A + 2^356 - (u4 * 2^f) % 2^356) % 2^356
    let Ahi4 := A / 2^317
    let Vhi4 := (u4 / 2^(317 - f)) % 2^39
    let d := (Ahi4 + 2^39 - Vhi4) % 2^39
    let k := d / 16
    (d % 16 ≠ 0 → rval / 2^321 = k) ∧
    (rval / 2^321 = k ∨ rval / 2^321 = (k + (2^35 - 1)) % 2^35) := by
  intro rval Ahi4 Vhi4 d k
  let v := (u4 * 2^f) % 2^356
  have hVhi4 : v / 2^317 = Vhi4 := by
    change ((u4 * 2^f) % 2^(317 + 39)) / 2^317 = (u4 / 2^(317 - f)) % 2^39
    rw [mod_div_pow_split]
    congr 1
    have h317 : 2^317 = 2^(317 - f) * 2^f := by rw [← pow_add, Nat.sub_add_cancel hf]
    rw [h317, Nat.mul_div_mul_right _ _ (Nat.two_pow_pos f)]
  have hAhi4_lt : Ahi4 < 2^39 := by
    have : A < 2^317 * 2^39 := by rw [← pow_add]; exact hA
    exact Nat.div_lt_of_lt_mul this
  have hVhi4_lt : Vhi4 < 2^39 := Nat.mod_lt _ (Nat.two_pow_pos 39)
  have hAlo_lt : A % 2^317 < 2^317 := Nat.mod_lt _ (Nat.two_pow_pos 317)
  have hVlo_lt : v % 2^317 < 2^317 := Nat.mod_lt _ (Nat.two_pow_pos 317)
  have hA_eq : A = 2^317 * Ahi4 + A % 2^317 := (Nat.div_add_mod A (2^317)).symm
  have hv_eq : v = 2^317 * Vhi4 + v % 2^317 := by
    rw [← hVhi4]; exact (Nat.div_add_mod v (2^317)).symm
  have h321 : rval / 2^321 = (rval / 2^317) / 16 := by
    rw [Nat.div_div_eq_div_mul]; rfl
  have hd_lt : d < 2^39 := Nat.mod_lt _ (Nat.two_pow_pos 39)
  have hk_lt : k < 2^35 := by
    have : d < 16 * 2^35 := by
      calc d < 2^39 := hd_lt
        _ = 2^4 * 2^35 := by rw [← pow_add]
        _ = 16 * 2^35 := rfl
    exact Nat.div_lt_of_lt_mul this
  have hdiv190 : rval / 2^317 = d ∨ rval / 2^317 = (d + 2^39 - 1) % 2^39 := by
    have h356 : (2 : ℕ)^356 = 2^317 * 2^39 := by rw [← pow_add]
    by_cases hcmp : v % 2^317 ≤ A % 2^317
    · left
      have hsub : A + 2^356 - v = 2^317 * (Ahi4 + 2^39 - Vhi4) + (A % 2^317 - v % 2^317) := by
        apply Nat.add_right_cancel (m := v)
        have hvle : v ≤ A + 2^356 := by
          have : v < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
          exact le_trans this.le (Nat.le_add_left _ _)
        rw [Nat.sub_add_cancel hvle]
        have h1 : A % 2^317 - v % 2^317 + v % 2^317 = A % 2^317 := Nat.sub_add_cancel hcmp
        have h2 : Ahi4 + 2^39 - Vhi4 + Vhi4 = Ahi4 + 2^39 := add_sub_add_cancel hVhi4_lt.le
        calc A + 2^356 = 2^317 * (Ahi4 + 2^39) + A % 2^317 := by
              conv_lhs => rw [hA_eq, h356]
              ring
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4 + Vhi4) + (A % 2^317 - v % 2^317 + v % 2^317) := by rw [h1, h2]
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4) + (A % 2^317 - v % 2^317) + (2^317 * Vhi4 + v % 2^317) := by ring
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4) + (A % 2^317 - v % 2^317) + v := by rw [← hv_eq]
      change (A + 2^356 - v) % 2^(317 + 39) / 2^317 = d
      rw [mod_div_pow_split, hsub, Nat.mul_add_div (Nat.two_pow_pos 317),
          Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) hAlo_lt), Nat.add_zero]
    · right
      have hlt_lo : A % 2^317 < v % 2^317 := Nat.lt_of_not_ge hcmp
      have hpos_hi : 1 ≤ Ahi4 + 2^39 - Vhi4 := by
        have : 1 + Vhi4 ≤ 2^39 := by rw [Nat.add_comm]; exact hVhi4_lt
        exact Nat.le_sub_of_add_le (le_trans this (Nat.le_add_left _ _))
      have hsub : A + 2^356 - v = 2^317 * (Ahi4 + 2^39 - Vhi4 - 1) + (2^317 + A % 2^317 - v % 2^317) := by
        apply Nat.add_right_cancel (m := v)
        have hvle : v ≤ A + 2^356 := by
          have : v < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
          exact le_trans this.le (Nat.le_add_left _ _)
        rw [Nat.sub_add_cancel hvle]
        have h1 : 2^317 + A % 2^317 - v % 2^317 + v % 2^317 = 2^317 + A % 2^317 :=
          Nat.sub_add_cancel (le_trans hVlo_lt.le (Nat.le_add_right _ _))
        have h2 : (Ahi4 + 2^39 - Vhi4 - 1) + 1 + Vhi4 = Ahi4 + 2^39 := by
          rw [Nat.sub_add_cancel hpos_hi, add_sub_add_cancel hVhi4_lt.le]
        calc A + 2^356 = 2^317 * (Ahi4 + 2^39) + A % 2^317 := by
              conv_lhs => rw [hA_eq, h356]
              ring
          _ = 2^317 * ((Ahi4 + 2^39 - Vhi4 - 1) + 1 + Vhi4) + A % 2^317 := by rw [h2]
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4 - 1) + 2^317 * Vhi4 + (2^317 + A % 2^317) := by ring
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4 - 1) + 2^317 * Vhi4 + (2^317 + A % 2^317 - v % 2^317 + v % 2^317) := by rw [h1]
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4 - 1) + (2^317 + A % 2^317 - v % 2^317) + (2^317 * Vhi4 + v % 2^317) := by ring
          _ = 2^317 * (Ahi4 + 2^39 - Vhi4 - 1) + (2^317 + A % 2^317 - v % 2^317) + v := by rw [← hv_eq]
      have hrem_lt : 2^317 + A % 2^317 - v % 2^317 < 2^317 := by
        apply Nat.sub_lt_left_of_lt_add (le_trans hVlo_lt.le (Nat.le_add_right _ _))
        rw [Nat.add_comm (v % 2^317)]
        exact Nat.add_lt_add_left hlt_lo _
      change (A + 2^356 - v) % 2^(317 + 39) / 2^317 = (d + 2^39 - 1) % 2^39
      rw [mod_div_pow_split, hsub, Nat.mul_add_div (Nat.two_pow_pos 317),
          Nat.div_eq_of_lt hrem_lt, Nat.add_zero]
      set m := Ahi4 + 2^39 - Vhi4
      change (m - 1) % 2^39 = (m % 2^39 + 2^39 - 1) % 2^39
      by_cases hm : m < 2^39
      · rw [Nat.mod_eq_of_lt hm]
        have heq : m + 2^39 - 1 = 2^39 + (m - 1) := by
          rw [Nat.add_comm m (2^39), Nat.add_sub_assoc hpos_hi]
        rw [heq, Nat.add_mod_left]
      · have hge : 2^39 ≤ m := Nat.le_of_not_lt hm
        have hm_lt : m < 2^39 + 2^39 := by
          calc m ≤ Ahi4 + 2^39 := Nat.sub_le _ _
            _ < 2^39 + 2^39 := Nat.add_lt_add_right hAhi4_lt _
        have hm1 : m % 2^39 = m - 2^39 := by
          have : m = 2^39 + (m - 2^39) := (Nat.add_sub_of_le hge).symm
          conv_lhs => rw [this]
          rw [Nat.add_mod_left, Nat.mod_eq_of_lt (Nat.sub_lt_left_of_lt_add hge hm_lt)]
        rw [hm1, Nat.sub_add_cancel hge]
  rw [h321]
  rcases hdiv190 with heq | heq
  · rw [heq]; exact ⟨fun _ => rfl, Or.inl rfl⟩
  · rw [heq]
    constructor
    · intro hne
      have hdpos : 1 ≤ d := Nat.pos_of_ne_zero (fun h0 => hne (by rw [h0]))
      have hdm : (d + 2^39 - 1) % 2^39 = d - 1 := by
        rw [Nat.add_comm d (2^39), Nat.add_sub_assoc hdpos, Nat.add_mod_left,
            Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) hd_lt)]
      rw [hdm]
      change (d - 1) / 16 = d / 16
      have hmod_ge1 : 1 ≤ d % 16 := Nat.pos_of_ne_zero hne
      have hd_eq : d - 1 = 16 * (d / 16) + (d % 16 - 1) := by
        have := Nat.div_add_mod d 16
        rw [← Nat.add_sub_assoc hmod_ge1, this]
      rw [hd_eq, Nat.mul_add_div (by decide),
          Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) (Nat.mod_lt d (by decide))),
          Nat.add_zero]
    · by_cases hd0 : d = 0
      · right
        dsimp only [k]
        rw [hd0, Nat.zero_add, Nat.zero_div, Nat.zero_add]
        have h35 : (2 : ℕ)^35 - 1 < 2^35 := Nat.sub_lt (Nat.two_pow_pos 35) (by decide)
        rw [Nat.mod_eq_of_lt (Nat.sub_lt (Nat.two_pow_pos 39) (by decide)), Nat.mod_eq_of_lt h35]
        have hsp : (2 : ℕ)^39 - 1 = 16 * (2^35 - 1) + 15 :=
          pow_sub1_split (m := 4) (k := 35)
        rw [hsp, Nat.mul_add_div (by decide), show 15 / 16 = 0 by rfl, Nat.add_zero]
      · have hdpos : 1 ≤ d := Nat.pos_of_ne_zero hd0
        have hdm : (d + 2^39 - 1) % 2^39 = d - 1 := by
          rw [Nat.add_comm d (2^39), Nat.add_sub_assoc hdpos, Nat.add_mod_left,
              Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) hd_lt)]
        rw [hdm]
        by_cases hmod16 : d % 16 = 0
        · right
          have hkpos : 1 ≤ k := by
            have := Nat.div_add_mod d 16
            rw [hmod16, Nat.add_zero] at this
            change 1 ≤ d / 16
            cases hdk : d / 16 with
            | zero => rw [hdk, Nat.mul_zero] at this; exact False.elim (hd0 this.symm)
            | succ _ => exact Nat.succ_pos _
          have h1 : (d - 1) / 16 = k - 1 := by
            have hd_eq : d - 1 = 16 * (k - 1) + 15 := by
              have hdiv : 16 * k = d := by
                have := Nat.div_add_mod d 16
                rwa [hmod16, Nat.add_zero] at this
              apply Nat.add_right_cancel (m := 1)
              rw [Nat.sub_add_cancel hdpos, Nat.add_assoc, show 15 + 1 = 16 by rfl,
                  ← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hkpos, hdiv]
            rw [hd_eq, Nat.mul_add_div (by decide), show 15 / 16 = 0 by rfl, Nat.add_zero]
          have h2 : (k + (2^35 - 1)) % 2^35 = k - 1 := by
            have heq : k + (2^35 - 1) = 2^35 + (k - 1) := by
              rw [Nat.add_comm k (2^35 - 1), ← Nat.sub_add_comm (Nat.one_le_two_pow),
                  Nat.add_sub_assoc hkpos]
            rw [heq, Nat.add_mod_left, Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) hk_lt)]
          rw [h1, h2]
        · left
          have hmod_ge1 : 1 ≤ d % 16 := Nat.pos_of_ne_zero hmod16
          have hd_eq : d - 1 = 16 * k + (d % 16 - 1) := by
            have := Nat.div_add_mod d 16
            rw [← Nat.add_sub_assoc hmod_ge1, this]
          rw [hd_eq, Nat.mul_add_div (by decide),
              Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) (Nat.mod_lt d (by decide))),
              Nat.add_zero]

private theorem sweepWordR_sound {bl : Bloom5} {tr : TableR} {A u4 cnt word fTop j : ℕ}
    (hA : A < 2^356) (hfTop : fTop ≤ 317) (hcnt : cnt ≤ 23) (hj : j < cnt) (hjf : j ≤ fTop)
    (hword : word = (u4 / 2^(317 - fTop)) % 2^62)
    (ok : sweepWordR bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr A u4 (A / 2^317) cnt word fTop = true) :
    slowHitR bl tr A u4 (fTop - j) = true := by
  have hinv : ∀ t < cnt, t ≤ fTop → (word / 2^t) % 2^39 = (u4 / 2^(317 - (fTop - t))) % 2^39 := by
    intro t ht htf
    rw [hword]
    have h62 : (62 : ℕ) = t + (62 - t) := by clear hA hword; omega
    rw [h62, mod_div_pow_split, Nat.div_div_eq_div_mul, ← pow_add,
        show 317 - fTop + t = 317 - (fTop - t) by clear hA hword; omega]
    have h39 : 39 ≤ 62 - t := by clear hA hword; omega
    exact Nat.mod_mod_of_dvd _ (Nat.pow_dvd_pow 2 h39)
  clear hword hcnt
  revert hinv
  induction cnt generalizing word fTop j with
  | zero => omega
  | succ cnt ih =>
    intro hinv
    rw [sweepWordR] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      simp only [Nat.sub_zero]
      have hw0 := hinv 0 (Nat.succ_pos _) (Nat.zero_le _)
      rw [pow_zero, Nat.div_one, Nat.sub_zero] at hw0
      have h1 := ok.1
      rw [twoW4_eq, land_maskW4, land_maskW4, hw0, nat_shr,
          show (2 : ℕ)^4 = 16 by rfl, land_maskW, maskW_eq,
          nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      have hmod15 : Nat.land ((A / 2^317 + 2^39 - u4 / 2^(317 - fTop) % 2^39) % 2^39) 15 =
          ((A / 2^317 + 2^39 - u4 / 2^(317 - fTop) % 2^39) % 2^39) % 16 :=
        nat_land_mod _ 4
      rw [hmod15] at h1
      have hg := guard4_sound (u4 := u4) hA hfTop
      set d := (A / 2^317 + 2^39 - u4 / 2^(317 - fTop) % 2^39) % 2^39
      set k := d / 16
      set rval := (A + 2^356 - (u4 * 2^fTop) % 2^356) % 2^356
      unfold slowHitR checkROne
      simp only [valB_eq]
      rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_shr, nat_add_eq, nat_sub_eq]
      change (!bl.active (rval / 2^321) || tr.contains (rval / 2^321) rval) = true
      by_cases hact : bl.active (rval / 2^321) = true
      · have htrig : (active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k ||
            (Nat.beq (d % 16) 0 &&
             active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 ((k + (2^35 - 1)) % 2^35))) = true := by
          rw [active5Fast_eq, active5Fast_eq, Bool.or_eq_true, Bool.and_eq_true]
          by_cases hd16 : d % 16 = 0
          · have hbeq : Nat.beq (d % 16) 0 = true := by rw [hd16]; rfl
            rcases hg.2 with heq | heq
            · left; dsimp only [k]; rw [← heq]; exact hact
            · right; exact ⟨hbeq, by dsimp only [k]; rw [← heq]; exact hact⟩
          · left
            have hkeq : rval / 2^321 = k := hg.1 hd16
            rw [← hkeq]; exact hact
        rw [htrig, Bool.not_true, Bool.false_or] at h1
        unfold slowHitR checkROne at h1
        simp only [valB_eq] at h1
        rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_shr, nat_add_eq, nat_sub_eq] at h1
        exact h1
      · have hactf : bl.active (rval / 2^321) = false := Bool.eq_false_iff.mpr hact
        rw [hactf]; rfl
    | succ j =>
      have hinv' : ∀ t < cnt, t ≤ Nat.sub fTop 1 → (Nat.shiftRight word 1 / 2^t) % 2^39 =
          (u4 / 2^(317 - (Nat.sub fTop 1 - t))) % 2^39 := by
        intro t ht htf
        rw [nat_shr, Nat.div_div_eq_div_mul, ← pow_add, show 1 + t = t + 1 by omega,
            show Nat.sub fTop 1 - t = fTop - (t + 1) by change fTop - 1 - t = _; omega]
        exact hinv (t + 1) (Nat.succ_lt_succ ht) (by change t ≤ fTop - 1 at htf; omega)
      have h := ih (by change fTop - 1 ≤ 317; omega) (Nat.lt_of_succ_lt_succ hj)
        (by change j ≤ fTop - 1; omega) ok.2 hinv'
      rwa [show Nat.sub fTop 1 - j = fTop - (j + 1) by change fTop - 1 - j = _; omega] at h

private theorem sweepChunksR_sound {bl : Bloom5} {tr : TableR} {A u4 k fTop rem f : ℕ}
    (hA : A < 2^356) (hfTop : fTop ≤ 317) (hrem : rem ≤ fTop + 1)
    (hk : rem ≤ 23 * k) (hf_le : f ≤ fTop) (hf_gt : fTop - f < rem)
    (ok : sweepChunksR bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr A u4 (A / 2^317) k fTop rem = true) :
    slowHitR bl tr A u4 f = true := by
  induction k generalizing fTop rem with
  | zero => omega
  | succ k ih =>
    rw [sweepChunksR] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    have hmin_eq : min329 23 rem = min 23 rem := by
      unfold min329
      by_cases h : 23 ≤ rem
      · rw [Nat.ble_eq_true_of_le h, Nat.min_eq_left h]; simp
      · rw [ble_eq_false (by omega), Nat.min_eq_right (by omega)]; simp
    by_cases hlt : fTop - f < min 23 rem
    · have h1 := ok.1
      rw [hmin_eq, land_m62, nat_shr, nat_sub_eq] at h1
      have hsw := sweepWordR_sound hA hfTop (Nat.min_le_left 23 rem) hlt (by omega) rfl h1
      rwa [show fTop - (fTop - f) = f by omega] at hsw
    · have hge : 23 ≤ rem := by omega
      have h23 : 23 ≤ fTop - f := by omega
      exact ih (by change fTop - 23 ≤ 317; omega)
        (by change rem - 23 ≤ fTop - 23 + 1; omega)
        (by change rem - 23 ≤ 23 * k; omega)
        (by change f ≤ fTop - 23; omega)
        (by change fTop - 23 - f < rem - 23; omega) ok.2

private theorem tailLoopR_sound {bl : Bloom5} {tr : TableR} {A u4 cnt f0 f : ℕ}
    (hf0 : f0 ≤ f) (hf1 : f < f0 + cnt)
    (ok : tailLoopR bl tr A u4 cnt f0 = true) :
    slowHitR bl tr A u4 f = true := by
  induction cnt generalizing f0 with
  | zero => omega
  | succ cnt ih =>
    rw [tailLoopR, Bool.and_eq_true] at ok
    by_cases heq : f = f0
    · exact heq ▸ ok.1
    · exact ih (by change f0 + 1 ≤ f; omega) (by change f < f0 + 1 + cnt; omega) ok.2

private theorem checkRCaseBLoop_at {bl : Bloom5} {tr : TableR} {u3 cnt sh j : ℕ}
    (hsh : sh < 2^356) (ok : checkRCaseBLoop bl tr u3 cnt sh = true) (hj : j < cnt) :
    let rv := (u3 + 2^356 - (sh * 2^j) % 2^356) % 2^356
    checkROne bl tr rv = true ∧ checkROne bl tr ((rv + 2^355) % 2^356) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkRCaseBLoop] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [twoK2_eq, land_maskK2, land_maskK2, bit355_eq, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [pow_zero, Nat.mul_one, Nat.mod_eq_of_lt hsh]
      exact h1
    | succ j =>
      have hsh1 : Nat.land (Nat.shiftLeft sh 1) maskK2 < 2^356 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
      have h := ih hsh1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskK2, nat_shl] at h
      have hmod : ((sh * 2^1) % 2^356 * 2^j) % 2^356 = (sh * 2^(j + 1)) % 2^356 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]; congr 1; rw [pow_succ]; ring
      rw [hmod] at h
      exact h

private theorem checkStage2L3_at {bl : Bloom5} {tr : TableR} {u3 u4 f_hi cnt l3 shDiff j : ℕ}
    (_hu3 : u3 < 2^356) (hsh : shDiff < 2^356)
    (ok : checkStage2L3 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr u3 u4 f_hi cnt l3 shDiff = true)
    (hj : j < cnt) :
    let l3' := l3 + j
    let A := (u3 + (shDiff * 2^j) % 2^356) % 2^356
    checkROne bl tr A = true ∧
    (∀ f, l3' + 1 ≤ f → f < f_hi → slowHitR bl tr A u4 f = true) := by
  induction cnt generalizing l3 shDiff j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage2L3] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have hA_eq : (u3 + (shDiff * 2^0) % 2^356) % 2^356 = Nat.land (Nat.add u3 shDiff) maskK2 := by
        rw [pow_zero, Nat.mul_one, Nat.mod_eq_of_lt hsh, land_maskK2]; rfl
      rw [hA_eq, Nat.add_zero]
      refine ⟨ok.1.1, ?_⟩
      intro f hflo hfhi
      have h2 := ok.1.2
      have hble0 : Nat.ble f_hi (Nat.add l3 1) = false :=
        ble_eq_false (by change l3 + 1 < f_hi; omega)
      rw [hble0] at h2
      simp only [Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at h2
      have hmin_eq : min329 318 f_hi = min 318 f_hi := by
        unfold min329
        by_cases h : 318 ≤ f_hi
        · rw [Nat.ble_eq_true_of_le h, Nat.min_eq_left h]; simp
        · rw [ble_eq_false (by omega), Nat.min_eq_right (by omega)]; simp
      have hmax_eq : max329 (Nat.add l3 1) (min329 318 f_hi) = max (l3 + 1) (min 318 f_hi) := by
        rw [hmin_eq]; unfold max329
        by_cases h : l3 + 1 ≤ min 318 f_hi
        · rw [Nat.ble_eq_true_of_le h, Nat.max_eq_right h]; simp
        · have hlt : min 318 f_hi < l3 + 1 := Nat.lt_of_not_ge h
          rw [ble_eq_false hlt, Nat.max_eq_left hlt.le]; simp
      rw [hmax_eq, hmin_eq] at h2
      set A := Nat.land (Nat.add u3 shDiff) maskK2
      have hA_lt : A < 2^356 := by dsimp only [A]; rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
      by_cases hf318 : f < min 318 f_hi
      · have hsw := h2.1
        have hble1 : Nat.ble (min 318 f_hi) (Nat.add l3 1) = false :=
          ble_eq_false (lt_of_le_of_lt hflo hf318)
        rw [hble1] at hsw
        simp only [Bool.false_eq_true, ↓reduceIte] at hsw
        rw [nat_shr] at hsw
        have hnSw : Nat.sub (min 318 f_hi) (Nat.add l3 1) ≤
            23 * Nat.div (Nat.add (Nat.sub (min 318 f_hi) (Nat.add l3 1)) 22) 23 := by
          change min 318 f_hi - (l3 + 1) ≤ 23 * ((min 318 f_hi - (l3 + 1) + 22) / 23); omega
        exact sweepChunksR_sound hA_lt
          (by change min 318 f_hi - 1 ≤ 317; omega)
          (by change min 318 f_hi - (l3 + 1) ≤ min 318 f_hi - 1 + 1; omega)
          hnSw (by change f ≤ min 318 f_hi - 1; omega)
          (by change min 318 f_hi - 1 - f < min 318 f_hi - (l3 + 1); omega) hsw
      · have htl := h2.2
        have hge : max (l3 + 1) (min 318 f_hi) ≤ f := by omega
        have hble2 : Nat.ble f_hi (max (l3 + 1) (min 318 f_hi)) = false :=
          ble_eq_false (by omega)
        rw [hble2] at htl
        simp only [Bool.false_eq_true, ↓reduceIte] at htl
        exact tailLoopR_sound hge (by change f < max (l3 + 1) (min 318 f_hi) + (f_hi - max (l3 + 1) (min 318 f_hi)); omega) htl
    | succ j =>
      have hsh1 : Nat.land (Nat.shiftLeft shDiff 1) maskK2 < 2^356 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
      have h := ih hsh1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskK2, nat_shl, nat_add_eq] at h
      have hl : l3 + 1 + j = l3 + (j + 1) := by omega
      have hmod : ((shDiff * 2^1) % 2^356 * 2^j) % 2^356 = (shDiff * 2^(j + 1)) % 2^356 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]; congr 1; rw [pow_succ]; ring
      rw [hl, hmod] at h
      exact h

private theorem slowHitR_eq {bl : Bloom5} {tr : TableR} {A u4 f : ℕ}
    (ok : slowHitR bl tr A u4 f = true) :
    checkROne bl tr ((A + 2^356 - (u4 * 2^f) % 2^356) % 2^356) = true := by
  unfold slowHitR at ok
  simp only [valB_eq] at ok
  rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_add_eq, nat_sub_eq] at ok
  exact ok

/-- R-side telescoping and case split: proves `checkROne bl tr ((u s2 * (x2 + 1)) % 2^356) = true`. -/
theorem stage2_sound {inv : ℕ} {bl : Bloom5} {tr : TableR}
    (tab : Inverses 686 354 (getU inv))
    (hab : checkRCaseAB inv bl tr = true)
    (h2 : PureDone (checkStage2Pair inv bl tr) 0 125316)
    {x2 x3 x4 x5 s2 a3 l3 a4 l4 a5 l5 : ℕ}
    (hs2 : s2 < 329) (hs3_lo : 9 ≤ s2 + a3) (hs4_lo : 17 ≤ s2 + a3 + a4)
    (hs5 : 354 ≤ s2 + a3 + a4 + a5)
    (b3 : Block x2 x3 a3 l3) (b4 : Block x3 x4 a4 l4) (b5 : Block x4 x5 a5 l5) :
    checkROne bl tr ((getU inv s2 * (x2 + 1)) % 2^356) = true := by
  set u := getU inv
  set s3 := s2 + a3
  set s4 := s3 + a4
  set rval := (u s2 * (x2 + 1)) % 2^356
  have hdiv2 : 2^s2 ∣ u s2 := tab.div (by omega) (by omega)
  unfold checkRCaseAB at hab
  simp only [Bool.and_eq_true] at hab
  by_cases hs3 : 354 ≤ s3
  · have hd : 2^354 ∣ u s2 * (x2 + 1) := by
      have h1 : 2^s3 ∣ u s2 * (x2 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv2 b3.div
      exact (Nat.pow_dvd_pow 2 hs3).trans h1
    have h356_4 : (2 : ℕ)^356 = 2^354 * 4 := by
      calc (2 : ℕ)^356 = 2^354 * 2^2 := pow_add 2 354 2
        _ = 2^354 * 4 := rfl
    have hd' : 2^354 ∣ rval := by
      obtain ⟨c, hc⟩ := hd
      refine ⟨c % 4, ?_⟩
      change (u s2 * (x2 + 1)) % 2^356 = 2^354 * (c % 4)
      rw [hc, h356_4, Nat.mul_mod_mul_left]
    obtain ⟨m, hm⟩ := hd'
    have hm_lt : m < 4 := by
      have hr : rval < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
      rw [hm, h356_4] at hr
      exact Nat.lt_of_mul_lt_mul_left hr
    interval_cases m
    · rw [hm, Nat.mul_zero]; exact hab.1.1.1.1
    · rw [hm, Nat.mul_one, ← bit354_eq]; exact hab.1.1.1.2
    · rw [hm, show 2^354 * 2 = bit355 by rw [bit355_eq]; exact (pow_succ 2 354).symm]
      exact hab.1.1.2
    · rw [hm, show 2^354 * 3 = Nat.add bit354 bit355 by
        rw [bit354_eq, bit355_eq, pow_succ]; change 2^354 * 3 = 2^354 + 2^354 * 2; ring]
      exact hab.1.2
  have hs3_lt : s3 < 354 := by omega
  have hdiv3 : 2^s3 ∣ u s3 := tab.div (by omega) hs3_lt
  have hadv3 : u s2 * (x2 + 1) ≡ u s3 * (1 + 2^l3 * x3) [MOD 2^356] :=
    (tab.advance b3 hs3_lt).of_dvd (Nat.pow_dvd_pow 2 (by omega : 356 ≤ 686))
  let u3 := u s3 % 2^356
  have hu3_lt : u3 < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
  have hstep3 : u s2 * (x2 + 1) + 2^l3 * u s3 ≡ u s3 + 2^l3 * (u s3 * (x3 + 1)) [MOD 2^356] := by
    have h := hadv3.add_right (2^l3 * u s3)
    rw [show u s3 * (1 + 2^l3 * x3) + 2^l3 * u s3 = u s3 + 2^l3 * (u s3 * (x3 + 1)) by ring] at h
    exact h
  by_cases hs4 : 354 ≤ s4
  · have hd4 : 2^355 ∣ 2^l3 * (u s3 * (x3 + 1)) := by
      have h1 : 2^s4 ∣ u s3 * (x3 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv3 b4.div
      have h2 : 2^(l3 + s4) ∣ 2^l3 * (u s3 * (x3 + 1)) := by rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
      have hl3 : 1 ≤ l3 := b3.down
      exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
    obtain ⟨c4, hc4⟩ := hd4
    have hrem : (2^l3 * (u s3 * (x3 + 1))) % 2^356 = 0 ∨ (2^l3 * (u s3 * (x3 + 1))) % 2^356 = 2^355 := by
      rw [hc4, pow_succ 2 355, Nat.mul_mod_mul_left]
      rcases Nat.mod_two_eq_zero_or_one c4 with h0 | h1
      · left; rw [h0, Nat.mul_zero]
      · right; rw [h1, Nat.mul_one]
    have hrow := every_at hab.2 (i := s3 - 9) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have hs3_eq : Nat.add (s3 - 9) 9 = s3 := by change (s3 - 9) + 9 = s3; omega
    rw [hs3_eq, land_maskK2] at hrow
    by_cases hl3_big : 356 ≤ s3 + l3
    · have hdu3 : 2^356 ∣ 2^l3 * u s3 := by
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hl3_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv3 _)
      have hm : u s2 * (x2 + 1) ≡ u3 + (2^l3 * (u s3 * (x3 + 1))) % 2^356 [MOD 2^356] := by
        have h0 := (Nat.modEq_zero_iff_dvd.mpr hdu3).add_left (u s2 * (x2 + 1))
        rw [Nat.add_zero] at h0
        exact h0.symm.trans (hstep3.trans ((Nat.mod_modEq _ _).symm.add (Nat.mod_modEq _ _).symm))
      rcases hrem with hr0 | hr1
      · rw [hr0, Nat.add_zero] at hm
        have heq : rval = u3 := by
          rw [Nat.ModEq] at hm
          rw [← Nat.mod_eq_of_lt hu3_lt]
          exact hm
        rw [heq]; exact hrow.1.1
      · rw [hr1] at hm
        have heq : rval = (u3 + 2^355) % 2^356 := by rw [Nat.ModEq] at hm; exact hm
        have hok := hrow.1.2
        rw [land_maskK2, bit355_eq, nat_add_eq] at hok
        rw [heq]; exact hok
    · have hl3_pos : 1 ≤ l3 := b3.down
      have hsh_lt : Nat.land (Nat.shiftLeft u3 1) maskK2 < 2^356 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
      have hloop := checkRCaseBLoop_at hsh_lt hrow.2 (j := l3 - 1) (by change l3 - 1 < 355 - s3; omega)
      rw [land_maskK2, nat_shl] at hloop
      have hpow_mod : ((u3 * 2^1) % 2^356 * 2^(l3 - 1)) % 2^356 = (2^l3 * u s3) % 2^356 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
        have he : u3 * 2^1 * 2^(l3 - 1) = 2^l3 * u3 := by
          rw [Nat.mul_assoc, ← pow_add, show 1 + (l3 - 1) = l3 by omega, Nat.mul_comm]
        rw [he, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
      rw [hpow_mod] at hloop
      set rv := (u3 + 2^356 - (2^l3 * u s3) % 2^356) % 2^356
      have hrv_add : rv + 2^l3 * u s3 ≡ u s3 [MOD 2^356] := by
        refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
        rw [add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 356)).le]
        change (u3 + 2^356) % 2^356 = u s3 % 2^356
        rw [Nat.add_mod_right, Nat.mod_mod]
      have hm : u s2 * (x2 + 1) ≡ rv + (2^l3 * (u s3 * (x3 + 1))) % 2^356 [MOD 2^356] := by
        apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3))
        refine hstep3.trans ?_
        have h1 : u s3 + 2^l3 * (u s3 * (x3 + 1)) ≡ (rv + 2^l3 * u s3) + (2^l3 * (u s3 * (x3 + 1))) % 2^356 [MOD 2^356] :=
          hrv_add.symm.add (Nat.mod_modEq _ _).symm
        rwa [show rv + 2^l3 * u s3 + (2^l3 * (u s3 * (x3 + 1))) % 2^356 =
          rv + (2^l3 * (u s3 * (x3 + 1))) % 2^356 + 2^l3 * u s3 by ring] at h1
      rcases hrem with hr0 | hr1
      · rw [hr0] at hm
        have heq : rval = rv := by
          have hrv_lt : rv < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
          rw [Nat.ModEq, add_zero, Nat.mod_eq_of_lt hrv_lt] at hm
          exact hm
        rw [heq]; exact hloop.1
      · rw [hr1] at hm
        have heq : rval = (rv + 2^355) % 2^356 := by rw [Nat.ModEq] at hm; exact hm
        rw [heq]; exact hloop.2
  have hs4_lt : s4 < 354 := by omega
  have hdiv4 : 2^s4 ∣ u s4 := tab.div (by omega) hs4_lt
  have hadv4 : u s3 * (x3 + 1) ≡ u s4 * (1 + 2^l4 * x4) [MOD 2^356] :=
    (tab.advance b4 hs4_lt).of_dvd (Nat.pow_dvd_pow 2 (by omega : 356 ≤ 686))
  have hd5 : 2^356 ∣ 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
    have h1 : 2^(s4 + a5) ∣ u s4 * (x4 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv4 b5.div
    have h2 : 2^((l3 + l4) + (s4 + a5)) ∣ 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
      rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
    have hl3 : 1 ≤ l3 := b3.down
    have hl4 : 1 ≤ l4 := b4.down
    exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
  have hmaster : u s2 * (x2 + 1) + 2^l3 * u s3 + 2^(l3 + l4) * u s4 ≡
      u s3 + 2^l3 * u s4 [MOD 2^356] := by
    have h1 := hstep3.trans ((hadv4.mul_left (2^l3)).add_left (u s3))
    have h2 := h1.add_right (2^(l3 + l4) * u s4)
    have hrhs : u s3 + 2^l3 * (u s4 * (1 + 2^l4 * x4)) + 2^(l3 + l4) * u s4 =
        (u s3 + 2^l3 * u s4) + 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
      rw [pow_add]; ring
    rw [hrhs] at h2
    have h0 := (Nat.modEq_zero_iff_dvd.mpr hd5).add_left (u s3 + 2^l3 * u s4)
    rw [Nat.add_zero] at h0
    exact h2.trans h0
  by_cases hl3_big : 356 ≤ s3 + l3
  · have hdu3 : 2^356 ∣ 2^l3 * u s3 := by
      rw [Nat.mul_comm]
      exact (Nat.pow_dvd_pow 2 hl3_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv3 _)
    have hdu4 : 2^356 ∣ 2^l3 * u s4 := by
      rw [Nat.mul_comm]
      have h356 : 356 ≤ s4 + l3 := by have := b4.up; omega
      exact (Nat.pow_dvd_pow 2 h356).trans
        (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv4 _)
    have hdu4b : 2^356 ∣ 2^(l3 + l4) * u s4 := by
      rw [pow_add, Nat.mul_right_comm]; exact dvd_mul_of_dvd_left hdu4 _
    have hm : u s2 * (x2 + 1) ≡ u3 [MOD 2^356] := by
      have hlhs : u s2 * (x2 + 1) + 2^l3 * u s3 + 2^(l3 + l4) * u s4 ≡ u s2 * (x2 + 1) [MOD 2^356] := by
        rw [Nat.add_assoc]
        have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hdu3 hdu4b)).add_left (u s2 * (x2 + 1))
        rwa [Nat.add_zero] at h0
      have hrhs' : u s3 + 2^l3 * u s4 ≡ u3 [MOD 2^356] := by
        have h0 := (Nat.modEq_zero_iff_dvd.mpr hdu4).add_left (u s3)
        rw [Nat.add_zero] at h0
        exact h0.trans (Nat.mod_modEq _ _).symm
      exact hlhs.symm.trans (hmaster.trans hrhs')
    have heq : rval = u3 := by
      rw [Nat.ModEq] at hm
      rw [← Nat.mod_eq_of_lt hu3_lt]
      exact hm
    have hrow := every_at hab.2 (i := s3 - 9) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have hs3_eq : Nat.add (s3 - 9) 9 = s3 := by change (s3 - 9) + 9 = s3; omega
    rw [hs3_eq, land_maskK2] at hrow
    rw [heq]; exact hrow.1.1
  have hl3_pos : 1 ≤ l3 := b3.down
  have hl4_pos : 1 ≤ l4 := b4.down
  have hidx_lt : s3 * 354 + s4 < 125316 := by omega
  have hpair := h2 (s3 * 354 + s4) (Nat.zero_le _) hidx_lt
  unfold checkStage2Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (s3 * 354 + s4) 354 = s3 := by
    change (s3 * 354 + s4) / 354 = s3
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs4_lt, Nat.add_zero]
  have hmod : Nat.mod (s3 * 354 + s4) 354 = s4 := by
    change (s3 * 354 + s4) % 354 = s4
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs4_lt]
  rw [hdiv, hmod] at hpair
  have hblt : Nat.blt s3 9 = false := ble_eq_false (by omega)
  have hble : Nat.ble s4 s3 = false := ble_eq_false (by have := b4.up; omega)
  have hblt4 : Nat.blt s4 17 = false := ble_eq_false (by omega)
  rw [hblt, hble, hblt4] at hpair
  simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hpair
  let u4 := u s4 % 2^356
  let diff := (u4 + 2^356 - u3) % 2^356
  have hsh_lt : Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (Nat.land (u s4) maskK2) twoK2)
      (Nat.land (u s3) maskK2)) maskK2) 1) maskK2 < 2^356 := by
    rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
  have hu3_lt' : Nat.land (u s3) maskK2 < 2^356 := by
    rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
  have hl3_ok := checkStage2L3_at hu3_lt' hsh_lt hpair (j := l3 - 1) (by change l3 - 1 < 355 - s3; omega)
  rw [land_maskK2, land_maskK2, land_maskK2, land_maskK2, twoK2_eq, nat_shl, nat_add_eq, nat_sub_eq] at hl3_ok
  set A := (u3 + ((diff * 2^1) % 2^356 * 2^(l3 - 1)) % 2^356) % 2^356
  have hA_mod : A + 2^l3 * u s3 ≡ u s3 + 2^l3 * u s4 [MOD 2^356] := by
    have hdiff_pow : ((diff * 2^1) % 2^356 * 2^(l3 - 1)) % 2^356 ≡ 2^l3 * diff [MOD 2^356] := by
      refine (Nat.mod_modEq _ _).trans ?_
      refine ((Nat.mod_modEq _ _).mul_right _).trans ?_
      rw [Nat.mul_assoc, ← pow_add, show 1 + (l3 - 1) = l3 by omega, Nat.mul_comm]
    have hdiff_add : diff + u s3 ≡ u s4 [MOD 2^356] := by
      refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
      rw [add_sub_add_cancel hu3_lt.le]
      change (u4 + 2^356) % 2^356 = u s4 % 2^356
      rw [Nat.add_mod_right, Nat.mod_mod]
    have h1 : A + 2^l3 * u s3 ≡ (u3 + 2^l3 * diff) + 2^l3 * u s3 [MOD 2^356] :=
      ((Nat.mod_modEq _ _).trans (hdiff_pow.add_left u3)).add_right _
    refine h1.trans ?_
    rw [show u3 + 2^l3 * diff + 2^l3 * u s3 = u3 + 2^l3 * (diff + u s3) by ring]
    exact (Nat.mod_modEq _ _).add (hdiff_add.mul_left _)
  by_cases hf_big : 356 ≤ s4 + (l3 + l4)
  · have hdu4b : 2^356 ∣ 2^(l3 + l4) * u s4 := by
      rw [Nat.mul_comm]
      exact (Nat.pow_dvd_pow 2 hf_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv4 _)
    have hm : u s2 * (x2 + 1) ≡ A [MOD 2^356] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3))
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hdu4b).add_left (u s2 * (x2 + 1) + 2^l3 * u s3)
      rw [Nat.add_zero] at h0
      exact h0.symm.trans (hmaster.trans hA_mod.symm)
    have heq : rval = A := by
      rw [Nat.ModEq, Nat.mod_eq_of_lt (Nat.mod_lt _ (Nat.two_pow_pos 356))] at hm
      exact hm
    rw [heq]; exact hl3_ok.1
  · have hf_ok := slowHitR_eq (hl3_ok.2 (l3 + l4) (by omega) (by change l3 + l4 < 356 - s4; omega))
    set r_cand := (A + 2^356 - (u4 * 2^(l3 + l4)) % 2^356) % 2^356
    have hrc_add : r_cand + 2^(l3 + l4) * u s4 ≡ A [MOD 2^356] := by
      have hpow : (u4 * 2^(l3 + l4)) % 2^356 = (2^(l3 + l4) * u s4) % 2^356 := by
        rw [Nat.mul_comm, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
      refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
      rw [hpow, add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 356)).le]
      change (A + 2^356) % 2^356 = A % 2^356
      rw [Nat.add_mod_right]
    have hm : u s2 * (x2 + 1) ≡ r_cand [MOD 2^356] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3 + 2^(l3 + l4) * u s4))
      rw [← Nat.add_assoc]
      refine hmaster.trans (hA_mod.symm.trans ?_)
      have h1 := hrc_add.symm.add_right (2^l3 * u s3)
      rwa [show r_cand + 2^(l3 + l4) * u s4 + 2^l3 * u s3 =
        r_cand + (2^l3 * u s3 + 2^(l3 + l4) * u s4) by ring] at h1
    have heq : rval = r_cand := by
      rw [Nat.ModEq, Nat.mod_eq_of_lt (Nat.mod_lt _ (Nat.two_pow_pos 356))] at hm
      exact hm
    rw [heq]; exact hf_ok

-- ===== 10. Stage 3 Soundness =====

private theorem checkStage3Span_at {tr : TableR} {base f2 boundQ neg_hi cnt k j : ℕ}
    (hk : k < 2^35) (ok : checkStage3Span tr base f2 boundQ neg_hi cnt k = true) (hj : j < cnt) :
    tr.run ((k + j) % 2^35) (fun rval =>
      valB (Nat.land (Nat.sub (Nat.add rval twoK2) neg_hi) maskK2) fun q =>
      Nat.ble boundQ q ||
        restore5 3 (Nat.add (Nat.shiftLeft q f2) (Nat.land base (Nat.sub (Nat.shiftLeft 1 f2) 1)))) = true := by
  induction cnt generalizing k j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage3Span, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [Nat.add_zero, Nat.mod_eq_of_lt hk]
      exact ok.1
    | succ j =>
      have hk1 : Nat.land (Nat.add k 1) maskW < 2^35 := by
        rw [land_maskW]; exact Nat.mod_lt _ (Nat.two_pow_pos 35)
      have h := ih hk1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskW, nat_add_eq] at h
      have hm : ((k + 1) % 2^35 + j) % 2^35 = (k + (j + 1)) % 2^35 := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]; congr 1; omega
      rwa [hm] at h

private theorem checkStage3F2_at {tr : TableR} {u2R base cnt f2 bcur j : ℕ}
    (ok : checkStage3F2 tr u2R base cnt f2 bcur = true) (hj : j < cnt) :
    let f2' := f2 + j
    let bcur' := bcur / 2^j
    let neg_hi := (u2R + 2^356 - bcur' % 2^356) % 2^356
    let k_lo := neg_hi / 2^321
    let span := (neg_hi % 2^321 + (2^(331 - f2') - 1)) / 2^321
    ∀ t ≤ span,
      tr.run ((k_lo + t) % 2^35) (fun rval =>
        valB (Nat.land (Nat.sub (Nat.add rval twoK2) neg_hi) maskK2) fun q =>
        Nat.ble (2^(331 - f2')) q ||
          restore5 3 (Nat.add (Nat.shiftLeft q f2') (Nat.land base (Nat.sub (Nat.shiftLeft 1 f2') 1)))) = true := by
  induction cnt generalizing f2 bcur j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage3F2] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      dsimp only
      intro t ht
      have h1 := ok.1
      rw [twoK2_eq, land_maskK2, land_maskK2, land_maskR, nat_shr, nat_shr, nat_shl, Nat.one_mul,
          nat_add_eq, nat_add_eq, nat_add_eq, nat_sub_eq, nat_sub_eq, nat_sub_eq] at h1
      have hkl : (u2R + 2^356 - bcur % 2^356) % 2^356 / 2^321 < 2^35 := by
        have hlt : (u2R + 2^356 - bcur % 2^356) % 2^356 < 2^321 * 2^35 := by
          rw [← pow_add]; exact Nat.mod_lt _ (Nat.two_pow_pos 356)
        exact Nat.div_lt_of_lt_mul hlt
      rw [pow_zero, Nat.div_one] at ht ⊢
      exact checkStage3Span_at hkl h1 (Nat.lt_succ_of_le ht)
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [nat_shr, Nat.div_div_eq_div_mul, nat_add_eq] at h
      have hpow : 2^1 * 2^j = 2^(j + 1) := by rw [← pow_add, show 1 + j = j + 1 by omega]
      have hf : f2 + 1 + j = f2 + (j + 1) := by omega
      rw [hpow, hf] at h
      exact h

private theorem checkStage3F1_at {tr : TableR} {u2R oneA max_f2 cnt f1 shStep j : ℕ}
    (ok : checkStage3F1 tr u2R oneA max_f2 cnt f1 shStep = true) (hj : j < cnt) :
    let f1' := f1 + j
    let base' := (oneA + shStep * 2^j) % 2^686
    checkStage3F2 tr u2R base' (max_f2 - f1') (f1' + 1) (base' / 2^(f1' + 1)) = true := by
  induction cnt generalizing f1 shStep j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage3F1] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [land_maskP, nat_shr, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [Nat.add_zero, pow_zero, Nat.mul_one]
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskP, nat_shl, nat_add_eq] at h
      have hf : f1 + 1 + j = f1 + (j + 1) := by omega
      have hmod : (oneA + (shStep * 2^1) % 2^686 * 2^j) % 2^686 =
          (oneA + shStep * 2^(j + 1)) % 2^686 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rw [hf, hmod] at h
      exact h

theorem stage3_sound {inv : ℕ} {tr : TableR}
    (h3 : PureDone (checkStage3Pair inv tr) 0 27307)
    {i s2 f1 f2 q : ℕ}
    (_hi : i < 83) (hs12 : 1 + 4 * i < s2) (hs2 : s2 < 329)
    (hf1 : 1 ≤ f1) (hf12 : f1 < f2) (hf2 : f2 < 331 - s2)
    (hq : q < 2^(331 - f2))
    (hcont :
      let s1 := 1 + 4 * i
      let b0 := canonBase inv s1 s2 f1
      let u2R := getU inv s2 % 2^356
      let neg_hi := (u2R + 2^356 - (b0 / 2^f2) % 2^356) % 2^356
      let rval := (neg_hi + q) % 2^356
      tr.contains (rval / 2^321) rval = true) :
    restore5 3 (q * 2^f2 + canonBase inv (1 + 4 * i) s2 f1 % 2^f2) = true := by
  have hidx_lt : i * 329 + s2 < 27307 := by omega
  have hpair := h3 (i * 329 + s2) (Nat.zero_le _) hidx_lt
  unfold checkStage3Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (i * 329 + s2) 329 = i := by
    change (i * 329 + s2) / 329 = i
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2, Nat.add_zero]
  have hmod : Nat.mod (i * 329 + s2) 329 = s2 := by
    change (i * 329 + s2) % 329 = s2
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2]
  rw [hdiv, hmod] at hpair
  have hble1 : Nat.ble s2 (Nat.add 1 (Nat.mul 4 i)) = false :=
    ble_eq_false (by change 1 + 4 * i < s2; omega)
  have hble2 : Nat.ble (Nat.sub 330 s2) 1 = false :=
    ble_eq_false (by change 1 < 330 - s2; omega)
  rw [hble1, hble2] at hpair
  simp only [Bool.false_eq_true, ↓reduceIte] at hpair
  have hf1_ok := checkStage3F1_at hpair (j := f1 - 1) (by change f1 - 1 < 330 - s2 - 1; omega)
  have hf1_eq : 1 + (f1 - 1) = f1 := by omega
  have hbase_eq : (Nat.land (Nat.add (getU inv (Nat.add 1 (Nat.mul 4 i))) maskP) maskP +
      Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (getU inv s2) twoP)
        (getU inv (Nat.add 1 (Nat.mul 4 i)))) maskP) 1) maskP * 2^(f1 - 1)) % 2^686 =
      canonBase inv (1 + 4 * i) s2 f1 := by
    unfold canonBase
    rw [land_maskP, land_maskP, land_maskP, twoP_eq, maskP_eq, nat_shl]
    rfl
  rw [hf1_eq, hbase_eq] at hf1_ok
  have hf2_ok := checkStage3F2_at hf1_ok (j := f2 - (f1 + 1)) (by change f2 - (f1 + 1) < (330 - s2) - f1; omega)
  have hf2_eq : f1 + 1 + (f2 - (f1 + 1)) = f2 := by omega
  have hdiv2 : canonBase inv (1 + 4 * i) s2 f1 / 2^(f1 + 1) / 2^(f2 - (f1 + 1)) =
      canonBase inv (1 + 4 * i) s2 f1 / 2^f2 := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, hf2_eq]
  rw [hf2_eq, hdiv2, land_maskK2] at hf2_ok
  set b0 := canonBase inv (1 + 4 * i) s2 f1
  set neg_hi := (getU inv s2 % 2^356 + 2^356 - (b0 / 2^f2) % 2^356) % 2^356
  set rval := (neg_hi + q) % 2^356
  have hneg_lt : neg_hi < 2^356 := Nat.mod_lt _ (Nat.two_pow_pos 356)
  obtain ⟨t, ht, hk_eq⟩ := key_in_span (neg_hi := neg_hi) hq
  have hrun := hf2_ok t ht
  rw [← hk_eq] at hrun
  have hfire := TableR.run_sound hcont hrun
  simp only [valB_eq] at hfire
  rw [twoK2_eq, land_maskK2, nat_shl, nat_land_shl_sub1, nat_add_eq, nat_add_eq, nat_sub_eq] at hfire
  have hq_rec : (rval + 2^356 - neg_hi) % 2^356 = q := by
    have hq_lt : q < 2^356 := hq.trans (Nat.pow_lt_pow_right (by decide) (by omega))
    have h1 : rval + 2^356 - neg_hi ≡ q [MOD 2^356] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl neg_hi)
      rw [add_sub_add_cancel hneg_lt.le]
      have ha : rval + 2^356 ≡ neg_hi + q [MOD 2^356] := by
        change (rval + 2^356) % 2^356 = (neg_hi + q) % 2^356
        rw [Nat.add_mod_right, Nat.mod_mod]
      rwa [Nat.add_comm neg_hi q] at ha
    change (rval + 2^356 - neg_hi) % 2^356 = q
    rw [h1, Nat.mod_eq_of_lt hq_lt]
  rw [hq_rec] at hfire
  have hble_f : Nat.ble (2^(331 - f2)) q = false := ble_eq_false hq
  rw [hble_f, Bool.false_or] at hfire
  exact hfire

-- ===== 11. Master Theorem: Ping-Pong Bloom Soundness => NextRise.complete329 =====

theorem five329_sound {inv : ℕ} {bl : Bloom5} {tr : TableR}
    (hinv : checkInv329 inv = true)
    (hcap2 : checkCap2_333 inv = true)
    (hb01 : checkBoundary01 inv = true)
    (hb2 : PureDone (checkBoundary2Pair inv) 0 27390)
    (hrab : checkRCaseAB inv bl tr = true)
    (hs1 : PureDone (checkStage1Pair inv bl) 0 27307)
    (hs2 : PureDone (checkStage2Pair inv bl tr) 0 125316)
    (hs3 : PureDone (checkStage3Pair inv tr) 0 27307) :
    NextRise.complete329 := by
  intro x hodd hx hgt
  rw [count_eq_steps] at hgt
  have tab : Inverses 686 354 (getU inv) := inverses_of_checkInv329 hinv
  have h2cap := cap2_333_sound tab hcap2
  obtain ⟨l1, b1, hx1⟩ := block hodd
  obtain ⟨l2, b2, hx2⟩ := block hx1
  obtain ⟨l3, b3, hx3⟩ := block hx2
  obtain ⟨l4, b4, hx4⟩ := block hx3
  obtain ⟨l5, b5, _⟩ := block hx4
  set a1 := rise x
  set a2 := rise (next x)
  set a3 := rise (next (next x))
  set a4 := rise (next (next (next x)))
  set a5 := rise (next (next (next (next x))))
  have hsteps5 : steps 5 x = a1 + a2 + a3 + a4 + a5 := by
    simp [steps, a1, a2, a3, a4, a5]; omega
  have hge357 : 357 ≤ a1 + a2 + a3 + a4 + a5 := by omega
  by_cases hsmall3 : a1 + a2 + a3 ≤ 11
  · have hx3_lt : next (next (next x)) < 2^333 := three_blocks_lt_333 hx b1 b2 b3 hsmall3
    have hst2 : steps 2 (next (next (next x))) ≤ 345 := h2cap _ hx3 hx3_lt
    have hst2_eq : steps 2 (next (next (next x))) = a4 + a5 := by simp [steps, a4, a5]
    omega
  have ha123 : 12 ≤ a1 + a2 + a3 := by omega
  by_cases hsmall4 : a1 + a2 + a3 + a4 ≤ 19
  · have ha5_lt : a5 < 337 := four_blocks_rise_lt_337 hx b1 b2 b3 b4 b5 hsmall4
    omega
  have ha1234 : 20 ≤ a1 + a2 + a3 + a4 := by omega
  let t := (a1 - 1) % 4
  have ht_le : t ≤ 3 := by omega
  have ht_lt : t < a1 := by have := b1.up; omega
  obtain ⟨x', hmov, b1'⟩ := Dyadic.move b1 ht_lt
  have hx'_lt : x' < 2^331 := moved_lt_three hmov hx ht_le
  set s1 := a1 - t
  have hs1_mod4 : (s1 - 1) % 4 = 0 := by have := b1.up; omega
  set s2 := s1 + a2
  set s3 := s2 + a3
  set s4 := s3 + a4
  set s5 := s4 + a5
  have hs3_ge9 : 9 ≤ s3 := by omega
  have hs4_ge17 : 17 ≤ s4 := by omega
  have hs5_ge354 : 354 ≤ s5 := by omega
  have hrest_fin : restore5 3 x' = true := by
    by_cases hbd : 331 ≤ s1 ∨ 331 ≤ s1 + l1 ∨ 331 ≤ s2 + l1 ∨ 331 ≤ s2 + (l1 + l2)
    · exact boundary_sound tab hx'_lt hs1_mod4 b1' b2 hb01 hb2 hbd
    push Not at hbd
    set f1 := l1
    set f2 := l1 + l2
    have hf1_pos : 1 ≤ f1 := b1'.down
    have hf12 : f1 < f2 := by have := b2.down; omega
    have hf2_lt : f2 < 331 - s2 := by omega
    have hs2_lt : s2 < 329 := by omega
    let i := (s1 - 1) / 4
    have hi_lt : i < 83 := by have := b1'.up; omega
    have hs1_eq : 1 + 4 * i = s1 := by have := b1'.up; omega
    have hs12 : 1 + 4 * i < s2 := by have := b2.up; omega
    set b0 := canonBase inv s1 s2 f1
    set u2R := getU inv s2 % 2^356
    set neg_hi := (u2R + 2^356 - (b0 / 2^f2) % 2^356) % 2^356
    set rval := (getU inv s2 * (next (next x) + 1)) % 2^356
    have hleft := (tab.left b1' b2 (by omega)).of_dvd
      (Nat.pow_dvd_pow 2 (by omega : 356 + f2 ≤ 686))
    have hbase_m : b0 ≡ base 686 (getU inv s1) (getU inv s2) f1 [MOD 2^(356 + f2)] :=
      (canonBase_modEq tab (by omega) hf1_pos).of_dvd
        (Nat.pow_dvd_pow 2 (by omega : 356 + f2 ≤ 686))
    have hx'_mod : x' ≡ b0 + 2^f2 * ((2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1))
        [MOD 2^(356 + f2)] := by
      refine hleft.trans ?_
      unfold Collatz.FourRise.left
      rw [Nat.add_assoc, ← Nat.mul_add]
      exact hbase_m.symm.add_right _
    have hx'_lo : x' % 2^f2 = b0 % 2^f2 := by
      have hm := hx'_mod.of_dvd (Nat.pow_dvd_pow 2 (by omega : f2 ≤ 356 + f2))
      change x' % 2^f2 = (b0 + 2^f2 * _) % 2^f2 at hm
      rwa [Nat.add_mul_mod_self_left] at hm
    set q := x' / 2^f2
    have hq_lt : q < 2^(331 - f2) := by
      have h331 : 2^331 = 2^f2 * 2^(331 - f2) := by rw [← pow_add, Nat.add_sub_of_le (by omega)]
      rw [h331] at hx'_lt
      exact Nat.div_lt_of_lt_mul hx'_lt
    have hx'_eq : x' = q * 2^f2 + b0 % 2^f2 := by
      rw [← hx'_lo, Nat.mul_comm]; exact (Nat.div_add_mod x' (2^f2)).symm
    have hq_cong : q ≡ b0 / 2^f2 + (2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)
        [MOD 2^356] := by
      have hmul : 2^f2 * q ≡ 2^f2 * (b0 / 2^f2 + (2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1))
          [MOD 2^f2 * 2^356] := by
        apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (b0 % 2^f2))
        have hl : 2^f2 * q + b0 % 2^f2 = x' := by rw [Nat.mul_comm]; exact hx'_eq.symm
        have hr : 2^f2 * (b0 / 2^f2 + (2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)) + b0 % 2^f2 =
            b0 + 2^f2 * ((2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by
          have hb := Nat.div_add_mod b0 (2^f2)
          calc 2^f2 * (b0 / 2^f2 + (2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)) + b0 % 2^f2
              = (2^f2 * (b0 / 2^f2) + b0 % 2^f2) +
                  2^f2 * ((2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by ring
            _ = b0 + 2^f2 * ((2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by rw [hb]
        rw [hl, hr, ← pow_add, show f2 + 356 = 356 + f2 by omega]
        exact hx'_mod
      exact Nat.ModEq.mul_left_cancel' (Nat.two_pow_pos f2).ne' hmul
    have hrval_eq : rval = (neg_hi + q) % 2^356 := by
      have h1 : getU inv s2 * (next (next x) + 1) ≡ neg_hi + q [MOD 2^356] := by
        apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (b0 / 2^f2 + (2^686 - getU inv s2)))
        have hneg_add : neg_hi + (b0 / 2^f2 + (2^686 - getU inv s2)) ≡ 0 [MOD 2^356] := by
          have hsub686 := modEq_sub_pow (a := getU inv s2) (m := 356) (P := 686) (by omega)
            (tab.small s2 (by omega)).le
          have hneg_def : neg_hi + (b0 / 2^f2) % 2^356 ≡ u2R [MOD 2^356] := by
            refine ((Nat.mod_modEq _ _).add_right _).trans ?_
            rw [add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 356)).le]
            change (u2R + 2^356) % 2^356 = u2R % 2^356
            rw [Nat.add_mod_right]
          calc neg_hi + (b0 / 2^f2 + (2^686 - getU inv s2))
              ≡ neg_hi + ((b0 / 2^f2) % 2^356 + (2^356 - u2R)) [MOD 2^356] :=
                ((Nat.mod_modEq _ _).symm.add hsub686).add_left neg_hi
            _ = (neg_hi + (b0 / 2^f2) % 2^356) + (2^356 - u2R) := by ring
            _ ≡ u2R + (2^356 - u2R) [MOD 2^356] := hneg_def.add_right _
            _ = 2^356 := Nat.add_sub_of_le (Nat.mod_lt _ (Nat.two_pow_pos 356)).le
            _ ≡ 0 [MOD 2^356] := Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
        have hlhs : getU inv s2 * (next (next x) + 1) + (b0 / 2^f2 + (2^686 - getU inv s2)) =
            b0 / 2^f2 + (2^686 - getU inv s2) + getU inv s2 * (next (next x) + 1) := by ring
        rw [hlhs]
        have hrhs : neg_hi + q + (b0 / 2^f2 + (2^686 - getU inv s2)) =
            q + (neg_hi + (b0 / 2^f2 + (2^686 - getU inv s2))) := by ring
        rw [hrhs]
        exact hq_cong.symm.trans (by
          have h0 := hneg_add.symm.add_left q
          rwa [Nat.add_zero] at h0)
      exact h1
    -- === PING-PONG: Stage 1 + Stage 2 + Stage 3 ===
    have hact : bl.active (rval / 2^321) = true := by
      have h := stage1_sound hs1 hi_lt hs12 hs2_lt hf1_pos hf12 hf2_lt hq_lt
      dsimp only at h
      rw [hs1_eq] at h
      rw [hrval_eq]
      exact h
    have hrone : checkROne bl tr rval = true :=
      stage2_sound tab hrab hs2 hs2_lt hs3_ge9 hs4_ge17 hs5_ge354 b3 b4 b5
    have hcont : tr.contains (rval / 2^321) rval = true := by
      unfold checkROne at hrone
      simp only [valB_eq] at hrone
      rw [nat_shr, hact, Bool.not_true, Bool.false_or] at hrone
      exact hrone
    have hcont' :
        let s1' := 1 + 4 * i
        let b0' := canonBase inv s1' s2 f1
        let u2R' := getU inv s2 % 2^356
        let neg_hi' := (u2R' + 2^356 - (b0' / 2^f2) % 2^356) % 2^356
        let rval' := (neg_hi' + q) % 2^356
        tr.contains (rval' / 2^321) rval' = true := by
      dsimp only
      rw [hs1_eq, ← hrval_eq]
      exact hcont
    have h := stage3_sound hs3 hi_lt hs12 hs2_lt hf1_pos hf12 hf2_lt hq_lt hcont'
    rw [hs1_eq] at h
    rwa [hx'_eq]
  rcases restore5_sound hodd hx hmov ht_le hrest_fin with hle | hmem
  · omega
  · exact hmem

end Five329
