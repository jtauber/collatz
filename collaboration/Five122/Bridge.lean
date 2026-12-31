import Five122.Kernel
import RiseSource.Arithmetic
import RiseSource.Replay
import RiseSource.Normalize
import RunBridge

/-!
# Soundness Proof for the `Cap 5 122 145` Ping-Pong Bloom Certificate

Connects the zero-Mathlib kernel evaluators in `Five122.Kernel` directly to
`RunBridge.Cap 5 122 145` with zero `sorry`, zero `native_decide`, and standard
axioms only.
-/

namespace Five122

open Collatz.FourRise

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

private theorem twoN5_eq   : twoN5 = 2^122 := by unfold twoN5; rw [nat_shl, Nat.one_mul]
private theorem twoNP5_eq  : twoNP5 = 2^124 := by unfold twoNP5; rw [nat_shl, Nat.one_mul]
private theorem maskNP5_eq : maskNP5 = 2^124 - 1 := by unfold maskNP5; rw [twoNP5_eq]; rfl
private theorem two125_eq  : two125 = 2^125 := by unfold two125; rw [nat_shl, Nat.one_mul]
private theorem mask125_eq : mask125 = 2^125 - 1 := by unfold mask125; rw [two125_eq]; rfl
private theorem twoK2_eq   : twoK2 = 2^145 := by unfold twoK2; rw [nat_shl, Nat.one_mul]
private theorem maskK2_eq  : maskK2 = 2^145 - 1 := by unfold maskK2; rw [twoK2_eq]; rfl
private theorem bit143_eq  : bit143 = 2^143 := by unfold bit143; rw [nat_shl, Nat.one_mul]
private theorem bit144_eq  : bit144 = 2^144 := by unfold bit144; rw [nat_shl, Nat.one_mul]
private theorem twoP5_eq   : twoP5 = 2^268 := by unfold twoP5; rw [nat_shl, Nat.one_mul]
private theorem maskP5_eq  : maskP5 = 2^268 - 1 := by unfold maskP5; rw [twoP5_eq]; rfl
private theorem twoW5_eq   : twoW5 = 2^29 := by unfold twoW5; rw [nat_shl, Nat.one_mul]
private theorem maskW5_eq  : maskW5 = 2^29 - 1 := by unfold maskW5; rw [twoW5_eq]; rfl
private theorem maskR5_eq  : maskR5 = 2^116 - 1 := by unfold maskR5; rw [nat_shl, Nat.one_mul]; rfl
private theorem twoW4_eq   : twoW4 = 2^33 := by unfold twoW4; rw [nat_shl, Nat.one_mul]
private theorem maskW4_eq  : maskW4 = 2^33 - 1 := by unfold maskW4; rw [twoW4_eq]; rfl
private theorem m62_eq     : m62 = 2^62 - 1 := by unfold m62; rw [nat_shl, Nat.one_mul]; rfl

private theorem land_maskNP5 (x : ℕ) : Nat.land x maskNP5 = x % 2^124 := by
  rw [maskNP5_eq]; exact nat_land_mod x 124
private theorem land_mask125 (x : ℕ) : Nat.land x mask125 = x % 2^125 := by
  rw [mask125_eq]; exact nat_land_mod x 125
private theorem land_maskK2 (x : ℕ) : Nat.land x maskK2 = x % 2^145 := by
  rw [maskK2_eq]; exact nat_land_mod x 145
private theorem land_maskP5 (x : ℕ) : Nat.land x maskP5 = x % 2^268 := by
  rw [maskP5_eq]; exact nat_land_mod x 268
private theorem land_maskW5 (x : ℕ) : Nat.land x maskW5 = x % 2^29 := by
  rw [maskW5_eq]; exact nat_land_mod x 29
private theorem land_maskR5 (x : ℕ) : Nat.land x maskR5 = x % 2^116 := by
  rw [maskR5_eq]; exact nat_land_mod x 116
private theorem land_maskW4 (x : ℕ) : Nat.land x maskW4 = x % 2^33 := by
  rw [maskW4_eq]; exact nat_land_mod x 33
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

theorem inverses_of_checkInv5 {inv : ℕ} (ok : checkInv5 inv = true) :
    Inverses 268 143 (getU inv) where
  small i _ := by
    unfold getU
    rw [land_maskP5]
    exact Nat.mod_lt _ (Nat.two_pow_pos 268)
  inv i hi := by
    have h := every_at ok hi
    have heq := Nat.eq_of_beq_eq_true h
    rw [land_maskP5, nat_shl, Nat.one_mul, nat_mul_eq, nat_pow_eq] at heq
    change (3^i * getU inv i) % 2^268 = 2^i % 2^268
    rw [heq, Nat.mod_eq_of_lt (Nat.pow_lt_pow_right (by decide) (by omega))]

-- ===== 4. T = 3 shift bound and restore5 soundness =====

theorem moved_lt_three {x z t : ℕ} (h : Dyadic.Moved x z t) (hx : x < 2^122) (ht : t ≤ 3) :
    z < 2^124 := by
  have hp : 0 < 2^t := Nat.two_pow_pos t
  have h3 : 3^t ≤ 4 * 2^t := by interval_cases t <;> decide
  have hle : z + 1 ≤ 2^124 := by
    apply Nat.le_of_mul_le_mul_left _ hp
    calc 2^t * (z + 1) = 3^t * (x + 1) := h.symm
      _ ≤ (4 * 2^t) * 2^122 := Nat.mul_le_mul h3 hx
      _ = 2^t * (2^2 * 2^122) := by ring
      _ = 2^t * 2^124 := by rw [← pow_add]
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

private theorem validStart5_sound {x : ℕ} (ho : x % 2 = 1) (hx : x < 2^122)
    (ok : validStart5 x = true) : steps 5 x ≤ 145 := by
  unfold validStart5 at ok
  rw [Bool.or_eq_true, Bool.or_eq_true] at ok
  rcases ok with (hpar | hge) | hrep
  · have h0 : x % 2 = 0 := by
      rw [← Nat.and_one_is_mod]
      exact Nat.eq_of_beq_eq_true hpar
    omega
  · have hle : 2^122 ≤ x := by
      rw [← twoN5_eq]
      exact Nat.le_of_ble_eq_true hge
    exact False.elim (hx.not_ge hle)
  · exact replay_sound hrep

theorem restore5_sound {x z t T : ℕ} (ho : x % 2 = 1) (hx : x < 2^122)
    (h : Dyadic.Moved x z t) (ht : t ≤ T) (ok : restore5 T z = true) :
    steps 5 x ≤ 145 := by
  induction T generalizing z t with
  | zero =>
    obtain rfl : t = 0 := by omega
    have he : x = z := by simpa [Dyadic.Moved] using h
    subst z
    exact validStart5_sound ho hx ok
  | succ T ih =>
    rw [restore5, Bool.and_eq_true] at ok
    cases t with
    | zero =>
      have he : x = z := by simpa [Dyadic.Moved] using h
      subst z
      exact validStart5_sound ho hx ok.1
    | succ t =>
      obtain ⟨hd, hm⟩ := retreat5 h
      have hc := ok.2
      rw [show Nat.mod (Nat.add z 1) 3 = 0 from Nat.mod_eq_zero_of_dvd hd] at hc
      exact ih hm (by omega) hc

-- ===== 5. Three-block upper bound and Cap 2 125 130 (gives s3 ≥ 8) =====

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

private theorem pow32_small {s : ℕ} (hs : s ≤ 10) : 3^s * 2^(10 - s) < 2^16 := by
  interval_cases s <;> decide

theorem three_blocks_lt_125 {x0 x1 x2 x3 a1 l1 a2 l2 a3 l3 : ℕ}
    (hx : x0 < 2^122)
    (b1 : Block x0 x1 a1 l1) (b2 : Block x1 x2 a2 l2) (b3 : Block x2 x3 a3 l3)
    (hs : a1 + a2 + a3 ≤ 10) : x3 < 2^125 := by
  have h0 : x0 + 1 ≤ 1 * 2^122 := by rw [one_mul]; exact hx
  have h1 := block_step_bound b1 h0 (by omega)
  have h2 := block_step_bound b2 h1 (by omega)
  have h3 := block_step_bound b3 h2 (by omega)
  have hpow : 3^a3 * (3^a2 * (3^a1 * 1)) = 3^(a1 + a2 + a3) := by
    rw [pow_add, pow_add]; ring
  rw [hpow] at h3
  have hexp : 122 - (a1 + 1) - (a2 + 1) - (a3 + 1) = (10 - (a1 + a2 + a3)) + 109 := by omega
  rw [hexp, pow_add] at h3
  have hsmall : 3^(a1 + a2 + a3) * 2^(10 - (a1 + a2 + a3)) < 2^16 := pow32_small hs
  have hlt : x3 + 1 < 2^125 := by
    have hpow125 : (2 : ℕ)^125 = 2^16 * 2^109 := (pow_add 2 16 109).symm
    rw [hpow125]
    rw [← pow_add, pow_add 2, ← Nat.mul_assoc] at h3
    exact Nat.lt_of_le_of_lt h3 (Nat.mul_lt_mul_of_pos_right hsmall (Nat.two_pow_pos 109))
  exact Nat.lt_of_succ_lt hlt

private theorem validCap2_sound {y : ℕ} (ho : y % 2 = 1) (ok : validCap2 y = true) :
    steps 2 y ≤ 130 := by
  unfold validCap2 at ok
  rw [Bool.or_eq_true] at ok
  rcases ok with hpar | hrep
  · have h0 : y % 2 = 0 := by rw [← Nat.and_one_is_mod]; exact Nat.eq_of_beq_eq_true hpar
    omega
  · exact replay_sound hrep

private theorem checkCap2LoopL_at {oneA negU cnt sh j : ℕ}
    (ok : checkCap2LoopL oneA negU cnt sh = true) (hj : j < cnt) :
    validCap2 ((oneA + sh * 2^j) % 2^125) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkCap2LoopL, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [pow_zero, Nat.mul_one]
      have h1 := ok.1
      rw [land_mask125, nat_add_eq] at h1
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_mask125, nat_shl] at h
      have hmod : (oneA + (sh * 2^1) % 2^125 * 2^j) % 2^125 = (oneA + sh * 2^(j + 1)) % 2^125 := by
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

private theorem modEq_268_sub1 {m : ℕ} (hm : m ≤ 268) :
    (2^268 - 1) ≡ (2^m - 1) [MOD 2^m] := by
  change (2^268 - 1) % 2^m = (2^m - 1) % 2^m
  have hsp : 2^268 - 1 = 2^m * (2^(268 - m) - 1) + (2^m - 1) := by
    have := pow_sub1_split (m := m) (k := 268 - m)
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

theorem cap2_125_sound {inv : ℕ} (tab : Inverses 268 143 (getU inv))
    (ok : checkCap2_125 inv = true) :
    ∀ y : ℕ, y % 2 = 1 → y < 2^125 → steps 2 y ≤ 130 := by
  intro y hy hlt
  obtain ⟨l1, b1, hy1⟩ := block hy
  obtain ⟨l2, b2, _⟩ := block hy1
  have hsteps : steps 2 y = rise y + rise (next y) := by simp [steps]
  rw [hsteps]
  by_cases hle : rise y + rise (next y) ≤ 130
  · exact hle
  exfalso
  have hgt : 131 ≤ rise y + rise (next y) := by omega
  unfold checkCap2_125 at ok
  rw [Bool.and_eq_true] at ok
  by_cases ha1 : 125 ≤ rise y
  · have hdvd : 2^125 ∣ y + 1 := (Nat.pow_dvd_pow 2 ha1).trans b1.div
    have hge' : 2^125 ≤ y + 1 := Nat.le_of_dvd (Nat.succ_pos y) hdvd
    have heq : y + 1 = 2^125 := le_antisymm hlt hge'
    have hy' : y = mask125 := by rw [mask125_eq, ← heq, Nat.add_sub_cancel]
    have hs := validCap2_sound hy (hy' ▸ ok.1)
    rw [hsteps] at hs; omega
  · have ha1_lt : rise y < 125 := by omega
    have ha1_pos : 0 < rise y := b1.up
    have hrow := every_at ok.2 (i := rise y - 1) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have ha1_eq : Nat.add (rise y - 1) 1 = rise y := by change (rise y - 1) + 1 = rise y; omega
    rw [ha1_eq] at hrow
    have hlow := tab.firstLow b1 (by omega)
    have hlow125 : y ≡ low 268 (getU inv (rise y)) l1 + 2^l1 * (getU inv (rise y) * (next y + 1))
        [MOD 2^125] := hlow.of_dvd (Nat.pow_dvd_pow 2 (by omega))
    have hdiv_u : 2^(rise y) ∣ getU inv (rise y) := tab.div (by omega) (by omega)
    by_cases hsum : 125 ≤ rise y + l1
    · have hd1 : 2^125 ∣ 2^l1 * getU inv (rise y) := by
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hsum).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv_u _)
      have hd2 : 2^125 ∣ 2^l1 * (2^268 - getU inv (rise y)) := by
        have hsub : 2^(rise y) ∣ 2^268 - getU inv (rise y) :=
          Nat.dvd_sub (Nat.pow_dvd_pow 2 (by omega)) hdiv_u
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hsum).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hsub _)
      have hd3 : 2^125 ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
        rw [← Nat.mul_assoc]; exact dvd_mul_of_dvd_left hd1 _
      have hm : y ≡ getU inv (rise y) % 2^125 + (2^125 - 1) [MOD 2^125] := by
        refine hlow125.trans ?_
        unfold low one
        rw [Nat.add_assoc]
        have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hd2 hd3)).add_left (getU inv (rise y) + (2^268 - 1))
        rw [Nat.add_zero] at h0
        exact h0.trans ((Nat.mod_modEq (getU inv (rise y)) (2^125)).symm.add (modEq_268_sub1 (m := 125) (by decide)))
      have hy_eq : y = (getU inv (rise y) % 2^125 + (2^125 - 1)) % 2^125 := by
        rw [Nat.ModEq] at hm; rwa [Nat.mod_eq_of_lt hlt] at hm
      have hok := hrow.1
      rw [land_mask125, land_mask125, mask125_eq, nat_add_eq, ← hy_eq] at hok
      have hs := validCap2_sound hy hok
      rw [hsteps] at hs; omega
    · have hl1_pos : 0 < l1 := b1.down
      have hd3 : 2^125 ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
        have h1 : 2^(rise y + rise (next y)) ∣ getU inv (rise y) * (next y + 1) := by
          rw [pow_add]; exact Nat.mul_dvd_mul hdiv_u b2.div
        have h2 : 2^(l1 + (rise y + rise (next y))) ∣ 2^l1 * (getU inv (rise y) * (next y + 1)) := by
          rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
        exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
      have hok := checkCap2LoopL_at hrow.2 (j := l1 - 1) (by change l1 - 1 < 124 - rise y; omega)
      rw [land_mask125, land_mask125, land_mask125, two125_eq, mask125_eq, nat_shl, nat_add_eq, nat_sub_eq] at hok
      have hsh : ((2^125 - getU inv (rise y) % 2^125) * 2^1) % 2^125 * 2^(l1 - 1) ≡
          2^l1 * (2^268 - getU inv (rise y)) [MOD 2^125] := by
        calc _ ≡ (2^125 - getU inv (rise y) % 2^125) * 2^1 * 2^(l1 - 1) [MOD 2^125] :=
              (Nat.mod_modEq _ _).mul_right _
          _ = 2^l1 * (2^125 - getU inv (rise y) % 2^125) := by
              rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
          _ ≡ 2^l1 * (2^268 - getU inv (rise y)) [MOD 2^125] :=
              (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.mul_left _
      have hm : y ≡ (getU inv (rise y) % 2^125 + (2^125 - 1)) % 2^125 +
          ((2^125 - getU inv (rise y) % 2^125) * 2^1) % 2^125 * 2^(l1 - 1) [MOD 2^125] := by
        refine hlow125.trans ?_
        have h0 := (Nat.modEq_zero_iff_dvd.mpr hd3).add_left (low 268 (getU inv (rise y)) l1)
        rw [Nat.add_zero] at h0
        refine h0.trans ?_
        unfold low one
        exact (((Nat.mod_modEq _ _).symm.add (modEq_268_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
      have hy_eq : y = ((getU inv (rise y) % 2^125 + (2^125 - 1)) % 2^125 +
          ((2^125 - getU inv (rise y) % 2^125) * 2^1) % 2^125 * 2^(l1 - 1)) % 2^125 := by
        rw [Nat.ModEq] at hm
        rwa [Nat.mod_eq_of_lt hlt] at hm
      have hs := validCap2_sound hy (hy_eq.symm ▸ hok)
      rw [hsteps] at hs; omega

-- ===== 6. Boundary Cases 0, 1a, 1b, 2 soundness =====

private theorem checkBoundLoop_at {oneA cnt sh j : ℕ}
    (ok : checkBound1bLoop oneA cnt sh = true) (hj : j < cnt) :
    restore5 3 ((oneA + sh * 2^j) % 2^124) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkBound1bLoop, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [pow_zero, Nat.mul_one]
      have h1 := ok.1
      rw [land_maskNP5, nat_add_eq] at h1
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskNP5, nat_shl] at h
      have hmod : (oneA + (sh * 2^1) % 2^124 * 2^j) % 2^124 = (oneA + sh * 2^(j + 1)) % 2^124 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rwa [hmod] at h

private theorem checkBound2Loop_at {oneA cnt sh j : ℕ}
    (ok : checkBound2Loop oneA cnt sh = true) (hj : j < cnt) :
    restore5 3 ((oneA + sh * 2^j) % 2^124) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkBound2Loop, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [pow_zero, Nat.mul_one]
      have h1 := ok.1
      rw [land_maskNP5, nat_add_eq] at h1
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskNP5, nat_shl] at h
      have hmod : (oneA + (sh * 2^1) % 2^124 * 2^j) % 2^124 = (oneA + sh * 2^(j + 1)) % 2^124 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rwa [hmod] at h

theorem boundary_sound {inv x' x1 x2 s1 l1 a2 l2 : ℕ}
    (tab : Inverses 268 143 (getU inv))
    (hx' : x' < 2^124)
    (hmod4 : (s1 - 1) % 4 = 0)
    (b1 : Block x' x1 s1 l1) (b2 : Block x1 x2 a2 l2)
    (hb01 : checkBoundary01 inv = true)
    (hb2 : PureDone (checkBoundary2Pair inv) 0 3813)
    (hbd : 124 ≤ s1 ∨ 124 ≤ s1 + l1 ∨ 124 ≤ s1 + a2 + l1 ∨ 124 ≤ s1 + a2 + (l1 + l2)) :
    restore5 3 x' = true := by
  unfold checkBoundary01 at hb01
  rw [Bool.and_eq_true] at hb01
  by_cases hs1 : 124 ≤ s1
  · have hdvd : 2^124 ∣ x' + 1 := (Nat.pow_dvd_pow 2 hs1).trans b1.div
    have hge : 2^124 ≤ x' + 1 := Nat.le_of_dvd (Nat.succ_pos x') hdvd
    have heq1 : x' + 1 = 2^124 := le_antisymm hx' hge
    have heq : x' = maskNP5 := by rw [maskNP5_eq, ← heq1, Nat.add_sub_cancel]
    exact heq ▸ hb01.1
  have hs1_lt : s1 < 124 := by omega
  have hs1_pos : 0 < s1 := b1.up
  let i := (s1 - 1) / 4
  have hi_lt : i < 31 := by omega
  have hs1_eq : Nat.add 1 (Nat.mul 4 i) = s1 := by change 1 + 4 * i = s1; omega
  have hrow := every_at hb01.2 hi_lt
  simp only [valB_eq, Bool.and_eq_true] at hrow
  rw [hs1_eq] at hrow
  have hlow := (tab.firstLow b1 (by omega)).of_dvd (Nat.pow_dvd_pow 2 (by omega : 124 ≤ 268))
  have hdiv1 : 2^s1 ∣ getU inv s1 := tab.div (by omega) (by omega)
  by_cases hf1 : 124 ≤ s1 + l1
  · have hd1 : 2^124 ∣ 2^l1 * getU inv s1 := by
      rw [Nat.mul_comm]; exact (Nat.pow_dvd_pow 2 hf1).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv1 _)
    have hd2 : 2^124 ∣ 2^l1 * (2^268 - getU inv s1) := by
      have hsub : 2^s1 ∣ 2^268 - getU inv s1 := Nat.dvd_sub (Nat.pow_dvd_pow 2 (by omega)) hdiv1
      rw [Nat.mul_comm]; exact (Nat.pow_dvd_pow 2 hf1).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hsub _)
    have hd3 : 2^124 ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
      rw [← Nat.mul_assoc]; exact dvd_mul_of_dvd_left hd1 _
    have hm : x' ≡ getU inv s1 % 2^124 + (2^124 - 1) [MOD 2^124] := by
      refine hlow.trans ?_
      unfold low one
      rw [Nat.add_assoc]
      have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hd2 hd3)).add_left (getU inv s1 + (2^268 - 1))
      rw [Nat.add_zero] at h0
      exact h0.trans ((Nat.mod_modEq (getU inv s1) (2^124)).symm.add (modEq_268_sub1 (m := 124) (by decide)))
    have heq : x' = (getU inv s1 % 2^124 + (2^124 - 1)) % 2^124 := by
      rw [Nat.ModEq] at hm; rwa [Nat.mod_eq_of_lt hx'] at hm
    have hok := hrow.1
    rw [land_maskNP5, land_maskNP5, maskNP5_eq, nat_add_eq, ← heq] at hok
    exact hok
  have hf1_lt : s1 + l1 < 124 := by omega
  have hl1_pos : 0 < l1 := b1.down
  by_cases hs2f1 : 124 ≤ s1 + a2 + l1
  · have hd3 : 2^124 ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
      have h1 : 2^(s1 + a2) ∣ getU inv s1 * (x1 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv1 b2.div
      have h2 : 2^(l1 + (s1 + a2)) ∣ 2^l1 * (getU inv s1 * (x1 + 1)) := by
        rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
      exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
    have hok := checkBoundLoop_at hrow.2 (j := l1 - 1) (by change l1 - 1 < 123 - s1; omega)
    rw [land_maskNP5, land_maskNP5, land_maskNP5, twoNP5_eq, maskNP5_eq, nat_shl, nat_add_eq, nat_sub_eq] at hok
    have hsh : ((2^124 - getU inv s1 % 2^124) * 2^1) % 2^124 * 2^(l1 - 1) ≡
        2^l1 * (2^268 - getU inv s1) [MOD 2^124] := by
      calc _ ≡ (2^124 - getU inv s1 % 2^124) * 2^1 * 2^(l1 - 1) [MOD 2^124] := (Nat.mod_modEq _ _).mul_right _
        _ = 2^l1 * (2^124 - getU inv s1 % 2^124) := by
            rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
        _ ≡ 2^l1 * (2^268 - getU inv s1) [MOD 2^124] :=
            (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.mul_left _
    have hm : x' ≡ (getU inv s1 % 2^124 + (2^124 - 1)) % 2^124 +
        ((2^124 - getU inv s1 % 2^124) * 2^1) % 2^124 * 2^(l1 - 1) [MOD 2^124] := by
      refine hlow.trans ?_
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hd3).add_left (low 268 (getU inv s1) l1)
      rw [Nat.add_zero] at h0
      refine h0.trans ?_
      unfold low one
      exact (((Nat.mod_modEq _ _).symm.add (modEq_268_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
    have heq : x' = ((getU inv s1 % 2^124 + (2^124 - 1)) % 2^124 +
        ((2^124 - getU inv s1 % 2^124) * 2^1) % 2^124 * 2^(l1 - 1)) % 2^124 := by
      rw [Nat.ModEq] at hm
      rwa [Nat.mod_eq_of_lt hx'] at hm
    exact heq.symm ▸ hok
  · have hs2f1_lt : s1 + a2 + l1 < 124 := by omega
    have hs2f2 : 124 ≤ s1 + a2 + (l1 + l2) := by omega
    let s2 := s1 + a2
    have hs2_lt : s2 < 123 := by omega
    have hidx_lt : i * 123 + s2 < 3813 := by omega
    have hpair := hb2 (i * 123 + s2) (Nat.zero_le _) hidx_lt
    unfold checkBoundary2Pair at hpair
    simp only [valB_eq] at hpair
    have hdiv_idx : Nat.div (i * 123 + s2) 123 = i := by
      change (i * 123 + s2) / 123 = i
      rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2_lt, Nat.add_zero]
    have hmod_idx : Nat.mod (i * 123 + s2) 123 = s2 := by
      change (i * 123 + s2) % 123 = s2
      rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2_lt]
    rw [hdiv_idx, hmod_idx, hs1_eq] at hpair
    have hble_f : Nat.ble s2 s1 = false := ble_eq_false (by have := b2.up; omega)
    rw [hble_f] at hpair
    simp only [Bool.false_eq_true, ↓reduceIte] at hpair
    have hok := checkBound2Loop_at hpair (j := l1 - 1) (by change l1 - 1 < 123 - s2; omega)
    rw [land_maskNP5, land_maskNP5, land_maskNP5, land_maskNP5, land_maskNP5,
        twoNP5_eq, maskNP5_eq, nat_shl, nat_add_eq, nat_add_eq, nat_sub_eq] at hok
    have hsec := (tab.second b1 b2 (by omega)).of_dvd (Nat.pow_dvd_pow 2 (by omega : 124 ≤ 268))
    have hdiv2 : 2^s2 ∣ getU inv s2 := tab.div (by omega) (by omega)
    have hd_tail : 2^124 ∣ 2^(l1 + l2) * (getU inv s2 * x2) := by
      have h1 : 2^(s2 + (l1 + l2)) ∣ 2^(l1 + l2) * getU inv s2 := by
        rw [Nat.mul_comm, pow_add]; exact Nat.mul_dvd_mul_right hdiv2 _
      rw [← Nat.mul_assoc]
      exact (Nat.pow_dvd_pow 2 (by omega)).trans (dvd_mul_of_dvd_left h1 _)
    have hstep_mod : (getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124 ≡
        2^268 - getU inv s1 + getU inv s2 [MOD 2^124] := by
      refine (Nat.mod_modEq _ _).trans ?_
      rw [add_sub_swap (Nat.mod_lt _ (Nat.two_pow_pos 124)).le]
      exact (modEq_sub_pow (by omega) (tab.small _ (by omega)).le).symm.add (Nat.mod_modEq _ _)
    have hsh : ((getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124 * 2^1) % 2^124 * 2^(l1 - 1) ≡
        2^l1 * (2^268 - getU inv s1 + getU inv s2) [MOD 2^124] := by
      calc _ ≡ (getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124 * 2^1 * 2^(l1 - 1) [MOD 2^124] :=
            (Nat.mod_modEq _ _).mul_right _
        _ = 2^l1 * ((getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124) := by
            rw [Nat.mul_assoc, ← pow_add, show 1 + (l1 - 1) = l1 by omega, Nat.mul_comm]
        _ ≡ 2^l1 * (2^268 - getU inv s1 + getU inv s2) [MOD 2^124] := hstep_mod.mul_left _
    have hm : x' ≡ (getU inv s1 % 2^124 + (2^124 - 1)) % 2^124 +
        ((getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124 * 2^1) % 2^124 * 2^(l1 - 1)
        [MOD 2^124] := by
      refine hsec.trans ?_
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hd_tail).add_left (base 268 (getU inv s1) (getU inv s2) l1)
      rw [Nat.add_zero] at h0
      refine h0.trans ?_
      unfold base one
      exact (((Nat.mod_modEq _ _).symm.add (modEq_268_sub1 (by omega))).trans (Nat.mod_modEq _ _).symm).add hsh.symm
    have heq : x' = ((getU inv s1 % 2^124 + (2^124 - 1)) % 2^124 +
        ((getU inv s2 % 2^124 + 2^124 - getU inv s1 % 2^124) % 2^124 * 2^1) % 2^124 * 2^(l1 - 1)) % 2^124 := by
      change x' % 2^124 = _ at hm; rwa [Nat.mod_eq_of_lt hx'] at hm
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

theorem key_in_span {neg_hi q f2 : ℕ} (hq : q < 2^(124 - f2)) :
    ∃ j ≤ (neg_hi % 2^116 + (2^(124 - f2) - 1)) / 2^116,
      ((neg_hi + q) % 2^145) / 2^116 = (neg_hi / 2^116 + j) % 2^29 := by
  let j := (neg_hi % 2^116 + q) / 2^116
  refine ⟨j, Nat.div_le_div_right (Nat.add_le_add_left (Nat.le_sub_one_of_lt hq) _), ?_⟩
  have h145 : (145 : ℕ) = 116 + 29 := rfl
  rw [h145, mod_div_pow_split]
  congr 1
  have h1 := Nat.div_add_mod neg_hi (2^116)
  have h2 : neg_hi + q = 2^116 * (neg_hi / 2^116) + (neg_hi % 2^116 + q) := by
    rw [← Nat.add_assoc, h1]
  rw [h2, Nat.mul_add_div (Nat.two_pow_pos 116)]

-- ===== 8. Stage 1 Soundness =====

private theorem checkBloomSpan_at {b1 b2 b3 b4 b5 cnt k j : ℕ}
    (hk : k < 2^29) (ok : checkBloomSpan b1 b2 b3 b4 b5 cnt k = true) (hj : j < cnt) :
    active5Fast b1 b2 b3 b4 b5 ((k + j) % 2^29) = true := by
  induction cnt generalizing k j with
  | zero => omega
  | succ cnt ih =>
    rw [checkBloomSpan, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      rw [Nat.add_zero, Nat.mod_eq_of_lt hk]
      exact ok.1
    | succ j =>
      have hk1 : Nat.land (Nat.add k 1) maskW5 < 2^29 := by
        rw [land_maskW5]; exact Nat.mod_lt _ (Nat.two_pow_pos 29)
      have h := ih hk1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskW5, nat_add_eq] at h
      have hm : ((k + 1) % 2^29 + j) % 2^29 = (k + (j + 1)) % 2^29 := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]; congr 1; omega
      rwa [hm] at h

private theorem checkStage1F2_at {b1 b2 b3 b4 b5 u2R cnt f2 bcur j : ℕ}
    (ok : checkStage1F2 b1 b2 b3 b4 b5 u2R cnt f2 bcur = true) (hj : j < cnt) :
    let f2' := f2 + j
    let bcur' := bcur / 2^j
    let neg_hi := (u2R + 2^145 - bcur' % 2^145) % 2^145
    let k_lo := neg_hi / 2^116
    let span := (neg_hi % 2^116 + (2^(124 - f2') - 1)) / 2^116
    ∀ t ≤ span, active5Fast b1 b2 b3 b4 b5 ((k_lo + t) % 2^29) = true := by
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
      rw [twoK2_eq, land_maskK2, land_maskK2, land_maskR5, nat_shr, nat_shr, nat_shl, Nat.one_mul,
          nat_add_eq, nat_add_eq, nat_add_eq, nat_sub_eq, nat_sub_eq, nat_sub_eq] at h1
      have hkl : (u2R + 2^145 - bcur % 2^145) % 2^145 / 2^116 < 2^29 := by
        have hlt : (u2R + 2^145 - bcur % 2^145) % 2^145 < 2^116 * 2^29 := by
          rw [← pow_add]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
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
    let base' := (oneA + shStep * 2^j) % 2^268
    checkStage1F2 b1 b2 b3 b4 b5 u2R (max_f2 - f1') (f1' + 1) (base' / 2^(f1' + 1)) = true := by
  induction cnt generalizing f1 shStep j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage1F1] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [land_maskP5, nat_shr, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [Nat.add_zero, pow_zero, Nat.mul_one]
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskP5, nat_shl, nat_add_eq] at h
      have hf : f1 + 1 + j = f1 + (j + 1) := by omega
      have hmod : (oneA + (shStep * 2^1) % 2^268 * 2^j) % 2^268 =
          (oneA + shStep * 2^(j + 1)) % 2^268 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rw [hf, hmod] at h
      exact h

/-- Canonical `base` mod `2^268` used by both Stage 1 and Stage 3. -/
def canonBase (inv s1 s2 f1 : ℕ) : ℕ :=
  let u1 := getU inv s1
  let u2 := getU inv s2
  let oneA := (u1 + (2^268 - 1)) % 2^268
  let stepZ := (u2 + 2^268 - u1) % 2^268
  (oneA + ((stepZ * 2^1) % 2^268) * 2^(f1 - 1)) % 2^268

theorem canonBase_modEq {inv s1 s2 f1 : ℕ} (tab : Inverses 268 143 (getU inv))
    (hs1 : s1 < 143) (hf1 : 1 ≤ f1) :
    canonBase inv s1 s2 f1 ≡ base 268 (getU inv s1) (getU inv s2) f1 [MOD 2^268] := by
  unfold canonBase base one
  have hu1 : getU inv s1 ≤ 2^268 := (tab.small s1 hs1).le
  refine (Nat.mod_modEq _ _).trans ?_
  apply Nat.ModEq.add (Nat.mod_modEq _ _)
  have h1 : (getU inv s2 + 2^268 - getU inv s1) % 2^268 * 2^1 % 2^268 * 2^(f1 - 1) ≡
      (getU inv s2 + 2^268 - getU inv s1) * 2^1 * 2^(f1 - 1) [MOD 2^268] := by
    refine ((Nat.mod_modEq _ _).mul_right _).trans ?_
    exact ((Nat.mod_modEq _ _).mul_right _).mul_right _
  refine h1.trans ?_
  have heq : (getU inv s2 + 2^268 - getU inv s1) * 2^1 * 2^(f1 - 1) =
      2^f1 * (2^268 - getU inv s1 + getU inv s2) := by
    rw [add_sub_swap hu1, Nat.mul_assoc, ← pow_add, show 1 + (f1 - 1) = f1 by omega, Nat.mul_comm]
  rw [heq]

theorem stage1_sound {inv : ℕ} {bl : Bloom5}
    (h1 : PureDone (checkStage1Pair inv bl) 0 3782)
    {i s2 f1 f2 q : ℕ}
    (_hi : i < 31) (hs12 : 1 + 4 * i < s2) (hs2 : s2 < 122)
    (hf1 : 1 ≤ f1) (hf12 : f1 < f2) (hf2 : f2 < 124 - s2)
    (hq : q < 2^(124 - f2)) :
    let s1 := 1 + 4 * i
    let b0 := canonBase inv s1 s2 f1
    let u2R := getU inv s2 % 2^145
    let neg_hi := (u2R + 2^145 - (b0 / 2^f2) % 2^145) % 2^145
    bl.active (((neg_hi + q) % 2^145) / 2^116) = true := by
  have hidx_lt : i * 122 + s2 < 3782 := by omega
  have hpair := h1 (i * 122 + s2) (Nat.zero_le _) hidx_lt
  unfold checkStage1Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (i * 122 + s2) 122 = i := by
    change (i * 122 + s2) / 122 = i
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2, Nat.add_zero]
  have hmod : Nat.mod (i * 122 + s2) 122 = s2 := by
    change (i * 122 + s2) % 122 = s2
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2]
  rw [hdiv, hmod] at hpair
  have hble1 : Nat.ble s2 (Nat.add 1 (Nat.mul 4 i)) = false :=
    ble_eq_false (by change 1 + 4 * i < s2; omega)
  have hble2 : Nat.ble (Nat.sub 123 s2) 1 = false :=
    ble_eq_false (by change 1 < 123 - s2; omega)
  rw [hble1, hble2] at hpair
  simp only [Bool.false_eq_true, ↓reduceIte] at hpair
  have hf1_ok := checkStage1F1_at hpair (j := f1 - 1) (by change f1 - 1 < 123 - s2 - 1; omega)
  have hf1_eq : 1 + (f1 - 1) = f1 := by omega
  have hbase_eq : (Nat.land (Nat.add (getU inv (Nat.add 1 (Nat.mul 4 i))) maskP5) maskP5 +
      Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (getU inv s2) twoP5)
        (getU inv (Nat.add 1 (Nat.mul 4 i)))) maskP5) 1) maskP5 * 2^(f1 - 1)) % 2^268 =
      canonBase inv (1 + 4 * i) s2 f1 := by
    unfold canonBase
    rw [land_maskP5, land_maskP5, land_maskP5, twoP5_eq, maskP5_eq, nat_shl]
    rfl
  rw [hf1_eq, hbase_eq] at hf1_ok
  have hf2_ok := checkStage1F2_at hf1_ok (j := f2 - (f1 + 1)) (by change f2 - (f1 + 1) < (123 - s2) - f1; omega)
  have hf2_eq : f1 + 1 + (f2 - (f1 + 1)) = f2 := by omega
  have hdiv2 : canonBase inv (1 + 4 * i) s2 f1 / 2^(f1 + 1) / 2^(f2 - (f1 + 1)) =
      canonBase inv (1 + 4 * i) s2 f1 / 2^f2 := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, hf2_eq]
  rw [hf2_eq, hdiv2, land_maskK2] at hf2_ok
  let neg_hi := (getU inv s2 % 2^145 + 2^145 - (canonBase inv (1 + 4 * i) s2 f1 / 2^f2) % 2^145) % 2^145
  obtain ⟨t, ht, hk_eq⟩ := key_in_span (neg_hi := neg_hi) hq
  have hact := hf2_ok t ht
  rw [active5Fast_eq] at hact
  change bl.active (((neg_hi + q) % 2^145) / 2^116) = true
  rw [hk_eq]
  exact hact

-- ===== 9. Stage 2 Soundness (4-guard-bit sweep + R-Cases A, B, C, D) =====

private theorem guard4_sound {A u4 f : ℕ} (hA : A < 2^145) (hf : f ≤ 112) :
    let rval := (A + 2^145 - (u4 * 2^f) % 2^145) % 2^145
    let Ahi4 := A / 2^112
    let Vhi4 := (u4 / 2^(112 - f)) % 2^33
    let d := (Ahi4 + 2^33 - Vhi4) % 2^33
    let k := d / 16
    (d % 16 ≠ 0 → rval / 2^116 = k) ∧
    (rval / 2^116 = k ∨ rval / 2^116 = (k + (2^29 - 1)) % 2^29) := by
  intro rval Ahi4 Vhi4 d k
  let v := (u4 * 2^f) % 2^145
  have hVhi4 : v / 2^112 = Vhi4 := by
    change ((u4 * 2^f) % 2^(112 + 33)) / 2^112 = (u4 / 2^(112 - f)) % 2^33
    rw [mod_div_pow_split]
    congr 1
    have h112 : 2^112 = 2^(112 - f) * 2^f := by rw [← pow_add, Nat.sub_add_cancel hf]
    rw [h112, Nat.mul_div_mul_right _ _ (Nat.two_pow_pos f)]
  have hAhi4_lt : Ahi4 < 2^33 := by
    have : A < 2^112 * 2^33 := by rw [← pow_add]; exact hA
    exact Nat.div_lt_of_lt_mul this
  have hVhi4_lt : Vhi4 < 2^33 := Nat.mod_lt _ (Nat.two_pow_pos 33)
  have hAlo_lt : A % 2^112 < 2^112 := Nat.mod_lt _ (Nat.two_pow_pos 112)
  have hVlo_lt : v % 2^112 < 2^112 := Nat.mod_lt _ (Nat.two_pow_pos 112)
  have hA_eq : A = 2^112 * Ahi4 + A % 2^112 := (Nat.div_add_mod A (2^112)).symm
  have hv_eq : v = 2^112 * Vhi4 + v % 2^112 := by
    rw [← hVhi4]; exact (Nat.div_add_mod v (2^112)).symm
  have h116 : rval / 2^116 = (rval / 2^112) / 16 := by
    rw [Nat.div_div_eq_div_mul]; rfl
  have hd_lt : d < 2^33 := Nat.mod_lt _ (Nat.two_pow_pos 33)
  have hk_lt : k < 2^29 := by
    have : d < 16 * 2^29 := by
      calc d < 2^33 := hd_lt
        _ = 2^4 * 2^29 := by rw [← pow_add]
        _ = 16 * 2^29 := rfl
    exact Nat.div_lt_of_lt_mul this
  have hdiv112 : rval / 2^112 = d ∨ rval / 2^112 = (d + 2^33 - 1) % 2^33 := by
    have h145 : (2 : ℕ)^145 = 2^112 * 2^33 := by rw [← pow_add]
    by_cases hcmp : v % 2^112 ≤ A % 2^112
    · left
      have hsub : A + 2^145 - v = 2^112 * (Ahi4 + 2^33 - Vhi4) + (A % 2^112 - v % 2^112) := by
        apply Nat.add_right_cancel (m := v)
        have hvle : v ≤ A + 2^145 := by
          have : v < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
          exact le_trans this.le (Nat.le_add_left _ _)
        rw [Nat.sub_add_cancel hvle]
        have h1 : A % 2^112 - v % 2^112 + v % 2^112 = A % 2^112 := Nat.sub_add_cancel hcmp
        have h2 : Ahi4 + 2^33 - Vhi4 + Vhi4 = Ahi4 + 2^33 := add_sub_add_cancel hVhi4_lt.le
        calc A + 2^145 = 2^112 * (Ahi4 + 2^33) + A % 2^112 := by
              conv_lhs => rw [hA_eq, h145]
              ring
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4 + Vhi4) + (A % 2^112 - v % 2^112 + v % 2^112) := by rw [h1, h2]
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4) + (A % 2^112 - v % 2^112) + (2^112 * Vhi4 + v % 2^112) := by ring
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4) + (A % 2^112 - v % 2^112) + v := by rw [← hv_eq]
      change (A + 2^145 - v) % 2^(112 + 33) / 2^112 = d
      rw [mod_div_pow_split, hsub, Nat.mul_add_div (Nat.two_pow_pos 112),
          Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.sub_le _ _) hAlo_lt), Nat.add_zero]
    · right
      have hlt_lo : A % 2^112 < v % 2^112 := Nat.lt_of_not_ge hcmp
      have hpos_hi : 1 ≤ Ahi4 + 2^33 - Vhi4 := by
        have : 1 + Vhi4 ≤ 2^33 := by rw [Nat.add_comm]; exact hVhi4_lt
        exact Nat.le_sub_of_add_le (le_trans this (Nat.le_add_left _ _))
      have hsub : A + 2^145 - v = 2^112 * (Ahi4 + 2^33 - Vhi4 - 1) + (2^112 + A % 2^112 - v % 2^112) := by
        apply Nat.add_right_cancel (m := v)
        have hvle : v ≤ A + 2^145 := by
          have : v < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
          exact le_trans this.le (Nat.le_add_left _ _)
        rw [Nat.sub_add_cancel hvle]
        have h1 : 2^112 + A % 2^112 - v % 2^112 + v % 2^112 = 2^112 + A % 2^112 :=
          Nat.sub_add_cancel (le_trans hVlo_lt.le (Nat.le_add_right _ _))
        have h2 : (Ahi4 + 2^33 - Vhi4 - 1) + 1 + Vhi4 = Ahi4 + 2^33 := by
          rw [Nat.sub_add_cancel hpos_hi, add_sub_add_cancel hVhi4_lt.le]
        calc A + 2^145 = 2^112 * (Ahi4 + 2^33) + A % 2^112 := by
              conv_lhs => rw [hA_eq, h145]
              ring
          _ = 2^112 * ((Ahi4 + 2^33 - Vhi4 - 1) + 1 + Vhi4) + A % 2^112 := by rw [h2]
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4 - 1) + 2^112 * Vhi4 + (2^112 + A % 2^112) := by ring
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4 - 1) + 2^112 * Vhi4 + (2^112 + A % 2^112 - v % 2^112 + v % 2^112) := by rw [h1]
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4 - 1) + (2^112 + A % 2^112 - v % 2^112) + (2^112 * Vhi4 + v % 2^112) := by ring
          _ = 2^112 * (Ahi4 + 2^33 - Vhi4 - 1) + (2^112 + A % 2^112 - v % 2^112) + v := by rw [← hv_eq]
      have hrem_lt : 2^112 + A % 2^112 - v % 2^112 < 2^112 := by
        apply Nat.sub_lt_left_of_lt_add (le_trans hVlo_lt.le (Nat.le_add_right _ _))
        rw [Nat.add_comm (v % 2^112)]
        exact Nat.add_lt_add_left hlt_lo _
      change (A + 2^145 - v) % 2^(112 + 33) / 2^112 = (d + 2^33 - 1) % 2^33
      rw [mod_div_pow_split, hsub, Nat.mul_add_div (Nat.two_pow_pos 112),
          Nat.div_eq_of_lt hrem_lt, Nat.add_zero]
      set m := Ahi4 + 2^33 - Vhi4
      change (m - 1) % 2^33 = (m % 2^33 + 2^33 - 1) % 2^33
      by_cases hm : m < 2^33
      · rw [Nat.mod_eq_of_lt hm]
        have heq : m + 2^33 - 1 = 2^33 + (m - 1) := by
          rw [Nat.add_comm m (2^33), Nat.add_sub_assoc hpos_hi]
        rw [heq, Nat.add_mod_left]
      · have hge : 2^33 ≤ m := Nat.le_of_not_lt hm
        have hm_lt : m < 2^33 + 2^33 := by
          calc m ≤ Ahi4 + 2^33 := Nat.sub_le _ _
            _ < 2^33 + 2^33 := Nat.add_lt_add_right hAhi4_lt _
        have hm1 : m % 2^33 = m - 2^33 := by
          have : m = 2^33 + (m - 2^33) := (Nat.add_sub_of_le hge).symm
          conv_lhs => rw [this]
          rw [Nat.add_mod_left, Nat.mod_eq_of_lt (Nat.sub_lt_left_of_lt_add hge hm_lt)]
        rw [hm1, Nat.sub_add_cancel hge]
  rw [h116]
  rcases hdiv112 with heq | heq
  · rw [heq]; exact ⟨fun _ => rfl, Or.inl rfl⟩
  · rw [heq]
    constructor
    · intro hne
      have hdpos : 1 ≤ d := Nat.pos_of_ne_zero (fun h0 => hne (by rw [h0]))
      have hdm : (d + 2^33 - 1) % 2^33 = d - 1 := by
        rw [Nat.add_comm d (2^33), Nat.add_sub_assoc hdpos, Nat.add_mod_left,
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
        have h29 : (2 : ℕ)^29 - 1 < 2^29 := Nat.sub_lt (Nat.two_pow_pos 29) (by decide)
        rw [Nat.mod_eq_of_lt (Nat.sub_lt (Nat.two_pow_pos 33) (by decide)), Nat.mod_eq_of_lt h29]
        have hsp : (2 : ℕ)^33 - 1 = 16 * (2^29 - 1) + 15 :=
          pow_sub1_split (m := 4) (k := 29)
        rw [hsp, Nat.mul_add_div (by decide), show 15 / 16 = 0 by rfl, Nat.add_zero]
      · have hdpos : 1 ≤ d := Nat.pos_of_ne_zero hd0
        have hdm : (d + 2^33 - 1) % 2^33 = d - 1 := by
          rw [Nat.add_comm d (2^33), Nat.add_sub_assoc hdpos, Nat.add_mod_left,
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
          have h2 : (k + (2^29 - 1)) % 2^29 = k - 1 := by
            have heq : k + (2^29 - 1) = 2^29 + (k - 1) := by
              rw [Nat.add_comm k (2^29 - 1), ← Nat.sub_add_comm (Nat.one_le_two_pow),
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
    (hA : A < 2^145) (hfTop : fTop ≤ 112) (hcnt : cnt ≤ 29) (hj : j < cnt) (hjf : j ≤ fTop)
    (hword : word = (u4 / 2^(112 - fTop)) % 2^62)
    (ok : sweepWordR bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr A u4 (A / 2^112) cnt word fTop = true) :
    slowHitR bl tr A u4 (fTop - j) = true := by
  have hinv : ∀ t < cnt, t ≤ fTop → (word / 2^t) % 2^33 = (u4 / 2^(112 - (fTop - t))) % 2^33 := by
    intro t ht htf
    rw [hword]
    have h62 : (62 : ℕ) = t + (62 - t) := by clear hA hword; omega
    rw [h62, mod_div_pow_split, Nat.div_div_eq_div_mul, ← pow_add,
        show 112 - fTop + t = 112 - (fTop - t) by clear hA hword; omega]
    have h33 : 33 ≤ 62 - t := by clear hA hword; omega
    exact Nat.mod_mod_of_dvd _ (Nat.pow_dvd_pow 2 h33)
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
          show (2 : ℕ)^4 = 16 by rfl, land_maskW5, maskW5_eq,
          nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      have hmod15 : Nat.land ((A / 2^112 + 2^33 - u4 / 2^(112 - fTop) % 2^33) % 2^33) 15 =
          ((A / 2^112 + 2^33 - u4 / 2^(112 - fTop) % 2^33) % 2^33) % 16 :=
        nat_land_mod _ 4
      rw [hmod15] at h1
      have hg := guard4_sound (u4 := u4) hA hfTop
      set d := (A / 2^112 + 2^33 - u4 / 2^(112 - fTop) % 2^33) % 2^33
      set k := d / 16
      set rval := (A + 2^145 - (u4 * 2^fTop) % 2^145) % 2^145
      unfold slowHitR checkROne
      simp only [valB_eq]
      rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_shr, nat_add_eq, nat_sub_eq]
      change (!bl.active (rval / 2^116) || tr.contains (rval / 2^116) rval) = true
      by_cases hact : bl.active (rval / 2^116) = true
      · by_cases hd16 : d % 16 = 0
        · have hbeq : Nat.beq (d % 16) 0 = true := by rw [hd16]; rfl
          rw [hbeq] at h1; simp only [↓reduceIte] at h1
          have hor : (active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k ||
              active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 ((k + (2^29 - 1)) % 2^29)) = true := by
            rw [active5Fast_eq, active5Fast_eq, Bool.or_eq_true]
            rcases hg.2 with heq | heq
            · left; dsimp only [k]; rw [← heq]; exact hact
            · right; dsimp only [k]; rw [← heq]; exact hact
          rw [hor] at h1; simp only [↓reduceIte] at h1
          unfold slowHitR checkROne at h1
          simp only [valB_eq] at h1
          rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_shr, nat_add_eq, nat_sub_eq] at h1
          exact h1
        · have hbeq : Nat.beq (d % 16) 0 = false := by
            cases hb : Nat.beq (d % 16) 0 with
            | false => rfl
            | true => exact False.elim (hd16 (Nat.eq_of_beq_eq_true hb))
          rw [hbeq] at h1; simp only [Bool.false_eq_true, ↓reduceIte] at h1
          have hkeq : rval / 2^116 = k := hg.1 hd16
          have hactk : active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k = true := by
            rw [active5Fast_eq]; rw [← hkeq]; exact hact
          rw [hactk] at h1; simp only [↓reduceIte] at h1
          unfold slowHitR checkROne at h1
          simp only [valB_eq] at h1
          rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_shr, nat_add_eq, nat_sub_eq] at h1
          exact h1
      · have hactf : bl.active (rval / 2^116) = false := Bool.eq_false_iff.mpr hact
        rw [hactf]; rfl
    | succ j =>
      have hinv' : ∀ t < cnt, t ≤ Nat.sub fTop 1 → (Nat.shiftRight word 1 / 2^t) % 2^33 =
          (u4 / 2^(112 - (Nat.sub fTop 1 - t))) % 2^33 := by
        intro t ht htf
        rw [nat_shr, Nat.div_div_eq_div_mul, ← pow_add, show 1 + t = t + 1 by omega,
            show Nat.sub fTop 1 - t = fTop - (t + 1) by change fTop - 1 - t = _; omega]
        exact hinv (t + 1) (Nat.succ_lt_succ ht) (by change t ≤ fTop - 1 at htf; omega)
      have h := ih (by change fTop - 1 ≤ 112; omega) (Nat.lt_of_succ_lt_succ hj)
        (by change j ≤ fTop - 1; omega) ok.2 hinv'
      rwa [show Nat.sub fTop 1 - j = fTop - (j + 1) by change fTop - 1 - j = _; omega] at h

private theorem sweepChunksR_sound {bl : Bloom5} {tr : TableR} {A u4 k fTop rem f : ℕ}
    (hA : A < 2^145) (hfTop : fTop ≤ 112) (hrem : rem ≤ fTop + 1)
    (hk : rem ≤ 29 * k) (hf_le : f ≤ fTop) (hf_gt : fTop - f < rem)
    (ok : sweepChunksR bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr A u4 (A / 2^112) k fTop rem = true) :
    slowHitR bl tr A u4 f = true := by
  induction k generalizing fTop rem with
  | zero => omega
  | succ k ih =>
    rw [sweepChunksR] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    have hmin_eq : min5 29 rem = min 29 rem := by
      unfold min5
      by_cases h : 29 ≤ rem
      · rw [Nat.ble_eq_true_of_le h, Nat.min_eq_left h]; simp
      · rw [ble_eq_false (by omega), Nat.min_eq_right (by omega)]; simp
    by_cases hlt : fTop - f < min 29 rem
    · have h1 := ok.1
      rw [hmin_eq, land_m62, nat_shr, nat_sub_eq] at h1
      have hsw := sweepWordR_sound hA hfTop (Nat.min_le_left 29 rem) hlt (by omega) rfl h1
      rwa [show fTop - (fTop - f) = f by omega] at hsw
    · have hge : 29 ≤ rem := by omega
      have h29 : 29 ≤ fTop - f := by omega
      exact ih (by change fTop - 29 ≤ 112; omega)
        (by change rem - 29 ≤ fTop - 29 + 1; omega)
        (by change rem - 29 ≤ 29 * k; omega)
        (by change f ≤ fTop - 29; omega)
        (by change fTop - 29 - f < rem - 29; omega) ok.2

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
    (hsh : sh < 2^145) (ok : checkRCaseBLoop bl tr u3 cnt sh = true) (hj : j < cnt) :
    let rv := (u3 + 2^145 - (sh * 2^j) % 2^145) % 2^145
    checkROne bl tr rv = true ∧ checkROne bl tr ((rv + 2^144) % 2^145) = true := by
  induction cnt generalizing sh j with
  | zero => omega
  | succ cnt ih =>
    rw [checkRCaseBLoop] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [twoK2_eq, land_maskK2, land_maskK2, bit144_eq, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [pow_zero, Nat.mul_one, Nat.mod_eq_of_lt hsh]
      exact h1
    | succ j =>
      have hsh1 : Nat.land (Nat.shiftLeft sh 1) maskK2 < 2^145 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
      have h := ih hsh1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskK2, nat_shl] at h
      have hmod : ((sh * 2^1) % 2^145 * 2^j) % 2^145 = (sh * 2^(j + 1)) % 2^145 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]; congr 1; rw [pow_succ]; ring
      rw [hmod] at h
      exact h

private theorem checkStage2L3_at {bl : Bloom5} {tr : TableR} {u3 u4 f_hi cnt l3 shDiff j : ℕ}
    (_hu3 : u3 < 2^145) (hsh : shDiff < 2^145)
    (ok : checkStage2L3 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr u3 u4 f_hi cnt l3 shDiff = true)
    (hj : j < cnt) :
    let l3' := l3 + j
    let A := (u3 + (shDiff * 2^j) % 2^145) % 2^145
    checkROne bl tr A = true ∧
    (∀ f, l3' + 1 ≤ f → f < f_hi → slowHitR bl tr A u4 f = true) := by
  induction cnt generalizing l3 shDiff j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage2L3] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have hA_eq : (u3 + (shDiff * 2^0) % 2^145) % 2^145 = Nat.land (Nat.add u3 shDiff) maskK2 := by
        rw [pow_zero, Nat.mul_one, Nat.mod_eq_of_lt hsh, land_maskK2]; rfl
      rw [hA_eq, Nat.add_zero]
      refine ⟨ok.1, ?_⟩
      intro f hflo hfhi
      have h2 := ok.2.1
      have hble0 : Nat.ble f_hi (Nat.add l3 1) = false :=
        ble_eq_false (by change l3 + 1 < f_hi; omega)
      rw [hble0] at h2
      simp only [Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at h2
      have hmin_eq : min5 113 f_hi = min 113 f_hi := by
        unfold min5
        by_cases h : 113 ≤ f_hi
        · rw [Nat.ble_eq_true_of_le h, Nat.min_eq_left h]; simp
        · rw [ble_eq_false (by omega), Nat.min_eq_right (by omega)]; simp
      have hmax_eq : max5 (Nat.add l3 1) (min5 113 f_hi) = max (l3 + 1) (min 113 f_hi) := by
        rw [hmin_eq]; unfold max5
        by_cases h : l3 + 1 ≤ min 113 f_hi
        · rw [Nat.ble_eq_true_of_le h, Nat.max_eq_right h]; simp
        · have hlt : min 113 f_hi < l3 + 1 := Nat.lt_of_not_ge h
          rw [ble_eq_false hlt, Nat.max_eq_left hlt.le]; simp
      rw [hmax_eq, hmin_eq] at h2
      set A := Nat.land (Nat.add u3 shDiff) maskK2
      have hA_lt : A < 2^145 := by dsimp only [A]; rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
      by_cases hf113 : f < min 113 f_hi
      · have hsw := h2.1
        have hble1 : Nat.ble (min 113 f_hi) (Nat.add l3 1) = false :=
          ble_eq_false (lt_of_le_of_lt hflo hf113)
        rw [hble1] at hsw
        simp only [Bool.false_eq_true, ↓reduceIte] at hsw
        rw [nat_shr] at hsw
        have hnSw : Nat.sub (min 113 f_hi) (Nat.add l3 1) ≤
            29 * Nat.div (Nat.add (Nat.sub (min 113 f_hi) (Nat.add l3 1)) 28) 29 := by
          change min 113 f_hi - (l3 + 1) ≤ 29 * ((min 113 f_hi - (l3 + 1) + 28) / 29); omega
        exact sweepChunksR_sound hA_lt
          (by change min 113 f_hi - 1 ≤ 112; omega)
          (by change min 113 f_hi - (l3 + 1) ≤ min 113 f_hi - 1 + 1; omega)
          hnSw (by change f ≤ min 113 f_hi - 1; omega)
          (by change min 113 f_hi - 1 - f < min 113 f_hi - (l3 + 1); omega) hsw
      · have htl := h2.2
        have hge : max (l3 + 1) (min 113 f_hi) ≤ f := by omega
        have hble2 : Nat.ble f_hi (max (l3 + 1) (min 113 f_hi)) = false :=
          ble_eq_false (by omega)
        rw [hble2] at htl
        simp only [Bool.false_eq_true, ↓reduceIte] at htl
        exact tailLoopR_sound hge (by change f < max (l3 + 1) (min 113 f_hi) + (f_hi - max (l3 + 1) (min 113 f_hi)); omega) htl
    | succ j =>
      have hsh1 : Nat.land (Nat.shiftLeft shDiff 1) maskK2 < 2^145 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
      have h := ih hsh1 ok.2.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskK2, nat_shl, nat_add_eq] at h
      have hl : l3 + 1 + j = l3 + (j + 1) := by omega
      have hmod : ((shDiff * 2^1) % 2^145 * 2^j) % 2^145 = (shDiff * 2^(j + 1)) % 2^145 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]; congr 1; rw [pow_succ]; ring
      rw [hl, hmod] at h
      exact h

private theorem slowHitR_eq {bl : Bloom5} {tr : TableR} {A u4 f : ℕ}
    (ok : slowHitR bl tr A u4 f = true) :
    checkROne bl tr ((A + 2^145 - (u4 * 2^f) % 2^145) % 2^145) = true := by
  unfold slowHitR at ok
  simp only [valB_eq] at ok
  rw [twoK2_eq, land_maskK2, land_maskK2, nat_shl, nat_add_eq, nat_sub_eq] at ok
  exact ok

/-- R-side telescoping and case split: proves `checkROne bl tr ((u s2 * (x2 + 1)) % 2^145) = true`. -/
theorem stage2_sound {inv : ℕ} {bl : Bloom5} {tr : TableR}
    (tab : Inverses 268 143 (getU inv))
    (hab : checkRCaseAB inv bl tr = true)
    (h2 : PureDone (checkStage2Pair inv bl tr) 0 20449)
    {x2 x3 x4 x5 s2 a3 l3 a4 l4 a5 l5 : ℕ}
    (hs2 : s2 < 122) (hs3_lo : 8 ≤ s2 + a3) (hs5 : 143 ≤ s2 + a3 + a4 + a5)
    (b3 : Block x2 x3 a3 l3) (b4 : Block x3 x4 a4 l4) (b5 : Block x4 x5 a5 l5) :
    checkROne bl tr ((getU inv s2 * (x2 + 1)) % 2^145) = true := by
  set u := getU inv
  set s3 := s2 + a3
  set s4 := s3 + a4
  set rval := (u s2 * (x2 + 1)) % 2^145
  have hdiv2 : 2^s2 ∣ u s2 := tab.div (by omega) (by omega)
  unfold checkRCaseAB at hab
  simp only [Bool.and_eq_true] at hab
  by_cases hs3 : 143 ≤ s3
  · have hd : 2^143 ∣ u s2 * (x2 + 1) := by
      have h1 : 2^s3 ∣ u s2 * (x2 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv2 b3.div
      exact (Nat.pow_dvd_pow 2 hs3).trans h1
    have h145_4 : (2 : ℕ)^145 = 2^143 * 4 := by
      calc (2 : ℕ)^145 = 2^143 * 2^2 := pow_add 2 143 2
        _ = 2^143 * 4 := rfl
    have hd' : 2^143 ∣ rval := by
      obtain ⟨c, hc⟩ := hd
      refine ⟨c % 4, ?_⟩
      change (u s2 * (x2 + 1)) % 2^145 = 2^143 * (c % 4)
      rw [hc, h145_4, Nat.mul_mod_mul_left]
    obtain ⟨m, hm⟩ := hd'
    have hm_lt : m < 4 := by
      have hr : rval < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
      rw [hm, h145_4] at hr
      exact Nat.lt_of_mul_lt_mul_left hr
    interval_cases m
    · rw [hm, Nat.mul_zero]; exact hab.1.1.1.1
    · rw [hm, Nat.mul_one, ← bit143_eq]; exact hab.1.1.1.2
    · rw [hm, show 2^143 * 2 = bit144 by rw [bit144_eq]; exact (pow_succ 2 143).symm]
      exact hab.1.1.2
    · rw [hm, show 2^143 * 3 = Nat.add bit143 bit144 by
        rw [bit143_eq, bit144_eq, pow_succ]; change 2^143 * 3 = 2^143 + 2^143 * 2; ring]
      exact hab.1.2
  have hs3_lt : s3 < 143 := by omega
  have hdiv3 : 2^s3 ∣ u s3 := tab.div (by omega) hs3_lt
  have hadv3 : u s2 * (x2 + 1) ≡ u s3 * (1 + 2^l3 * x3) [MOD 2^145] :=
    (tab.advance b3 hs3_lt).of_dvd (Nat.pow_dvd_pow 2 (by omega : 145 ≤ 268))
  let u3 := u s3 % 2^145
  have hu3_lt : u3 < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
  have hstep3 : u s2 * (x2 + 1) + 2^l3 * u s3 ≡ u s3 + 2^l3 * (u s3 * (x3 + 1)) [MOD 2^145] := by
    have h := hadv3.add_right (2^l3 * u s3)
    rw [show u s3 * (1 + 2^l3 * x3) + 2^l3 * u s3 = u s3 + 2^l3 * (u s3 * (x3 + 1)) by ring] at h
    exact h
  by_cases hs4 : 143 ≤ s4
  · have hd4 : 2^144 ∣ 2^l3 * (u s3 * (x3 + 1)) := by
      have h1 : 2^s4 ∣ u s3 * (x3 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv3 b4.div
      have h2 : 2^(l3 + s4) ∣ 2^l3 * (u s3 * (x3 + 1)) := by rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
      have hl3 : 1 ≤ l3 := b3.down
      exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
    obtain ⟨c4, hc4⟩ := hd4
    have hrem : (2^l3 * (u s3 * (x3 + 1))) % 2^145 = 0 ∨ (2^l3 * (u s3 * (x3 + 1))) % 2^145 = 2^144 := by
      rw [hc4, pow_succ 2 144, Nat.mul_mod_mul_left]
      rcases Nat.mod_two_eq_zero_or_one c4 with h0 | h1
      · left; rw [h0, Nat.mul_zero]
      · right; rw [h1, Nat.mul_one]
    have hrow := every_at hab.2 (i := s3 - 8) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have hs3_eq : Nat.add (s3 - 8) 8 = s3 := by change (s3 - 8) + 8 = s3; omega
    rw [hs3_eq, land_maskK2] at hrow
    by_cases hl3_big : 145 ≤ s3 + l3
    · have hdu3 : 2^145 ∣ 2^l3 * u s3 := by
        rw [Nat.mul_comm]
        exact (Nat.pow_dvd_pow 2 hl3_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv3 _)
      have hm : u s2 * (x2 + 1) ≡ u3 + (2^l3 * (u s3 * (x3 + 1))) % 2^145 [MOD 2^145] := by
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
        have heq : rval = (u3 + 2^144) % 2^145 := by rw [Nat.ModEq] at hm; exact hm
        have hok := hrow.1.2
        rw [land_maskK2, bit144_eq, nat_add_eq] at hok
        rw [heq]; exact hok
    · have hl3_pos : 1 ≤ l3 := b3.down
      have hsh_lt : Nat.land (Nat.shiftLeft u3 1) maskK2 < 2^145 := by
        rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
      have hloop := checkRCaseBLoop_at hsh_lt hrow.2 (j := l3 - 1) (by change l3 - 1 < 144 - s3; omega)
      rw [land_maskK2, nat_shl] at hloop
      have hpow_mod : ((u3 * 2^1) % 2^145 * 2^(l3 - 1)) % 2^145 = (2^l3 * u s3) % 2^145 := by
        rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
        have he : u3 * 2^1 * 2^(l3 - 1) = 2^l3 * u3 := by
          rw [Nat.mul_assoc, ← pow_add, show 1 + (l3 - 1) = l3 by omega, Nat.mul_comm]
        rw [he, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
      rw [hpow_mod] at hloop
      set rv := (u3 + 2^145 - (2^l3 * u s3) % 2^145) % 2^145
      have hrv_add : rv + 2^l3 * u s3 ≡ u s3 [MOD 2^145] := by
        refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
        rw [add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 145)).le]
        change (u3 + 2^145) % 2^145 = u s3 % 2^145
        rw [Nat.add_mod_right, Nat.mod_mod]
      have hm : u s2 * (x2 + 1) ≡ rv + (2^l3 * (u s3 * (x3 + 1))) % 2^145 [MOD 2^145] := by
        apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3))
        refine hstep3.trans ?_
        have h1 : u s3 + 2^l3 * (u s3 * (x3 + 1)) ≡ (rv + 2^l3 * u s3) + (2^l3 * (u s3 * (x3 + 1))) % 2^145 [MOD 2^145] :=
          hrv_add.symm.add (Nat.mod_modEq _ _).symm
        rwa [show rv + 2^l3 * u s3 + (2^l3 * (u s3 * (x3 + 1))) % 2^145 =
          rv + (2^l3 * (u s3 * (x3 + 1))) % 2^145 + 2^l3 * u s3 by ring] at h1
      rcases hrem with hr0 | hr1
      · rw [hr0] at hm
        have heq : rval = rv := by
          have hrv_lt : rv < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
          rw [Nat.ModEq, add_zero, Nat.mod_eq_of_lt hrv_lt] at hm
          exact hm
        rw [heq]; exact hloop.1
      · rw [hr1] at hm
        have heq : rval = (rv + 2^144) % 2^145 := by rw [Nat.ModEq] at hm; exact hm
        rw [heq]; exact hloop.2
  have hs4_lt : s4 < 143 := by omega
  have hdiv4 : 2^s4 ∣ u s4 := tab.div (by omega) hs4_lt
  have hadv4 : u s3 * (x3 + 1) ≡ u s4 * (1 + 2^l4 * x4) [MOD 2^145] :=
    (tab.advance b4 hs4_lt).of_dvd (Nat.pow_dvd_pow 2 (by omega : 145 ≤ 268))
  have hd5 : 2^145 ∣ 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
    have h1 : 2^(s4 + a5) ∣ u s4 * (x4 + 1) := by rw [pow_add]; exact Nat.mul_dvd_mul hdiv4 b5.div
    have h2 : 2^((l3 + l4) + (s4 + a5)) ∣ 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
      rw [pow_add]; exact Nat.mul_dvd_mul_left _ h1
    have hl3 : 1 ≤ l3 := b3.down
    have hl4 : 1 ≤ l4 := b4.down
    exact (Nat.pow_dvd_pow 2 (by omega)).trans h2
  have hmaster : u s2 * (x2 + 1) + 2^l3 * u s3 + 2^(l3 + l4) * u s4 ≡
      u s3 + 2^l3 * u s4 [MOD 2^145] := by
    have h1 := hstep3.trans ((hadv4.mul_left (2^l3)).add_left (u s3))
    have h2 := h1.add_right (2^(l3 + l4) * u s4)
    have hrhs : u s3 + 2^l3 * (u s4 * (1 + 2^l4 * x4)) + 2^(l3 + l4) * u s4 =
        (u s3 + 2^l3 * u s4) + 2^(l3 + l4) * (u s4 * (x4 + 1)) := by
      rw [pow_add]; ring
    rw [hrhs] at h2
    have h0 := (Nat.modEq_zero_iff_dvd.mpr hd5).add_left (u s3 + 2^l3 * u s4)
    rw [Nat.add_zero] at h0
    exact h2.trans h0
  by_cases hl3_big : 145 ≤ s3 + l3
  · have hdu3 : 2^145 ∣ 2^l3 * u s3 := by
      rw [Nat.mul_comm]
      exact (Nat.pow_dvd_pow 2 hl3_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv3 _)
    have hdu4 : 2^145 ∣ 2^l3 * u s4 := by
      rw [Nat.mul_comm]
      have h145 : 145 ≤ s4 + l3 := by have := b4.up; omega
      exact (Nat.pow_dvd_pow 2 h145).trans
        (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv4 _)
    have hdu4b : 2^145 ∣ 2^(l3 + l4) * u s4 := by
      rw [pow_add, Nat.mul_right_comm]; exact dvd_mul_of_dvd_left hdu4 _
    have hm : u s2 * (x2 + 1) ≡ u3 [MOD 2^145] := by
      have hlhs : u s2 * (x2 + 1) + 2^l3 * u s3 + 2^(l3 + l4) * u s4 ≡ u s2 * (x2 + 1) [MOD 2^145] := by
        rw [Nat.add_assoc]
        have h0 := (Nat.modEq_zero_iff_dvd.mpr (dvd_add hdu3 hdu4b)).add_left (u s2 * (x2 + 1))
        rwa [Nat.add_zero] at h0
      have hrhs' : u s3 + 2^l3 * u s4 ≡ u3 [MOD 2^145] := by
        have h0 := (Nat.modEq_zero_iff_dvd.mpr hdu4).add_left (u s3)
        rw [Nat.add_zero] at h0
        exact h0.trans (Nat.mod_modEq _ _).symm
      exact hlhs.symm.trans (hmaster.trans hrhs')
    have heq : rval = u3 := by
      rw [Nat.ModEq] at hm
      rw [← Nat.mod_eq_of_lt hu3_lt]
      exact hm
    have hrow := every_at hab.2 (i := s3 - 8) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hrow
    have hs3_eq : Nat.add (s3 - 8) 8 = s3 := by change (s3 - 8) + 8 = s3; omega
    rw [hs3_eq, land_maskK2] at hrow
    rw [heq]; exact hrow.1.1
  have hl3_pos : 1 ≤ l3 := b3.down
  have hl4_pos : 1 ≤ l4 := b4.down
  have hidx_lt : s3 * 143 + s4 < 20449 := by omega
  have hpair := h2 (s3 * 143 + s4) (Nat.zero_le _) hidx_lt
  unfold checkStage2Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (s3 * 143 + s4) 143 = s3 := by
    change (s3 * 143 + s4) / 143 = s3
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs4_lt, Nat.add_zero]
  have hmod : Nat.mod (s3 * 143 + s4) 143 = s4 := by
    change (s3 * 143 + s4) % 143 = s4
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs4_lt]
  rw [hdiv, hmod] at hpair
  have hblt : Nat.blt s3 8 = false := ble_eq_false (by omega)
  have hble : Nat.ble s4 s3 = false := ble_eq_false (by have := b4.up; omega)
  rw [hblt, hble] at hpair
  simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hpair
  let u4 := u s4 % 2^145
  let diff := (u4 + 2^145 - u3) % 2^145
  have hsh_lt : Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (Nat.land (u s4) maskK2) twoK2)
      (Nat.land (u s3) maskK2)) maskK2) 1) maskK2 < 2^145 := by
    rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
  have hu3_lt' : Nat.land (u s3) maskK2 < 2^145 := by
    rw [land_maskK2]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
  have hl3_ok := checkStage2L3_at hu3_lt' hsh_lt hpair (j := l3 - 1) (by change l3 - 1 < 144 - s3; omega)
  rw [land_maskK2, land_maskK2, land_maskK2, land_maskK2, twoK2_eq, nat_shl, nat_add_eq, nat_sub_eq] at hl3_ok
  set A := (u3 + ((diff * 2^1) % 2^145 * 2^(l3 - 1)) % 2^145) % 2^145
  have hA_mod : A + 2^l3 * u s3 ≡ u s3 + 2^l3 * u s4 [MOD 2^145] := by
    have hdiff_pow : ((diff * 2^1) % 2^145 * 2^(l3 - 1)) % 2^145 ≡ 2^l3 * diff [MOD 2^145] := by
      refine (Nat.mod_modEq _ _).trans ?_
      refine ((Nat.mod_modEq _ _).mul_right _).trans ?_
      rw [Nat.mul_assoc, ← pow_add, show 1 + (l3 - 1) = l3 by omega, Nat.mul_comm]
    have hdiff_add : diff + u s3 ≡ u s4 [MOD 2^145] := by
      refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
      rw [add_sub_add_cancel hu3_lt.le]
      change (u4 + 2^145) % 2^145 = u s4 % 2^145
      rw [Nat.add_mod_right, Nat.mod_mod]
    have h1 : A + 2^l3 * u s3 ≡ (u3 + 2^l3 * diff) + 2^l3 * u s3 [MOD 2^145] :=
      ((Nat.mod_modEq _ _).trans (hdiff_pow.add_left u3)).add_right _
    refine h1.trans ?_
    rw [show u3 + 2^l3 * diff + 2^l3 * u s3 = u3 + 2^l3 * (diff + u s3) by ring]
    exact (Nat.mod_modEq _ _).add (hdiff_add.mul_left _)
  by_cases hf_big : 145 ≤ s4 + (l3 + l4)
  · have hdu4b : 2^145 ∣ 2^(l3 + l4) * u s4 := by
      rw [Nat.mul_comm]
      exact (Nat.pow_dvd_pow 2 hf_big).trans (by rw [pow_add]; exact Nat.mul_dvd_mul_right hdiv4 _)
    have hm : u s2 * (x2 + 1) ≡ A [MOD 2^145] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3))
      have h0 := (Nat.modEq_zero_iff_dvd.mpr hdu4b).add_left (u s2 * (x2 + 1) + 2^l3 * u s3)
      rw [Nat.add_zero] at h0
      exact h0.symm.trans (hmaster.trans hA_mod.symm)
    have heq : rval = A := by
      rw [Nat.ModEq, Nat.mod_eq_of_lt (Nat.mod_lt _ (Nat.two_pow_pos 145))] at hm
      exact hm
    rw [heq]; exact hl3_ok.1
  · have hf_ok := slowHitR_eq (hl3_ok.2 (l3 + l4) (by omega) (by change l3 + l4 < 145 - s4; omega))
    set r_cand := (A + 2^145 - (u4 * 2^(l3 + l4)) % 2^145) % 2^145
    have hrc_add : r_cand + 2^(l3 + l4) * u s4 ≡ A [MOD 2^145] := by
      have hpow : (u4 * 2^(l3 + l4)) % 2^145 = (2^(l3 + l4) * u s4) % 2^145 := by
        rw [Nat.mul_comm, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
      refine ((Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm).trans ?_
      rw [hpow, add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 145)).le]
      change (A + 2^145) % 2^145 = A % 2^145
      rw [Nat.add_mod_right]
    have hm : u s2 * (x2 + 1) ≡ r_cand [MOD 2^145] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^l3 * u s3 + 2^(l3 + l4) * u s4))
      rw [← Nat.add_assoc]
      refine hmaster.trans (hA_mod.symm.trans ?_)
      have h1 := hrc_add.symm.add_right (2^l3 * u s3)
      rwa [show r_cand + 2^(l3 + l4) * u s4 + 2^l3 * u s3 =
        r_cand + (2^l3 * u s3 + 2^(l3 + l4) * u s4) by ring] at h1
    have heq : rval = r_cand := by
      rw [Nat.ModEq, Nat.mod_eq_of_lt (Nat.mod_lt _ (Nat.two_pow_pos 145))] at hm
      exact hm
    rw [heq]; exact hf_ok

-- ===== 10. Stage 3 Soundness =====

private theorem checkStage3Span_at {tr : TableR} {base f2 boundQ neg_hi cnt k j : ℕ}
    (hk : k < 2^29) (ok : checkStage3Span tr base f2 boundQ neg_hi cnt k = true) (hj : j < cnt) :
    tr.run ((k + j) % 2^29) (fun rval =>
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
      have hk1 : Nat.land (Nat.add k 1) maskW5 < 2^29 := by
        rw [land_maskW5]; exact Nat.mod_lt _ (Nat.two_pow_pos 29)
      have h := ih hk1 ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskW5, nat_add_eq] at h
      have hm : ((k + 1) % 2^29 + j) % 2^29 = (k + (j + 1)) % 2^29 := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]; congr 1; omega
      rwa [hm] at h

private theorem checkStage3F2_at {tr : TableR} {u2R base cnt f2 bcur j : ℕ}
    (ok : checkStage3F2 tr u2R base cnt f2 bcur = true) (hj : j < cnt) :
    let f2' := f2 + j
    let bcur' := bcur / 2^j
    let neg_hi := (u2R + 2^145 - bcur' % 2^145) % 2^145
    let k_lo := neg_hi / 2^116
    let span := (neg_hi % 2^116 + (2^(124 - f2') - 1)) / 2^116
    ∀ t ≤ span,
      tr.run ((k_lo + t) % 2^29) (fun rval =>
        valB (Nat.land (Nat.sub (Nat.add rval twoK2) neg_hi) maskK2) fun q =>
        Nat.ble (2^(124 - f2')) q ||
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
      rw [twoK2_eq, land_maskK2, land_maskK2, land_maskR5, nat_shr, nat_shr, nat_shl, Nat.one_mul,
          nat_add_eq, nat_add_eq, nat_add_eq, nat_sub_eq, nat_sub_eq, nat_sub_eq] at h1
      have hkl : (u2R + 2^145 - bcur % 2^145) % 2^145 / 2^116 < 2^29 := by
        have hlt : (u2R + 2^145 - bcur % 2^145) % 2^145 < 2^116 * 2^29 := by
          rw [← pow_add]; exact Nat.mod_lt _ (Nat.two_pow_pos 145)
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
    let base' := (oneA + shStep * 2^j) % 2^268
    checkStage3F2 tr u2R base' (max_f2 - f1') (f1' + 1) (base' / 2^(f1' + 1)) = true := by
  induction cnt generalizing f1 shStep j with
  | zero => omega
  | succ cnt ih =>
    rw [checkStage3F1] at ok
    simp only [valB_eq, Bool.and_eq_true] at ok
    cases j with
    | zero =>
      have h1 := ok.1
      rw [land_maskP5, nat_shr, nat_add_eq, nat_add_eq, nat_sub_eq] at h1
      rw [Nat.add_zero, pow_zero, Nat.mul_one]
      exact h1
    | succ j =>
      have h := ih ok.2 (Nat.lt_of_succ_lt_succ hj)
      rw [land_maskP5, nat_shl, nat_add_eq] at h
      have hf : f1 + 1 + j = f1 + (j + 1) := by omega
      have hmod : (oneA + (shStep * 2^1) % 2^268 * 2^j) % 2^268 =
          (oneA + shStep * 2^(j + 1)) % 2^268 := by
        rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
        congr 2; rw [pow_succ]; ring
      rw [hf, hmod] at h
      exact h

theorem stage3_sound {inv : ℕ} {tr : TableR}
    (h3 : PureDone (checkStage3Pair inv tr) 0 3782)
    {i s2 f1 f2 q : ℕ}
    (_hi : i < 31) (hs12 : 1 + 4 * i < s2) (hs2 : s2 < 122)
    (hf1 : 1 ≤ f1) (hf12 : f1 < f2) (hf2 : f2 < 124 - s2)
    (hq : q < 2^(124 - f2))
    (hcont :
      let s1 := 1 + 4 * i
      let b0 := canonBase inv s1 s2 f1
      let u2R := getU inv s2 % 2^145
      let neg_hi := (u2R + 2^145 - (b0 / 2^f2) % 2^145) % 2^145
      let rval := (neg_hi + q) % 2^145
      tr.contains (rval / 2^116) rval = true) :
    restore5 3 (q * 2^f2 + canonBase inv (1 + 4 * i) s2 f1 % 2^f2) = true := by
  have hidx_lt : i * 122 + s2 < 3782 := by omega
  have hpair := h3 (i * 122 + s2) (Nat.zero_le _) hidx_lt
  unfold checkStage3Pair at hpair
  simp only [valB_eq] at hpair
  have hdiv : Nat.div (i * 122 + s2) 122 = i := by
    change (i * 122 + s2) / 122 = i
    rw [Nat.mul_comm, Nat.mul_add_div (by decide), Nat.div_eq_of_lt hs2, Nat.add_zero]
  have hmod : Nat.mod (i * 122 + s2) 122 = s2 := by
    change (i * 122 + s2) % 122 = s2
    rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hs2]
  rw [hdiv, hmod] at hpair
  have hble1 : Nat.ble s2 (Nat.add 1 (Nat.mul 4 i)) = false :=
    ble_eq_false (by change 1 + 4 * i < s2; omega)
  have hble2 : Nat.ble (Nat.sub 123 s2) 1 = false :=
    ble_eq_false (by change 1 < 123 - s2; omega)
  rw [hble1, hble2] at hpair
  simp only [Bool.false_eq_true, ↓reduceIte] at hpair
  have hf1_ok := checkStage3F1_at hpair (j := f1 - 1) (by change f1 - 1 < 123 - s2 - 1; omega)
  have hf1_eq : 1 + (f1 - 1) = f1 := by omega
  have hbase_eq : (Nat.land (Nat.add (getU inv (Nat.add 1 (Nat.mul 4 i))) maskP5) maskP5 +
      Nat.land (Nat.shiftLeft (Nat.land (Nat.sub (Nat.add (getU inv s2) twoP5)
        (getU inv (Nat.add 1 (Nat.mul 4 i)))) maskP5) 1) maskP5 * 2^(f1 - 1)) % 2^268 =
      canonBase inv (1 + 4 * i) s2 f1 := by
    unfold canonBase
    rw [land_maskP5, land_maskP5, land_maskP5, twoP5_eq, maskP5_eq, nat_shl]
    rfl
  rw [hf1_eq, hbase_eq] at hf1_ok
  have hf2_ok := checkStage3F2_at hf1_ok (j := f2 - (f1 + 1)) (by change f2 - (f1 + 1) < (123 - s2) - f1; omega)
  have hf2_eq : f1 + 1 + (f2 - (f1 + 1)) = f2 := by omega
  have hdiv2 : canonBase inv (1 + 4 * i) s2 f1 / 2^(f1 + 1) / 2^(f2 - (f1 + 1)) =
      canonBase inv (1 + 4 * i) s2 f1 / 2^f2 := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, hf2_eq]
  rw [hf2_eq, hdiv2, land_maskK2] at hf2_ok
  set b0 := canonBase inv (1 + 4 * i) s2 f1
  set neg_hi := (getU inv s2 % 2^145 + 2^145 - (b0 / 2^f2) % 2^145) % 2^145
  set rval := (neg_hi + q) % 2^145
  have hneg_lt : neg_hi < 2^145 := Nat.mod_lt _ (Nat.two_pow_pos 145)
  obtain ⟨t, ht, hk_eq⟩ := key_in_span (neg_hi := neg_hi) hq
  have hrun := hf2_ok t ht
  rw [← hk_eq] at hrun
  have hfire := TableR.run_sound hcont hrun
  simp only [valB_eq] at hfire
  rw [twoK2_eq, land_maskK2, nat_shl, nat_land_shl_sub1, nat_add_eq, nat_add_eq, nat_sub_eq] at hfire
  have hq_rec : (rval + 2^145 - neg_hi) % 2^145 = q := by
    have hq_lt : q < 2^145 := hq.trans (Nat.pow_lt_pow_right (by decide) (by omega))
    have h1 : rval + 2^145 - neg_hi ≡ q [MOD 2^145] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl neg_hi)
      rw [add_sub_add_cancel hneg_lt.le]
      have ha : rval + 2^145 ≡ neg_hi + q [MOD 2^145] := by
        change (rval + 2^145) % 2^145 = (neg_hi + q) % 2^145
        rw [Nat.add_mod_right, Nat.mod_mod]
      rwa [Nat.add_comm neg_hi q] at ha
    change (rval + 2^145 - neg_hi) % 2^145 = q
    rw [h1, Nat.mod_eq_of_lt hq_lt]
  rw [hq_rec] at hfire
  have hble_f : Nat.ble (2^(124 - f2)) q = false := ble_eq_false hq
  rw [hble_f, Bool.false_or] at hfire
  exact hfire

-- ===== 11. Master Theorem: Ping-Pong Bloom Soundness => RunBridge.Cap 5 122 145 =====

theorem five122_sound {inv : ℕ} {bl : Bloom5} {tr : TableR}
    (hinv : checkInv5 inv = true)
    (hcap2 : checkCap2_125 inv = true)
    (hb01 : checkBoundary01 inv = true)
    (hb2 : PureDone (checkBoundary2Pair inv) 0 3813)
    (hrab : checkRCaseAB inv bl tr = true)
    (hs1 : PureDone (checkStage1Pair inv bl) 0 3782)
    (hs2 : PureDone (checkStage2Pair inv bl tr) 0 20449)
    (hs3 : PureDone (checkStage3Pair inv tr) 0 3782) :
    RunBridge.Cap 5 122 145 := by
  intro x hodd hx
  rw [count_eq_steps]
  have tab : Inverses 268 143 (getU inv) := inverses_of_checkInv5 hinv
  have h2cap := cap2_125_sound tab hcap2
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
  by_cases hle : steps 5 x ≤ 145
  · exact hle
  have hge146 : 146 ≤ a1 + a2 + a3 + a4 + a5 := by omega
  by_cases hsmall3 : a1 + a2 + a3 ≤ 10
  · have hx3_lt : next (next (next x)) < 2^125 := three_blocks_lt_125 hx b1 b2 b3 hsmall3
    have hst2 : steps 2 (next (next (next x))) ≤ 130 := h2cap _ hx3 hx3_lt
    have hst2_eq : steps 2 (next (next (next x))) = a4 + a5 := by simp [steps, a4, a5]
    omega
  have ha123 : 11 ≤ a1 + a2 + a3 := by omega
  let t := (a1 - 1) % 4
  have ht_le : t ≤ 3 := by omega
  have ht_lt : t < a1 := by have := b1.up; omega
  obtain ⟨x', hmov, b1'⟩ := Dyadic.move b1 ht_lt
  have hx'_lt : x' < 2^124 := moved_lt_three hmov hx ht_le
  set s1 := a1 - t
  have hs1_mod4 : (s1 - 1) % 4 = 0 := by have := b1.up; omega
  set s2 := s1 + a2
  set s3 := s2 + a3
  set s4 := s3 + a4
  set s5 := s4 + a5
  have hs3_ge8 : 8 ≤ s3 := by omega
  have hs5_ge143 : 143 ≤ s5 := by omega
  by_cases hbd : 124 ≤ s1 ∨ 124 ≤ s1 + l1 ∨ 124 ≤ s2 + l1 ∨ 124 ≤ s2 + (l1 + l2)
  · exact restore5_sound hodd hx hmov ht_le (boundary_sound tab hx'_lt hs1_mod4 b1' b2 hb01 hb2 hbd)
  push Not at hbd
  set f1 := l1
  set f2 := l1 + l2
  have hf1_pos : 1 ≤ f1 := b1'.down
  have hf12 : f1 < f2 := by have := b2.down; omega
  have hf2_lt : f2 < 124 - s2 := by omega
  have hs2_lt : s2 < 122 := by omega
  let i := (s1 - 1) / 4
  have hi_lt : i < 31 := by have := b1'.up; omega
  have hs1_eq : 1 + 4 * i = s1 := by have := b1'.up; omega
  have hs12 : 1 + 4 * i < s2 := by have := b2.up; omega
  set b0 := canonBase inv s1 s2 f1
  set u2R := getU inv s2 % 2^145
  set neg_hi := (u2R + 2^145 - (b0 / 2^f2) % 2^145) % 2^145
  set rval := (getU inv s2 * (next (next x) + 1)) % 2^145
  have hleft := (tab.left b1' b2 (by omega)).of_dvd
    (Nat.pow_dvd_pow 2 (by omega : 145 + f2 ≤ 268))
  have hbase_m : b0 ≡ base 268 (getU inv s1) (getU inv s2) f1 [MOD 2^(145 + f2)] :=
    (canonBase_modEq tab (by omega) hf1_pos).of_dvd
      (Nat.pow_dvd_pow 2 (by omega : 145 + f2 ≤ 268))
  have hx'_mod : x' ≡ b0 + 2^f2 * ((2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1))
      [MOD 2^(145 + f2)] := by
    refine hleft.trans ?_
    unfold Collatz.FourRise.left
    rw [Nat.add_assoc, ← Nat.mul_add]
    exact hbase_m.symm.add_right _
  have hx'_lo : x' % 2^f2 = b0 % 2^f2 := by
    have hm := hx'_mod.of_dvd (Nat.pow_dvd_pow 2 (by omega : f2 ≤ 145 + f2))
    change x' % 2^f2 = (b0 + 2^f2 * _) % 2^f2 at hm
    rwa [Nat.add_mul_mod_self_left] at hm
  set q := x' / 2^f2
  have hq_lt : q < 2^(124 - f2) := by
    have h124 : 2^124 = 2^f2 * 2^(124 - f2) := by rw [← pow_add, Nat.add_sub_of_le (by omega)]
    rw [h124] at hx'_lt
    exact Nat.div_lt_of_lt_mul hx'_lt
  have hx'_eq : x' = q * 2^f2 + b0 % 2^f2 := by
    rw [← hx'_lo, Nat.mul_comm]; exact (Nat.div_add_mod x' (2^f2)).symm
  have hq_cong : q ≡ b0 / 2^f2 + (2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)
      [MOD 2^145] := by
    have hmul : 2^f2 * q ≡ 2^f2 * (b0 / 2^f2 + (2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1))
        [MOD 2^f2 * 2^145] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (b0 % 2^f2))
      have hl : 2^f2 * q + b0 % 2^f2 = x' := by rw [Nat.mul_comm]; exact hx'_eq.symm
      have hr : 2^f2 * (b0 / 2^f2 + (2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)) + b0 % 2^f2 =
          b0 + 2^f2 * ((2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by
        have hb := Nat.div_add_mod b0 (2^f2)
        calc 2^f2 * (b0 / 2^f2 + (2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)) + b0 % 2^f2
            = (2^f2 * (b0 / 2^f2) + b0 % 2^f2) +
                2^f2 * ((2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by ring
          _ = b0 + 2^f2 * ((2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1)) := by rw [hb]
      rw [hl, hr, ← pow_add, show f2 + 145 = 145 + f2 by omega]
      exact hx'_mod
    exact Nat.ModEq.mul_left_cancel' (Nat.two_pow_pos f2).ne' hmul
  have hrval_eq : rval = (neg_hi + q) % 2^145 := by
    have h1 : getU inv s2 * (next (next x) + 1) ≡ neg_hi + q [MOD 2^145] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (b0 / 2^f2 + (2^268 - getU inv s2)))
      have hneg_add : neg_hi + (b0 / 2^f2 + (2^268 - getU inv s2)) ≡ 0 [MOD 2^145] := by
        have hsub268 := modEq_sub_pow (a := getU inv s2) (m := 145) (P := 268) (by omega)
          (tab.small s2 (by omega)).le
        have hneg_def : neg_hi + (b0 / 2^f2) % 2^145 ≡ u2R [MOD 2^145] := by
          refine ((Nat.mod_modEq _ _).add_right _).trans ?_
          rw [add_sub_add_cancel (Nat.mod_lt _ (Nat.two_pow_pos 145)).le]
          change (u2R + 2^145) % 2^145 = u2R % 2^145
          rw [Nat.add_mod_right]
        calc neg_hi + (b0 / 2^f2 + (2^268 - getU inv s2))
            ≡ neg_hi + ((b0 / 2^f2) % 2^145 + (2^145 - u2R)) [MOD 2^145] :=
              ((Nat.mod_modEq _ _).symm.add hsub268).add_left neg_hi
          _ = (neg_hi + (b0 / 2^f2) % 2^145) + (2^145 - u2R) := by ring
          _ ≡ u2R + (2^145 - u2R) [MOD 2^145] := hneg_def.add_right _
          _ = 2^145 := Nat.add_sub_of_le (Nat.mod_lt _ (Nat.two_pow_pos 145)).le
          _ ≡ 0 [MOD 2^145] := Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
      have hlhs : getU inv s2 * (next (next x) + 1) + (b0 / 2^f2 + (2^268 - getU inv s2)) =
          b0 / 2^f2 + (2^268 - getU inv s2) + getU inv s2 * (next (next x) + 1) := by ring
      rw [hlhs]
      have hrhs : neg_hi + q + (b0 / 2^f2 + (2^268 - getU inv s2)) =
          q + (neg_hi + (b0 / 2^f2 + (2^268 - getU inv s2))) := by ring
      rw [hrhs]
      exact hq_cong.symm.trans (by
        have h0 := hneg_add.symm.add_left q
        rwa [Nat.add_zero] at h0)
    exact h1
  -- === PING-PONG: Stage 1 + Stage 2 + Stage 3 ===
  have hact : bl.active (rval / 2^116) = true := by
    have h := stage1_sound hs1 hi_lt hs12 hs2_lt hf1_pos hf12 hf2_lt hq_lt
    dsimp only at h
    rw [hs1_eq] at h
    rw [hrval_eq]
    exact h
  have hrone : checkROne bl tr rval = true :=
    stage2_sound tab hrab hs2 hs2_lt hs3_ge8 hs5_ge143 b3 b4 b5
  have hcont : tr.contains (rval / 2^116) rval = true := by
    unfold checkROne at hrone
    simp only [valB_eq] at hrone
    rw [nat_shr, hact, Bool.not_true, Bool.false_or] at hrone
    exact hrone
  have hrest : restore5 3 x' = true := by
    have hcont' :
        let s1' := 1 + 4 * i
        let b0' := canonBase inv s1' s2 f1
        let u2R' := getU inv s2 % 2^145
        let neg_hi' := (u2R' + 2^145 - (b0' / 2^f2) % 2^145) % 2^145
        let rval' := (neg_hi' + q) % 2^145
        tr.contains (rval' / 2^116) rval' = true := by
      dsimp only
      rw [hs1_eq, ← hrval_eq]
      exact hcont
    have h := stage3_sound hs3 hi_lt hs12 hs2_lt hf1_pos hf12 hf2_lt hq_lt hcont'
    rw [hs1_eq] at h
    rwa [hx'_eq]
  exact restore5_sound hodd hx hmov ht_le hrest

end Five122
