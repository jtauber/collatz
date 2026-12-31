import StrideJoint
import CombinedSteps

/-!
# Memory- and multiply-optimized two-row stride certificate

Replaces four bottlenecks in `Stride.joint` at billion-bit moduli without
modifying any audited module:
1. `halfInv`: half-precision Newton update keeping the second product at
   `(n - s) × (n - s)` bits and avoiding `n`-bit intermediate masking.
2. Modular-reduced `powMod` for `v = (3 * u)^m * u mod 2^b`, avoiding
   `(m + 1) * D`-bit unreduced products, plus pre-masked steps in `scanFast`
   that skip the unused final multiplication.
3. `maskZeroFast` / `screenFast`: bit-sliced `W`-bit window filter (default
   `W = 2^24` bits, 2 MB) with early exit and tiny `0..43`-bit right shifts
   instead of `D`-bit left shifts by `w - i`.
4. `hz : 3^(t - 1) < 2^(bitGuess (t - 1))` discharged analytically via
   `log_two_three_55` instead of materializing `3^(683,409,068)` (1.08B bits).

`jointFast_sound` returns the exact `row (G*t) H G = true ∧ row (F*((m+1)*t)) J F = true`
conjunction used by `StrideTarget.stage30`, and `stage30Fast` builds
`Plan 532742806 30 6577650811` directly from `strideTargetFast = true`.
-/
namespace Suffix.StrideFast
open Suffix Suffix.ScalePair Suffix.Stride
set_option maxHeartbeats 25000000

/-- Half-width Newton lift: given `z * u ≡ 1 [MOD 2^s]` with `u < 2^s`,
lifts to `n ≤ 2*s` using only a `min(bitlen z, n) × s` product and a
`(n - s) × (n - s)` product. -/
def halfInv (z D : ℕ) : ℕ → ℕ
  | 0 => 1
  | j+1 =>
    let s := min D (2^j)
    let n := min D (2^(j+1))
    let u := halfInv z D j
    if n ≤ s then u else
      let d := n - s
      let M := 1 <<< n
      let Md := 1 <<< d
      let r := (((z &&& (M - 1)) * u) >>> s) &&& (Md - 1)
      let q := (r * (u &&& (Md - 1))) &&& (Md - 1)
      let hi := if q = 0 then 0 else Md - q
      u + (hi <<< s)

private theorem shiftOne (n : ℕ) : (1 <<< n : ℕ) = 2^n := by
  rw [Nat.shiftLeft_eq, one_mul]

private theorem testBit_complement {D x b : ℕ} (hx : x < 2^D) (hb : b < D) :
    ((2^D - 1) - x).testBit b = !(x.testBit b) := by
  have hp : 0 < 2^b := Nat.two_pow_pos b
  have hpow : 2^D = 2^(D - b) * 2^b := by
    rw [← pow_add, Nat.sub_add_cancel hb.le]
  have hq : x / 2^b < 2^(D - b) := by
    apply (Nat.div_lt_iff_lt_mul hp).mpr
    rwa [← hpow]
  have hr : x % 2^b < 2^b := Nat.mod_lt x hp
  have hdecomp : (2^D - 1) - x = (2^b - 1 - x % 2^b) + (2^(D - b) - 1 - x / 2^b) * 2^b := by
    let q := x / 2^b
    let r := x % 2^b
    have hx' : x = r + q * 2^b := by
      rw [mul_comm]; exact (Nat.mod_add_div x (2^b)).symm
    have hq' : q + 1 ≤ 2^(D - b) := hq
    have hr' : r < 2^b := hr
    have h2 : (2^(D - b) - 1 - q) * 2^b + q * 2^b = (2^(D - b) - 1) * 2^b := by
      rw [← add_mul, Nat.sub_add_cancel (by omega : q ≤ 2^(D - b) - 1)]
    have h3 : (2^(D - b) - 1) * 2^b + 2^b = 2^D := by
      rw [hpow]
      calc (2^(D - b) - 1) * 2^b + 2^b = (2^(D - b) - 1 + 1) * 2^b := by ring
      _ = 2^(D - b) * 2^b := by rw [Nat.sub_add_cancel (Nat.two_pow_pos (D - b))]
    have h4 : (2^b - 1 - r) + r = 2^b - 1 := by omega
    have hsum : (2^b - 1 - r) + (2^(D - b) - 1 - q) * 2^b + x = 2^D - 1 := by
      calc (2^b - 1 - r) + (2^(D - b) - 1 - q) * 2^b + x
          = ((2^b - 1 - r) + r) + ((2^(D - b) - 1 - q) * 2^b + q * 2^b) := by rw [hx']; ring
        _ = (2^b - 1) + (2^(D - b) - 1) * 2^b := by rw [h4, h2]
        _ = 2^D - 1 := by omega
    change (2^D - 1) - x = (2^b - 1 - r) + (2^(D - b) - 1 - q) * 2^b
    omega
  have hdiv : ((2^D - 1) - x) / 2^b = 2^(D - b) - 1 - x / 2^b := by
    rw [hdecomp, Nat.add_mul_div_right _ _ hp, Nat.div_eq_of_lt (by omega), zero_add]
  have heven : 2^(D - b) % 2 = 0 := by
    obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (show D - b ≠ 0 by omega)
    rw [hm, pow_succ]; omega
  rw [Nat.testBit_eq_decide_div_mod_eq, Nat.testBit_eq_decide_div_mod_eq, hdiv]
  have hmod : (2^(D - b) - 1 - x / 2^b) % 2 = 1 - (x / 2^b) % 2 := by
    have hle : x / 2^b + 1 ≤ 2^(D - b) := hq
    omega
  rw [hmod]
  cases h : (x / 2^b) % 2 with
  | zero => decide
  | succ k =>
    have hk : k = 0 := by have := Nat.mod_lt (x / 2^b) (by decide : 0 < 2); omega
    subst hk; decide

private theorem halfStep {z u s n : ℕ} (hs : 0 < s) (hsn : s < n) (h2 : n ≤ 2*s)
    (hu : u < 2^s) (hz : z * u ≡ 1 [MOD 2^s]) :
    let d := n - s
    let M := 1 <<< n
    let Md := 1 <<< d
    let r := (((z &&& (M - 1)) * u) >>> s) &&& (Md - 1)
    let q := (r * (u &&& (Md - 1))) &&& (Md - 1)
    let hi := if q = 0 then 0 else Md - q
    u + (hi <<< s) < 2^n ∧ z * (u + (hi <<< s)) ≡ 1 [MOD 2^n] := by
  intro d M Md r q hi
  have hM : M = 2^n := shiftOne n
  have hMd : Md = 2^d := shiftOne d
  have hds : d ≤ s := by omega
  have hsn_eq : s + d = n := by omega
  have hpow : 2^n = 2^s * 2^d := by rw [← pow_add, hsn_eq]
  have hq_lt : q < 2^d := by
    unfold q
    rw [hMd, Nat.and_two_pow_sub_one_eq_mod]
    exact Nat.mod_lt _ (Nat.two_pow_pos d)
  have hhi_lt : hi < 2^d := by
    unfold hi
    by_cases hq : q = 0
    · rw [ite_eq_left hq]; exact Nat.two_pow_pos d
    · rw [ite_eq_right hq, hMd]
      have hq_pos : 0 < q := Nat.pos_of_ne_zero hq
      omega
  have hlt : u + (hi <<< s) < 2^n := by
    rw [Nat.shiftLeft_eq, hpow]
    have h1 : hi + 1 ≤ 2^d := hhi_lt
    have h2' : hi * 2^s + 2^s ≤ 2^d * 2^s := by
      calc hi * 2^s + 2^s = (hi + 1) * 2^s := by ring
      _ ≤ 2^d * 2^s := Nat.mul_le_mul_right _ h1
    rw [mul_comm (2^s) (2^d)]
    omega
  refine ⟨hlt, ?_⟩
  have hzu_mod_s : (z * u) % 2^s = 1 := by
    change (z * u) % 2^s = 1 % 2^s at hz
    rwa [Nat.mod_eq_of_lt (one_lt_pow₀ (by decide : (1:ℕ) < 2) hs.ne')] at hz
  have hzM : (z % 2^n * u) % 2^n = (z * u) % 2^n := by
    exact (Nat.mod_modEq z (2^n)).mul_right u
  have hr_eq : r = ((z * u) % 2^n) / 2^s := by
    unfold r
    rw [hM, hMd, Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
      Nat.shiftRight_eq_div_pow, ← Nat.mod_mul_right_div_self, ← hpow, hzM]
  have hzu_decomp : (z * u) % 2^n = 1 + r * 2^s := by
    have hdiv := Nat.mod_add_div ((z * u) % 2^n) (2^s)
    have hlow : ((z * u) % 2^n) % 2^s = 1 := by
      rw [Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 hsn.le), hzu_mod_s]
    rw [hlow, ← hr_eq, mul_comm (2^s) r] at hdiv
    exact hdiv.symm
  have hq_mod : q ≡ r * u [MOD 2^d] := by
    unfold q
    rw [hMd, Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod]
    exact (Nat.mod_modEq _ _).trans ((Nat.mod_modEq u (2^d)).mul_left r)
  have hq_hi : q + hi ≡ 0 [MOD 2^d] := by
    unfold hi
    by_cases hq : q = 0
    · rw [ite_eq_left hq, hq]
    · rw [ite_eq_right hq, hMd, Nat.add_sub_of_le hq_lt.le]
      exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have hzu_d : z * u ≡ 1 [MOD 2^d] := hz.of_dvd (pow_dvd_pow 2 hds)
  have hz_hi : z * hi + r ≡ 0 [MOD 2^d] := by
    have h1 : z * q ≡ r [MOD 2^d] := by
      calc z * q ≡ z * (r * u) [MOD 2^d] := hq_mod.mul_left z
      _ = r * (z * u) := by ring
      _ ≡ r * 1 [MOD 2^d] := hzu_d.mul_left r
      _ = r := by ring
    have h2 : z * q + z * hi ≡ 0 [MOD 2^d] := by
      rw [← mul_add]
      simpa only [mul_zero] using hq_hi.mul_left z
    calc z * hi + r ≡ z * hi + z * q [MOD 2^d] := h1.symm.add_left _
    _ = z * q + z * hi := by ring
    _ ≡ 0 [MOD 2^d] := h2
  have hlift : (z * hi + r) * 2^s ≡ 0 [MOD 2^n] := by
    rw [hpow, mul_comm (2^s) (2^d)]
    exact Nat.modEq_zero_iff_dvd.mpr
      (Nat.mul_dvd_mul_right (Nat.modEq_zero_iff_dvd.mp hz_hi) (2^s))
  rw [Nat.shiftLeft_eq, mul_add, ← mul_assoc]
  calc z * u + z * hi * 2^s
      ≡ (z * u) % 2^n + z * hi * 2^s [MOD 2^n] := (Nat.mod_modEq (z * u) (2^n)).symm.add_right _
    _ = 1 + (z * hi + r) * 2^s := by rw [hzu_decomp]; ring
    _ ≡ 1 + 0 [MOD 2^n] := hlift.add_left 1
    _ = 1 := by ring

theorem halfInv_spec {z D : ℕ} (hz : z ≡ 1 [MOD 2]) (hd : 0 < D) (i : ℕ) :
    halfInv z D i < 2^(min D (2^i)) ∧
    z * halfInv z D i ≡ 1 [MOD 2^(min D (2^i))] := by
  induction i with
  | zero =>
    have hmin : min D (2^0) = 1 := by omega
    rw [halfInv, hmin, pow_one, mul_one]
    exact ⟨by decide, hz⟩
  | succ i ih =>
    rw [halfInv]
    dsimp only
    by_cases hle : min D (2^(i+1)) ≤ min D (2^i)
    · rw [ite_eq_left hle]
      have hpow_le : 2^i ≤ 2^(i+1) := Nat.pow_le_pow_right (by decide) (Nat.le_succ i)
      have heq : min D (2^(i+1)) = min D (2^i) := by omega
      rw [heq]; exact ih
    · rw [ite_eq_right hle]
      have hs : 0 < min D (2^i) := lt_min hd (Nat.two_pow_pos i)
      have hsn : min D (2^i) < min D (2^(i+1)) := by omega
      have h2 : min D (2^(i+1)) ≤ 2 * min D (2^i) := by
        rw [pow_succ]; omega
      exact halfStep hs hsn h2 ih.1 ih.2

/-- Modular power `a^m mod 2^D`, reducing after every multiply. -/
def powMod (a D : ℕ) : ℕ → ℕ
  | 0 => 1
  | m+1 =>
    let M := 1 <<< D
    ((powMod a D m) * (a &&& (M - 1))) &&& (M - 1)

theorem powMod_spec (a D m : ℕ) : powMod a D m ≡ a^m [MOD 2^D] := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [powMod, pow_succ]
    simp only [shiftOne, Nat.and_two_pow_sub_one_eq_mod]
    exact (Nat.mod_modEq _ _).trans (ih.mul (Nat.mod_modEq a (2^D)))

/-- Filter one `len`-bit window of `mask D w u v k` with early exit. -/
def chunkFilter (len maskLen chunk v : ℕ) : ℕ → ℕ → Bool
  | 0, acc => acc == 0
  | i+1, acc =>
    if acc == 0 then true else
      let c := (chunk >>> i) &&& maskLen
      let acc' := acc &&& (if v.testBit i then c else maskLen - c)
      chunkFilter len maskLen chunk v i acc'

/-- Walk `n` consecutive `W`-bit windows starting at index `j`, covering `[s, D)`. -/
def checkWindows (W k L u v : ℕ) : ℕ → ℕ → Bool
  | 0, _ => true
  | n+1, j =>
    let rem := L - j * W
    let len := min W rem
    let maskLen := (1 <<< len) - 1
    let chunk :=
      if j = 0 then (u &&& maskLen) <<< k
      else (u >>> (j * W - k)) &&& ((1 <<< (len + k)) - 1)
    chunkFilter len maskLen chunk v k maskLen &&
      checkWindows W k L u v n (j + 1)

/-- Fast zero-check for `mask D w u v (min 44 w)` using `2^24`-bit (2 MB) chunks. -/
def maskZeroFast (D w u v : ℕ) (W : ℕ := 16777216) : Bool :=
  let k := min 44 w
  let s := w - k
  let L := D - s
  let chunks := (L + W - 1) / W
  decide (0 < k ∧ k ≤ W ∧ s ≤ D) &&
    decide ((v &&& ((1 <<< k) - 1)) ≠ 0) &&
    checkWindows W k L u v chunks 0

private theorem mask_bit_implies {D w u v n b : ℕ}
    (hb : (mask D w u v n).testBit b = true) :
    b < D ∧ ∀ i, i < n →
      (v.testBit i = true → w - i ≤ b ∧ u.testBit (b - (w - i)) = true) ∧
      (v.testBit i = false → w - i ≤ b → u.testBit (b - (w - i)) = false) := by
  induction n with
  | zero =>
    rw [mask, power_eq, Nat.testBit_two_pow_sub_one] at hb
    exact ⟨of_decide_eq_true hb, fun _ hi => by omega⟩
  | succ n ih =>
    rw [mask, power_eq, Nat.testBit_and, Bool.and_eq_true] at hb
    obtain ⟨hD, hprev⟩ := ih hb.1
    refine ⟨hD, fun i hi => ?_⟩
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
    · exact hprev i hlt
    · have hbit := hb.2
      have hc_bit : (((u <<< (w - i)) &&& (2^D - 1)).testBit b) =
          (decide (w - i ≤ b) && u.testBit (b - (w - i))) := by
        rw [Nat.testBit_and, Nat.testBit_two_pow_sub_one, decide_eq_true hD,
          Bool.and_true, Nat.testBit_shiftLeft]
      constructor
      · intro hv
        rw [ite_eq_left hv, hc_bit, Bool.and_eq_true, decide_eq_true_eq] at hbit
        exact hbit
      · intro hv hw
        rw [ite_eq_right (by rw [hv]; decide)] at hbit
        have hclt : (u <<< (w - i)) &&& (2^D - 1) < 2^D := by
          rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos D)
        rw [testBit_complement hclt hD, hc_bit, decide_eq_true hw, Bool.true_and,
          Bool.not_eq_true'] at hbit
        exact hbit

private theorem chunkFilter_false {len chunk v r : ℕ} (hr : r < len) :
    ∀ {n acc : ℕ},
      chunkFilter len ((1 <<< len) - 1) chunk v n acc = true →
      acc.testBit r = true →
      (∀ i, i < n →
        (v.testBit i = true → chunk.testBit (r + i) = true) ∧
        (v.testBit i = false → chunk.testBit (r + i) = false)) →
      False
  | 0, acc, hok, hacc, _ => by
    rw [chunkFilter, beq_iff_eq] at hok
    rw [hok, Nat.zero_testBit] at hacc
    exact Bool.false_ne_true hacc
  | i+1, acc, hok, hacc, hmatch => by
    rw [chunkFilter] at hok
    by_cases hz : (acc == 0) = true
    · rw [beq_iff_eq] at hz
      rw [hz, Nat.zero_testBit] at hacc
      exact Bool.false_ne_true hacc
    · rw [ite_eq_right hz] at hok
      dsimp only at hok
      have hc_bit : (((chunk >>> i) &&& ((1 <<< len) - 1)).testBit r) = chunk.testBit (r + i) := by
        rw [shiftOne, Nat.testBit_and, Nat.testBit_two_pow_sub_one, decide_eq_true hr,
          Bool.and_true, Nat.testBit_shiftRight, add_comm]
      have hclt : ((chunk >>> i) &&& ((1 <<< len) - 1)) < 2^len := by
        rw [shiftOne, Nat.and_two_pow_sub_one_eq_mod]
        exact Nat.mod_lt _ (Nat.two_pow_pos len)
      have hstep : (acc &&& (if v.testBit i = true then (chunk >>> i) &&& ((1 <<< len) - 1)
          else ((1 <<< len) - 1) - ((chunk >>> i) &&& ((1 <<< len) - 1)))).testBit r = true := by
        rw [Nat.testBit_and, hacc, Bool.true_and]
        have hm := hmatch i (Nat.lt_succ_self i)
        cases hv : v.testBit i
        · rw [ite_eq_right (by decide)]
          have hcomp := testBit_complement hclt hr
          rw [← shiftOne] at hcomp
          rw [hcomp, hc_bit, hm.2 hv]; rfl
        · rw [ite_eq_left rfl, hc_bit, hm.1 hv]
      exact chunkFilter_false hr hok hstep (fun j hj => hmatch j (Nat.lt_succ_of_lt hj))

private theorem checkWindows_at {W k L u v : ℕ} :
    ∀ {n j0 j : ℕ},
      checkWindows W k L u v n j0 = true → j0 ≤ j → j < j0 + n →
      let len := min W (L - j * W)
      let maskLen := (1 <<< len) - 1
      let chunk :=
        if j = 0 then (u &&& maskLen) <<< k
        else (u >>> (j * W - k)) &&& ((1 <<< (len + k)) - 1)
      chunkFilter len maskLen chunk v k maskLen = true
  | 0, _, _, _, hj0, hj1 => by omega
  | n+1, j0, j, hok, hj0, hj1 => by
    rw [checkWindows, Bool.and_eq_true] at hok
    rcases Nat.eq_or_lt_of_le hj0 with rfl | hlt
    · exact hok.1
    · exact checkWindows_at hok.2 hlt (by omega)

theorem maskZeroFast_sound {D w u v W : ℕ} (h : maskZeroFast D w u v W = true) :
    mask D w u v (min 44 w) = 0 := by
  let k := min 44 w
  let s := w - k
  let L := D - s
  let chunks := (L + W - 1) / W
  change (decide (0 < k ∧ k ≤ W ∧ s ≤ D) &&
    decide ((v &&& ((1 <<< k) - 1)) ≠ 0) &&
    checkWindows W k L u v chunks 0) = true at h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hk0, hkW, hsD⟩, hvne⟩, hwin⟩ := h
  have hW0 : 0 < W := lt_of_lt_of_le hk0 hkW
  have hkw : k ≤ w := min_le_right 44 w
  apply Nat.eq_of_testBit_eq
  intro b
  rw [Nat.zero_testBit]
  by_contra hnb
  have hb : (mask D w u v k).testBit b = true := by
    cases htb : (mask D w u v k).testBit b
    · exact False.elim (hnb htb)
    · rfl
  obtain ⟨hbD, hall⟩ := mask_bit_implies hb
  by_cases hbs : b < s
  · have hex : ∃ i < k, v.testBit i = true := by
      by_contra hno
      apply hvne
      apply Nat.eq_of_testBit_eq
      intro i
      rw [shiftOne, Nat.testBit_and, Nat.testBit_two_pow_sub_one, Nat.zero_testBit]
      by_cases hik : i < k
      · rw [decide_eq_true hik, Bool.and_true]
        cases hvi : v.testBit i
        · rfl
        · exact False.elim (hno ⟨i, hik, hvi⟩)
      · rw [decide_eq_false hik, Bool.and_false]
    obtain ⟨i, hik, hvi⟩ := hex
    have hwi := ((hall i hik).1 hvi).1
    omega
  · let pos := b - s
    have hposL : pos < L := by omega
    let j := pos / W
    let r := pos % W
    have hrW : r < W := Nat.mod_lt pos hW0
    have hpos_eq : j * W + r = pos := by
      rw [mul_comm]; exact Nat.div_add_mod pos W
    have hj_lt : j < chunks := by
      unfold chunks j
      apply (Nat.div_lt_iff_lt_mul hW0).mpr
      have hdiv := Nat.div_add_mod (L + W - 1) W
      have hmod := Nat.mod_lt (L + W - 1) hW0
      rw [mul_comm] at hdiv
      have hmul : L ≤ (L + W - 1) / W * W := by omega
      omega
    have hlen : r < min W (L - j * W) := lt_min hrW (by omega)
    have hcf := checkWindows_at hwin (Nat.zero_le j) (by omega : j < 0 + chunks)
    have hmask_bit : (((1 <<< min W (L - j * W)) - 1).testBit r) = true := by
      rw [shiftOne, Nat.testBit_two_pow_sub_one, decide_eq_true hlen]
    refine chunkFilter_false hlen hcf hmask_bit (fun i hik => ?_)
    have hmatch := hall i hik
    have hwi_eq : w - i = s + (k - i) := by omega
    have hchunk_bit :
        (if j = 0 then (u &&& ((1 <<< min W (L - j * W)) - 1)) <<< k
         else (u >>> (j * W - k)) &&& ((1 <<< (min W (L - j * W) + k)) - 1)).testBit (r + i) =
        (decide (w - i ≤ b) && u.testBit (b - (w - i))) := by
      split_ifs with hj0
      · have hpos_r : pos = r := by rw [← hpos_eq, hj0, zero_mul, zero_add]
        rw [Nat.testBit_shiftLeft]
        by_cases hkr : k ≤ r + i
        · have hle : w - i ≤ b := by omega
          have hsub_lt : r + i - k < min W (L - j * W) := by omega
          have hsub_eq : r + i - k = b - (w - i) := by omega
          rw [decide_eq_true hkr, Bool.true_and, decide_eq_true hle, Bool.true_and,
            shiftOne, Nat.testBit_and, Nat.testBit_two_pow_sub_one,
            decide_eq_true hsub_lt, Bool.and_true, hsub_eq]
        · have hnot : ¬ (w - i ≤ b) := by omega
          rw [decide_eq_false hkr, Bool.false_and, decide_eq_false hnot, Bool.false_and]
      · have hj1 : 1 ≤ j := Nat.pos_of_ne_zero hj0
        have hkjw : k ≤ j * W := by
          calc k ≤ W := hkW
          _ = 1 * W := (one_mul W).symm
          _ ≤ j * W := Nat.mul_le_mul_right W hj1
        have hle : w - i ≤ b := by omega
        have hri_lt : r + i < min W (L - j * W) + k := by omega
        have hidx : j * W - k + (r + i) = b - (w - i) := by omega
        rw [shiftOne, Nat.testBit_and, Nat.testBit_two_pow_sub_one,
          decide_eq_true hri_lt, Bool.and_true, Nat.testBit_shiftRight,
          decide_eq_true hle, Bool.true_and, hidx]
    constructor
    · intro hvi
      rw [hchunk_bit, Bool.and_eq_true, decide_eq_true_eq]
      exact hmatch.1 hvi
    · intro hvi
      rw [hchunk_bit]
      by_cases hle : w - i ≤ b
      · rw [decide_eq_true hle, Bool.true_and]; exact hmatch.2 hvi hle
      · rw [decide_eq_false hle, Bool.false_and]

/-- Fast screen using `>>> (D - w)` and 2 MB chunked mask elimination. -/
def screenFast (D w u : ℕ) : Bool :=
  let X := u >>> (D - w)
  decide (256 < D ∧ 0 < w ∧ 1 < X) &&
    maskZeroFast D w u X && maskZeroFast D w u (X - 1)

theorem screenFast_sound {D w u : ℕ} (h : screenFast D w u = true) :
    Stride.screen D w u = true := by
  simp only [screenFast, Stride.screen, power_eq, Nat.shiftRight_eq_div_pow,
    Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h ⊢
  exact ⟨⟨h.1.1, maskZeroFast_sound h.1.2⟩, maskZeroFast_sound h.2⟩

/-- Pre-masked row scan that skips the unused multiplication on the final group. -/
def scanFast (t H G delta : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | 1, j, u =>
    let D := cut t H j
    let w := D - (bitGuess (t - 1) + (G * t - (j + 1) * t))
    screenFast D w u
  | n+2, j, u =>
    let D := cut t H j
    let w := D - (bitGuess (t - 1) + (G * t - (j + 1) * t))
    let Dnext := cut t H (j + 1)
    let maskNext := (1 <<< Dnext) - 1
    screenFast D w u &&
      scanFast t H G delta (n + 1) (j + 1)
        (((u &&& maskNext) * (delta &&& maskNext)) &&& maskNext)

private theorem scanFast_sound {t H G delta : ℕ} (hg : 0 < G) (ht : 0 < t)
    (hz : 3^(t - 1) < 2^(bitGuess (t - 1)))
    (hd : 3^t * delta ≡ 1 [MOD 2^(cut t H 1)]) :
    ∀ {n j u : ℕ}, 1 ≤ j → u < 2^(cut t H j) →
      3^(j * t + 1) * u ≡ 1 [MOD 2^(cut t H j)] →
      scanFast t H G delta n j u = true →
      Stride.scan t H G delta n j u = true
  | 0, _, _, _, _, _, _ => rfl
  | 1, j, u, _, _, _, h => by
    rw [scanFast] at h
    rw [Stride.scan, Stride.scan, Bool.and_true]
    exact screenFast_sound h
  | n+2, j, u, hj, hu, hi, h => by
    rw [scanFast, Bool.and_eq_true] at h
    rw [Stride.scan, Bool.and_eq_true]
    refine ⟨screenFast_sound h.1, ?_⟩
    have hstep_eq :
        (((u &&& ((1 <<< cut t H (j + 1)) - 1)) * (delta &&& ((1 <<< cut t H (j + 1)) - 1))) &&&
          ((1 <<< cut t H (j + 1)) - 1)) =
        (u * delta &&& (power 2 (cut t H (j + 1)) - 1)) := by
      rw [shiftOne, power_eq, Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
        Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod]
      exact (Nat.mul_mod u delta (2^(cut t H (j + 1)))).symm
    rw [← hstep_eq]
    let m := 2^(cut t H (j + 1))
    have hdiv (k : ℕ) (hk : k ≤ j + 1) : m ∣ 2^(cut t H k) := by
      apply pow_dvd_pow
      unfold cut
      exact Nat.sub_le_sub_left (Nat.mul_le_mul_right _ (by omega)) _
    have hi' := (hi.of_dvd (hdiv j (by omega))).mul (hd.of_dvd (hdiv 1 (by omega)))
    rw [mul_mul_mul_comm, ← pow_add, one_mul,
        show j * t + 1 + t = (j + 1) * t + 1 by rw [Nat.add_mul, one_mul]; omega] at hi'
    have hnext_lt : (((u &&& ((1 <<< cut t H (j + 1)) - 1)) *
        (delta &&& ((1 <<< cut t H (j + 1)) - 1))) &&& ((1 <<< cut t H (j + 1)) - 1)) < m := by
      rw [shiftOne, Nat.and_two_pow_sub_one_eq_mod]
      exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hnext_mod : 3^((j + 1) * t + 1) *
        (((u &&& ((1 <<< cut t H (j + 1)) - 1)) *
          (delta &&& ((1 <<< cut t H (j + 1)) - 1))) &&& ((1 <<< cut t H (j + 1)) - 1))
        ≡ 1 [MOD m] := by
      rw [hstep_eq, power_eq, Nat.and_two_pow_sub_one_eq_mod]
      exact ((Nat.mod_modEq _ m).mul_left _).trans hi'
    exact scanFast_sound hg ht hz hd (by omega) hnext_lt hnext_mod h.2

/-- Fast seeded row check; avoids recomputing `3^(t - 1)`. -/
def seededFast (t H G u : ℕ) : Bool :=
  decide (0 < t ∧ 2 ≤ G ∧ G * t < H ∧ 485 * t ≤ 306 * (H - 1 - G * t)) &&
  scanFast t H G (3 * u) (G - 1) 1 u

theorem seededFast_sound {t H G u : ℕ}
    (hz : 3^(t - 1) < 2^(bitGuess (t - 1)))
    (hu : u < 2^(cut t H 1))
    (hi : 3^(t + 1) * u ≡ 1 [MOD 2^(cut t H 1)])
    (h : seededFast t H G u = true) :
    row (G * t) H G = true := by
  have hp := h
  simp only [seededFast, Bool.and_eq_true, decide_eq_true_eq] at hp
  obtain ⟨⟨ht, hg, hh, he⟩, hscan⟩ := hp
  have hd : 3^t * (3 * u) ≡ 1 [MOD 2^(cut t H 1)] := by
    rw [← mul_assoc, ← pow_succ]; exact hi
  have h1 : 3^(1 * t + 1) * u ≡ 1 [MOD 2^(cut t H 1)] := by
    simpa only [one_mul] using hi
  have hscan' := scanFast_sound (by omega : 0 < G) ht hz hd le_rfl hu h1 hscan
  apply Stride.seeded_sound hu hi
  simp only [Stride.seeded, power_eq, Bool.and_eq_true, decide_eq_true_eq]
  exact ⟨⟨ht, hg, hh, he, hz⟩, hscan'⟩

/-- Fast two-row joint check using `halfInv`, modular `powMod`, and `seededFast`. -/
def jointFast (t m H G J F : ℕ) : Bool :=
  let a := cut t H 1
  let b := cut ((m + 1) * t) J 1
  let D := max a b
  let u := halfInv (power 3 (t + 1)) D (D.log2 + 1)
  let ua := u &&& ((1 <<< a) - 1)
  let ub := u &&& ((1 <<< b) - 1)
  let v := (powMod (3 * ub) b m * ub) &&& ((1 <<< b) - 1)
  decide (0 < D) &&
    seededFast t H G ua &&
    seededFast ((m + 1) * t) J F v

theorem jointFast_sound {t m H G J F : ℕ}
    (hz₁ : 3^(t - 1) < 2^(bitGuess (t - 1)))
    (hz₂ : 3^((m + 1) * t - 1) < 2^(bitGuess ((m + 1) * t - 1)))
    (h : jointFast t m H G J F = true) :
    row (G * t) H G = true ∧ row (F * ((m + 1) * t)) J F = true := by
  simp only [jointFast, power_eq, shiftOne, Nat.and_two_pow_sub_one_eq_mod,
    Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨hd, h₁⟩, h₂⟩ := h
  let a := cut t H 1
  let b := cut ((m + 1) * t) J 1
  let D := max a b
  have ho : (3 : ℕ)^(t + 1) ≡ 1 [MOD 2] := by
    simpa only [one_pow] using (show (3 : ℕ) ≡ 1 [MOD 2] by decide).pow (t + 1)
  have hi := (halfInv_spec ho hd (D.log2 + 1)).2
  rw [min_eq_left (show D ≤ 2^(D.log2 + 1) from Nat.lt_log2_self.le)] at hi
  have ha : 2^a ∣ (2 : ℕ)^D := pow_dvd_pow _ (le_max_left _ _)
  have hb : 2^b ∣ (2 : ℕ)^D := pow_dvd_pow _ (le_max_right _ _)
  let u := halfInv (3^(t + 1)) D (D.log2 + 1)
  refine ⟨seededFast_sound hz₁ (Nat.mod_lt _ (Nat.two_pow_pos _)) ?_ h₁,
    seededFast_sound hz₂ (Nat.mod_lt _ (Nat.two_pow_pos _)) ?_ h₂⟩
  · exact ((Nat.mod_modEq u (2^a)).mul_left _).trans (hi.of_dvd ha)
  · have hv_eq : (powMod (3 * (u % 2^b)) b m * (u % 2^b)) % 2^b ≡ (3 * u)^m * u [MOD 2^b] := by
      have hp := (powMod_spec (3 * (u % 2^b)) b m).trans
        (((Nat.mod_modEq u (2^b)).mul_left 3).pow m)
      exact (Nat.mod_modEq _ _).trans (hp.mul (Nat.mod_modEq u (2^b)))
    exact (hv_eq.mul_left _).trans ((Stride.multiple hi m).of_dvd hb)

private theorem pow3_lt_pow2 {a b : ℕ}
    (h : (a : ℝ) * Real.log 3 < (b : ℝ) * Real.log 2) : 3^a < 2^b := by
  have h1 : Real.log ((3 : ℝ)^a) < Real.log ((2 : ℝ)^b) := by
    rw [Real.log_pow, Real.log_pow]; exact h
  have h2 : ((3 : ℝ)^a) < ((2 : ℝ)^b) :=
    (Real.log_lt_log_iff (by positivity) (by positivity)).mp h1
  exact_mod_cast h2

private theorem bg_row1 : 3^(227803023 - 1) < 2^(bitGuess (227803023 - 1)) := by
  have heq : bitGuess (227803023 - 1) = 361059248 := by decide
  rw [heq]
  obtain ⟨hl2, _, _, hu3⟩ := Cycles.log_two_three_55
  apply pow3_lt_pow2
  norm_num at hl2 hu3 ⊢
  linarith

private theorem bg_row2 :
    3^((2 + 1) * 227803023 - 1) < 2^(bitGuess ((2 + 1) * 227803023 - 1)) := by
  have heq : bitGuess ((2 + 1) * 227803023 - 1) = 1083177746 := by decide
  rw [heq]
  obtain ⟨hl2, _, _, hu3⟩ := Cycles.log_two_three_55
  apply pow3_lt_pow2
  norm_num at hl2 hu3 ⊢
  linarith

/-- Optimized drop-in target matching `Trade.strideTarget`. -/
def strideTargetFast : Bool :=
  jointFast 227803023 2 1500075522 5 3133408308 3

/-- Direct `stage30` theorem using `strideTargetFast = true` (zero edits to `StrideTarget.lean`). -/
theorem stage30Fast (p : Trade.Plan 532742806 26 1944166983)
    (test : strideTargetFast = true) :
    Trade.Plan 532742806 30 6577650811 := by
  obtain ⟨a, b⟩ := jointFast_sound (t := 227803023) (m := 2)
    (H := 1500075522) (G := 5) (J := 3133408308) (F := 3) bg_row1 bg_row2 test
  have q : Trade.Plan 532742806 28 3444242504 :=
    Trade.Plan.join (e := 532742806) (t := 306 * 1139015115) (r := 26) (s := 2)
      (P := 1944166983) (K := 1500075521) p (Trade.Plan.ofPair a) (by decide +kernel)
  exact Trade.Plan.join (e := 532742806) (t := 306 * 2050227207) (r := 28) (s := 2)
    (P := 3444242504) (K := 3133408307) q (Trade.Plan.ofPair b) (by decide +kernel)

#print axioms halfInv_spec
#print axioms maskZeroFast_sound
#print axioms jointFast_sound
#print axioms stage30Fast
end Suffix.StrideFast
