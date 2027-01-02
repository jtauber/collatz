import NineCert.Kernel
import NineRise.Frontier
import RiseSource.Replay

/-!
# Soundness Proof for `NineRise.test7` & `NineRise.test53` (`NineCert.Bridge`)

Connects the zero-Mathlib kernel evaluators in `NineCert.Kernel` directly to:
- `NineRise.test7`  (`Split.Tests 46 63 3 3 3 (fun _ _ _ => True) NineRise.valid7`)
- `NineRise.test53` (`Split.Tests 43 72 5 3 14 NineRise.guard9 NineRise.valid9`)

with zero `sorry`, zero `native_decide`, and standard axioms only.
-/

namespace NineCert

open Collatz.FourRise NineRise NineRise.Split Cycles

set_option maxRecDepth 4000
set_option maxHeartbeats 2000000

-- ===== 1. Bitwise & arithmetic normalization helpers =====

private theorem nat_add (a b : ℕ) : Nat.add a b = a + b := rfl
private theorem nat_sub (a b : ℕ) : Nat.sub a b = a - b := rfl
private theorem nat_mul (a b : ℕ) : Nat.mul a b = a * b := rfl
private theorem nat_div (a b : ℕ) : Nat.div a b = a / b := rfl
private theorem nat_mod (a b : ℕ) : Nat.mod a b = a % b := rfl

private theorem nat_shl (a b : ℕ) : Nat.shiftLeft a b = a * 2 ^ b := by
  change a <<< b = a * 2 ^ b; exact Nat.shiftLeft_eq a b

private theorem nat_shr (a b : ℕ) : Nat.shiftRight a b = a / 2 ^ b := by
  change a >>> b = a / 2 ^ b; exact Nat.shiftRight_eq_div_pow a b

private theorem nat_land_mod (a n : ℕ) : Nat.land a (2 ^ n - 1) = a % 2 ^ n := by
  change a &&& (2 ^ n - 1) = a % 2 ^ n; exact Nat.and_two_pow_sub_one_eq_mod a n

private theorem nat_land_shl_sub1 (a n : ℕ) :
    Nat.land a (Nat.sub (Nat.shiftLeft 1 n) 1) = a % 2 ^ n := by
  rw [nat_shl, Nat.one_mul, nat_sub]; exact nat_land_mod a n

private theorem everyRange_at {lo hi x : ℕ} {f : ℕ → Bool}
    (h : everyRange lo hi f = true) (hlo : lo ≤ x) (hhi : x < hi) : f x = true := by
  unfold everyRange at h
  have h1 := every_at h (i := x - lo) (by rw [nat_sub]; omega)
  rwa [show Nat.add lo (x - lo) = x by rw [nat_add]; omega] at h1

private theorem lt_of_blt {a b : ℕ} (hb : Nat.blt a b = true) : a < b := by
  rwa [Nat.blt_eq] at hb

private theorem le_of_ble {a b : ℕ} (hb : Nat.ble a b = true) : a ≤ b := by
  rwa [Nat.ble_eq] at hb

private theorem gt_of_ble_false {a b : ℕ} (hb : Nat.ble a b = false) : b < a := by
  by_contra h
  have htrue : Nat.ble a b = true := by rw [Nat.ble_eq]; omega
  rw [htrue] at hb; cases hb

private theorem ble_false {a b : ℕ} (h : b < a) : Nat.ble a b = false := by
  cases hb : Nat.ble a b with
  | false => rfl
  | true => exact False.elim (by have := le_of_ble hb; omega)

private theorem blt_false {a b : ℕ} (h : b ≤ a) : Nat.blt a b = false := by
  cases hb : Nat.blt a b with
  | false => rfl
  | true => exact False.elim (by have := lt_of_blt hb; omega)

private theorem blt_true {a b : ℕ} (h : a < b) : Nat.blt a b = true := by
  rw [Nat.blt_eq]; exact h

private theorem ble_true {a b : ℕ} (h : a ≤ b) : Nat.ble a b = true := by
  rw [Nat.ble_eq]; exact h

private theorem beq_zero_false {a : ℕ} (h : 0 < a) : Nat.beq a 0 = false := by
  cases a with | zero => omega | succ _ => rfl

private theorem minNat_eq (a b : ℕ) : minNat a b = min a b := by
  unfold minNat
  by_cases h : a ≤ b
  · rw [ble_true h, Nat.min_eq_left h]; rfl
  · rw [ble_false (by omega), Nat.min_eq_right (by omega)]; rfl

-- Constant equalities
private theorem two43_eq   : two43 = 2 ^ 43 := by unfold two43; rw [nat_shl, Nat.one_mul]
private theorem mask43_eq  : mask43 = 2 ^ 43 - 1 := by unfold mask43; rw [two43_eq, nat_sub]
private theorem two46_eq   : two46 = 2 ^ 46 := by unfold two46; rw [nat_shl, Nat.one_mul]
private theorem mask46_eq  : mask46 = 2 ^ 46 - 1 := by unfold mask46; rw [two46_eq, nat_sub]
private theorem two57_eq   : two57 = 2 ^ 57 := by unfold two57; rw [nat_shl, Nat.one_mul]
private theorem mask57_eq  : mask57 = 2 ^ 57 - 1 := by unfold mask57; rw [two57_eq, nat_sub]
private theorem two59_eq   : two59 = 2 ^ 59 := by unfold two59; rw [nat_shl, Nat.one_mul]
private theorem mask59_eq  : mask59 = 2 ^ 59 - 1 := by unfold mask59; rw [two59_eq, nat_sub]
private theorem two63_eq   : two63 = 2 ^ 63 := by unfold two63; rw [nat_shl, Nat.one_mul]
private theorem mask63_eq  : mask63 = 2 ^ 63 - 1 := by unfold mask63; rw [two63_eq, nat_sub]
private theorem two72_eq   : two72 = 2 ^ 72 := by unfold two72; rw [nat_shl, Nat.one_mul]
private theorem mask72_eq  : mask72 = 2 ^ 72 - 1 := by unfold mask72; rw [two72_eq, nat_sub]
private theorem two105_eq  : two105 = 2 ^ 105 := by unfold two105; rw [nat_shl, Nat.one_mul]
private theorem mask105_eq : mask105 = 2 ^ 105 - 1 := by unfold mask105; rw [two105_eq, nat_sub]
private theorem two110_eq  : two110 = 2 ^ 110 := by unfold two110; rw [nat_shl, Nat.one_mul]
private theorem mask110_eq : mask110 = 2 ^ 110 - 1 := by unfold mask110; rw [two110_eq, nat_sub]
private theorem mask24_eq  : mask24 = 2 ^ 24 - 1 := by decide
private theorem mask27_eq  : mask27 = 2 ^ 27 - 1 := by decide
private theorem mask36_eq  : mask36 = 2 ^ 36 - 1 := by unfold mask36; rw [nat_shl, Nat.one_mul, nat_sub]
private theorem mask39_eq  : mask39 = 2 ^ 39 - 1 := by unfold mask39; rw [nat_shl, Nat.one_mul, nat_sub]

-- ===== 2. `vpow` and modular arithmetic identities =====

private theorem v128_eq : v128 = NineRise.Split.v := rfl

private theorem vpowRec_eq {P : ℕ} (hP : 0 < P) (s : ℕ) : vpowRec (2 ^ P - 1) s = v ^ s % 2 ^ P := by
  induction s with
  | zero =>
    unfold vpowRec
    have : 1 < 2 ^ P := Nat.one_lt_two_pow (by omega)
    simp [Nat.mod_eq_of_lt this]
  | succ s ih =>
    unfold vpowRec
    rw [ih, v128_eq, nat_land_mod, nat_mul, pow_succ]
    rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]

private theorem vpow43_eq (s : ℕ) : vpow43 s = v ^ s % 2 ^ 43 := by
  unfold vpow43
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only; rw [mask43_eq, vpowRec_eq (by decide)]

private theorem vpow46_eq (s : ℕ) : vpow46 s = v ^ s % 2 ^ 46 := by
  unfold vpow46
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only; rw [mask46_eq, vpowRec_eq (by decide)]

private theorem vpow105_eq (s : ℕ) : vpow105 s = v ^ s % 2 ^ 105 := by
  unfold vpow105
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only; rw [mask105_eq, vpowRec_eq (by decide)]

private theorem vpow110_eq (s : ℕ) : vpow110 s = v ^ s % 2 ^ 110 := by
  unfold vpow110
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only; rw [mask110_eq, vpowRec_eq (by decide)]

private theorem vpow7R_eq (s : ℕ) : vpow7R s = (v ^ s % 2 ^ 63) / 2 ^ 4 := by
  unfold vpow7R
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only
  rw [nat_shr, mask63_eq, vpowRec_eq (by decide)]

private theorem vpow53R_eq (s : ℕ) : vpow53R s = (v ^ s % 2 ^ 72) / 2 ^ 15 := by
  unfold vpow53R
  rw [show Nat.add 1 s = s + 1 from Nat.add_comm 1 s]
  dsimp only
  rw [nat_shr, mask72_eq, vpowRec_eq (by decide)]

private theorem two_pow_dvd_v_pow {d s : ℕ} (h : d ≤ s) : 2 ^ d ∣ v ^ s :=
  dvd_trans (Nat.pow_dvd_pow 2 h) (pow_dvd_pow_of_dvd (by decide : 2 ∣ v) s)

private theorem two_pow_dvd_part {B : ℕ} {G : Guard} {i t s f R d : ℕ}
    (H : Split.Part B G i t s f R) (h : d ≤ s) : 2 ^ d ∣ R := by
  induction H with
  | stop => exact dvd_zero _
  | @opening i t s f a ha _ _ =>
    exact dvd_mul_of_dvd_right (two_pow_dvd_v_pow (by omega)) _
  | @both i t s f a l R ha _ _ _ _ ih =>
    apply dvd_add
    · unfold Split.pair Split.term
      exact dvd_add (dvd_mul_of_dvd_right (two_pow_dvd_v_pow (by omega)) _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right (two_pow_dvd_v_pow (by omega)) _) _)
    · exact ih (by omega)

private theorem two_dvd_part {B : ℕ} {G : Guard} {i t s f R : ℕ}
    (H : Split.Part B G i t s f R) : 2 ∣ R := by
  induction H with
  | stop => exact dvd_zero _
  | @opening i t s f a ha _ _ =>
    unfold Split.term
    have h1 : 2 ∣ v ^ (s + a) := by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)
    exact dvd_mul_of_dvd_right h1 _
  | @both i t s f a l R ha _ _ _ _ ih =>
    have h1 : 2 ∣ v ^ (s + a) := by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)
    apply dvd_add
    · unfold Split.pair Split.term
      exact dvd_add (dvd_mul_of_dvd_right h1 _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right h1 _) _)
    · exact ih

private theorem two_dvd_full {B : ℕ} {G : Guard} {i k s f S F L : ℕ}
    (H : Full B G i k s f S F L) : 2 ∣ L := by
  induction H with
  | done => exact dvd_zero _
  | @more i k s f a l S F L ha _ _ _ _ ih =>
    have h1 : 2 ∣ v ^ (s + a) := by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)
    apply dvd_add
    · unfold Split.pair Split.term
      exact dvd_add (dvd_mul_of_dvd_right h1 _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right h1 _) _)
    · exact ih

private theorem recover_odd {B q : ℕ} (hB : 0 < B) (hq : 2 ∣ q) : recover B q % 2 = 1 := by
  unfold recover
  have h2 : 2 ∣ 2 ^ B := dvd_trans (by decide : 2 ∣ 2 ^ 1) (Nat.pow_dvd_pow 2 hB)
  rw [Nat.mod_mod_of_dvd _ h2]
  have hpos : 2 ≤ 2 ^ B := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ B := Nat.pow_le_pow_right (by decide) hB
  rcases hq with ⟨k, rfl⟩
  rcases h2 with ⟨m, hm⟩
  omega

private theorem recoverB_eq_mod {B q q' : ℕ} (hq : q' % 2 ^ B = q % 2 ^ B) :
    recoverB (2 ^ B) (2 ^ B - 1) q' = recover B q := by
  unfold recoverB recover
  rw [nat_land_mod, nat_add, nat_sub, Nat.add_mod, hq, ← Nat.add_mod]

private theorem recoverB_eq {B q q' : ℕ} (hq : q' = q % 2 ^ B) :
    recoverB (2 ^ B) (2 ^ B - 1) q' = recover B q :=
  recoverB_eq_mod (by rw [hq, Nat.mod_mod])

private theorem addMod_term {P q q' s f : ℕ} (hq : q' = q % 2 ^ P) :
    Nat.land (q' + Nat.shiftLeft (v ^ s % 2 ^ P) f) (2 ^ P - 1) =
    (q + term s f) % 2 ^ P := by
  rw [nat_land_mod, nat_shl, hq]
  unfold term
  rw [Nat.add_mod, Nat.mod_mod, Nat.mul_comm (v ^ s % 2 ^ P),
      Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]

private theorem subMod_pair {P q op s f g : ℕ} (hP : P ≤ 128)
    (hop : op = (q + term s f) % 2 ^ P) :
    subMod (2 ^ P) (2 ^ P - 1) op (Nat.shiftLeft (v ^ s % 2 ^ P) g) =
    (q + Split.pair s f g) % 2 ^ P := by
  unfold subMod
  rw [nat_land_mod, nat_land_mod, nat_add, nat_sub, nat_shl, hop]
  set M := 2 ^ P
  set T := 2 ^ g * v ^ s
  have hT : (v ^ s % M * 2 ^ g) % M = T % M := by
    rw [Nat.mul_comm, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
  unfold Split.pair
  change ((q + term s f) % M + (M - (v ^ s % M * 2 ^ g) % M)) % M =
    (q + (term s f + (2 ^ 128 - 1) * T)) % M
  rw [hT]
  have hM : M ∣ 2 ^ 128 := Nat.pow_dvd_pow 2 hP
  have hpos : 0 < M := Nat.two_pow_pos P
  have hlt : T % M < M := Nat.mod_lt T hpos
  have hsub : (M - T % M) % M = ((2 ^ 128 - 1) * T) % M := by
    have hsum : (M - T % M) + T ≡ 0 [MOD M] := by
      change ((M - T % M) + T) % M = 0 % M
      cases Nat.eq_zero_or_pos (T % M) with
      | inl hz =>
        rw [Nat.add_mod, hz, Nat.sub_zero, Nat.mod_self, Nat.zero_add, Nat.zero_mod]
      | inr hp =>
        have hlt2 : M - T % M < M := by omega
        rw [Nat.add_mod, Nat.mod_eq_of_lt hlt2, show M - T % M + T % M = M by omega,
            Nat.mod_self, Nat.zero_mod]
    have hsum2 : (2 ^ 128 - 1) * T + T ≡ 0 [MOD M] := by
      have : (2 ^ 128 - 1) * T + T = 2 ^ 128 * T := by
        have h128 : 1 ≤ 2 ^ 128 := by decide
        zify [h128]; ring
      rw [this]
      exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hM T)
    exact Nat.ModEq.add_right_cancel' T (hsum.trans hsum2.symm)
  rw [Nat.add_mod, Nat.mod_mod, hsub, ← Nat.add_mod, ← Nat.add_assoc]

/-- Shifted version of `addMod_term` for `Right` (`R' = (R % 2^(D+K)) / 2^D`, `D ≤ s`). -/
private theorem addMod_term_shift {D K q q' s f : ℕ} (hD : D ≤ s)
    (hq : q' = (q % 2 ^ (D + K)) / 2 ^ D) (hdq : 2 ^ D ∣ q) :
    Nat.land (q' + Nat.shiftLeft ((v ^ s % 2 ^ (D + K)) / 2 ^ D) f) (2 ^ K - 1) =
    ((q + term s f) % 2 ^ (D + K)) / 2 ^ D := by
  rw [nat_land_mod, nat_shl, hq]
  have hdv : 2 ^ D ∣ v ^ s := two_pow_dvd_v_pow hD
  have hdm : 2 ^ D ∣ 2 ^ (D + K) := by rw [pow_add]; exact dvd_mul_right _ _
  have hdv_mod : 2 ^ D ∣ v ^ s % 2 ^ (D + K) := (Nat.dvd_mod_iff hdm).mpr hdv
  have hdq_mod : 2 ^ D ∣ q % 2 ^ (D + K) := (Nat.dvd_mod_iff hdm).mpr hdq
  rcases hdv_mod with ⟨a, ha⟩
  rcases hdq_mod with ⟨b, hb⟩
  have hpos : 0 < 2 ^ D := Nat.two_pow_pos D
  have hdiv1 : (q % 2 ^ (D + K)) / 2 ^ D = b := by rw [hb, Nat.mul_div_cancel_left _ hpos]
  have hdiv2 : (v ^ s % 2 ^ (D + K)) / 2 ^ D = a := by rw [ha, Nat.mul_div_cancel_left _ hpos]
  rw [hdiv1, hdiv2, pow_add]
  unfold term
  have hq_me : q ≡ 2 ^ D * b [MOD 2 ^ (D + K)] := by
    change q % 2 ^ (D + K) = (2 ^ D * b) % 2 ^ (D + K)
    rw [hb, ← hb, Nat.mod_mod]
  have hv_me : v ^ s ≡ 2 ^ D * a [MOD 2 ^ (D + K)] := by
    change v ^ s % 2 ^ (D + K) = (2 ^ D * a) % 2 ^ (D + K)
    rw [ha, ← ha, Nat.mod_mod]
  have hmod : (q + 2 ^ f * v ^ s) % (2 ^ D * 2 ^ K) =
      (2 ^ D * (b + a * 2 ^ f)) % (2 ^ D * 2 ^ K) := by
    rw [← pow_add]
    have hme := hq_me.add (hv_me.mul_left (2 ^ f))
    rwa [show 2 ^ D * b + 2 ^ f * (2 ^ D * a) = 2 ^ D * (b + a * 2 ^ f) by ring] at hme
  rw [hmod, Nat.mul_mod_mul_left, Nat.mul_div_cancel_left _ hpos]

/-- Shifted version of `subMod_pair` for `Right` (`R' = (R % 2^(D+K)) / 2^D`, `D ≤ s`). -/
private theorem subMod_pair_shift {D K q op s f g : ℕ} (hDK : D + K ≤ 128) (hD : D ≤ s)
    (hop : op = ((q + term s f) % 2 ^ (D + K)) / 2 ^ D) (hdq : 2 ^ D ∣ q) :
    subMod (2 ^ K) (2 ^ K - 1) op (Nat.shiftLeft ((v ^ s % 2 ^ (D + K)) / 2 ^ D) g) =
    ((q + Split.pair s f g) % 2 ^ (D + K)) / 2 ^ D := by
  have hdv : 2 ^ D ∣ v ^ s := two_pow_dvd_v_pow hD
  have hdt : 2 ^ D ∣ term s f := dvd_mul_of_dvd_right hdv _
  have hdm : 2 ^ D ∣ 2 ^ (D + K) := by rw [pow_add]; exact dvd_mul_right _ _
  have hd1 : 2 ^ D ∣ (q + term s f) % 2 ^ (D + K) := (Nat.dvd_mod_iff hdm).mpr (dvd_add hdq hdt)
  have hd2 : 2 ^ D ∣ v ^ s % 2 ^ (D + K) := (Nat.dvd_mod_iff hdm).mpr hdv
  have hpos : 0 < 2 ^ D := Nat.two_pow_pos D
  have h1 := subMod_pair (P := D + K) hDK (q := q) (op := (q + term s f) % 2 ^ (D + K))
    (s := s) (f := f) (g := g) rfl
  rw [← h1]
  unfold subMod
  rw [nat_land_mod, nat_land_mod, nat_land_mod, nat_land_mod,
      nat_add, nat_add, nat_sub, nat_sub, nat_shl, nat_shl, hop]
  rcases hd1 with ⟨b, hb⟩
  rcases hd2 with ⟨a, ha⟩
  rw [hb, ha, Nat.mul_div_cancel_left _ hpos, Nat.mul_div_cancel_left _ hpos]
  rw [pow_add]
  have he1 : 2 ^ D * a * 2 ^ g = 2 ^ D * (a * 2 ^ g) := by ring
  rw [he1, Nat.mul_mod_mul_left]
  have he2 : 2 ^ D * 2 ^ K - 2 ^ D * ((a * 2 ^ g) % 2 ^ K) =
      2 ^ D * (2 ^ K - (a * 2 ^ g) % 2 ^ K) := by rw [Nat.mul_sub]
  rw [he2, ← Nat.mul_add, Nat.mul_mod_mul_left, Nat.mul_div_cancel_left _ hpos]

-- ===== 3. Universal circular-interval bucket-cover lemma =====

private theorem bucket_cover {R' qhi W S K : ℕ}
    (hR : R' < 2 ^ (S + K)) (hq : qhi < 2 ^ (S + K))
    (hd : (qhi + R') % 2 ^ (S + K) < W) (hW : 0 < W) :
    let lo := (2 ^ (S + K) - qhi) % 2 ^ (S + K)
    ∃ j < ((lo % 2 ^ S + W - 1) / 2 ^ S) + 1,
      R' / 2 ^ S = (lo / 2 ^ S + j) % 2 ^ K := by
  intro lo
  set M := 2 ^ (S + K)
  set d := (qhi + R') % M
  have hM : M = 2 ^ S * 2 ^ K := pow_add 2 S K
  have hposS : 0 < 2 ^ S := Nat.two_pow_pos S
  have hR_eq : R' = (lo + d) % M := by
    have hlo : (qhi + lo) % M = 0 := by
      change (qhi + (M - qhi) % M) % M = 0
      cases Nat.eq_zero_or_pos qhi with
      | inl hz => simp [hz]
      | inr hp =>
        have hlt : M - qhi < M := by omega
        rw [Nat.mod_eq_of_lt hlt, show qhi + (M - qhi) = M by omega, Nat.mod_self]
    have heq : (lo + d) % M = R' % M := by
      rw [Nat.add_mod lo d, show d % M = (qhi + R') % M by simp [d],
          ← Nat.add_mod, ← Nat.add_assoc, Nat.add_comm lo qhi,
          Nat.add_mod (qhi + lo), hlo, Nat.zero_add, Nat.mod_mod]
    rw [heq, Nat.mod_eq_of_lt hR]
  have hdecomp : lo + d = 2 ^ S * (lo / 2 ^ S) + (lo % 2 ^ S + d) := by
    have := Nat.div_add_mod lo (2 ^ S); omega
  set j := (lo % 2 ^ S + d) / 2 ^ S
  have hj_lt : j < ((lo % 2 ^ S + W - 1) / 2 ^ S) + 1 := by
    have : lo % 2 ^ S + d ≤ lo % 2 ^ S + W - 1 := by omega
    have hle := Nat.div_le_div_right (c := 2 ^ S) this
    omega
  refine ⟨j, hj_lt, ?_⟩
  rw [hR_eq, hM, Nat.mod_mul_right_div_self, hdecomp, Nat.mul_add_div hposS]

private theorem bucket_cover_two {R' qhi W S K : ℕ}
    (hR : R' < 2 ^ (S + K)) (hq : qhi < 2 ^ (S + K))
    (hd : (qhi + R') % 2 ^ (S + K) < W) (hW0 : 0 < W) (hWS : W ≤ 2 ^ S) :
    let lo := (2 ^ (S + K) - qhi) % 2 ^ (S + K)
    R' / 2 ^ S = lo / 2 ^ S ∨ R' / 2 ^ S = ((lo + (W - 1)) % 2 ^ (S + K)) / 2 ^ S := by
  intro lo
  have ⟨j, hj_lt, hj_eq⟩ := bucket_cover hR hq hd hW0
  change j < ((lo % 2 ^ S + W - 1) / 2 ^ S) + 1 at hj_lt
  change R' / 2 ^ S = (lo / 2 ^ S + j) % 2 ^ K at hj_eq
  have hrem : lo % 2 ^ S < 2 ^ S := Nat.mod_lt lo (Nat.two_pow_pos S)
  have hj_le1 : j ≤ 1 := by
    have hdiv1 : (lo % 2 ^ S + W - 1) / 2 ^ S ≤ 1 := by
      have : lo % 2 ^ S + W - 1 < 2 * 2 ^ S := by omega
      exact Nat.lt_succ_iff.mp ((Nat.div_lt_iff_lt_mul (Nat.two_pow_pos S)).mpr (by omega))
    omega
  rcases Nat.eq_zero_or_pos j with rfl | hj1
  · left
    rw [hj_eq, Nat.add_zero]
    have hlo_lt : lo < 2 ^ (S + K) := Nat.mod_lt _ (Nat.two_pow_pos _)
    have hdiv_lt : lo / 2 ^ S < 2 ^ K :=
      (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos S)).mpr (by rw [← pow_add, Nat.add_comm]; exact hlo_lt)
    exact Nat.mod_eq_of_lt hdiv_lt
  · right
    have hj_one : j = 1 := by omega
    subst hj_one
    have hge : 2 ^ S ≤ lo % 2 ^ S + W - 1 := by
      by_contra hlt
      push Not at hlt
      have h0 : (lo % 2 ^ S + W - 1) / 2 ^ S = 0 := Nat.div_eq_of_lt hlt
      omega
    have hlt2 : lo % 2 ^ S + (W - 1) < 2 * 2 ^ S := by omega
    have hq1 : (lo % 2 ^ S + (W - 1)) / 2 ^ S = 1 := by
      have h1 : 1 * 2 ^ S ≤ lo % 2 ^ S + (W - 1) := by omega
      have hle := Nat.div_le_div_right (c := 2 ^ S) h1
      have hlt' := (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos S)).mpr hlt2
      rw [Nat.mul_div_cancel _ (Nat.two_pow_pos S)] at hle
      omega
    have hdec : lo + (W - 1) = 2 ^ S * (lo / 2 ^ S) + (lo % 2 ^ S + (W - 1)) := by
      have := Nat.div_add_mod lo (2 ^ S); omega
    have hrhs : ((lo + (W - 1)) % 2 ^ (S + K)) / 2 ^ S = ((lo + (W - 1)) / 2 ^ S) % 2 ^ K := by
      rw [pow_add, Nat.mod_mul_right_div_self]
    rw [hj_eq, hrhs, hdec, Nat.mul_add_div (Nat.two_pow_pos S), hq1]

-- ===== 4. Soundness of `checkValid7` and `checkValid9` =====

private theorem bsearchSeven_sound {z x fuel lo hi : ℕ}
    (h : bsearchSeven z x fuel lo hi = true) :
    ∃ i, lo ≤ i ∧ i < hi ∧ getSeven z i = x := by
  induction fuel generalizing lo hi with
  | zero => simp [bsearchSeven] at h
  | succ fuel ih =>
    unfold bsearchSeven at h
    by_cases hle : Nat.ble hi lo = true
    · rw [hle] at h; simp at h
    · have hlt : lo < hi := gt_of_ble_false (Bool.eq_false_iff.mpr hle)
      simp only [hle, Bool.false_eq_true, ↓reduceIte, valB_eq, nat_add] at h
      set mid := Nat.shiftRight (lo + hi) 1
      have hmid_eq : mid = (lo + hi) / 2 := by unfold mid; rw [nat_shr]; rfl
      have hmid_lo : lo ≤ mid := by omega
      have hmid_hi : mid < hi := by omega
      by_cases heq : Nat.beq x (getSeven z mid) = true
      · exact ⟨mid, hmid_lo, hmid_hi, (Nat.eq_of_beq_eq_true heq).symm⟩
      · simp only [heq, Bool.false_eq_true, ↓reduceIte] at h
        by_cases hblt : Nat.blt x (getSeven z mid) = true
        · simp only [hblt, ↓reduceIte] at h
          obtain ⟨i, hi1, hi2, hi3⟩ := ih h
          exact ⟨i, hi1, by omega, hi3⟩
        · simp only [hblt, Bool.false_eq_true, ↓reduceIte] at h
          obtain ⟨i, hi1, hi2, hi3⟩ := ih h
          exact ⟨i, by omega, hi2, hi3⟩

/-- Helper list unpacker for `sevenSorted` (checked against `NineRise.sevenStarts` once via `decide +kernel`). -/
def unpackSeven (z : ℕ) : ℕ → ℕ → List ℕ
  | 0, _ => []
  | n + 1, i => getSeven z i :: unpackSeven z n (i + 1)

theorem getSeven_mem_unpack {z n i j : ℕ} (h : j < n) :
    getSeven z (i + j) ∈ unpackSeven z n i := by
  induction n generalizing i j with
  | zero => omega
  | succ n ih =>
    unfold unpackSeven
    cases j with
    | zero => simp
    | succ j =>
      right
      rw [show i + (j + 1) = (i + 1) + j by omega]
      exact ih (by omega)

theorem checkValid7_sound {z x : ℕ}
    (hlist : unpackSeven z 3185 0 = NineRise.sevenStarts)
    (hok : checkValid7 z x = true) : NineRise.valid7 x := by
  intro h59
  rw [Five202.count_eq_steps] at h59
  unfold checkValid7 at hok
  simp only [Bool.or_eq_true] at hok
  rcases hok with hrep | hbs
  · have hle : steps 7 x ≤ 59 := replay_sound hrep
    omega
  · obtain ⟨i, _, hi, heq⟩ := bsearchSeven_sound hbs
    rw [← heq, ← hlist]
    simpa using getSeven_mem_unpack (z := z) (n := 3185) (i := 0) hi

private theorem inXs_sound {x : ℕ} (h : inXs x = true) : x ∈ NineRise.xs := by
  unfold inXs at h
  simp only [Bool.or_eq_true, Nat.beq_eq, or_assoc] at h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    decide

private theorem steps_next_eq {x : ℕ} (hx : x % 2 = 1) (k : ℕ) :
    start x (k + 1) = next (start x k) :=
  (RunBridge.agree hx k).2.symm

private theorem steps_split {x : ℕ} (a b : ℕ) :
    steps (a + b) x = steps a x + steps b (next^[a] x) := by
  induction a generalizing x with
  | zero => simp [steps]
  | succ a ih =>
    rw [Nat.succ_add, steps, steps, Function.iterate_succ_apply, ih, Nat.add_assoc]

private theorem next_iter_eq_start {x : ℕ} (hx : x % 2 = 1) (k : ℕ) :
    next^[k] x = start x k := by
  induction k with
  | zero => exact (start_zero x).symm
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih, steps_next_eq hx k]

private theorem replay9Mid_sound {x0 rem s k : ℕ}
    (hx0 : x0 % 2 = 1) (hk : k + rem = 7) (hk1 : 1 ≤ k)
    (hs : s = steps k x0)
    (hok : replay9Mid x0 rem s (start x0 k) = true)
    (hw : Window x0) (h7 : steps 7 x0 ≤ 59) (h9 : 68 < steps 9 x0) :
    x0 ∈ NineRise.xs := by
  induction rem generalizing k s with
  | zero =>
    have hk7 : k = 7 := by omega
    subst hk7
    unfold replay9Mid at hok
    have h1 := splitChecked_sound hok
    simp only [valB_eq] at h1
    have h2 := splitChecked_sound h1
    have h2' : (Nat.blt (next (start x0 7)) two46 ||
      (!Nat.ble 69 (s + rise (start x0 7)) &&
        !(Nat.beq (Nat.land (next (start x0 7) + 1)
          (Nat.sub (Nat.shiftLeft 1 (Nat.sub 69 (s + rise (start x0 7)))) 1)) 0)) ||
      inXs x0) = true := h2
    rw [← steps_next_eq hx0 7] at h2'
    have hge8 : 2 ^ 46 ≤ start x0 8 := hw.2 8 (by decide) (by decide)
    rw [two46_eq, blt_false hge8, Bool.false_or] at h2'
    have hs8 : s + rise (start x0 7) = steps 8 x0 := by
      rw [hs, show (8 : ℕ) = 7 + 1 from rfl, steps_split 7 1, next_iter_eq_start hx0 7]
      simp [steps]
    have hs9 : steps 8 x0 + rise (start x0 8) = steps 9 x0 := by
      rw [show (9 : ℕ) = 8 + 1 from rfl, steps_split 8 1, next_iter_eq_start hx0 8]
      simp [steps]
    rw [hs8] at h2'
    simp only [Bool.or_eq_true] at h2'
    rcases h2' with hmid | hxs
    · exfalso
      simp only [Bool.and_eq_true, Bool.not_eq_true'] at hmid
      have hlt69 : steps 8 x0 < 69 := gt_of_ble_false hmid.1
      have hr9 : 69 - steps 8 x0 ≤ rise (start x0 8) := by omega
      have hdvd : 2 ^ (69 - steps 8 x0) ∣ start x0 8 + 1 :=
        dvd_trans (Nat.pow_dvd_pow 2 hr9) (two_dvd (start x0 8 + 1))
      have hmod0 : Nat.land (start x0 8 + 1)
          (Nat.sub (Nat.shiftLeft 1 (Nat.sub 69 (steps 8 x0))) 1) = 0 := by
        rw [nat_land_shl_sub1, nat_sub]
        exact Nat.mod_eq_zero_of_dvd hdvd
      rw [hmod0] at hmid
      simp at hmid
    · exact inXs_sound hxs
  | succ rem ih =>
    unfold replay9Mid at hok
    have h1 := splitChecked_sound hok
    simp only [valB_eq, nat_add, Bool.or_eq_true] at h1
    have hs' : s + rise (start x0 k) = steps (k + 1) x0 := by
      rw [hs, steps_split k 1, next_iter_eq_start hx0 k]
      simp [steps]
    have hle59 : steps (k + 1) x0 ≤ 59 := by
      have h7eq : steps 7 x0 = steps (k + 1) x0 + steps (7 - (k + 1)) (next^[k + 1] x0) := by
        rw [← steps_split, show k + 1 + (7 - (k + 1)) = 7 by omega]
      omega
    rcases h1 with hbig | hnext
    · have hlt59 : 59 < s + rise (start x0 k) := lt_of_blt hbig
      rw [hs'] at hlt59; omega
    · have h2 := splitChecked_sound hnext
      have h2' : (Nat.blt (next (start x0 k)) two46 ||
        replay9Mid x0 rem (s + rise (start x0 k)) (next (start x0 k))) = true := h2
      rw [← steps_next_eq hx0 k, two46_eq] at h2'
      have hge : 2 ^ 46 ≤ start x0 (k + 1) := hw.2 (k + 1) (by omega) (by omega)
      rw [blt_false hge, Bool.false_or] at h2'
      exact ih (k := k + 1) (by omega) (by omega) hs' h2'

theorem checkValid9_sound {x : ℕ} (hx : x % 2 = 1) (hok : checkValid9 x = true) :
    NineRise.valid9 x := by
  intro hlo hw h7 h9
  rw [Five202.count_eq_steps] at h7 h9
  unfold checkValid9 at hok
  rw [blt_false hlo, Bool.false_or] at hok
  have h1 := splitChecked_sound hok
  simp only [Bool.or_eq_true] at h1
  have ha1 : padicValNat 2 (x + 1) = steps 1 x := by simp [steps, rise]
  have hle1 : steps 1 x ≤ 59 := by
    have h7eq : steps 7 x = steps 1 x + steps 6 (next^[1] x) := by
      rw [← steps_split]
    omega
  rcases h1 with hbig | hnext
  · have := lt_of_blt hbig; rw [ha1] at this; omega
  · have h2 := splitChecked_sound hnext
    have h2' : (Nat.blt (next x) two43 || replay9Mid x 6 (rise x) (next x)) = true := h2
    have hnx : next x = start x 1 := by
      have := (steps_next_eq hx 0).symm
      rwa [start_zero] at this
    rw [hnx, two43_eq, blt_false hw.1, Bool.false_or] at h2'
    exact replay9Mid_sound hx rfl le_rfl (by simp [steps]) h2' hw h7 h9

-- ===== 5. `guard9` ↔ `gmax9` equivalence =====

private theorem gmax9_of_guard {i s' g off : ℕ} (hg : 0 < g)
    (hok : offset guard9 off (i + 1) s' g) : g ≤ gmax9 i s' off := by
  unfold offset guard9 at hok
  unfold gmax9
  simp only [nat_mul, nat_sub, nat_div]
  have h1 := hok.1
  by_cases hi : i = 0
  · subst hi
    simp only [Nat.beq, Nat.zero_add, ↓reduceIte] at h1 ⊢
    rw [blt_false (by omega : 0 ≤ 179 * s')]
    simp only [Bool.false_eq_true, ↓reduceIte, Nat.sub_zero]
    have hdiv : off + g ≤ 179 * s' / 305 := (Nat.le_div_iff_mul_le (by decide)).mpr (by omega)
    omega
  · have hbeq : Nat.beq i 0 = false := by cases i with | zero => contradiction | succ _ => rfl
    have hne : i + 1 ≠ 1 := by omega
    simp only [hne, ↓reduceIte] at h1
    simp only [hbeq, Bool.false_eq_true, ↓reduceIte]
    rw [blt_false (by omega : 918 ≤ 179 * s')]
    simp only [Bool.false_eq_true, ↓reduceIte]
    have hdiv : off + g ≤ (179 * s' - 918) / 305 :=
      (Nat.le_div_iff_mul_le (by decide)).mpr (by omega)
    omega

-- ===== 6. PART A: Soundness of `NineRise.test7` =====

theorem test7_direct_sound {z : ℕ}
    (hlist : unpackSeven z 3185 0 = NineRise.sevenStarts)
    (hHeads : direct7Heads z = true)
    (hDone : PureDone (direct7Idx z) 0 2116) :
    ∀ q, Split.Part 46 (fun _ _ _ => True) 0 5 0 0 q → NineRise.valid7 (recover 46 q) := by
  unfold direct7Heads at hHeads
  simp only [Bool.and_eq_true] at hHeads
  intro q H
  cases H with
  | stop =>
    have h0 := hHeads.1
    rw [two46_eq, mask46_eq, recoverB_eq (B := 46) (q := 0) (by decide)] at h0
    exact checkValid7_sound hlist h0
  | @opening _ _ _ _ a1 ha1 hlt1 _ =>
    have h1 := everyRange_at hHeads.2 (x := a1) (by omega) (by omega)
    rw [vpow46_eq, two46_eq, mask46_eq,
        recoverB_eq (B := 46) (q := term a1 0) (by simp [term])] at h1
    simpa [Nat.zero_add] using checkValid7_sound hlist h1
  | @both _ _ _ _ a1 l1 R1 ha1 hl1 hlt1 _ H1 =>
    simp only [Nat.zero_add] at hlt1 H1 ⊢
    have hidx : a1 * 46 + l1 < 2116 := by omega
    have hcell := hDone (a1 * 46 + l1) (Nat.zero_le _) hidx
    unfold direct7Idx at hcell
    simp only [valB_eq, nat_add, nat_div, nat_mod] at hcell
    have hdiv : (a1 * 46 + l1) / 46 = a1 := by omega
    have hmod : (a1 * 46 + l1) % 46 = l1 := by omega
    rw [hdiv, hmod] at hcell
    rw [beq_zero_false (by omega : 0 < a1), beq_zero_false (by omega : 0 < l1),
        ble_false (by omega : a1 + l1 < 46)] at hcell
    simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
    set q1 := subMod two46 mask46 (vpow46 a1) (Nat.shiftLeft (vpow46 a1) l1)
    have hq1 : q1 = Split.pair a1 0 l1 % 2 ^ 46 := by
      unfold q1
      rw [two46_eq, mask46_eq, vpow46_eq]
      simpa only [Nat.zero_add] using
        subMod_pair (P := 46) (q := 0) (op := v ^ a1 % 2 ^ 46) (s := a1) (f := 0) (g := l1)
          (by decide) (by simp [term])
    unfold direct7From1 at hcell
    simp only [Bool.and_eq_true, nat_add, nat_sub] at hcell
    cases H1 with
    | stop =>
      have h0 := hcell.1
      rw [two46_eq, mask46_eq, recoverB_eq hq1] at h0
      simpa using checkValid7_sound hlist h0
    | @opening _ _ _ _ a2 ha2 hlt2 _ =>
      have hs2 := everyRange_at hcell.2 (x := a1 + a2) (by omega) (by omega)
      simp only [valB_eq, Bool.and_eq_true] at hs2
      have hop2 : Nat.land (q1 + Nat.shiftLeft (vpow46 (a1 + a2)) l1) mask46 =
          (Split.pair a1 0 l1 + term (a1 + a2) l1) % 2 ^ 46 := by
        rw [mask46_eq, vpow46_eq]; exact addMod_term hq1
      have h0 := hs2.1
      rw [hop2, two46_eq, mask46_eq, recoverB_eq rfl] at h0
      exact checkValid7_sound hlist h0
    | @both _ _ _ _ a2 l2 R2 ha2 hl2 hlt2 _ H2 =>
      have hs2 := everyRange_at hcell.2 (x := a1 + a2) (by omega) (by omega)
      simp only [valB_eq, Bool.and_eq_true] at hs2
      have hop2 : Nat.land (q1 + Nat.shiftLeft (vpow46 (a1 + a2)) l1) mask46 =
          (Split.pair a1 0 l1 + term (a1 + a2) l1) % 2 ^ 46 := by
        rw [mask46_eq, vpow46_eq]; exact addMod_term hq1
      have hf2 := everyRange_at hs2.2 (x := l1 + l2) (by omega) (by omega)
      simp only [Bool.and_eq_true] at hf2
      set q2 := subMod two46 mask46
        (Nat.land (q1 + Nat.shiftLeft (vpow46 (a1 + a2)) l1) mask46)
        (Nat.shiftLeft (vpow46 (a1 + a2)) (l1 + l2))
      have hq2 : q2 = (Split.pair a1 0 l1 + Split.pair (a1 + a2) l1 (l1 + l2)) % 2 ^ 46 := by
        unfold q2
        rw [hop2, two46_eq, mask46_eq, vpow46_eq]
        exact subMod_pair (P := 46) (by decide) rfl
      cases H2 with
      | stop =>
        have h0 := hf2.1
        rw [two46_eq, mask46_eq, recoverB_eq hq2] at h0
        simpa [Nat.add_assoc] using checkValid7_sound hlist h0
      | @opening _ _ _ _ a3 ha3 hlt3 _ =>
        have hs3 := everyRange_at hf2.2 (x := a1 + a2 + a3) (by omega) (by omega)
        have hop3 : Nat.land (q2 + Nat.shiftLeft (vpow46 (a1 + a2 + a3)) (l1 + l2)) mask46 =
            (Split.pair a1 0 l1 + Split.pair (a1 + a2) l1 (l1 + l2) +
              term (a1 + a2 + a3) (l1 + l2)) % 2 ^ 46 := by
          rw [mask46_eq, vpow46_eq]; exact addMod_term hq2
        rw [hop3, two46_eq, mask46_eq, recoverB_eq rfl, Nat.add_assoc] at hs3
        exact checkValid7_sound hlist hs3

private theorem full7_done_sound {leaf : ℕ → ℕ → Bool}
    (hDone : PureDone (full7Idx leaf) 0 97336)
    {S F L : ℕ} (H : Full 46 (fun _ _ _ => True) 0 3 0 0 S F L) :
    leaf F (L % 2 ^ 105) = true := by
  cases H with
  | @more _ _ _ _ a1 l1 _ _ L1 ha1 hl1 hlt1 _ H1 =>
    cases H1 with
    | @more _ _ _ _ a2 l2 _ _ L2 ha2 hl2 hlt2 _ H2 =>
      cases H2 with
      | @more _ _ _ _ a3 l3 _ _ L3 ha3 hl3 hlt3 _ H3 =>
        cases H3 with
        | done =>
          simp only [Nat.zero_add, Nat.add_zero] at hlt1 hlt2 hlt3 ⊢
          set s1 := a1; set f1 := l1; set s2 := a1 + a2; set f2 := l1 + l2
          set s3 := s2 + a3; set f3 := f2 + l3
          have hidx : s1 * 2116 + f1 * 46 + s2 < 97336 := by omega
          have hcell := hDone (s1 * 2116 + f1 * 46 + s2) (Nat.zero_le _) hidx
          unfold full7Idx at hcell
          simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
          have hd1 : (s1 * 2116 + f1 * 46 + s2) / 2116 = s1 := by omega
          have hm1 : (s1 * 2116 + f1 * 46 + s2) % 2116 = f1 * 46 + s2 := by omega
          have hd2 : (f1 * 46 + s2) / 46 = f1 := by omega
          have hm2 : (f1 * 46 + s2) % 46 = s2 := by omega
          rw [hd1, hm1, hd2, hm2] at hcell
          rw [beq_zero_false (by omega : 0 < s1), beq_zero_false (by omega : 0 < f1),
              ble_false (by omega : s1 < s2), ble_false (by omega : s2 + f1 < 46)] at hcell
          simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
          have hq1 : subMod two105 mask105 (vpow105 s1) (Nat.shiftLeft (vpow105 s1) f1) =
              Split.pair s1 0 f1 % 2 ^ 105 := by
            rw [two105_eq, mask105_eq, vpow105_eq]
            simpa only [Nat.zero_add] using
              subMod_pair (P := 105) (q := 0) (op := v ^ s1 % 2 ^ 105) (s := s1) (f := 0) (g := f1)
                (by decide) (by simp [term])
          have hop2 : Nat.land (subMod two105 mask105 (vpow105 s1) (Nat.shiftLeft (vpow105 s1) f1) +
              Nat.shiftLeft (vpow105 s2) f1) mask105 =
              (Split.pair s1 0 f1 + term s2 f1) % 2 ^ 105 := by
            rw [hq1, mask105_eq, vpow105_eq]; exact addMod_term rfl
          have hf2 := everyRange_at hcell (x := f2) (by omega) (by omega)
          have hq2 : subMod two105 mask105
              (Nat.land (subMod two105 mask105 (vpow105 s1) (Nat.shiftLeft (vpow105 s1) f1) +
                Nat.shiftLeft (vpow105 s2) f1) mask105)
              (Nat.shiftLeft (vpow105 s2) f2) =
              (Split.pair s1 0 f1 + Split.pair s2 f1 f2) % 2 ^ 105 := by
            rw [hop2, two105_eq, mask105_eq, vpow105_eq]
            exact subMod_pair (P := 105) (by decide) rfl
          unfold full7From2 at hf2
          simp only [nat_add, nat_sub] at hf2
          have hs3 := everyRange_at hf2 (x := s3) (by omega) (by omega)
          simp only [valB_eq] at hs3
          have hf3 := everyRange_at hs3 (x := f3) (by omega) (by omega)
          have hop3 : Nat.land (subMod two105 mask105
              (Nat.land (subMod two105 mask105 (vpow105 s1) (Nat.shiftLeft (vpow105 s1) f1) +
                Nat.shiftLeft (vpow105 s2) f1) mask105)
              (Nat.shiftLeft (vpow105 s2) f2) + Nat.shiftLeft (vpow105 s3) f2) mask105 =
              (Split.pair s1 0 f1 + Split.pair s2 f1 f2 + term s3 f2) % 2 ^ 105 := by
            rw [hq2, mask105_eq, vpow105_eq]; exact addMod_term rfl
          have hq3 : subMod two105 mask105
              (Nat.land (subMod two105 mask105
                (Nat.land (subMod two105 mask105 (vpow105 s1) (Nat.shiftLeft (vpow105 s1) f1) +
                  Nat.shiftLeft (vpow105 s2) f1) mask105)
                (Nat.shiftLeft (vpow105 s2) f2) + Nat.shiftLeft (vpow105 s3) f2) mask105)
              (Nat.shiftLeft (vpow105 s3) f3) =
              (Split.pair s1 0 f1 + (Split.pair s2 f1 f2 + Split.pair s3 f2 f3)) % 2 ^ 105 := by
            rw [hop3, two105_eq, mask105_eq, vpow105_eq, ← Nat.add_assoc]
            exact subMod_pair (P := 105) (by decide) rfl
          rwa [hq3] at hf3

private theorem enumRight7_sound {chk : ℕ → Bool} {rem i s f q q' R : ℕ}
    (hge : 4 ≤ s) (hdq : 2 ^ 4 ∣ q) (hq : q' = (q % 2 ^ 63) / 2 ^ 4)
    (hok : enumRight7 chk rem s f q' = true)
    (H : Split.Part 63 (offset (fun _ _ _ => True) 3) i (2 * rem) s f R) :
    chk (((q + R) % 2 ^ 63) / 2 ^ 4) = true := by
  induction rem generalizing i s f q q' R with
  | zero =>
    cases H with
    | stop =>
      unfold enumRight7 at hok
      simpa [hq] using hok
  | succ rem ih =>
    unfold enumRight7 at hok
    simp only [Bool.and_eq_true, nat_add, nat_sub] at hok
    cases H with
    | stop => simpa [hq] using hok.1
    | @opening _ _ _ _ a ha hlt _ =>
      have hs := everyRange_at hok.2 (x := s + a) (by omega) (by omega)
      simp only [valB_eq, Bool.and_eq_true] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow7R (s + a)) f) mask59 =
          ((q + term (s + a) f) % 2 ^ 63) / 2 ^ 4 := by
        rw [mask59_eq, vpow7R_eq]
        exact addMod_term_shift (D := 4) (K := 59) (by omega) hq hdq
      have h0 := hs.1
      rwa [hop] at h0
    | @both _ _ _ _ a l R' ha hl hlt _ H' =>
      have hs := everyRange_at hok.2 (x := s + a) (by omega) (by omega)
      simp only [valB_eq, Bool.and_eq_true] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow7R (s + a)) f) mask59 =
          ((q + term (s + a) f) % 2 ^ 63) / 2 ^ 4 := by
        rw [mask59_eq, vpow7R_eq]
        exact addMod_term_shift (D := 4) (K := 59) (by omega) hq hdq
      have hg := everyRange_at hs.2 (x := f + l) (by omega) (by omega)
      set qp := subMod two59 mask59
        (Nat.land (q' + Nat.shiftLeft (vpow7R (s + a)) f) mask59)
        (Nat.shiftLeft (vpow7R (s + a)) (f + l))
      have hqp : qp = ((q + Split.pair (s + a) f (f + l)) % 2 ^ 63) / 2 ^ 4 := by
        unfold qp
        rw [hop, two59_eq, mask59_eq, vpow7R_eq]
        exact subMod_pair_shift (D := 4) (K := 59) (by decide) (by omega) rfl hdq
      have hdp : 2 ^ 4 ∣ q + Split.pair (s + a) f (f + l) := by
        apply dvd_add hdq
        unfold Split.pair Split.term
        have hdv : 2 ^ 4 ∣ v ^ (s + a) := two_pow_dvd_v_pow (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := ih (by omega) hdp hqp hg H'
      rwa [Nat.add_assoc] at hres

private theorem test7_right_sound {presL7 presR7 : ℕ} {tr7 : SplitTable}
    (hHeads : right7Heads presL7 presR7 tr7 = true)
    (hDone : PureDone (right7Idx presL7 presR7 tr7) 0 250047)
    {R : ℕ} (H : Split.Part 63 (offset (fun _ _ _ => True) 3) 3 6 3 0 R) :
    checkRight7 presL7 presR7 tr7 ((R % 2 ^ 63) / 2 ^ 4) = true := by
  unfold right7Heads at hHeads
  simp only [Bool.and_eq_true, nat_sub] at hHeads
  cases H with
  | stop => simpa using hHeads.1
  | @opening _ _ _ _ a4 ha4 hlt4 _ =>
    have hs4 := everyRange_at hHeads.2 (x := 3 + a4) (by omega) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hs4
    rw [vpow7R_eq] at hs4
    simpa [term] using hs4.1
  | @both _ _ _ _ a4 l4 R4 ha4 hl4 hlt4 _ H4 =>
    set s4 := 3 + a4; set f4 := l4
    simp only [Nat.zero_add] at hlt4 H4 ⊢
    have hs4 := everyRange_at hHeads.2 (x := s4) (by omega) (by omega)
    simp only [valB_eq, Bool.and_eq_true] at hs4
    have hq4 : subMod two59 mask59 (vpow7R s4) (Nat.shiftLeft (vpow7R s4) f4) =
        (Split.pair s4 0 f4 % 2 ^ 63) / 2 ^ 4 := by
      rw [two59_eq, mask59_eq, vpow7R_eq]
      simpa only [Nat.zero_add] using
        subMod_pair_shift (D := 4) (K := 59) (q := 0) (op := (v ^ s4 % 2 ^ 63) / 2 ^ 4)
          (s := s4) (f := 0) (g := f4) (by decide) (by omega) (by simp [term]) (dvd_zero _)
    have hdp4 : 2 ^ 4 ∣ Split.pair s4 0 f4 := by
      unfold Split.pair Split.term
      have hdv : 2 ^ 4 ∣ v ^ s4 := two_pow_dvd_v_pow (by omega)
      exact dvd_add (dvd_mul_of_dvd_right hdv _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
    cases H4 with
    | stop =>
      have hf4 := everyRange_at hs4.2 (x := f4) (by omega) (by omega)
      rw [hq4] at hf4
      simpa using hf4
    | @opening _ _ _ _ a5 ha5 hlt5 _ =>
      set s5 := s4 + a5
      have hidx : s4 * 3969 + f4 * 63 + s5 < 250047 := by omega
      have hcell := hDone (s4 * 3969 + f4 * 63 + s5) (Nat.zero_le _) hidx
      unfold right7Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : (s4 * 3969 + f4 * 63 + s5) / 3969 = s4 := by omega
      have hm1 : (s4 * 3969 + f4 * 63 + s5) % 3969 = f4 * 63 + s5 := by omega
      have hd2 : (f4 * 63 + s5) / 63 = f4 := by omega
      have hm2 : (f4 * 63 + s5) % 63 = s5 := by omega
      rw [hd1, hm1, hd2, hm2] at hcell
      rw [blt_false (by omega : 4 ≤ s4), beq_zero_false (by omega : 0 < f4),
          ble_false (by omega : s4 < s5), ble_false (by omega : s5 + f4 < 63)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have hop5 : Nat.land (subMod two59 mask59 (vpow7R s4) (Nat.shiftLeft (vpow7R s4) f4) +
          Nat.shiftLeft (vpow7R s5) f4) mask59 =
          ((Split.pair s4 0 f4 + term s5 f4) % 2 ^ 63) / 2 ^ 4 := by
        rw [hq4, mask59_eq, vpow7R_eq]
        exact addMod_term_shift (D := 4) (K := 59) (by omega) rfl hdp4
      have h0 := hcell.1
      rwa [hop5] at h0
    | @both _ _ _ _ a5 l5 R5 ha5 hl5 hlt5 _ H5 =>
      set s5 := s4 + a5; set f5 := f4 + l5
      have hidx : s4 * 3969 + f4 * 63 + s5 < 250047 := by omega
      have hcell := hDone (s4 * 3969 + f4 * 63 + s5) (Nat.zero_le _) hidx
      unfold right7Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : (s4 * 3969 + f4 * 63 + s5) / 3969 = s4 := by omega
      have hm1 : (s4 * 3969 + f4 * 63 + s5) % 3969 = f4 * 63 + s5 := by omega
      have hd2 : (f4 * 63 + s5) / 63 = f4 := by omega
      have hm2 : (f4 * 63 + s5) % 63 = s5 := by omega
      rw [hd1, hm1, hd2, hm2] at hcell
      rw [blt_false (by omega : 4 ≤ s4), beq_zero_false (by omega : 0 < f4),
          ble_false (by omega : s4 < s5), ble_false (by omega : s5 + f4 < 63)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have hop5 : Nat.land (subMod two59 mask59 (vpow7R s4) (Nat.shiftLeft (vpow7R s4) f4) +
          Nat.shiftLeft (vpow7R s5) f4) mask59 =
          ((Split.pair s4 0 f4 + term s5 f4) % 2 ^ 63) / 2 ^ 4 := by
        rw [hq4, mask59_eq, vpow7R_eq]
        exact addMod_term_shift (D := 4) (K := 59) (by omega) rfl hdp4
      have hf5 := everyRange_at hcell.2 (x := f5) (by omega) (by omega)
      have hq5 : subMod two59 mask59
          (Nat.land (subMod two59 mask59 (vpow7R s4) (Nat.shiftLeft (vpow7R s4) f4) +
            Nat.shiftLeft (vpow7R s5) f4) mask59)
          (Nat.shiftLeft (vpow7R s5) f5) =
          ((Split.pair s4 0 f4 + Split.pair s5 f4 f5) % 2 ^ 63) / 2 ^ 4 := by
        rw [hop5, two59_eq, mask59_eq, vpow7R_eq]
        exact subMod_pair_shift (D := 4) (K := 59) (by decide) (by omega) rfl hdp4
      have hdp5 : 2 ^ 4 ∣ Split.pair s4 0 f4 + Split.pair s5 f4 f5 := by
        apply dvd_add hdp4
        unfold Split.pair Split.term
        have hdv : 2 ^ 4 ∣ v ^ s5 := two_pow_dvd_v_pow (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := enumRight7_sound (by omega) hdp5 hq5 hf5 H5
      rwa [Nat.add_assoc] at hres

theorem test7_sound {z presL7 presR7 : ℕ} {tr7 : SplitTable}
    (hlist : unpackSeven z 3185 0 = NineRise.sevenStarts)
    (hDHeads : direct7Heads z = true)
    (hDDone  : PureDone (direct7Idx z) 0 2116)
    (hS1     : PureDone (full7Idx (markPresL7 presL7)) 0 97336)
    (hRHeads : right7Heads presL7 presR7 tr7 = true)
    (hS2     : PureDone (right7Idx presL7 presR7 tr7) 0 250047)
    (hS3     : PureDone (full7Idx (join7Leaf z presR7 tr7)) 0 97336) :
    NineRise.test7 := by
  refine ⟨test7_direct_sound hlist hDHeads hDDone, ?_⟩
  intro S F L R HFull hSF HRight hInt
  have hlen := lengths HFull
  have hF_le : F ≤ 42 := by omega
  set L' := L % 2 ^ 105
  have hqhi_eq : (L' / 2 ^ F) % 2 ^ 63 = (L / 2 ^ F) % 2 ^ 63 := by
    have hFM : F + 63 ≤ 105 := by omega
    have hmod1 : L' % 2 ^ (F + 63) = L % 2 ^ (F + 63) :=
      Nat.mod_mod_of_dvd L (Nat.pow_dvd_pow 2 hFM)
    have hdiv := congrArg (fun u => u / 2 ^ F) hmod1
    simpa only [pow_add, Nat.mod_mul_right_div_self] using hdiv
  set R' := R % 2 ^ 63
  have hd4 : 2 ^ 4 ∣ R' := by
    have hdR : 2 ^ 4 ∣ R := by
      cases HRight with
      | stop => exact dvd_zero _
      | @opening _ _ _ _ a ha _ _ =>
        exact dvd_mul_of_dvd_right (two_pow_dvd_v_pow (by omega)) _
      | @both _ _ _ _ a l R4 ha _ _ _ H4 =>
        apply dvd_add
        · unfold Split.pair Split.term
          have hdv := two_pow_dvd_v_pow (d := 4) (s := 3 + a) (by omega)
          exact dvd_add (dvd_mul_of_dvd_right hdv _)
            (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
        · exact two_pow_dvd_part H4 (by omega)
    exact (Nat.dvd_mod_iff (Nat.pow_dvd_pow 2 (by decide : 4 ≤ 63))).mpr hdR
  set rval := R' / 2 ^ 4
  have hR'_eq : rval * 2 ^ 4 = R' := Nat.div_mul_cancel hd4
  have hInt' : ((L' / 2 ^ F) % 2 ^ 63 + R') % 2 ^ 63 < 2 ^ (46 - F) := by
    rw [hqhi_eq]
    simpa [R', Nat.add_mod] using hInt
  -- Stage 1: `presL7` is set at `R' / 2^36 = rval / 2^32`
  have hmark := full7_done_sound hS1 HFull
  unfold markPresL7 at hmark
  simp only [valB_eq, nat_shr, nat_shl, Nat.one_mul, mask63_eq, two63_eq, mask36_eq, mask27_eq,
    nat_land_mod, nat_add, nat_sub] at hmark
  have ⟨j1, hj1_lt, hj1_eq⟩ := bucket_cover (S := 36) (K := 27)
    (Nat.mod_lt R (Nat.two_pow_pos 63)) (Nat.mod_lt _ (Nat.two_pow_pos 63)) hInt'
    (Nat.two_pow_pos (46 - F))
  have hpresL : bit16M presL7 (rval / 2 ^ 32) = true := by
    have hbit := every_at hmark hj1_lt
    have hsh : rval / 2 ^ 32 = R' / 2 ^ 36 := by
      unfold rval; rw [Nat.div_div_eq_div_mul, ← pow_add]
    rw [hsh, hj1_eq]
    exact hbit
  -- Stage 2: since `presL7` is set, `presR7` is set and `tr7.contains` holds
  have hr7 := test7_right_sound hRHeads hS2 HRight
  unfold checkRight7 at hr7
  simp only [nat_shr] at hr7
  change (!bit16M presL7 (rval / 2 ^ 32) ||
    (bit2M presR7 (rval / 2 ^ 35) && tr7.contains (rval / 2 ^ 36) rval)) = true at hr7
  simp only [hpresL, Bool.not_true, Bool.false_or, Bool.and_eq_true] at hr7
  -- Stage 3: `join7Leaf` scans the bucket containing `rval` and validates `recover 46 (L + 2^F * R)`
  have hjoin := full7_done_sound hS3 HFull
  unfold join7Leaf at hjoin
  simp only [valB_eq, nat_shr, nat_shl, Nat.one_mul, mask63_eq, two63_eq, mask39_eq, mask24_eq,
    nat_land_mod, nat_add, nat_sub] at hjoin
  have ⟨j3, hj3_lt, hj3_eq⟩ := bucket_cover (S := 39) (K := 24)
    (Nat.mod_lt R (Nat.two_pow_pos 63)) (Nat.mod_lt _ (Nat.two_pow_pos 63)) hInt'
    (Nat.two_pow_pos (46 - F))
  have hpb := every_at hjoin hj3_lt
  have hshR : rval / 2 ^ 35 = R' / 2 ^ 39 := by
    unfold rval; rw [Nat.div_div_eq_div_mul, ← pow_add]
  have hshT : (R' / 2 ^ 39) / 2 ^ 1 = rval / 2 ^ 36 := by
    rw [← hshR, Nat.div_div_eq_div_mul, ← pow_add]
  rw [← hj3_eq, ← hshR, hr7.1, Bool.not_true, Bool.false_or, hshR, hshT] at hpb
  have hchk := SplitTable.runBuck_sound hr7.2 hpb
  rw [hR'_eq, blt_true hInt', Bool.not_true, Bool.false_or] at hchk
  have hrec : recoverB two46 mask46 (L' + R' * 2 ^ F) = recover 46 (L + 2 ^ F * R) := by
    rw [two46_eq, mask46_eq]
    apply recoverB_eq_mod
    have h46L : L' % 2 ^ 46 = L % 2 ^ 46 := Nat.mod_mod_of_dvd L (Nat.pow_dvd_pow 2 (by decide))
    have h46R : R' % 2 ^ 46 = R % 2 ^ 46 := Nat.mod_mod_of_dvd R (Nat.pow_dvd_pow 2 (by decide))
    rw [Nat.add_mod, h46L, Nat.mul_comm R', Nat.mul_mod, h46R, ← Nat.mul_mod, ← Nat.add_mod]
  rw [hrec] at hchk
  exact checkValid7_sound hlist hchk

-- ===== 7. PART B: Soundness of `NineRise.test53` =====

private theorem enumDirect53_sound {rem i s f q q' R : ℕ}
    (hq : q' = q % 2 ^ 43) (hdq : 2 ∣ q)
    (hok : enumDirect53 rem i s f q' = true)
    (H : Split.Part 43 guard9 i (2 * rem + 1) s f R) :
    NineRise.valid9 (recover 43 (q + R)) := by
  induction rem generalizing i s f q q' R with
  | zero =>
    unfold enumDirect53 at hok
    simp only [Bool.and_eq_true, nat_add, nat_sub] at hok
    cases H with
    | stop =>
      have h0 := hok.1
      rw [two43_eq, mask43_eq, recoverB_eq hq] at h0
      simpa using checkValid9_sound (recover_odd (by decide) hdq) h0
    | @opening _ _ _ _ a ha hlt hex =>
      obtain ⟨g, hfg, h43, hguard⟩ := hex
      have hs := everyRange_at hok.2 (x := s + a) (by omega) (by omega)
      simp only [valB_eq] at hs
      have hgm : g ≤ gmax9 i (s + a) 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard)
      rw [blt_true (by omega : f < gmax9 i (s + a) 0),
          ble_true (by omega : 43 ≤ s + a + gmax9 i (s + a) 0)] at hs
      simp only [Bool.not_true, Bool.false_or] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow43 (s + a)) f) mask43 =
          (q + term (s + a) f) % 2 ^ 43 := by
        rw [mask43_eq, vpow43_eq]; exact addMod_term hq
      rw [hop, two43_eq, mask43_eq, recoverB_eq rfl] at hs
      have hodd : 2 ∣ q + term (s + a) f :=
        dvd_add hdq (dvd_mul_of_dvd_right (by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)) _)
      exact checkValid9_sound (recover_odd (by decide) hodd) hs
  | succ rem ih =>
    unfold enumDirect53 at hok
    simp only [Bool.and_eq_true, nat_add, nat_sub] at hok
    cases H with
    | stop =>
      have h0 := hok.1
      rw [two43_eq, mask43_eq, recoverB_eq hq] at h0
      simpa using checkValid9_sound (recover_odd (by decide) hdq) h0
    | @opening _ _ _ _ a ha hlt hex =>
      obtain ⟨g, hfg, h43, hguard⟩ := hex
      have hs := everyRange_at hok.2 (x := s + a) (by omega) (by omega)
      simp only [valB_eq] at hs
      have hgm : g ≤ gmax9 i (s + a) 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard)
      rw [blt_true (by omega : f < gmax9 i (s + a) 0), Bool.not_true, Bool.false_or] at hs
      simp only [Bool.and_eq_true] at hs
      have h0 := hs.1
      rw [ble_true (by omega : 43 ≤ s + a + gmax9 i (s + a) 0), Bool.not_true, Bool.false_or] at h0
      have hop : Nat.land (q' + Nat.shiftLeft (vpow43 (s + a)) f) mask43 =
          (q + term (s + a) f) % 2 ^ 43 := by
        rw [mask43_eq, vpow43_eq]; exact addMod_term hq
      rw [hop, two43_eq, mask43_eq, recoverB_eq rfl] at h0
      have hodd : 2 ∣ q + term (s + a) f :=
        dvd_add hdq (dvd_mul_of_dvd_right (by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)) _)
      exact checkValid9_sound (recover_odd (by decide) hodd) h0
    | @both _ _ _ _ a l R' ha hl hlt hguard H' =>
      have hs := everyRange_at hok.2 (x := s + a) (by omega) (by omega)
      simp only [valB_eq] at hs
      have hgm : f + l ≤ gmax9 i (s + a) 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard)
      rw [blt_true (by omega : f < gmax9 i (s + a) 0), Bool.not_true, Bool.false_or] at hs
      simp only [Bool.and_eq_true] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow43 (s + a)) f) mask43 =
          (q + term (s + a) f) % 2 ^ 43 := by
        rw [mask43_eq, vpow43_eq]; exact addMod_term hq
      have hg := everyRange_at hs.2 (x := f + l) (by omega) (by rw [minNat_eq]; omega)
      have hqp : subMod two43 mask43
          (Nat.land (q' + Nat.shiftLeft (vpow43 (s + a)) f) mask43)
          (Nat.shiftLeft (vpow43 (s + a)) (f + l)) =
          (q + Split.pair (s + a) f (f + l)) % 2 ^ 43 := by
        rw [hop, two43_eq, mask43_eq, vpow43_eq]
        exact subMod_pair (P := 43) (by decide) rfl
      have hdp : 2 ∣ q + Split.pair (s + a) f (f + l) := by
        apply dvd_add hdq
        unfold Split.pair Split.term
        have hdv : 2 ∣ v ^ (s + a) := by simpa using two_pow_dvd_v_pow (d := 1) (s := s + a) (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := ih hqp hdp hg H'
      rwa [Nat.add_assoc] at hres

theorem test53_direct_sound
    (hHeads : direct53Heads = true)
    (hDone  : PureDone direct53Idx 0 29584) :
    ∀ q, Split.Part 43 guard9 0 9 0 0 q → NineRise.valid9 (recover 43 q) := by
  unfold direct53Heads at hHeads
  simp only [Bool.and_eq_true] at hHeads
  intro q H
  cases H with
  | stop =>
    have h0 := hHeads.1
    rw [two43_eq, mask43_eq, recoverB_eq (B := 43) (q := 0) (by decide)] at h0
    exact checkValid9_sound (recover_odd (by decide) (dvd_zero 2)) h0
  | @opening _ _ _ _ a1 ha1 hlt1 hex1 =>
    obtain ⟨g1, hg1, h43, hguard1⟩ := hex1
    simp only [Nat.zero_add] at hlt1 h43 hguard1 ⊢
    have hs1 := everyRange_at hHeads.2 (x := a1) (by omega) (by omega)
    simp only [valB_eq, nat_add, nat_sub] at hs1
    have hgm1 : g1 ≤ gmax9 0 a1 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard1)
    rw [blt_true (by omega : 0 < gmax9 0 a1 0), Bool.not_true, Bool.false_or] at hs1
    simp only [Bool.and_eq_true] at hs1
    have h0 := hs1.1
    rw [ble_true (by omega : 43 ≤ a1 + gmax9 0 a1 0), Bool.not_true, Bool.false_or] at h0
    rw [vpow43_eq, two43_eq, mask43_eq, recoverB_eq (q := term a1 0) (by simp [term])] at h0
    have hodd : 2 ∣ term a1 0 :=
      dvd_mul_of_dvd_right (by simpa using two_pow_dvd_v_pow (d := 1) (s := a1) (by omega)) _
    exact checkValid9_sound (recover_odd (by decide) hodd) h0
  | @both _ _ _ _ a1 l1 R1 ha1 hl1 hlt1 hguard1 H1 =>
    set s1 := a1; set f1 := l1
    simp only [Nat.zero_add] at hlt1 hguard1 H1 ⊢
    have hgm1 : f1 ≤ gmax9 0 s1 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard1)
    have hf1_lt : f1 < 16 := by
      have h1 := hguard1.1; simp only [↓reduceIte, Nat.add_zero] at h1; omega
    have hq1 : subMod two43 mask43 (vpow43 s1) (Nat.shiftLeft (vpow43 s1) f1) =
        Split.pair s1 0 f1 % 2 ^ 43 := by
      rw [two43_eq, mask43_eq, vpow43_eq]
      simpa only [Nat.zero_add] using
        subMod_pair (P := 43) (q := 0) (op := v ^ s1 % 2 ^ 43) (s := s1) (f := 0) (g := f1)
          (by decide) (by simp [term])
    have hdp1 : 2 ∣ Split.pair s1 0 f1 := by
      unfold Split.pair Split.term
      have hdv : 2 ∣ v ^ s1 := by simpa using two_pow_dvd_v_pow (d := 1) (s := s1) (by omega)
      exact dvd_add (dvd_mul_of_dvd_right hdv _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
    cases H1 with
    | stop =>
      have hs1 := everyRange_at hHeads.2 (x := s1) (by omega) (by omega)
      simp only [valB_eq, nat_add, nat_sub] at hs1
      rw [blt_true (by omega : 0 < gmax9 0 s1 0), Bool.not_true, Bool.false_or] at hs1
      simp only [Bool.and_eq_true] at hs1
      have hf1 := everyRange_at hs1.2 (x := f1) (by omega) (by rw [minNat_eq]; omega)
      rw [hq1, two43_eq, mask43_eq, recoverB_eq rfl] at hf1
      simpa using checkValid9_sound (recover_odd (by decide) hdp1) hf1
    | @opening _ _ _ _ a2 ha2 hlt2 hex2 =>
      obtain ⟨g2, hg2, h43, hguard2⟩ := hex2
      set s2 := s1 + a2
      have hgm2 : g2 ≤ gmax9 1 s2 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard2)
      have hidx : s1 * 688 + f1 * 43 + s2 < 29584 := by omega
      have hcell := hDone (s1 * 688 + f1 * 43 + s2) (Nat.zero_le _) hidx
      unfold direct53Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : (s1 * 688 + f1 * 43 + s2) / 688 = s1 := by omega
      have hm1 : (s1 * 688 + f1 * 43 + s2) % 688 = f1 * 43 + s2 := by omega
      have hd2 : (f1 * 43 + s2) / 43 = f1 := by omega
      have hm2 : (f1 * 43 + s2) % 43 = s2 := by omega
      rw [hd1, hm1, hd2, hm2] at hcell
      rw [beq_zero_false (by omega : 0 < s1), beq_zero_false (by omega : 0 < f1),
          blt_false hgm1, ble_false (by omega : s1 < s2),
          ble_false (by omega : s2 + f1 < 43)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
      rw [blt_true (by omega : f1 < gmax9 1 s2 0)] at hcell
      simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have h0 := hcell.1
      rw [ble_true (by omega : 43 ≤ s2 + gmax9 1 s2 0), Bool.not_true, Bool.false_or] at h0
      have hop2 : Nat.land (subMod two43 mask43 (vpow43 s1) (Nat.shiftLeft (vpow43 s1) f1) +
          Nat.shiftLeft (vpow43 s2) f1) mask43 =
          (Split.pair s1 0 f1 + term s2 f1) % 2 ^ 43 := by
        rw [hq1, mask43_eq, vpow43_eq]; exact addMod_term rfl
      rw [hop2, two43_eq, mask43_eq, recoverB_eq rfl] at h0
      have hodd : 2 ∣ Split.pair s1 0 f1 + term s2 f1 :=
        dvd_add hdp1 (dvd_mul_of_dvd_right (by simpa using two_pow_dvd_v_pow (d := 1) (s := s2) (by omega)) _)
      exact checkValid9_sound (recover_odd (by decide) hodd) h0
    | @both _ _ _ _ a2 l2 R2 ha2 hl2 hlt2 hguard2 H2 =>
      set s2 := s1 + a2; set f2 := f1 + l2
      have hgm2 : f2 ≤ gmax9 1 s2 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard2)
      have hidx : s1 * 688 + f1 * 43 + s2 < 29584 := by omega
      have hcell := hDone (s1 * 688 + f1 * 43 + s2) (Nat.zero_le _) hidx
      unfold direct53Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : (s1 * 688 + f1 * 43 + s2) / 688 = s1 := by omega
      have hm1 : (s1 * 688 + f1 * 43 + s2) % 688 = f1 * 43 + s2 := by omega
      have hd2 : (f1 * 43 + s2) / 43 = f1 := by omega
      have hm2 : (f1 * 43 + s2) % 43 = s2 := by omega
      rw [hd1, hm1, hd2, hm2] at hcell
      rw [beq_zero_false (by omega : 0 < s1), beq_zero_false (by omega : 0 < f1),
          blt_false hgm1, ble_false (by omega : s1 < s2),
          ble_false (by omega : s2 + f1 < 43)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
      rw [blt_true (by omega : f1 < gmax9 1 s2 0)] at hcell
      simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have hop2 : Nat.land (subMod two43 mask43 (vpow43 s1) (Nat.shiftLeft (vpow43 s1) f1) +
          Nat.shiftLeft (vpow43 s2) f1) mask43 =
          (Split.pair s1 0 f1 + term s2 f1) % 2 ^ 43 := by
        rw [hq1, mask43_eq, vpow43_eq]; exact addMod_term rfl
      have hf2 := everyRange_at hcell.2 (x := f2) (by omega) (by rw [minNat_eq]; omega)
      have hq2 : subMod two43 mask43
          (Nat.land (subMod two43 mask43 (vpow43 s1) (Nat.shiftLeft (vpow43 s1) f1) +
            Nat.shiftLeft (vpow43 s2) f1) mask43)
          (Nat.shiftLeft (vpow43 s2) f2) =
          (Split.pair s1 0 f1 + Split.pair s2 f1 f2) % 2 ^ 43 := by
        rw [hop2, two43_eq, mask43_eq, vpow43_eq]
        exact subMod_pair (P := 43) (by decide) rfl
      have hdp2 : 2 ∣ Split.pair s1 0 f1 + Split.pair s2 f1 f2 := by
        apply dvd_add hdp1
        unfold Split.pair Split.term
        have hdv : 2 ∣ v ^ s2 := by simpa using two_pow_dvd_v_pow (d := 1) (s := s2) (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := enumDirect53_sound hq2 hdp2 hf2 H2
      rwa [Nat.add_assoc] at hres

private theorem enumRight53_sound {chk : ℕ → Bool} {rem i s f q q' R : ℕ}
    (hge : 15 ≤ s) (hdq : 2 ^ 15 ∣ q) (hq : q' = (q % 2 ^ 72) / 2 ^ 15)
    (hok : enumRight53 chk rem i s f q' = true)
    (H : Split.Part 72 (offset guard9 5) i (2 * rem) s f R) :
    chk (((q + R) % 2 ^ 72) / 2 ^ 15) = true := by
  induction rem generalizing i s f q q' R with
  | zero =>
    cases H with
    | stop => unfold enumRight53 at hok; simpa [hq] using hok
  | succ rem ih =>
    unfold enumRight53 at hok
    simp only [valB_eq, nat_add, nat_sub, Bool.and_eq_true] at hok
    cases H with
    | stop => simpa [hq] using hok.1
    | @opening _ _ _ _ a ha hlt hex =>
      obtain ⟨g, hfg, h72, hguard⟩ := hex
      have hs_lt : s + a < (if Nat.ble i 6 then minNat 60 (72 - f) else 72 - f) := by
        by_cases hi6 : i ≤ 6
        · rw [ble_true hi6, minNat_eq]
          simp only [↓reduceIte]
          have h59 : s + a ≤ 59 := hguard.2 (by omega)
          omega
        · rw [ble_false (by omega)]
          simp only [Bool.false_eq_true, ↓reduceIte]
          omega
      have hs := everyRange_at hok.2 (x := s + a) (by omega) hs_lt
      have hgm : g ≤ gmax9 i (s + a) 5 := gmax9_of_guard (by omega) hguard
      rw [blt_true (by omega : f < gmax9 i (s + a) 5), Bool.not_true, Bool.false_or] at hs
      simp only [Bool.and_eq_true] at hs
      have h0 := hs.1
      rw [ble_true (by omega : 72 ≤ s + a + gmax9 i (s + a) 5), Bool.not_true, Bool.false_or] at h0
      have hop : Nat.land (q' + Nat.shiftLeft (vpow53R (s + a)) f) mask57 =
          ((q + term (s + a) f) % 2 ^ 72) / 2 ^ 15 := by
        rw [mask57_eq, vpow53R_eq]
        exact addMod_term_shift (D := 15) (K := 57) (by omega) hq hdq
      rwa [hop] at h0
    | @both _ _ _ _ a l R' ha hl hlt hguard H' =>
      have hs_lt : s + a < (if Nat.ble i 6 then minNat 60 (72 - f) else 72 - f) := by
        by_cases hi6 : i ≤ 6
        · rw [ble_true hi6, minNat_eq]
          simp only [↓reduceIte]
          have h59 : s + a ≤ 59 := hguard.2 (by omega)
          omega
        · rw [ble_false (by omega)]
          simp only [Bool.false_eq_true, ↓reduceIte]
          omega
      have hs := everyRange_at hok.2 (x := s + a) (by omega) hs_lt
      have hgm : f + l ≤ gmax9 i (s + a) 5 := gmax9_of_guard (by omega) hguard
      rw [blt_true (by omega : f < gmax9 i (s + a) 5), Bool.not_true, Bool.false_or] at hs
      simp only [Bool.and_eq_true] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow53R (s + a)) f) mask57 =
          ((q + term (s + a) f) % 2 ^ 72) / 2 ^ 15 := by
        rw [mask57_eq, vpow53R_eq]
        exact addMod_term_shift (D := 15) (K := 57) (by omega) hq hdq
      have hg := everyRange_at hs.2 (x := f + l) (by omega) (by rw [minNat_eq]; omega)
      have hqp : subMod two57 mask57
          (Nat.land (q' + Nat.shiftLeft (vpow53R (s + a)) f) mask57)
          (Nat.shiftLeft (vpow53R (s + a)) (f + l)) =
          ((q + Split.pair (s + a) f (f + l)) % 2 ^ 72) / 2 ^ 15 := by
        rw [hop, two57_eq, mask57_eq, vpow53R_eq]
        exact subMod_pair_shift (D := 15) (K := 57) (by decide) (by omega) rfl hdq
      have hdp : 2 ^ 15 ∣ q + Split.pair (s + a) f (f + l) := by
        apply dvd_add hdq
        unfold Split.pair Split.term
        have hdv := two_pow_dvd_v_pow (d := 15) (s := s + a) (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := ih (by omega) hdp hqp hg H'
      rwa [Nat.add_assoc] at hres

private theorem test53_right_sound {presR53 : ℕ} {tr53 : SplitTable}
    (hHeads : right53Heads presR53 tr53 = true)
    (hDone  : PureDone (right53Idx presR53 tr53) 0 54675)
    {R : ℕ} (H : Split.Part 72 (offset guard9 5) 5 6 14 0 R) :
    checkRight53 presR53 tr53 ((R % 2 ^ 72) / 2 ^ 15) = true := by
  unfold right53Heads at hHeads
  simp only [Bool.and_eq_true] at hHeads
  cases H with
  | stop => simpa using hHeads.1
  | @opening _ _ _ _ a6 ha6 hlt6 hex6 =>
    obtain ⟨g6, hg6, h72, hguard6⟩ := hex6
    set s6 := 14 + a6
    have hs6_le : s6 ≤ 59 := hguard6.2 (by decide)
    have hs6 := everyRange_at hHeads.2 (x := s6) (by omega) (by omega)
    simp only [valB_eq, nat_add, nat_sub] at hs6
    have hgm6 : g6 ≤ gmax9 5 s6 5 := gmax9_of_guard (by omega) hguard6
    rw [blt_true (by omega : 0 < gmax9 5 s6 5), Bool.not_true, Bool.false_or] at hs6
    simp only [Bool.and_eq_true] at hs6
    have h0 := hs6.1
    rw [ble_true (by omega : 72 ≤ s6 + gmax9 5 s6 5), Bool.not_true, Bool.false_or, vpow53R_eq] at h0
    simpa [term] using h0
  | @both _ _ _ _ a6 l6 R6 ha6 hl6 hlt6 hguard6 H6 =>
    set s6 := 14 + a6; set f6 := l6
    simp only [Nat.zero_add] at hlt6 hguard6 H6 ⊢
    have hs6_le : s6 ≤ 59 := hguard6.2 (by decide)
    have hgm6 : f6 ≤ gmax9 5 s6 5 := gmax9_of_guard (by omega) hguard6
    have hf6_lt : f6 < 27 := by
      have h1 := hguard6.1; simp only [show (5 + 1 : ℕ) ≠ 1 by decide, ↓reduceIte] at h1; omega
    have hq6 : subMod two57 mask57 (vpow53R s6) (Nat.shiftLeft (vpow53R s6) f6) =
        (Split.pair s6 0 f6 % 2 ^ 72) / 2 ^ 15 := by
      rw [two57_eq, mask57_eq, vpow53R_eq]
      simpa only [Nat.zero_add] using
        subMod_pair_shift (D := 15) (K := 57) (q := 0) (op := (v ^ s6 % 2 ^ 72) / 2 ^ 15)
          (s := s6) (f := 0) (g := f6) (by decide) (by omega) (by simp [term]) (dvd_zero _)
    have hdp6 : 2 ^ 15 ∣ Split.pair s6 0 f6 := by
      unfold Split.pair Split.term
      have hdv := two_pow_dvd_v_pow (d := 15) (s := s6) (by omega)
      exact dvd_add (dvd_mul_of_dvd_right hdv _)
        (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
    cases H6 with
    | stop =>
      have hs6 := everyRange_at hHeads.2 (x := s6) (by omega) (by omega)
      simp only [valB_eq, nat_add, nat_sub] at hs6
      rw [blt_true (by omega : 0 < gmax9 5 s6 5), Bool.not_true, Bool.false_or] at hs6
      simp only [Bool.and_eq_true] at hs6
      have hf6 := everyRange_at hs6.2 (x := f6) (by omega) (by rw [minNat_eq]; omega)
      rw [hq6] at hf6
      simpa using hf6
    | @opening _ _ _ _ a7 ha7 hlt7 hex7 =>
      obtain ⟨g7, hg7, h72, hguard7⟩ := hex7
      set s7 := s6 + a7
      have hs7_le : s7 ≤ 59 := hguard7.2 (by decide)
      have hgm7 : g7 ≤ gmax9 6 s7 5 := gmax9_of_guard (by omega) hguard7
      have hidx : (s6 - 15) * 1215 + f6 * 45 + (s7 - 15) < 54675 := by omega
      have hcell := hDone ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) (Nat.zero_le _) hidx
      unfold right53Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : 15 + ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) / 1215 = s6 := by omega
      have hm1 : ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) % 1215 = f6 * 45 + (s7 - 15) := by omega
      have hd2 : (f6 * 45 + (s7 - 15)) / 45 = f6 := by omega
      have hm2 : 15 + (f6 * 45 + (s7 - 15)) % 45 = s7 := by omega
      rw [hm1, hd1, hd2, hm2] at hcell
      rw [beq_zero_false (by omega : 0 < f6), blt_false hgm6, ble_false (by omega : s6 < s7),
          ble_false (by omega : s7 + f6 < 72)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
      rw [blt_true (by omega : f6 < gmax9 6 s7 5)] at hcell
      simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have h0 := hcell.1
      rw [ble_true (by omega : 72 ≤ s7 + gmax9 6 s7 5), Bool.not_true, Bool.false_or] at h0
      have hop7 : Nat.land (subMod two57 mask57 (vpow53R s6) (Nat.shiftLeft (vpow53R s6) f6) +
          Nat.shiftLeft (vpow53R s7) f6) mask57 =
          ((Split.pair s6 0 f6 + term s7 f6) % 2 ^ 72) / 2 ^ 15 := by
        rw [hq6, mask57_eq, vpow53R_eq]
        exact addMod_term_shift (D := 15) (K := 57) (by omega) rfl hdp6
      rwa [hop7] at h0
    | @both _ _ _ _ a7 l7 R7 ha7 hl7 hlt7 hguard7 H7 =>
      set s7 := s6 + a7; set f7 := f6 + l7
      have hs7_le : s7 ≤ 59 := hguard7.2 (by decide)
      have hgm7 : f7 ≤ gmax9 6 s7 5 := gmax9_of_guard (by omega) hguard7
      have hidx : (s6 - 15) * 1215 + f6 * 45 + (s7 - 15) < 54675 := by omega
      have hcell := hDone ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) (Nat.zero_le _) hidx
      unfold right53Idx at hcell
      simp only [valB_eq, nat_add, nat_sub, nat_div, nat_mod] at hcell
      have hd1 : 15 + ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) / 1215 = s6 := by omega
      have hm1 : ((s6 - 15) * 1215 + f6 * 45 + (s7 - 15)) % 1215 = f6 * 45 + (s7 - 15) := by omega
      have hd2 : (f6 * 45 + (s7 - 15)) / 45 = f6 := by omega
      have hm2 : 15 + (f6 * 45 + (s7 - 15)) % 45 = s7 := by omega
      rw [hm1, hd1, hd2, hm2] at hcell
      rw [beq_zero_false (by omega : 0 < f6), blt_false hgm6, ble_false (by omega : s6 < s7),
          ble_false (by omega : s7 + f6 < 72)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
      rw [blt_true (by omega : f6 < gmax9 6 s7 5)] at hcell
      simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hcell
      have hop7 : Nat.land (subMod two57 mask57 (vpow53R s6) (Nat.shiftLeft (vpow53R s6) f6) +
          Nat.shiftLeft (vpow53R s7) f6) mask57 =
          ((Split.pair s6 0 f6 + term s7 f6) % 2 ^ 72) / 2 ^ 15 := by
        rw [hq6, mask57_eq, vpow53R_eq]
        exact addMod_term_shift (D := 15) (K := 57) (by omega) rfl hdp6
      have hf7 := everyRange_at hcell.2 (x := f7) (by omega) (by rw [minNat_eq]; omega)
      have hq7 : subMod two57 mask57
          (Nat.land (subMod two57 mask57 (vpow53R s6) (Nat.shiftLeft (vpow53R s6) f6) +
            Nat.shiftLeft (vpow53R s7) f6) mask57)
          (Nat.shiftLeft (vpow53R s7) f7) =
          ((Split.pair s6 0 f6 + Split.pair s7 f6 f7) % 2 ^ 72) / 2 ^ 15 := by
        rw [hop7, two57_eq, mask57_eq, vpow53R_eq]
        exact subMod_pair_shift (D := 15) (K := 57) (by decide) (by omega) rfl hdp6
      have hdp7 : 2 ^ 15 ∣ Split.pair s6 0 f6 + Split.pair s7 f6 f7 := by
        apply dvd_add hdp6
        unfold Split.pair Split.term
        have hdv := two_pow_dvd_v_pow (d := 15) (s := s7) (by omega)
        exact dvd_add (dvd_mul_of_dvd_right hdv _)
          (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
      have hres := enumRight53_sound (by omega) hdp7 hq7 hf7 H7
      rwa [Nat.add_assoc] at hres

private theorem enumFull53_sound {leaf : ℕ → ℕ → Bool} {rem i s f S F q q' L : ℕ}
    (hq : q' = q % 2 ^ 110)
    (hok : enumFull53 leaf rem i s f q' = true)
    (H : Full 43 guard9 i rem s f S F L) :
    leaf F ((q + L) % 2 ^ 110) = true := by
  induction rem generalizing i s f q q' L with
  | zero =>
    cases H with
    | done => unfold enumFull53 at hok; simpa [hq] using hok
  | succ rem ih =>
    cases H with
    | @more _ _ _ _ a l _ _ L' ha hl hlt hguard H' =>
      unfold enumFull53 at hok
      simp only [nat_add, nat_sub] at hok
      have hs := everyRange_at hok (x := s + a) (by omega) (by omega)
      simp only [valB_eq] at hs
      have hgm : f + l ≤ gmax9 i (s + a) 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard)
      rw [blt_true (by omega : f < gmax9 i (s + a) 0), Bool.not_true, Bool.false_or] at hs
      have hop : Nat.land (q' + Nat.shiftLeft (vpow110 (s + a)) f) mask110 =
          (q + term (s + a) f) % 2 ^ 110 := by
        rw [mask110_eq, vpow110_eq]; exact addMod_term hq
      have hg := everyRange_at hs (x := f + l) (by omega) (by rw [minNat_eq]; omega)
      have hqp : subMod two110 mask110
          (Nat.land (q' + Nat.shiftLeft (vpow110 (s + a)) f) mask110)
          (Nat.shiftLeft (vpow110 (s + a)) (f + l)) =
          (q + Split.pair (s + a) f (f + l)) % 2 ^ 110 := by
        rw [hop, two110_eq, mask110_eq, vpow110_eq]
        exact subMod_pair (P := 110) (by decide) rfl
      have hres := ih hqp hg H'
      rwa [Nat.add_assoc] at hres

private theorem left53_done_sound {presR53 : ℕ} {tr53 : SplitTable}
    (hDone : PureDone (left53Idx presR53 tr53) 0 414176)
    {S F L : ℕ} (H : Full 43 guard9 0 5 0 0 S F L) :
    join53Leaf presR53 tr53 F (L % 2 ^ 110) = true := by
  cases H with
  | @more _ _ _ _ a1 l1 _ _ L1 ha1 hl1 hlt1 hguard1 H1 =>
    cases H1 with
    | @more _ _ _ _ a2 l2 _ _ L2 ha2 hl2 hlt2 hguard2 H2 =>
      set s1 := a1; set f1 := l1; set s2 := a1 + a2; set f2 := l1 + l2
      simp only [Nat.zero_add] at hlt1 hlt2 hguard1 hguard2 H2 ⊢
      have hgm1 : f1 ≤ gmax9 0 s1 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard1)
      have hgm2 : f2 ≤ gmax9 1 s2 0 := gmax9_of_guard (by omega) (by simpa [offset] using hguard2)
      have hf1_lt : f1 < 16 := by
        have h1 := hguard1.1; simp only [↓reduceIte, Nat.add_zero] at h1; omega
      have hf2_lt : f2 < 14 := by
        have h2 := hguard2.1; simp only [show (1 + 1 : ℕ) ≠ 1 by decide, ↓reduceIte] at h2; omega
      have hidx : s1 * 9632 + f1 * 602 + s2 * 14 + f2 < 414176 := by omega
      have hcell := hDone (s1 * 9632 + f1 * 602 + s2 * 14 + f2) (Nat.zero_le _) hidx
      unfold left53Idx at hcell
      simp only [valB_eq, nat_add, nat_div, nat_mod] at hcell
      have hd1 : (s1 * 9632 + f1 * 602 + s2 * 14 + f2) / 9632 = s1 := by omega
      have hm1 : (s1 * 9632 + f1 * 602 + s2 * 14 + f2) % 9632 = f1 * 602 + s2 * 14 + f2 := by omega
      have hd2 : (f1 * 602 + s2 * 14 + f2) / 602 = f1 := by omega
      have hm2 : (f1 * 602 + s2 * 14 + f2) % 602 = s2 * 14 + f2 := by omega
      have hd3 : (s2 * 14 + f2) / 14 = s2 := by omega
      have hm3 : (s2 * 14 + f2) % 14 = f2 := by omega
      rw [hm1, hm2, hd1, hd2, hd3, hm3] at hcell
      rw [beq_zero_false (by omega : 0 < s1), beq_zero_false (by omega : 0 < f1),
          blt_false hgm1, ble_false (by omega : s1 < s2),
          ble_false (by omega : f1 < f2), blt_false hgm2, ble_false (by omega : s2 + f2 < 43)] at hcell
      simp only [Bool.or_false, Bool.false_eq_true, ↓reduceIte] at hcell
      have hq1 : subMod two110 mask110 (vpow110 s1) (Nat.shiftLeft (vpow110 s1) f1) =
          Split.pair s1 0 f1 % 2 ^ 110 := by
        rw [two110_eq, mask110_eq, vpow110_eq]
        simpa only [Nat.zero_add] using
          subMod_pair (P := 110) (q := 0) (op := v ^ s1 % 2 ^ 110) (s := s1) (f := 0) (g := f1)
            (by decide) (by simp [term])
      have hop2 : Nat.land (subMod two110 mask110 (vpow110 s1) (Nat.shiftLeft (vpow110 s1) f1) +
          Nat.shiftLeft (vpow110 s2) f1) mask110 =
          (Split.pair s1 0 f1 + term s2 f1) % 2 ^ 110 := by
        rw [hq1, mask110_eq, vpow110_eq]; exact addMod_term rfl
      have hq2 : subMod two110 mask110
          (Nat.land (subMod two110 mask110 (vpow110 s1) (Nat.shiftLeft (vpow110 s1) f1) +
            Nat.shiftLeft (vpow110 s2) f1) mask110)
          (Nat.shiftLeft (vpow110 s2) f2) =
          (Split.pair s1 0 f1 + Split.pair s2 f1 f2) % 2 ^ 110 := by
        rw [hop2, two110_eq, mask110_eq, vpow110_eq]
        exact subMod_pair (P := 110) (by decide) rfl
      have hres := enumFull53_sound hq2 hcell H2
      rwa [Nat.add_assoc] at hres

theorem test53_sound {presR53 : ℕ} {tr53 : SplitTable}
    (hDHeads : direct53Heads = true)
    (hDDone  : PureDone direct53Idx 0 29584)
    (hRHeads : right53Heads presR53 tr53 = true)
    (hRDone  : PureDone (right53Idx presR53 tr53) 0 54675)
    (hLDone  : PureDone (left53Idx presR53 tr53) 0 414176) :
    NineRise.test53 := by
  refine ⟨test53_direct_sound hDHeads hDDone, ?_⟩
  intro S F L R HFull hSF HRight hInt
  have hlen := lengths HFull
  have hF_ge : 5 ≤ F := by omega
  have hF_le : F ≤ 38 := by omega
  set L' := L % 2 ^ 110
  have hqhi_eq : (L' / 2 ^ F) % 2 ^ 72 = (L / 2 ^ F) % 2 ^ 72 := by
    have hFM : F + 72 ≤ 110 := by omega
    have hmod1 : L' % 2 ^ (F + 72) = L % 2 ^ (F + 72) :=
      Nat.mod_mod_of_dvd L (Nat.pow_dvd_pow 2 hFM)
    have hdiv := congrArg (fun u => u / 2 ^ F) hmod1
    simpa only [pow_add, Nat.mod_mul_right_div_self] using hdiv
  set R' := R % 2 ^ 72
  have hd15 : 2 ^ 15 ∣ R' := by
    have hdR : 2 ^ 15 ∣ R := by
      cases HRight with
      | stop => exact dvd_zero _
      | @opening _ _ _ _ a ha _ _ =>
        exact dvd_mul_of_dvd_right (two_pow_dvd_v_pow (by omega)) _
      | @both _ _ _ _ a l R6 ha _ _ _ H6 =>
        apply dvd_add
        · unfold Split.pair Split.term
          have hdv := two_pow_dvd_v_pow (d := 15) (s := 14 + a) (by omega)
          exact dvd_add (dvd_mul_of_dvd_right hdv _)
            (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdv _) _)
        · exact two_pow_dvd_part H6 (by omega)
    exact (Nat.dvd_mod_iff (Nat.pow_dvd_pow 2 (by decide : 15 ≤ 72))).mpr hdR
  set rval := R' / 2 ^ 15
  have hR'_eq : rval * 2 ^ 15 = R' := Nat.div_mul_cancel hd15
  have hInt' : ((L' / 2 ^ F) % 2 ^ 72 + R') % 2 ^ 72 < 2 ^ (43 - F) := by
    rw [hqhi_eq]
    simpa [R', Nat.add_mod] using hInt
  -- Stage 1 (Right): `presR53` is set at `rval / 2^30 = R' / 2^45` and `tr53.contains` holds
  have hr53 := test53_right_sound hRHeads hRDone HRight
  unfold checkRight53 at hr53
  simp only [nat_shr, Bool.and_eq_true] at hr53
  -- Stage 2 (Left): `join53Leaf` probes `b0` and `b1`, one of which equals `R' / 2^45`
  have hjoin := left53_done_sound hLDone HFull
  unfold join53Leaf at hjoin
  simp only [valB_eq, nat_shr, nat_shl, Nat.one_mul, mask72_eq, two72_eq, nat_land_mod,
    nat_add, nat_sub, Bool.and_eq_true] at hjoin
  have hWS : 2 ^ (43 - F) ≤ 2 ^ 45 := Nat.pow_le_pow_right (by decide) (by omega)
  have hcov := bucket_cover_two (S := 45) (K := 27)
    (Nat.mod_lt R (Nat.two_pow_pos 72)) (Nat.mod_lt _ (Nat.two_pow_pos 72)) hInt'
    (Nat.two_pow_pos (43 - F)) hWS
  have hbuck : checkBuck53 presR53 tr53 F L' ((L' / 2 ^ F) % 2 ^ 72) (2 ^ (43 - F))
      (R' / 2 ^ 45) = true := by
    rcases hcov with heq | heq
    · rw [heq]; exact hjoin.1
    · rw [heq]
      rcases Bool.or_eq_true _ _ |>.mp hjoin.2 with hsame | hb1
      · rw [← Nat.eq_of_beq_eq_true hsame]; exact hjoin.1
      · exact hb1
  unfold checkBuck53 at hbuck
  simp only [nat_shr] at hbuck
  have hshR : rval / 2 ^ 30 = R' / 2 ^ 45 := by
    unfold rval; rw [Nat.div_div_eq_div_mul, ← pow_add]
  have hshT : (R' / 2 ^ 45) / 2 ^ 4 = rval / 2 ^ 34 := by
    rw [← hshR, Nat.div_div_eq_div_mul, ← pow_add]
  rw [← hshR, hr53.1, Bool.not_true, Bool.false_or, hshR, hshT] at hbuck
  have hchk := SplitTable.runBuck_sound hr53.2 hbuck
  simp only [valB_eq, nat_shl, mask72_eq, nat_land_mod, nat_add] at hchk
  rw [hR'_eq, blt_true hInt', Bool.not_true, Bool.false_or] at hchk
  have hrec : recoverB two43 mask43 (L' + R' * 2 ^ F) = recover 43 (L + 2 ^ F * R) := by
    rw [two43_eq, mask43_eq]
    apply recoverB_eq_mod
    have h43L : L' % 2 ^ 43 = L % 2 ^ 43 := Nat.mod_mod_of_dvd L (Nat.pow_dvd_pow 2 (by decide))
    have h43R : R' % 2 ^ 43 = R % 2 ^ 43 := Nat.mod_mod_of_dvd R (Nat.pow_dvd_pow 2 (by decide))
    rw [Nat.add_mod, h43L, Nat.mul_comm R', Nat.mul_mod, h43R, ← Nat.mul_mod, ← Nat.add_mod]
  rw [hrec] at hchk
  have hodd : 2 ∣ L + 2 ^ F * R :=
    dvd_add (two_dvd_full HFull) (dvd_mul_of_dvd_right (two_dvd_part HRight) _)
  exact checkValid9_sound (recover_odd (by decide) hodd) hchk

#print axioms test7_sound
#print axioms test53_sound

end NineCert
