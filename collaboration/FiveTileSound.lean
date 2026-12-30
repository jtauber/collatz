import FiveRuns
import FiveTileCheck
import QuadRectSound
import RunBridge

/-!
# Soundness of `FiveTile` (4D bit-packed 5-run checker with fractional cutoff)

Proves that passing `FiveTile.checkTail` + `FiveTile.groupFive` (or `m1`-sliced
`FiveTile.groupFiveHeader` + `FiveTile.groupFiveSlice` shards), together with upper caps
`P2, P3, P4` on 2, 3, and 4 runs below `C * 2 ^ B`, certifies
`∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K`
using only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`).
-/
namespace FiveTile
open Cycles Terras Top2p PackedTriple WindowTriple QuadRect Suffix FiveRuns RunBridge
set_option maxHeartbeats 4000000
set_option maxRecDepth 20000

-- =============================================================================
-- Part 1: Soundness of `v2Fast`, `step5Fast`, `count5Ok`, `recoverOk`, `checkTail`
-- =============================================================================

lemma v2Fast_dvd (fuel : ℕ) : ∀ n, 2 ^ v2Fast fuel n ∣ n := by
  induction fuel with
  | zero => intro n; simp [v2Fast]
  | succ fuel ih =>
    intro n
    unfold v2Fast
    by_cases h : n % 2 = 0
    · have hb : (n % 2 == 0) = true := by simp [h]
      simp only [hb, ↓reduceIte]
      rw [add_comm 1, pow_succ']
      have hdiv := ih (n / 2)
      have hn : n = 2 * (n / 2) := by omega
      conv_rhs => rw [hn]
      exact Nat.mul_dvd_mul_left 2 hdiv
    · have hb : (n % 2 == 0) = false := by simp [h]
      simp only [hb, Bool.false_eq_true, ↓reduceIte, pow_zero]
      exact one_dvd n

lemma v2Fast_eq_padicValNat {fuel n : ℕ} (hodd : (n >>> v2Fast fuel n) % 2 = 1) :
    padicValNat 2 n = v2Fast fuel n := by
  set k := v2Fast fuel n
  have hdvd : 2 ^ k ∣ n := v2Fast_dvd fuel n
  have hsh : n >>> k = n / 2 ^ k := Nat.shiftRight_eq_div_pow n k
  rw [hsh] at hodd
  have hmul : 2 ^ k * (n / 2 ^ k) = n := Nat.mul_div_cancel' hdvd
  have ht_ne : n / 2 ^ k ≠ 0 := by omega
  have hnd : ¬ 2 ∣ (n / 2 ^ k) := by rw [Nat.dvd_iff_mod_eq_zero]; omega
  have he := Nat.maxPowDvdDiv_of_pow_mul_eq
    (show 2 ^ k * (n / 2 ^ k) ≠ 0 by positivity) rfl hnd
  rw [hmul] at he
  exact congrArg Prod.fst he

lemma step5Fast_sound {fuel x k x' : ℕ} (h : step5Fast fuel x = (true, k, x')) :
    RunBridge.rise x = k ∧ RunBridge.valley x = x' := by
  unfold step5Fast at h
  dsimp only at h
  set y := x + 1
  set k0 := v2Fast fuel y
  set r := y >>> k0
  by_cases hr : r % 2 = 1
  · have hrb : (r % 2 != 1) = false := by simp [hr]
    simp only [hrb, Bool.false_eq_true, ↓reduceIte] at h
    set prod := 3 ^ k0 * r
    by_cases hp : prod ≤ 1
    · simp only [hp, ↓reduceIte] at h; cases h
    · simp only [hp, ↓reduceIte] at h
      set z := prod - 1
      set l0 := v2Fast fuel z
      set x1 := z >>> l0
      by_cases hx1 : x1 % 2 = 1
      · have hx1b : (x1 % 2 != 1) = false := by simp [hx1]
        simp only [hx1b, Bool.false_eq_true, ↓reduceIte, Prod.mk.injEq] at h
        obtain ⟨-, hk_eq, hx'_eq⟩ := h
        have hrise : RunBridge.rise x = k0 := by
          unfold RunBridge.rise
          exact v2Fast_eq_padicValNat hr
        have hr_div : r = y / 2 ^ k0 := Nat.shiftRight_eq_div_pow y k0
        have hz_val : padicValNat 2 z = l0 := v2Fast_eq_padicValNat hx1
        have hx1_div : x1 = z / 2 ^ l0 := Nat.shiftRight_eq_div_pow z l0
        refine ⟨hrise.trans hk_eq, ?_⟩
        unfold RunBridge.valley
        dsimp only
        rw [hrise, ← hr_div]
        change z / 2 ^ padicValNat 2 z = x'
        rw [hz_val, ← hx1_div, hx'_eq]
      · have hx1b : (x1 % 2 != 1) = true := by simp; omega
        simp only [hx1b, ↓reduceIte] at h; cases h
  · have hrb : (r % 2 != 1) = true := by simp; omega
    simp only [hrb, ↓reduceIte] at h; cases h

lemma countFastOk_sound {fuel : ℕ} :
    ∀ steps K x, countFastOk fuel steps K x = true → RunBridge.count steps x ≤ K := by
  intro steps
  induction steps with
  | zero =>
    intro K x _
    simp [RunBridge.count]
  | succ steps ih =>
    cases steps with
    | zero =>
      intro K x h
      unfold countFastOk at h
      simp only [decide_eq_true_eq, beq_iff_eq] at h
      have hrise : RunBridge.rise x = v2Fast fuel (x + 1) := v2Fast_eq_padicValNat h.1
      simp only [RunBridge.count, add_zero, hrise]
      exact h.2
    | succ steps =>
      intro K x h
      unfold countFastOk at h
      match hs : step5Fast fuel x with
      | (ok, k, x') =>
        rw [hs] at h
        dsimp only at h
        cases ok with
        | false => simp at h
        | true =>
          simp only [Bool.not_true, Bool.false_or, decide_eq_true_eq] at h
          by_cases hk : K < k
          · simp [hk] at h
          · simp only [hk, ↓reduceIte] at h
            obtain ⟨hrise, hval⟩ := step5Fast_sound hs
            have hrec := ih (K - k) x' h
            rw [RunBridge.count, hrise, hval]
            omega

lemma count5Ok_sound {fuel K x : ℕ} (h : count5Ok fuel K x = true) :
    RunBridge.count 5 x ≤ K :=
  countFastOk_sound 5 K x h

lemma okOrWhitelisted_sound {wl : List ℕ} {fuel K x : ℕ}
    (h : okOrWhitelisted wl fuel K x = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  unfold okOrWhitelisted at h
  simp only [Bool.or_eq_true, List.any_eq_true, beq_iff_eq] at h
  rcases h with ⟨y, hy, rfl⟩ | hcnt
  · exact .inr hy
  · exact .inl (count5Ok_sound hcnt)

lemma recoverAux_sound {wl : List ℕ} {lim K fuel : ℕ} :
    ∀ rem k cur, recoverAux wl lim K fuel rem k cur = true →
      ∀ j r, j < rem → cur = 3 ^ j * r → r % 2 = 1 → 2 ^ (k + j) * r ≤ lim →
        RunBridge.count 5 (2 ^ (k + j) * r - 1) ≤ K ∨ (2 ^ (k + j) * r - 1) ∈ wl := by
  intro rem
  induction rem with
  | zero => intro _ _ _ _ _ hj; omega
  | succ rem ih =>
    intro k cur h j r hj hcur hr hlim
    unfold recoverAux at h
    dsimp only at h
    have hokHere : (if (cur % 2 == 1 && decide (cur <<< k ≤ lim)) = true then
        okOrWhitelisted wl fuel K ((cur <<< k) - 1) else true) = true := by
      cases h1 : (if (cur % 2 == 1 && decide (cur <<< k ≤ lim)) = true then
          okOrWhitelisted wl fuel K ((cur <<< k) - 1) else true)
      · rw [h1] at h; simp at h
      · rfl
    cases j with
    | zero =>
      simp only [pow_zero, one_mul] at hcur
      rw [hcur] at hokHere
      simp only [add_zero] at hlim ⊢
      have hsh : r <<< k = 2 ^ k * r := by rw [Nat.shiftLeft_eq, mul_comm]
      have hcond : (r % 2 == 1 && decide (r <<< k ≤ lim)) = true := by
        simp [hr, hsh, hlim]
      rw [hcond] at hokHere
      simp only [↓reduceIte, hsh] at hokHere
      exact okOrWhitelisted_sound hokHere
    | succ j =>
      have hrem_ne : rem ≠ 0 := by omega
      have hrem_b : (rem == 0) = false := by simp [hrem_ne]
      have hdiv3 : cur % 3 = 0 := by
        rw [hcur, pow_succ', mul_assoc]; exact Nat.mul_mod_right 3 _
      have hdiv3_b : (cur % 3 != 0) = false := by simp [hdiv3]
      have hq : cur / 3 = 3 ^ j * r := by
        rw [hcur, pow_succ', mul_assoc]
        exact Nat.mul_div_right _ (by decide)
      rw [hokHere] at h
      simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, hrem_b, hdiv3_b] at h
      have hres := ih (k + 1) (cur / 3) h j r (by omega) hq hr
        (by rwa [show k + 1 + j = k + (j + 1) by omega])
      rwa [show k + 1 + j = k + (j + 1) by omega] at hres

lemma rejectOrRecover_sound {wl : List ℕ} {a b C B K fuel T val k r x : ℕ}
    (h : rejectOrRecover wl a b (C <<< B) K fuel T val = true)
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r)
    (hx : x < C * 2 ^ B) (hval : val = 3 ^ (k - a) * r) (hz : 3 ^ (k - a) * r ≤ T) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  unfold rejectOrRecover at h
  simp only [Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at h
  have hr0 : 0 < r := by omega
  have hval_pos : 0 < val := by rw [hval]; positivity
  rcases h with (h0 | hgt) | hrec
  · omega
  · omega
  · unfold recoverOk at hrec
    have hlim : 2 ^ (a + (k - a)) * r ≤ C <<< B := by
      rw [Nat.add_sub_of_le ha, ← hxr, Nat.shiftLeft_eq]
      omega
    have hcnt := recoverAux_sound (b - a + 1) a val hrec (k - a) r (by omega) hval hr hlim
    rw [Nat.add_sub_of_le ha, ← hxr, Nat.add_sub_cancel] at hcnt
    exact hcnt

lemma checkTail_sound {wl : List ℕ} {C B K fuel x : ℕ}
    (h : checkTail wl C B K fuel = true) (hx : x % 2 = 1) (hxs : x < C * 2 ^ B)
    (hk : B < RunBridge.rise x) : RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  have hdvd : 2 ^ (B + 1) ∣ x + 1 := by
    have hagr := (RunBridge.agree hx 0).1
    rw [start_zero] at hagr
    have hblk := (FullModulus.block_data hx 0).2.1
    rw [start_zero, ← hagr] at hblk
    exact dvd_trans (pow_dvd_pow 2 (by omega : B + 1 ≤ RunBridge.rise x)) hblk
  obtain ⟨t, ht⟩ := hdvd
  have ht_pos : 1 ≤ t := by
    by_contra! h0; rw [show t = 0 by omega, mul_zero] at ht; omega
  have ht_le : t ≤ C / 2 := by
    have h1 : (t * 2) * 2 ^ B ≤ C * 2 ^ B := by
      have : 2 ^ (B + 1) * t ≤ C * 2 ^ B := by omega
      rw [pow_succ] at this; linarith
    have h2 : t * 2 ≤ C := Nat.le_of_mul_le_mul_right h1 (Nat.two_pow_pos B)
    omega
  unfold checkTail at h
  simp only [List.all_eq_true, List.mem_range] at h
  have hok := h (t - 1) (by omega)
  rw [Nat.sub_add_cancel ht_pos, Nat.shiftLeft_eq, mul_comm t (2 ^ (B + 1)), ← ht,
      Nat.add_sub_cancel] at hok
  exact okOrWhitelisted_sound hok

-- =============================================================================
-- Part 2: `liveBoth`, 5-run rearrangement, and slim-lane truncation
-- =============================================================================

lemma liveBoth_survives {z valid w aTop kDiff aShared needA1 pos target : ℕ}
    (hk : kDiff ≤ w) (ha1 : aTop >>> kDiff = aShared) (ha2 : (aTop - 1) >>> kDiff = aShared)
    (htarg : target = aTop ∨ (needA1 ≠ 0 ∧ target = aTop - 1))
    (hv : valid.testBit (pos + w) = true)
    (hbits : ∀ i < w, z.testBit (pos + i) = target.testBit i) :
    (liveBoth z valid w aTop kDiff aShared needA1).testBit pos = true := by
  have htarg_sh : target >>> kDiff = aShared := by
    rcases htarg with rfl | ⟨-, rfl⟩
    · exact ha1
    · exact ha2
  have hlive : (liveTop z target w valid).testBit pos = true :=
    Top2p.liveTop_survives hv hbits
  have hsp : liveTop z target w valid =
      liveTop z target kDiff (liveTop z aShared (w - kDiff) valid) := by
    have := Top2p.liveTop_split z target (w - kDiff) kDiff valid
    rw [Nat.sub_add_cancel hk, htarg_sh] at this
    exact this
  rw [hsp] at hlive
  unfold liveBoth
  set sh := liveTop z aShared (w - kDiff) valid
  have hsh_ne : sh ≠ 0 := by
    intro h0; rw [h0] at hlive
    cases kDiff with
    | zero => simp [liveTop] at hlive
    | succ k => simp [liveTop] at hlive
  have hsh_b : (sh == 0) = false := by simp [hsh_ne]
  simp only [hsh_b, Bool.false_eq_true, ↓reduceIte, Nat.testBit_or]
  rcases htarg with rfl | ⟨hne, rfl⟩
  · rw [hlive, Bool.true_or]
  · have hnb : (needA1 == 0) = false := by simp [hne]
    simp only [hnb, Bool.false_eq_true, ↓reduceIte, hlive, Bool.or_true]

/-- Algebraic rearrangement from `five_condition` to the `(x0, x1, x2, u3)` shift form. -/
lemma rearrange_five {E u0 u1 u2 u3 x0 x1 x2 z q1 d2 d3 d4 : ℕ}
    (hx0 : x0 + u1 ≡ u0 [MOD 2 ^ E]) (hx1 : x1 + u2 ≡ u1 [MOD 2 ^ E])
    (hx2 : x2 + u3 ≡ u2 [MOD 2 ^ E])
    (heq : z + u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) + u3 * 2 ^ (q1 + d4) ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3) [MOD 2 ^ E]) :
    z + (x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 ≡ u0 [MOD 2 ^ E] := by
  have h1 : (x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 +
      (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3)) =
      (x0 + u1) * 2 ^ q1 + (x1 + u2) * 2 ^ (q1 + d2) + (x2 + u3) * 2 ^ (q1 + d3) +
        u3 * 2 ^ (q1 + d4) := by
    rw [pow_add 2 q1 d2, pow_add 2 q1 d3, pow_add 2 q1 d4]; ring
  have h2 : (x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 +
      (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3)) ≡
      u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) + u3 * 2 ^ (q1 + d4) [MOD 2 ^ E] := by
    rw [h1]
    exact (((hx0.mul_right _).add (hx1.mul_right _)).add (hx2.mul_right _)).add_right _
  have h3 : (z + (x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1) +
      (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3)) ≡
      u0 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3)) [MOD 2 ^ E] := by
    calc
      (z + (x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1) +
          (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3))
          = z + ((x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 +
              (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3))) := by ring
      _ ≡ z + (u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) +
              u3 * 2 ^ (q1 + d4)) [MOD 2 ^ E] := h2.add_left z
      _ = z + u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) + u3 * 2 ^ (q1 + d4) := by ring
      _ ≡ u0 + u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3) [MOD 2 ^ E] := heq
      _ = u0 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) + u3 * 2 ^ (q1 + d3)) := by ring
  exact Nat.ModEq.add_right_cancel' _ h3

private lemma zero_term_pow {p s u e : ℕ} (hu : 2 ^ s ∣ u) (he : p ≤ s + e) :
    u * 2 ^ e ≡ 0 [MOD 2 ^ p] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  apply dvd_trans (pow_dvd_pow 2 he)
  rw [pow_add]
  exact Nat.mul_dvd_mul_right hu _

/-- Slim-lane truncation decomposition for the 5-term 3D tile sum. -/
lemma slim_trunc_5 {p shLow x0 x1 u2 u3 d2_0 d3_0 d4_0 i2 i3 i4 : ℕ}
    (hsh : shLow ≤ p) (hi2 : i2 < 8) (hi3 : i3 < 8) (hi4 : i4 < 8) (hu3 : u3 < 2 ^ p) :
    let M := 2 ^ p
    let pEff := p - shLow
    let negU3 := (M - u3) % M
    let t0 := x0 >>> shLow
    let t1 := ((x1 <<< d2_0) % M) >>> shLow
    let t2 := ((u2 <<< d3_0) % M) >>> shLow
    let t3 := ((negU3 <<< d3_0) % M) >>> shLow
    let t4 := ((u3 <<< d4_0) % M) >>> shLow
    let x2 := (u2 + M - u3) % M
    let Xslim := (t0 + t1 * 2 ^ i2 + t2 * 2 ^ i3 + t3 * 2 ^ i3 + t4 * 2 ^ i4) % 2 ^ pEff
    ∃ rem, rem < 5 * 2 ^ (shLow + 7) ∧ (shLow = 0 → rem = 0) ∧
      x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) + u3 * 2 ^ (d4_0 + i4) ≡
        2 ^ shLow * Xslim + rem [MOD M] := by
  intro M pEff negU3 t0 t1 t2 t3 t4 x2 Xslim
  have hdiv_mod (A : ℕ) : A = 2 ^ shLow * (A >>> shLow) + A % 2 ^ shLow := by
    rw [Nat.shiftRight_eq_div_pow]; exact (Nat.div_add_mod A (2 ^ shLow)).symm
  set r0 := x0 % 2 ^ shLow
  set r1 := ((x1 <<< d2_0) % M) % 2 ^ shLow
  set r2 := ((u2 <<< d3_0) % M) % 2 ^ shLow
  set r3 := ((negU3 <<< d3_0) % M) % 2 ^ shLow
  set r4 := ((u3 <<< d4_0) % M) % 2 ^ shLow
  set rem := r0 + r1 * 2 ^ i2 + r2 * 2 ^ i3 + r3 * 2 ^ i3 + r4 * 2 ^ i4
  have hlt (r i : ℕ) (hr : r < 2 ^ shLow) (hi : i < 8) : r * 2 ^ i < 2 ^ (shLow + 7) := by
    calc
      r * 2 ^ i < 2 ^ shLow * 2 ^ i := Nat.mul_lt_mul_of_pos_right hr (Nat.two_pow_pos i)
      _ = 2 ^ (shLow + i) := (pow_add 2 shLow i).symm
      _ ≤ 2 ^ (shLow + 7) := Nat.pow_le_pow_right (by decide) (by omega)
  have hrem_lt : rem < 5 * 2 ^ (shLow + 7) := by
    have h0 : r0 < 2 ^ (shLow + 7) := by
      calc r0 < 2 ^ shLow := Nat.mod_lt _ (Nat.two_pow_pos _)
        _ ≤ 2 ^ (shLow + 7) := Nat.pow_le_pow_right (by decide) (by omega)
    have h1 := hlt r1 i2 (Nat.mod_lt _ (Nat.two_pow_pos _)) hi2
    have h2 := hlt r2 i3 (Nat.mod_lt _ (Nat.two_pow_pos _)) hi3
    have h3 := hlt r3 i3 (Nat.mod_lt _ (Nat.two_pow_pos _)) hi3
    have h4 := hlt r4 i4 (Nat.mod_lt _ (Nat.two_pow_pos _)) hi4
    omega
  have hrem0 : shLow = 0 → rem = 0 := by
    intro h0; subst h0
    simp [rem, r0, r1, r2, r3, r4, Nat.mod_one]
  refine ⟨rem, hrem_lt, hrem0, ?_⟩
  have hx2_mod : x2 ≡ u2 + negU3 [MOD M] := by
    unfold x2 negU3 M
    have : u2 + 2 ^ p - u3 = u2 + (2 ^ p - u3) := by omega
    rw [this]
    exact (Nat.mod_modEq _ _).trans (Nat.ModEq.add_left u2 (Nat.mod_modEq _ _).symm)
  have hsh_mod : ∀ A, 2 ^ shLow * (A % 2 ^ pEff) ≡ 2 ^ shLow * A [MOD M] := by
    intro A
    have hM : M = 2 ^ shLow * 2 ^ pEff := by
      unfold M pEff; rw [← pow_add, Nat.add_sub_of_le hsh]
    rw [Nat.ModEq, hM, Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, Nat.mod_mod]
  have hm1 : x1 * 2 ^ (d2_0 + i2) ≡ (2 ^ shLow * t1 + r1) * 2 ^ i2 [MOD M] := by
    rw [← hdiv_mod ((x1 <<< d2_0) % M), pow_add, ← mul_assoc, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).symm.mul_right _
  have hm2 : u2 * 2 ^ (d3_0 + i3) ≡ (2 ^ shLow * t2 + r2) * 2 ^ i3 [MOD M] := by
    rw [← hdiv_mod ((u2 <<< d3_0) % M), pow_add, ← mul_assoc, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).symm.mul_right _
  have hm3 : negU3 * 2 ^ (d3_0 + i3) ≡ (2 ^ shLow * t3 + r3) * 2 ^ i3 [MOD M] := by
    rw [← hdiv_mod ((negU3 <<< d3_0) % M), pow_add, ← mul_assoc, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).symm.mul_right _
  have hm4 : u3 * 2 ^ (d4_0 + i4) ≡ (2 ^ shLow * t4 + r4) * 2 ^ i4 [MOD M] := by
    rw [← hdiv_mod ((u3 <<< d4_0) % M), pow_add, ← mul_assoc, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).symm.mul_right _
  have hsum : x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) + u3 * 2 ^ (d4_0 + i4) ≡
      (2 ^ shLow * t0 + r0) + (2 ^ shLow * t1 + r1) * 2 ^ i2 +
      (2 ^ shLow * t2 + r2) * 2 ^ i3 + (2 ^ shLow * t3 + r3) * 2 ^ i3 +
      (2 ^ shLow * t4 + r4) * 2 ^ i4 [MOD M] := by
    have h0 : x0 = 2 ^ shLow * t0 + r0 := hdiv_mod x0
    have hx2' : x2 * 2 ^ (d3_0 + i3) ≡ u2 * 2 ^ (d3_0 + i3) + negU3 * 2 ^ (d3_0 + i3) [MOD M] := by
      rw [← add_mul]; exact hx2_mod.mul_right _
    calc
      x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) + u3 * 2 ^ (d4_0 + i4)
          ≡ x0 + x1 * 2 ^ (d2_0 + i2) + (u2 * 2 ^ (d3_0 + i3) + negU3 * 2 ^ (d3_0 + i3)) +
              u3 * 2 ^ (d4_0 + i4) [MOD M] := ((hx2'.add_left _).add_right _)
      _ = x0 + x1 * 2 ^ (d2_0 + i2) + u2 * 2 ^ (d3_0 + i3) + negU3 * 2 ^ (d3_0 + i3) +
              u3 * 2 ^ (d4_0 + i4) := by ring
      _ ≡ (2 ^ shLow * t0 + r0) + (2 ^ shLow * t1 + r1) * 2 ^ i2 +
            (2 ^ shLow * t2 + r2) * 2 ^ i3 + (2 ^ shLow * t3 + r3) * 2 ^ i3 +
            (2 ^ shLow * t4 + r4) * 2 ^ i4 [MOD M] := by
          rw [← h0]
          exact ((((Nat.ModEq.refl x0).add hm1).add hm2).add hm3).add hm4
  have hcol : (2 ^ shLow * t0 + r0) + (2 ^ shLow * t1 + r1) * 2 ^ i2 +
      (2 ^ shLow * t2 + r2) * 2 ^ i3 + (2 ^ shLow * t3 + r3) * 2 ^ i3 +
      (2 ^ shLow * t4 + r4) * 2 ^ i4 =
      2 ^ shLow * (t0 + t1 * 2 ^ i2 + t2 * 2 ^ i3 + t3 * 2 ^ i3 + t4 * 2 ^ i4) + rem := by
    unfold rem; ring
  rw [hcol] at hsum
  exact hsum.trans ((hsh_mod _).symm.add_right rem)

/-- Slim-lane truncation decomposition for the 4-term 2D tile sum (Subcase `3g`). -/
lemma slim_trunc_4 {p shLow x0 x1 u2 u3 d2_0 d3_0 i2 i3 : ℕ}
    (hsh : shLow ≤ p) (hi2 : i2 < 8) (hi3 : i3 < 8) (hu3 : u3 < 2 ^ p) :
    let M := 2 ^ p
    let pEff := p - shLow
    let negU3 := (M - u3) % M
    let t0 := x0 >>> shLow
    let t1 := ((x1 <<< d2_0) % M) >>> shLow
    let t2 := ((u2 <<< d3_0) % M) >>> shLow
    let t3 := ((negU3 <<< d3_0) % M) >>> shLow
    let x2 := (u2 + M - u3) % M
    let Xslim := (t0 + t1 * 2 ^ i2 + t2 * 2 ^ i3 + t3 * 2 ^ i3) % 2 ^ pEff
    ∃ rem, rem < 5 * 2 ^ (shLow + 7) ∧ (shLow = 0 → rem = 0) ∧
      x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) ≡
        2 ^ shLow * Xslim + rem [MOD M] := by
  intro M pEff negU3 t0 t1 t2 t3 x2 Xslim
  have h5 := slim_trunc_5 (p := p) (shLow := shLow) (x0 := x0) (x1 := x1) (u2 := u2) (u3 := u3)
    (d2_0 := d2_0) (d3_0 := d3_0) (d4_0 := p) (i2 := i2) (i3 := i3) (i4 := 0)
    hsh hi2 hi3 (by decide) hu3
  dsimp only at h5
  have ht4 : ((u3 <<< p) % 2 ^ p) >>> shLow = 0 := by
    rw [Nat.shiftLeft_eq, Nat.mul_mod_left]; simp
  obtain ⟨rem, hlt, h0, hmod⟩ := h5
  rw [ht4, zero_mul, add_zero] at hmod
  have hu3p : u3 * 2 ^ (p + 0) ≡ 0 [MOD 2 ^ p] := by
    rw [add_zero]; exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left _ _)
  have hmod' : x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) ≡
      2 ^ shLow * Xslim + rem [MOD M] := by
    calc
      x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3)
          = x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) + 0 := (add_zero _).symm
      _ ≡ x0 + x1 * 2 ^ (d2_0 + i2) + x2 * 2 ^ (d3_0 + i3) + u3 * 2 ^ (p + 0) [MOD M] :=
          hu3p.symm.add_left _
      _ ≡ 2 ^ shLow * Xslim + rem [MOD M] := hmod
  exact ⟨rem, hlt, h0, hmod'⟩

/-- Core top-`w`-bit matching lemma for slim-lane truncated sums. -/
lemma slim_top_match {p shLow bT w l1 z u0 Xexact Xslim rem needA1 : ℕ}
    (hsh : shLow ≤ bT) (hbT : bT ≤ p) (hw : w = p - bT) (hu0 : u0 < 2 ^ p)
    (haTop_gt : 1 < u0 >>> bT) (hz0 : 0 < z)
    (hmodX : Xexact ≡ 2 ^ shLow * Xslim + rem [MOD 2 ^ p])
    (hmodZ : z + Xexact * 2 ^ l1 ≡ u0 [MOD 2 ^ p])
    (herr_lt : z + rem * 2 ^ l1 < 2 ^ bT)
    (hneed0 : needA1 = 0 → z + rem * 2 ^ l1 ≤ u0 % 2 ^ bT) :
    let pEff := p - shLow
    let topX := ((Xslim <<< l1) % 2 ^ pEff) >>> (pEff - w)
    topX = u0 >>> bT ∨ (needA1 ≠ 0 ∧ topX = (u0 >>> bT) - 1) := by
  intro pEff topX
  set S := (Xslim <<< l1) % 2 ^ pEff
  set err := z + rem * 2 ^ l1
  have hS_lt : S < 2 ^ pEff := Nat.mod_lt _ (Nat.two_pow_pos _)
  have hM : 2 ^ p = 2 ^ shLow * 2 ^ pEff := by
    unfold pEff; rw [← pow_add, Nat.add_sub_of_le (hsh.trans hbT)]
  have h2S_lt : 2 ^ shLow * S < 2 ^ p := by
    rw [hM]; exact Nat.mul_lt_mul_of_pos_left hS_lt (Nat.two_pow_pos _)
  have hS_mod : 2 ^ shLow * S ≡ 2 ^ shLow * (Xslim * 2 ^ l1) [MOD 2 ^ p] := by
    unfold S
    rw [Nat.shiftLeft_eq, Nat.ModEq, hM, Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, Nat.mod_mod]
  have hsum_mod : err + 2 ^ shLow * S ≡ u0 [MOD 2 ^ p] := by
    calc
      err + 2 ^ shLow * S = z + (2 ^ shLow * S + rem * 2 ^ l1) := by unfold err; ring
      _ ≡ z + (2 ^ shLow * (Xslim * 2 ^ l1) + rem * 2 ^ l1) [MOD 2 ^ p] :=
          (hS_mod.add_right _).add_left z
      _ = z + (2 ^ shLow * Xslim + rem) * 2 ^ l1 := by ring
      _ ≡ z + Xexact * 2 ^ l1 [MOD 2 ^ p] := (hmodX.symm.mul_right _).add_left z
      _ ≡ u0 [MOD 2 ^ p] := hmodZ
  have hu0_ge : 2 * 2 ^ bT ≤ u0 := by
    have hdiv := Nat.div_add_mod u0 (2 ^ bT)
    rw [Nat.shiftRight_eq_div_pow] at haTop_gt
    have h2 : 2 * 2 ^ bT ≤ 2 ^ bT * (u0 / 2 ^ bT) := by
      rw [mul_comm (2 ^ bT)]; exact Nat.mul_le_mul_right (2 ^ bT) (by omega : 2 ≤ u0 / 2 ^ bT)
    omega
  have heq_exact : err + 2 ^ shLow * S = u0 := by
    have h1 : (err + 2 ^ shLow * S) % 2 ^ p = u0 := by
      rw [hsum_mod, Nat.mod_eq_of_lt hu0]
    by_cases hlt : err + 2 ^ shLow * S < 2 ^ p
    · rwa [Nat.mod_eq_of_lt hlt] at h1
    · have hlt2 : err + 2 ^ shLow * S < 2 ^ p + 2 ^ p := by
        have : 2 ^ bT ≤ 2 ^ p := Nat.pow_le_pow_right (by decide) hbT
        omega
      have hmod2 : (err + 2 ^ shLow * S) % 2 ^ p = err + 2 ^ shLow * S - 2 ^ p := by
        rw [Nat.mod_eq_sub_mod (by omega)]
        exact Nat.mod_eq_of_lt (by omega)
      rw [hmod2] at h1
      omega
  have hbT_split : 2 ^ bT = 2 ^ shLow * 2 ^ (pEff - w) := by
    rw [← pow_add, show shLow + (pEff - w) = bT by unfold pEff; omega]
  have htop_eq : topX = (u0 - err) / 2 ^ bT := by
    unfold topX
    change S >>> (pEff - w) = (u0 - err) / 2 ^ bT
    rw [Nat.shiftRight_eq_div_pow, hbT_split,
        show u0 - err = 2 ^ shLow * S by omega,
        Nat.mul_div_mul_left _ _ (Nat.two_pow_pos shLow)]
  have hu0_split : u0 = 2 ^ bT * (u0 / 2 ^ bT) + u0 % 2 ^ bT := (Nat.div_add_mod u0 (2 ^ bT)).symm
  have htop_u0 : u0 >>> bT = u0 / 2 ^ bT := Nat.shiftRight_eq_div_pow u0 bT
  rw [htop_eq, htop_u0]
  by_cases hle : err ≤ u0 % 2 ^ bT
  · left
    have hsub : u0 - err = 2 ^ bT * (u0 / 2 ^ bT) + (u0 % 2 ^ bT - err) := by omega
    have hrm : u0 % 2 ^ bT - err < 2 ^ bT := by
      have := Nat.mod_lt u0 (Nat.two_pow_pos bT); omega
    rw [hsub, Nat.mul_add_div (Nat.two_pow_pos bT), Nat.div_eq_of_lt hrm, add_zero]
  · right
    have hne : needA1 ≠ 0 := by intro h0; exact hle (hneed0 h0)
    refine ⟨hne, ?_⟩
    have hq_pos : 1 ≤ u0 / 2 ^ bT := by rw [← htop_u0]; omega
    have hsub : u0 - err = 2 ^ bT * (u0 / 2 ^ bT - 1) + (2 ^ bT + u0 % 2 ^ bT - err) := by
      have : 2 ^ bT * (u0 / 2 ^ bT) = 2 ^ bT * (u0 / 2 ^ bT - 1) + 2 ^ bT := by
        rw [← mul_add_one, Nat.sub_add_cancel hq_pos]
      omega
    have hrm : 2 ^ bT + u0 % 2 ^ bT - err < 2 ^ bT := by omega
    rw [hsub, Nat.mul_add_div (Nat.two_pow_pos bT), Nat.div_eq_of_lt hrm, add_zero]

-- =============================================================================
-- Part 3: `tri8Aux`, `tri234Aux`, `shiftPow2`, `TileGeom`, `U3Tree`, `buildZ`/`buildV`
-- =============================================================================

/-- Shifting a bounded `< 2^K` block into slot `i0 * W` and adding a higher block. -/
private lemma testBit_shift_add_high {A B pos K : ℕ} (hA : A < 2 ^ K)
    (hdiv : 2 ^ (pos + K) ∣ B) (k : ℕ) :
    ((A <<< pos) + B).testBit k =
      if k < pos + K then (A <<< pos).testBit k else B.testBit k := by
  obtain ⟨q, rfl⟩ := hdiv
  have h1 : A <<< pos < 2 ^ (pos + K) := by
    rw [Nat.shiftLeft_eq, pow_add, mul_comm (2 ^ pos)]
    exact Nat.mul_lt_mul_of_pos_right hA (Nat.two_pow_pos pos)
  have h2 : (A <<< pos) + 2 ^ (pos + K) * q = (A <<< pos) + (q <<< (pos + K)) := by
    rw [Nat.shiftLeft_eq (a := q), mul_comm]
  rw [h2, testBit_add_shiftLeft h1]
  by_cases h : k < pos + K
  · simp [h]
  · simp only [h, ↓reduceIte]
    rw [show 2 ^ (pos + K) * q = q <<< (pos + K) by rw [Nat.shiftLeft_eq, mul_comm],
        Nat.testBit_shiftLeft, decide_eq_true (by omega : pos + K ≤ k), Bool.true_and]

/-- Complete specification of `tri8Aux s W shiftHi n i0` multiplied by any `x < 2^(s - 7)` (or `x = 1`). -/
lemma tri8Aux_mul_spec {s W x : ℕ} (shiftHi : Bool) (hs : 8 ≤ s) (hW : 8 * s ≤ W)
    (hx : x * 2 ^ (if shiftHi then 7 else 0) < 2 ^ s) :
    ∀ n i0, i0 + n ≤ 8 →
      let T := tri8Aux s W shiftHi n i0
      2 ^ (i0 * W) ∣ T ∧ T < 2 ^ ((i0 + n) * W) ∧
      (∀ iHi iLo e, i0 ≤ iHi → iHi < i0 + n → iLo < 8 → e < s →
        (T * x).testBit (iHi * W + iLo * s + e) =
          (decide (iLo < iHi) &&
            (if shiftHi then decide (iHi ≤ e) && x.testBit (e - iHi) else x.testBit e))) := by
  intro n
  induction n with
  | zero =>
    intro i0 _
    refine ⟨dvd_zero _, by simp [tri8Aux], ?_⟩
    intro _ _ _ h1 h2; omega
  | succ n ih =>
    intro i0 hle
    have hih := ih (i0 + 1) (by omega)
    dsimp only at hih ⊢
    obtain ⟨hdvdR, hltR, hbitR⟩ := hih
    set R := tri8Aux s W shiftHi n (i0 + 1)
    set sh := if shiftHi then i0 else 0
    set pos := i0 * W + sh
    have hi0_le7 : i0 ≤ 7 := by omega
    have hsh_le : sh ≤ (if shiftHi then 7 else 0) := by unfold sh; split <;> omega
    have hx_sh : x * 2 ^ sh < 2 ^ s := by
      calc
        x * 2 ^ sh ≤ x * 2 ^ (if shiftHi then 7 else 0) :=
          Nat.mul_le_mul_left x (Nat.pow_le_pow_right (by decide) hsh_le)
        _ < 2 ^ s := hx
    have hx_lt : x < 2 ^ s := by
      have : 1 ≤ 2 ^ sh := Nat.two_pow_pos sh
      nlinarith
    have hrow_lt : stripes s i0 < 2 ^ (i0 * s) := stripes_lt s i0 (by omega)
    have hpos_fit : i0 * s + sh ≤ W := by
      have h1 : i0 * s ≤ 7 * s := Nat.mul_le_mul_right s hi0_le7
      have h2 : sh ≤ 7 := by unfold sh; split <;> omega
      omega
    have hA_lt : stripes s i0 * 2 ^ sh < 2 ^ W := by
      calc
        stripes s i0 * 2 ^ sh < 2 ^ (i0 * s) * 2 ^ sh :=
          Nat.mul_lt_mul_of_pos_right hrow_lt (Nat.two_pow_pos _)
        _ = 2 ^ (i0 * s + sh) := (pow_add 2 _ _).symm
        _ ≤ 2 ^ W := Nat.pow_le_pow_right (by decide) hpos_fit
    have hAx_lt : stripes s i0 * (x * 2 ^ sh) < 2 ^ W := by
      have h1 : stripes s i0 * (x * 2 ^ sh) < 2 ^ (i0 * s) := stripes_mul_lt hx_sh
      have h2 : i0 * s ≤ W := by
        have : i0 * s ≤ 8 * s := Nat.mul_le_mul_right s (by omega)
        omega
      exact h1.trans_le (Nat.pow_le_pow_right (by decide) h2)
    have hunfold : tri8Aux s W shiftHi (n + 1) i0 = (stripes s i0 <<< pos) + R := by
      unfold tri8Aux; rw [fastStripes_eq]
    rw [hunfold]
    refine ⟨?_, ?_, ?_⟩
    · apply dvd_add
      · rw [Nat.shiftLeft_eq]; unfold pos; rw [pow_add]
        exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
      · exact dvd_trans (pow_dvd_pow 2 (Nat.mul_le_mul_right W (by omega : i0 ≤ i0 + 1))) hdvdR
    · have hhead : stripes s i0 <<< pos < 2 ^ ((i0 + 1) * W) := by
        rw [Nat.shiftLeft_eq]; unfold pos
        rw [pow_add, ← mul_assoc, mul_right_comm, add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * W))]
        exact Nat.mul_lt_mul_of_pos_right hA_lt (Nat.two_pow_pos _)
      have hR_split : ∃ q, R = 2 ^ ((i0 + 1) * W) * q := hdvdR
      obtain ⟨q, hq⟩ := hR_split
      have hq_lt : q < 2 ^ (n * W) := by
        apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * W))
        rw [← hq, ← pow_add, show (i0 + 1) * W + n * W = (i0 + 1 + n) * W by ring]
        exact hltR
      have hle_q : q ≤ 2 ^ (n * W) - 1 := by omega
      have hpos1 : 1 ≤ 2 ^ ((i0 + 1) * W) := Nat.two_pow_pos _
      have hpos2 : 1 ≤ 2 ^ (n * W) := Nat.two_pow_pos _
      rw [hq, show (i0 + (n + 1)) * W = (i0 + 1) * W + n * W by ring, pow_add]
      nlinarith
    · intro iHi iLo e hi0_le hiHi hiLo he
      have hmul : ((stripes s i0 <<< pos) + R) * x =
          ((stripes s i0 * (x * 2 ^ sh)) <<< (i0 * W)) + R * x := by
        rw [add_mul, Nat.shiftLeft_eq, Nat.shiftLeft_eq]; unfold pos
        rw [pow_add]; ring
      have hdvdRx : 2 ^ (i0 * W + W) ∣ R * x := by
        rw [show i0 * W + W = (i0 + 1) * W by ring]
        exact dvd_mul_of_dvd_left hdvdR x
      rw [hmul, testBit_shift_add_high hAx_lt hdvdRx]
      by_cases heq : iHi = i0
      · subst iHi
        have hlt_slot : i0 * W + iLo * s + e < i0 * W + W := by
          have : (iLo + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hiLo
          nlinarith
        simp only [hlt_slot, ↓reduceIte, Nat.testBit_shiftLeft,
          decide_eq_true (by omega : i0 * W ≤ i0 * W + iLo * s + e), Bool.true_and,
          show i0 * W + iLo * s + e - i0 * W = s * iLo + e by rw [Nat.add_assoc, Nat.add_sub_cancel_left, mul_comm iLo s]]
        by_cases hlt_lo : iLo < i0
        · simp only [decide_eq_true hlt_lo, Bool.true_and]
          rw [stripes_mul_testBit hlt_lo he hx_sh]
          unfold sh
          cases shiftHi
          · simp
          · simp only [↓reduceIte, show x * 2 ^ i0 = x <<< i0 by rw [Nat.shiftLeft_eq],
              Nat.testBit_shiftLeft]
        · simp only [decide_eq_false hlt_lo, Bool.false_and]
          have hge_idx : i0 * s ≤ s * iLo + e := by
            have : i0 * s ≤ iLo * s := Nat.mul_le_mul_right s (by omega)
            linarith
          exact Nat.testBit_lt_two_pow ((stripes_mul_lt hx_sh).trans_le
            (Nat.pow_le_pow_right (by decide) hge_idx))
      · have hge_slot : ¬ iHi * W + iLo * s + e < i0 * W + W := by
          have : (i0 + 1) * W ≤ iHi * W := Nat.mul_le_mul_right W (by omega)
          rw [add_mul, one_mul] at this; omega
        simp only [hge_slot, ↓reduceIte]
        exact hbitR iHi iLo e (by omega) (by omega) hiLo he

/-- Complete specification of `tri234Aux s W2 W3 shift4 n i0` multiplied by `x`. -/
lemma tri234Aux_mul_spec {s W2 W3 x : ℕ} (shift4 : Bool)
    (hs : 8 ≤ s) (hW2 : 8 * s ≤ W2) (hW3 : 8 * W2 ≤ W3)
    (hx : x * 2 ^ (if shift4 then 7 else 0) < 2 ^ s) :
    ∀ n i0, i0 + n ≤ 8 →
      let T := tri234Aux s W2 W3 shift4 n i0
      2 ^ (i0 * W3) ∣ T ∧ T < 2 ^ ((i0 + n) * W3) ∧
      (∀ i4 i3 i2 e, i0 ≤ i4 → i4 < i0 + n → i3 < 8 → i2 < 8 → e < s →
        (T * x).testBit (i4 * W3 + i3 * W2 + i2 * s + e) =
          (decide (i2 < i3 ∧ i3 < i4) &&
            (if shift4 then decide (i4 ≤ e) && x.testBit (e - i4) else x.testBit e))) := by
  intro n
  induction n with
  | zero =>
    intro i0 _
    refine ⟨dvd_zero _, by simp [tri234Aux], ?_⟩
    intro _ _ _ _ h1 h2; omega
  | succ n ih =>
    intro i0 hle
    have hih := ih (i0 + 1) (by omega)
    dsimp only at hih ⊢
    obtain ⟨hdvdR, hltR, hbitR⟩ := hih
    set R := tri234Aux s W2 W3 shift4 n (i0 + 1)
    set sh := if shift4 then i0 else 0
    set pos := i0 * W3 + sh
    have hi0_le7 : i0 ≤ 7 := by omega
    have hsh_le : sh ≤ (if shift4 then 7 else 0) := by unfold sh; split <;> omega
    have hx_sh : x * 2 ^ sh < 2 ^ s := by
      calc
        x * 2 ^ sh ≤ x * 2 ^ (if shift4 then 7 else 0) :=
          Nat.mul_le_mul_left x (Nat.pow_le_pow_right (by decide) hsh_le)
        _ < 2 ^ s := hx
    have hslice_spec := tri8Aux_mul_spec (s := s) (W := W2) (x := x * 2 ^ sh) false hs hW2
      (by simpa using hx_sh) i0 0 (by omega)
    have hslice1_spec := tri8Aux_mul_spec (s := s) (W := W2) (x := 1) false hs hW2
      (by simp; omega) i0 0 (by omega)
    dsimp only at hslice_spec hslice1_spec
    simp only [zero_add] at hslice_spec hslice1_spec
    set sl := tri8Aux s W2 false i0 0
    have hsl_lt : sl < 2 ^ (i0 * W2) := hslice1_spec.2.1
    have hA_lt : sl * 2 ^ sh < 2 ^ W3 := by
      have hfit : i0 * W2 + sh ≤ W3 := by
        have h1 : i0 * W2 ≤ 7 * W2 := Nat.mul_le_mul_right W2 hi0_le7
        have h2 : sh ≤ 7 := by unfold sh; split <;> omega
        have h3 : 8 ≤ W2 := by omega
        omega
      calc
        sl * 2 ^ sh < 2 ^ (i0 * W2) * 2 ^ sh := Nat.mul_lt_mul_of_pos_right hsl_lt (Nat.two_pow_pos _)
        _ = 2 ^ (i0 * W2 + sh) := (pow_add 2 _ _).symm
        _ ≤ 2 ^ W3 := Nat.pow_le_pow_right (by decide) hfit
    have hAx_lt : sl * (x * 2 ^ sh) < 2 ^ W3 := by
      have hfit : i0 * W2 + s ≤ W3 := by
        have h1 : i0 * W2 ≤ 7 * W2 := Nat.mul_le_mul_right W2 hi0_le7
        have h2 : s ≤ W2 := by omega
        omega
      calc
        sl * (x * 2 ^ sh) < 2 ^ (i0 * W2) * 2 ^ s := Nat.mul_lt_mul'' hsl_lt hx_sh
        _ = 2 ^ (i0 * W2 + s) := (pow_add 2 _ _).symm
        _ ≤ 2 ^ W3 := Nat.pow_le_pow_right (by decide) hfit
    have hunfold : tri234Aux s W2 W3 shift4 (n + 1) i0 = (sl <<< pos) + R := rfl
    rw [hunfold]
    refine ⟨?_, ?_, ?_⟩
    · apply dvd_add
      · rw [Nat.shiftLeft_eq]; unfold pos; rw [pow_add]
        exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
      · exact dvd_trans (pow_dvd_pow 2 (Nat.mul_le_mul_right W3 (by omega : i0 ≤ i0 + 1))) hdvdR
    · have hhead : sl <<< pos < 2 ^ ((i0 + 1) * W3) := by
        rw [Nat.shiftLeft_eq]; unfold pos
        rw [pow_add, ← mul_assoc, mul_right_comm, add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * W3))]
        exact Nat.mul_lt_mul_of_pos_right hA_lt (Nat.two_pow_pos _)
      obtain ⟨q, hq⟩ := hdvdR
      have hq_lt : q < 2 ^ (n * W3) := by
        apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * W3))
        rw [← hq, ← pow_add, show (i0 + 1) * W3 + n * W3 = (i0 + 1 + n) * W3 by ring]
        exact hltR
      have hle_q : q ≤ 2 ^ (n * W3) - 1 := by omega
      have hpos1 : 1 ≤ 2 ^ ((i0 + 1) * W3) := Nat.two_pow_pos _
      have hpos2 : 1 ≤ 2 ^ (n * W3) := Nat.two_pow_pos _
      rw [hq, show (i0 + (n + 1)) * W3 = (i0 + 1) * W3 + n * W3 by ring, pow_add]
      nlinarith
    · intro i4 i3 i2 e hi0_le hi4 hi3 hi2 he
      have hmul : ((sl <<< pos) + R) * x = ((sl * (x * 2 ^ sh)) <<< (i0 * W3)) + R * x := by
        rw [add_mul, Nat.shiftLeft_eq, Nat.shiftLeft_eq]; unfold pos
        rw [pow_add]; ring
      have hdvdRx : 2 ^ (i0 * W3 + W3) ∣ R * x := by
        rw [show i0 * W3 + W3 = (i0 + 1) * W3 by ring]
        exact dvd_mul_of_dvd_left hdvdR x
      rw [hmul, testBit_shift_add_high hAx_lt hdvdRx]
      by_cases heq : i4 = i0
      · subst i4
        have hlt_slot : i0 * W3 + i3 * W2 + i2 * s + e < i0 * W3 + W3 := by
          have h1 : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2
          have h2 : (i3 + 1) * W2 ≤ 8 * W2 := Nat.mul_le_mul_right W2 hi3
          nlinarith
        simp only [hlt_slot, ↓reduceIte, Nat.testBit_shiftLeft,
          decide_eq_true (by omega : i0 * W3 ≤ i0 * W3 + i3 * W2 + i2 * s + e), Bool.true_and,
          show i0 * W3 + i3 * W2 + i2 * s + e - i0 * W3 = i3 * W2 + i2 * s + e by
            rw [Nat.add_assoc, Nat.add_assoc, Nat.add_sub_cancel_left, ← Nat.add_assoc]]
        by_cases hlt3 : i3 < i0
        · have hb := hslice_spec.2.2 i3 i2 e (Nat.zero_le _) hlt3 hi2 he
          simp only [Bool.false_eq_true, ↓reduceIte] at hb
          rw [hb]
          have hdec : decide (i2 < i3 ∧ i3 < i0) = decide (i2 < i3) := by
            simp [hlt3]
          rw [hdec]
          unfold sh
          cases shift4
          · simp
          · simp only [↓reduceIte, show x * 2 ^ i0 = x <<< i0 by rw [Nat.shiftLeft_eq],
              Nat.testBit_shiftLeft]
        · have hdec : decide (i2 < i3 ∧ i3 < i0) = false := by simp [hlt3]
          rw [hdec, Bool.false_and]
          have hAx_lt' : sl * (x * 2 ^ sh) < 2 ^ (i3 * W2 + i2 * s + e) := by
            have hbound : sl * (x * 2 ^ sh) < 2 ^ (i0 * W2 + s) := by
              rw [pow_add]
              exact Nat.mul_lt_mul'' hsl_lt hx_sh
            by_cases hgt : i0 < i3
            · have : i0 * W2 + s ≤ i3 * W2 := by
                have : (i0 + 1) * W2 ≤ i3 * W2 := Nat.mul_le_mul_right W2 hgt
                rw [add_mul, one_mul] at this; omega
              exact hbound.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
            · have hsl_x : sl * (x * 2 ^ sh) < 2 ^ (i0 * W2) := by
                cases i0 with
                | zero => simp [sl, tri8Aux]
                | succ m =>
                  have hsum : ∀ k j, j + k ≤ m + 1 →
                      tri8Aux s W2 false k j * (x * 2 ^ sh) < 2 ^ ((j + k) * W2) := by
                    intro k
                    induction k with
                    | zero => intro j _; simp [tri8Aux]
                    | succ k ihk =>
                      intro j hjk
                      have hrec := ihk (j + 1) (by omega)
                      have hspecR := tri8Aux_mul_spec (s := s) (W := W2) (x := 1) false hs hW2
                        (by simp; omega) k (j + 1) (by omega)
                      obtain ⟨q, hq⟩ := hspecR.1
                      have hrow_x : stripes s j * (x * 2 ^ sh) < 2 ^ W2 := by
                        have h1 : stripes s j * (x * 2 ^ sh) < 2 ^ (j * s) := stripes_mul_lt hx_sh
                        have h2 : j * s ≤ W2 := by
                          have : j * s ≤ 8 * s := Nat.mul_le_mul_right s (by omega)
                          omega
                        exact h1.trans_le (Nat.pow_le_pow_right (by decide) h2)
                      have hunf : tri8Aux s W2 false (k + 1) j * (x * 2 ^ sh) =
                          (stripes s j * (x * 2 ^ sh)) * 2 ^ (j * W2) +
                          2 ^ ((j + 1) * W2) * (q * (x * 2 ^ sh)) := by
                        unfold tri8Aux; rw [fastStripes_eq, add_mul, Nat.shiftLeft_eq]
                        simp only [Bool.false_eq_true, ↓reduceIte, add_zero]
                        rw [hq]; ring
                      rw [hunf]
                      have hhead : (stripes s j * (x * 2 ^ sh)) * 2 ^ (j * W2) < 2 ^ ((j + 1) * W2) := by
                        rw [add_mul, one_mul, pow_add, mul_comm (2 ^ (j * W2))]
                        exact Nat.mul_lt_mul_of_pos_right hrow_x (Nat.two_pow_pos _)
                      have hq_lt : q * (x * 2 ^ sh) < 2 ^ (k * W2) := by
                        apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((j + 1) * W2))
                        rw [← mul_assoc, ← hq, ← pow_add,
                            show (j + 1) * W2 + k * W2 = (j + 1 + k) * W2 by ring]
                        exact hrec
                      have hle_q : q * (x * 2 ^ sh) ≤ 2 ^ (k * W2) - 1 := by omega
                      have hp1 : 1 ≤ 2 ^ ((j + 1) * W2) := Nat.two_pow_pos _
                      have hp2 : 1 ≤ 2 ^ (k * W2) := Nat.two_pow_pos _
                      rw [show (j + (k + 1)) * W2 = (j + 1) * W2 + k * W2 by ring, pow_add]
                      nlinarith
                  simpa using hsum (m + 1) 0 (by omega)
              have hge_idx : i0 * W2 ≤ i3 * W2 + i2 * s + e := by
                have : i0 * W2 ≤ i3 * W2 := Nat.mul_le_mul_right W2 (by omega)
                omega
              exact hsl_x.trans_le (Nat.pow_le_pow_right (by decide) hge_idx)
          exact Nat.testBit_lt_two_pow hAx_lt'
      · have hge_slot : ¬ i4 * W3 + i3 * W2 + i2 * s + e < i0 * W3 + W3 := by
          have : (i0 + 1) * W3 ≤ i4 * W3 := Nat.mul_le_mul_right W3 (by omega)
          rw [add_mul, one_mul] at this; omega
        simp only [hge_slot, ↓reduceIte]
        exact hbitR i4 i3 i2 e (by omega) (by omega) hi3 hi2 he

/-- Three-level `8 × 8 × 8` extraction for `FiveTile`'s 3D tile sum. -/
lemma lanes_3d_extract {s t0 t1 t2 t3 t4 i2 i3 i4 e : ℕ}
    (hi2 : i2 < 8) (hi3 : i3 < 8) (hi4 : i4 < 8) (he : e < s)
    (bound : ∀ a < 8, ∀ b < 8, ∀ c < 8,
      t0 + t1 * 2 ^ a + (t2 + t3) * 2 ^ b + t4 * 2 ^ c < 2 ^ s) :
    let W2 := 8 * s
    let W3 := 8 * W2
    let s2 := stripes s 8
    let s2_1 := stripes (s + 1) 8
    let s3 := stripes W2 8
    let s3_1 := stripes (W2 + 1) 8
    let s4 := stripes W3 8
    let s4_1 := stripes (W3 + 1) 8
    let raw := (s4 * (s3 * s2)) * t0 + (s4 * (s3 * s2_1)) * t1 + (s4 * (s3_1 * s2)) * t2 +
      (s4_1 * (s3 * s2)) * t4 + (s4 * (s3_1 * s2)) * t3
    raw.testBit (i4 * W3 + i3 * W2 + i2 * s + e) =
      (t0 + t1 * 2 ^ i2 + (t2 + t3) * 2 ^ i3 + t4 * 2 ^ i4).testBit e := by
  intro W2 W3 s2 s2_1 s3 s3_1 s4 s4_1 raw
  set X4 := s3 * (s2 * t0 + s2_1 * t1) + s3_1 * (s2 * (t2 + t3))
  set V4 := s3 * (s2 * t4)
  have hraw : raw = lanes W3 8 X4 V4 := by
    unfold raw lanes X4 V4; ring
  have hslice (c : ℕ) : X4 + V4 * 2 ^ c =
      lanes W2 8 (s2 * (t0 + t4 * 2 ^ c) + s2_1 * t1) (s2 * (t2 + t3)) := by
    unfold X4 V4 lanes; ring
  have hrow (c b : ℕ) : (s2 * (t0 + t4 * 2 ^ c) + s2_1 * t1) + (s2 * (t2 + t3)) * 2 ^ b =
      lanes s 8 (t0 + (t2 + t3) * 2 ^ b + t4 * 2 ^ c) t1 := by
    unfold lanes; ring
  have hbound2 (c : ℕ) (hc : c < 8) (b : ℕ) (hb : b < 8) :
      (s2 * (t0 + t4 * 2 ^ c) + s2_1 * t1) + (s2 * (t2 + t3)) * 2 ^ b < 2 ^ W2 := by
    rw [hrow c b]
    apply lanes_lt
    intro a ha
    have := bound a ha b hb c hc
    linarith
  have hbound3 (c : ℕ) (hc : c < 8) : X4 + V4 * 2 ^ c < 2 ^ W3 := by
    rw [hslice c]
    exact lanes_lt (hbound2 c hc)
  have hlt2 : i2 * s + e < W2 := by
    have : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2
    unfold W2; nlinarith
  have hlt3 : i3 * W2 + (i2 * s + e) < W3 := by
    have : (i3 + 1) * W2 ≤ 8 * W2 := Nat.mul_le_mul_right W2 hi3
    unfold W3; nlinarith
  rw [hraw, show i4 * W3 + i3 * W2 + i2 * s + e = W3 * i4 + (i3 * W2 + (i2 * s + e)) by ring]
  rw [PackedTriple.extract hi4 hlt3 hbound3, hslice i4,
      show i3 * W2 + (i2 * s + e) = W2 * i3 + (i2 * s + e) by ring]
  rw [PackedTriple.extract hi3 hlt2 (hbound2 i4 hi4), hrow i4 i3,
      show i2 * s + e = s * i2 + e by ring]
  have hres := PackedTriple.extract (x := t0 + (t2 + t3) * 2 ^ i3 + t4 * 2 ^ i4) (v := t1)
    hi2 he (fun a ha => by have := bound a ha i3 hi3 i4 hi4; linarith)
  rw [hres]
  congr 1; ring

/-- Two-level `8 × 8` extraction for Subcase `3g`'s 2D tile sum. -/
lemma lanes_2d_tile_extract {s t0 t1 t2 t3 i2 i3 e : ℕ}
    (hi2 : i2 < 8) (hi3 : i3 < 8) (he : e < s)
    (bound : ∀ a < 8, ∀ b < 8, t0 + t1 * 2 ^ a + (t2 + t3) * 2 ^ b < 2 ^ s) :
    let W2 := 8 * s
    let s2 := stripes s 8
    let s2_1 := stripes (s + 1) 8
    let s3 := stripes W2 8
    let s3_1 := stripes (W2 + 1) 8
    let raw := (s3 * s2) * t0 + (s3 * s2_1) * t1 + (s3_1 * s2) * t2 + (s3_1 * s2) * t3
    raw.testBit (i3 * W2 + i2 * s + e) =
      (t0 + t1 * 2 ^ i2 + (t2 + t3) * 2 ^ i3).testBit e := by
  intro W2 s2 s2_1 s3 s3_1 raw
  have hraw : raw = lanes W2 8 (s2 * t0 + s2_1 * t1) (s2 * (t2 + t3)) := by
    unfold raw lanes; ring
  have hrow (b : ℕ) : (s2 * t0 + s2_1 * t1) + (s2 * (t2 + t3)) * 2 ^ b =
      lanes s 8 (t0 + (t2 + t3) * 2 ^ b) t1 := by
    unfold lanes; ring
  have hbound2 (b : ℕ) (hb : b < 8) : (s2 * t0 + s2_1 * t1) + (s2 * (t2 + t3)) * 2 ^ b < 2 ^ W2 := by
    rw [hrow b]
    apply lanes_lt
    intro a ha; have := bound a ha b hb; linarith
  have hlt2 : i2 * s + e < W2 := by
    have : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2
    unfold W2; nlinarith
  rw [hraw, show i3 * W2 + i2 * s + e = W2 * i3 + (i2 * s + e) by ring,
      PackedTriple.extract hi3 hlt2 hbound2, hrow i3,
      show i2 * s + e = s * i2 + e by ring]
  have hres := PackedTriple.extract (x := t0 + (t2 + t3) * 2 ^ i3) (v := t1)
    hi2 he (fun a ha => by have := bound a ha i3 hi3; linarith)
  rw [hres]
  congr 1; ring

/-- One step of `shiftPow2` (`k ≤ 8`): intra-lane left shift with zero inter-lane bleed
when every set bit of `mask` sits at `e < pEff` and `pEff + 8 ≤ stride`. -/
lemma shift_and_mask_lane {stride pEff mask tv k : ℕ}
    (hpad : pEff + 8 ≤ stride) (hk : k ≤ 8)
    (hmask_pad : ∀ q e, pEff ≤ e → e < stride → mask.testBit (q * stride + e) = false)
    (htv_sub : ∀ pos, tv.testBit pos = true → mask.testBit pos = true) :
    ∀ q e, e < stride →
      ((tv <<< k) &&& mask).testBit (q * stride + e) =
        (mask.testBit (q * stride + e) && (decide (k ≤ e) && tv.testBit (q * stride + (e - k)))) := by
  intro q e he
  rw [Nat.testBit_and, Nat.testBit_shiftLeft]
  by_cases hm : mask.testBit (q * stride + e) = true
  · simp only [hm, Bool.and_true, Bool.true_and]
    have he_lt : e < pEff := by
      by_contra! hge
      have := hmask_pad q e hge he
      rw [this] at hm; cases hm
    by_cases hke : k ≤ e
    · have hge : k ≤ q * stride + e := by omega
      simp only [decide_eq_true hke, decide_eq_true hge, Bool.true_and,
        show q * stride + e - k = q * stride + (e - k) by omega]
    · simp only [decide_eq_false hke, Bool.false_and]
      cases q with
      | zero =>
        simp only [zero_mul, zero_add]
        simp [hke]
      | succ q =>
        have hge : k ≤ (q + 1) * stride + e := by rw [add_mul, one_mul]; omega
        have hidx : (q + 1) * stride + e - k = q * stride + (stride + e - k) := by
          rw [add_mul, one_mul]; omega
        simp only [decide_eq_true hge, Bool.true_and, hidx]
        cases htv : tv.testBit (q * stride + (stride + e - k))
        · rfl
        · exfalso
          have hm' := htv_sub _ htv
          have hm0 := hmask_pad q (stride + e - k) (by omega) (by omega)
          rw [hm0] at hm'; cases hm'
  · have hmf : mask.testBit (q * stride + e) = false := by
      cases h : mask.testBit (q * stride + e) <;> simp_all
    simp [hmf]

/-- Complete specification of `shiftPow2 mask d tv` (`shift` by `2^d` inside each lane). -/
lemma shiftPow2_spec {stride pEff mask : ℕ}
    (hpad : pEff + 8 ≤ stride)
    (hmask_pad : ∀ q e, pEff ≤ e → e < stride → mask.testBit (q * stride + e) = false)
    (hmask_down : ∀ q e1 e2, e1 ≤ e2 → e2 < stride →
      mask.testBit (q * stride + e2) = true → mask.testBit (q * stride + e1) = true) :
    ∀ d tv, (∀ pos, tv.testBit pos = true → mask.testBit pos = true) →
      (∀ pos, (shiftPow2 mask d tv).testBit pos = true → mask.testBit pos = true) ∧
      (∀ q e, e < stride →
        (shiftPow2 mask d tv).testBit (q * stride + e) =
          (mask.testBit (q * stride + e) &&
            (decide (2 ^ d ≤ e) && tv.testBit (q * stride + (e - 2 ^ d))))) := by
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro tv hsub
    have hstep (k : ℕ) (hk : k ≤ 8) :
        (∀ pos, ((tv <<< k) &&& mask).testBit pos = true → mask.testBit pos = true) ∧
        (∀ q e, e < stride →
          ((tv <<< k) &&& mask).testBit (q * stride + e) =
            (mask.testBit (q * stride + e) &&
              (decide (k ≤ e) && tv.testBit (q * stride + (e - k))))) := by
      refine ⟨fun pos hp => by rw [Nat.testBit_and] at hp; exact (Bool.and_eq_true _ _ ▸ hp).2,
              shift_and_mask_lane hpad hk hmask_pad hsub⟩
    match d with
    | 0 => simpa [shiftPow2] using hstep 1 (by decide)
    | 1 => simpa [shiftPow2] using hstep 2 (by decide)
    | 2 => simpa [shiftPow2] using hstep 4 (by decide)
    | 3 => simpa [shiftPow2] using hstep 8 (by decide)
    | d' + 4 =>
      have h1 := ih (d' + 3) (by omega) tv hsub
      have h2 := ih (d' + 3) (by omega) (shiftPow2 mask (d' + 3) tv) h1.1
      refine ⟨h2.1, ?_⟩
      intro q e he
      unfold shiftPow2
      rw [h2.2 q e he]
      by_cases hm : mask.testBit (q * stride + e) = true
      · simp only [hm, Bool.true_and]
        by_cases h1le : 2 ^ (d' + 3) ≤ e
        · simp only [decide_eq_true h1le, Bool.true_and]
          have h2p : 0 < 2 ^ (d' + 3) := Nat.two_pow_pos _
          rw [h1.2 q (e - 2 ^ (d' + 3)) (by omega)]
          have hpow : 2 ^ (d' + 4) = 2 ^ (d' + 3) + 2 ^ (d' + 3) := by rw [pow_succ, mul_two]
          by_cases h2le : 2 ^ (d' + 3) ≤ e - 2 ^ (d' + 3)
          · have hfull : 2 ^ (d' + 4) ≤ e := by omega
            have hmd := hmask_down q (e - 2 ^ (d' + 3)) e (by omega) he hm
            simp only [decide_eq_true h2le, decide_eq_true hfull, hmd, Bool.true_and,
              show e - 2 ^ (d' + 3) - 2 ^ (d' + 3) = e - 2 ^ (d' + 4) by omega]
          · have hnot : ¬ 2 ^ (d' + 4) ≤ e := by omega
            simp [h2le, hnot]
        · have hnot : ¬ 2 ^ (d' + 4) ≤ e := by
            have : 2 ^ (d' + 3) ≤ 2 ^ (d' + 4) := Nat.pow_le_pow_right (by decide) (by omega)
            omega
          simp [h1le, hnot]
      · have hmf : mask.testBit (q * stride + e) = false := by
          cases h : mask.testBit (q * stride + e) <;> simp_all
        simp [hmf]

-- =============================================================================
-- Part 4: `getGeom`, `TileGeom` masks, `buildVTree`, `U3Tree`, `buildZ4`/`buildZ2`,
--         `searchAxis`, `verifyTree4D`/`verifyTree2D`, `checkTile4D`/`checkTile2D`
-- =============================================================================

private lemma getGeomAux_eq (fb : TileGeom) :
    ∀ (l : List TileGeom) (q : ℕ) (hq : q < l.length),
      getGeomAux fb l q = l[q]
  | [], _, hq => absurd hq (Nat.not_lt_zero _)
  | _ :: _, 0, _ => rfl
  | _ :: rest, q + 1, hq => getGeomAux_eq fb rest q (Nat.lt_of_succ_lt_succ hq)

lemma getGeom_buildGeomTable {p w nQ q : ℕ} (hq : q < nQ) :
    getGeom (buildGeomTable p w nQ) q = mkTileGeom p w (8 * q) := by
  unfold buildGeomTable
  have hlen : ((List.range nQ).map fun k => mkTileGeom p w (8 * k)).length = nQ := by simp
  match h : (List.range nQ).map fun k => mkTileGeom p w (8 * k) with
  | [] => rw [h] at hlen; simp at hlen; omega
  | g0 :: rest =>
    unfold getGeom
    dsimp only
    rw [getGeomAux_eq g0 (g0 :: rest) q (by rw [← h, hlen]; exact hq)]
    simp only [← h, List.getElem_map, List.getElem_range]

/-- Helper: bit `i4 * W3 + i3 * W2 + i2 * s + e` of `stripes W3 8 * (stripes W2 8 * (stripes s 8 * x))`. -/
private lemma stripes_3d_mul_spec {s x : ℕ} (_hs : 0 < s) (hx : x < 2 ^ s) :
    let W2 := 8 * s
    let W3 := 8 * W2
    let W4 := 8 * W3
    let M := stripes W3 8 * (stripes W2 8 * (stripes s 8 * x))
    M < 2 ^ W4 ∧
    ∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < s,
      M.testBit (i4 * W3 + i3 * W2 + i2 * s + e) = x.testBit e := by
  intro W2 W3 W4 M
  have h1 : stripes s 8 * x < 2 ^ W2 := stripes_mul_lt hx
  have h2 : stripes W2 8 * (stripes s 8 * x) < 2 ^ W3 := stripes_mul_lt h1
  have h3 : M < 2 ^ W4 := stripes_mul_lt h2
  refine ⟨h3, ?_⟩
  intro i4 hi4 i3 hi3 i2 hi2 e he
  have hlt2 : i2 * s + e < W2 := by
    have : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2; unfold W2; nlinarith
  have hlt3 : i3 * W2 + (i2 * s + e) < W3 := by
    have : (i3 + 1) * W2 ≤ 8 * W2 := Nat.mul_le_mul_right W2 hi3; unfold W3; nlinarith
  unfold M
  rw [show i4 * W3 + i3 * W2 + i2 * s + e = W3 * i4 + (i3 * W2 + (i2 * s + e)) by ring,
      stripes_mul_testBit hi4 hlt3 h2,
      show i3 * W2 + (i2 * s + e) = W2 * i3 + (i2 * s + e) by ring,
      stripes_mul_testBit hi3 hlt2 h1,
      show i2 * s + e = s * i2 + e by ring,
      stripes_mul_testBit hi2 he hx]

/-- Helper: bit `i3 * W2 + i2 * s + e` of `stripes W2 8 * (stripes s 8 * x)`. -/
private lemma stripes_2d_mul_spec {s x : ℕ} (_hs : 0 < s) (hx : x < 2 ^ s) :
    let W2 := 8 * s
    let W3 := 8 * W2
    let M := stripes W2 8 * (stripes s 8 * x)
    M < 2 ^ W3 ∧
    ∀ i3 < 8, ∀ i2 < 8, ∀ e < s,
      M.testBit (i3 * W2 + i2 * s + e) = x.testBit e := by
  intro W2 W3 M
  have h1 : stripes s 8 * x < 2 ^ W2 := stripes_mul_lt hx
  have h2 : M < 2 ^ W3 := stripes_mul_lt h1
  refine ⟨h2, ?_⟩
  intro i3 hi3 i2 hi2 e he
  have hlt2 : i2 * s + e < W2 := by
    have : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2; unfold W2; nlinarith
  unfold M
  rw [show i3 * W2 + i2 * s + e = W2 * i3 + (i2 * s + e) by ring,
      stripes_mul_testBit hi3 hlt2 h1,
      show i2 * s + e = s * i2 + e by ring,
      stripes_mul_testBit hi2 he hx]

/-- Helper: bit `i4 * W3 + i3 * W2 + i2 * s + e` of `stripes (W3 + 1) 8 * slice`. -/
private lemma stripes_shift_mul_testBit {W x i e : ℕ}
    (hi : i < 8) (he : e < W) (hx : x * 2 ^ 7 < 2 ^ W) :
    (stripes (W + 1) 8 * x).testBit (i * W + e) = (decide (i ≤ e) && x.testBit (e - i)) := by
  have hb : ∀ a < 8, 0 + x * 2 ^ a < 2 ^ W := fun a ha => by
    simp only [zero_add]
    calc x * 2 ^ a ≤ x * 2 ^ 7 := Nat.mul_le_mul_left x (Nat.pow_le_pow_right (by decide) (by omega))
      _ < 2 ^ W := hx
  have hex := PackedTriple.extract (w := W) (p := 8) (x := 0) (v := x) hi he hb
  simp only [lanes, mul_zero, zero_add] at hex
  rw [mul_comm i W, hex, ← Nat.shiftLeft_eq, Nat.testBit_shiftLeft]

/-- Helper: `tri8Aux` multiplied on the right by `stripes s 8 * x` (for `triMask34` and `tri4_34`). -/
private lemma tri34_mul_spec {s x : ℕ} (shift4 : Bool) (hs : 8 ≤ s)
    (hx : x * 2 ^ (if shift4 then 7 else 0) < 2 ^ s) :
    let W2 := 8 * s
    let W3 := 8 * W2
    let W4 := 8 * W3
    let M := (tri8Aux W2 W3 shift4 8 0 * stripes s 8) * x
    M < 2 ^ W4 ∧
    ∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < s,
      M.testBit (i4 * W3 + i3 * W2 + i2 * s + e) =
        (decide (i3 < i4) &&
          (if shift4 then decide (i4 ≤ e) && x.testBit (e - i4) else x.testBit e)) := by
  intro W2 W3 W4 M
  set sx := stripes s 8 * x
  have hsh_le : (if shift4 then 7 else 0) ≤ 7 := by split <;> omega
  have hx_lt : x < 2 ^ s := by
    have : 1 ≤ 2 ^ (if shift4 then 7 else 0) := Nat.two_pow_pos _
    nlinarith
  have hsx_sh : sx * 2 ^ (if shift4 then 7 else 0) < 2 ^ W2 := by
    unfold sx
    rw [mul_assoc]
    exact stripes_mul_lt hx
  have hspec := tri8Aux_mul_spec (s := W2) (W := W3) (x := sx) shift4 (by omega) le_rfl hsx_sh 8 0 (by decide)
  dsimp only at hspec
  simp only [zero_add] at hspec
  have hM_eq : M = tri8Aux W2 W3 shift4 8 0 * sx := by unfold M sx; ring
  have hM_lt : M < 2 ^ W4 := by
    rw [hM_eq]
    -- `tri8Aux W2 W3 shift4 8 0 * sx`: each slot `i4` has `stripes W2 i4 * (sx * 2^sh) < 2^W3`
    have hsum : ∀ n i0, i0 + n ≤ 8 →
        tri8Aux W2 W3 shift4 n i0 * sx < 2 ^ ((i0 + n) * W3) := by
      intro n
      induction n with
      | zero => intro i0 _; simp [tri8Aux]
      | succ n ihn =>
        intro i0 hle
        have hrec := ihn (i0 + 1) (by omega)
        have hspecR := tri8Aux_mul_spec (s := W2) (W := W3) (x := 1) shift4 (by omega) le_rfl
          (by have : 2 ^ (if shift4 then 7 else 0) ≤ 2 ^ 7 := Nat.pow_le_pow_right (by decide) hsh_le
              have : 2 ^ 7 < 2 ^ W2 := Nat.pow_lt_pow_right (by decide) (by omega)
              omega) n (i0 + 1) (by omega)
        obtain ⟨q, hq⟩ := hspecR.1
        set sh := if shift4 then i0 else 0
        have hsx_i0 : sx * 2 ^ sh < 2 ^ W2 := by
          calc sx * 2 ^ sh ≤ sx * 2 ^ (if shift4 then 7 else 0) :=
                Nat.mul_le_mul_left sx (Nat.pow_le_pow_right (by decide) (by unfold sh; split <;> omega))
            _ < 2 ^ W2 := hsx_sh
        have hrow : stripes W2 i0 * (sx * 2 ^ sh) < 2 ^ W3 := by
          have h1 : stripes W2 i0 * (sx * 2 ^ sh) < 2 ^ (i0 * W2) := stripes_mul_lt hsx_i0
          have h2 : i0 * W2 ≤ W3 := by
            have : i0 * W2 ≤ 8 * W2 := Nat.mul_le_mul_right W2 (by omega); unfold W3; omega
          exact h1.trans_le (Nat.pow_le_pow_right (by decide) h2)
        have hunf : tri8Aux W2 W3 shift4 (n + 1) i0 * sx =
            (stripes W2 i0 * (sx * 2 ^ sh)) * 2 ^ (i0 * W3) + 2 ^ ((i0 + 1) * W3) * (q * sx) := by
          unfold tri8Aux; rw [fastStripes_eq, add_mul, Nat.shiftLeft_eq, pow_add, hq]; unfold sh; ring
        rw [hunf]
        have hhead : (stripes W2 i0 * (sx * 2 ^ sh)) * 2 ^ (i0 * W3) < 2 ^ ((i0 + 1) * W3) := by
          rw [add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * W3))]
          exact Nat.mul_lt_mul_of_pos_right hrow (Nat.two_pow_pos _)
        have hq_lt : q * sx < 2 ^ (n * W3) := by
          apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * W3))
          rw [← mul_assoc, ← hq, ← pow_add,
              show (i0 + 1) * W3 + n * W3 = (i0 + 1 + n) * W3 by ring]
          exact hrec
        have hle_q : q * sx ≤ 2 ^ (n * W3) - 1 := by omega
        have hp1 : 1 ≤ 2 ^ ((i0 + 1) * W3) := Nat.two_pow_pos _
        have hp2 : 1 ≤ 2 ^ (n * W3) := Nat.two_pow_pos _
        rw [show (i0 + (n + 1)) * W3 = (i0 + 1) * W3 + n * W3 by ring, pow_add]
        nlinarith
    simpa [W4] using hsum 8 0 (by decide)
  refine ⟨hM_lt, ?_⟩
  intro i4 hi4 i3 hi3 i2 hi2 e he
  have hlt2 : i2 * s + e < W2 := by
    have : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2; unfold W2; nlinarith
  rw [hM_eq, show i4 * W3 + i3 * W2 + i2 * s + e = i4 * W3 + i3 * W2 + (i2 * s + e) by ring,
      hspec.2.2 i4 i3 (i2 * s + e) (Nat.zero_le _) hi4 hi3 hlt2]
  cases shift4
  · simp only [Bool.false_eq_true, ↓reduceIte]
    unfold sx
    rw [show i2 * s + e = s * i2 + e by ring, stripes_mul_testBit hi2 he hx_lt]
  · simp only [↓reduceIte]
    have hx7 : x * 2 ^ i4 < 2 ^ s := by
      calc x * 2 ^ i4 ≤ x * 2 ^ 7 := Nat.mul_le_mul_left x (Nat.pow_le_pow_right (by decide) (by omega))
        _ < 2 ^ s := by simpa using hx
    by_cases hle : i4 ≤ e
    · have hle2 : i4 ≤ i2 * s + e := by omega
      have hsub : i2 * s + e - i4 = s * i2 + (e - i4) := by rw [mul_comm i2 s]; omega
      simp only [decide_eq_true hle, decide_eq_true hle2, Bool.true_and, hsub]
      unfold sx
      rw [stripes_mul_testBit hi2 (by omega) hx_lt]
    · simp only [decide_eq_false hle, Bool.false_and]
      cases i2 with
      | zero =>
        simp only [zero_mul, zero_add, decide_eq_false hle, Bool.false_and]
      | succ i2 =>
        have hle2 : i4 ≤ (i2 + 1) * s + e := by rw [add_mul, one_mul]; omega
        have hsub : (i2 + 1) * s + e - i4 = s * i2 + (s + e - i4) := by rw [add_mul, one_mul, mul_comm i2 s]; omega
        simp only [decide_eq_true hle2, Bool.true_and, hsub]
        unfold sx
        rw [stripes_mul_testBit (by omega) (by omega) hx_lt]
        have hbig : x < 2 ^ (s + e - i4) := by
          have : x < 2 ^ (s - 7) := by
            apply Nat.lt_of_mul_lt_mul_right (a := 2 ^ 7)
            rw [← pow_add, Nat.sub_add_cancel (by omega : 7 ≤ s)]
            simpa using hx
          exact this.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
        rw [Nat.testBit_lt_two_pow hbig, Bool.and_false]

/-- Helper: `tri8Aux` multiplied on the left by `stripes W3 8` or `stripes (W3 + 1) 8` (`triMask23`, `tri4_23`). -/
private lemma tri23_mul_spec {s x : ℕ} (shift4 : Bool) (hs : 8 ≤ s)
    (hx : x * 2 ^ (if shift4 then 7 else 0) < 2 ^ s) :
    let W2 := 8 * s
    let W3 := 8 * W2
    let W4 := 8 * W3
    let t23 := tri8Aux s W2 false 8 0
    let M := (if shift4 then stripes (W3 + 1) 8 else stripes W3 8) * (t23 * x)
    (shift4 = false → M < 2 ^ W4) ∧
    ∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < s,
      M.testBit (i4 * W3 + i3 * W2 + i2 * s + e) =
        (decide (i2 < i3) &&
          (if shift4 then decide (i4 ≤ e) && x.testBit (e - i4) else x.testBit e)) := by
  intro W2 W3 W4 t23 M
  have hsh_le : (if shift4 then 7 else 0) ≤ 7 := by split <;> omega
  have hx_lt : x < 2 ^ s := by
    have : 1 ≤ 2 ^ (if shift4 then 7 else 0) := Nat.two_pow_pos _
    nlinarith
  have hspec := tri8Aux_mul_spec (s := s) (W := W2) (x := x) false hs le_rfl (by simpa using hx_lt) 8 0 (by decide)
  dsimp only at hspec
  simp only [zero_add, Bool.false_eq_true, ↓reduceIte] at hspec
  -- Show `t23 * (x * 2^sh) < 2^W3`
  have ht23_sh : ∀ sh ≤ (if shift4 then 7 else 0), (t23 * x) * 2 ^ sh < 2 ^ W3 := by
    intro sh hsh
    have hx_s : x * 2 ^ sh < 2 ^ s := by
      calc x * 2 ^ sh ≤ x * 2 ^ (if shift4 then 7 else 0) :=
            Nat.mul_le_mul_left x (Nat.pow_le_pow_right (by decide) hsh)
        _ < 2 ^ s := hx
    rw [mul_assoc]
    have hsum : ∀ n i0, i0 + n ≤ 8 →
        tri8Aux s W2 false n i0 * (x * 2 ^ sh) < 2 ^ ((i0 + n) * W2) := by
      intro n
      induction n with
      | zero => intro i0 _; simp [tri8Aux]
      | succ n ihn =>
        intro i0 hle
        have hrec := ihn (i0 + 1) (by omega)
        have hspecR := tri8Aux_mul_spec (s := s) (W := W2) (x := 1) false hs le_rfl
          (by simp; omega) n (i0 + 1) (by omega)
        obtain ⟨q, hq⟩ := hspecR.1
        have hrow : stripes s i0 * (x * 2 ^ sh) < 2 ^ W2 := by
          have h1 : stripes s i0 * (x * 2 ^ sh) < 2 ^ (i0 * s) := stripes_mul_lt hx_s
          have h2 : i0 * s ≤ W2 := by
            have : i0 * s ≤ 8 * s := Nat.mul_le_mul_right s (by omega); unfold W2; omega
          exact h1.trans_le (Nat.pow_le_pow_right (by decide) h2)
        have hunf : tri8Aux s W2 false (n + 1) i0 * (x * 2 ^ sh) =
            (stripes s i0 * (x * 2 ^ sh)) * 2 ^ (i0 * W2) + 2 ^ ((i0 + 1) * W2) * (q * (x * 2 ^ sh)) := by
          unfold tri8Aux; rw [fastStripes_eq, add_mul, Nat.shiftLeft_eq]
          simp only [Bool.false_eq_true, ↓reduceIte, add_zero]; rw [hq]; ring
        rw [hunf]
        have hhead : (stripes s i0 * (x * 2 ^ sh)) * 2 ^ (i0 * W2) < 2 ^ ((i0 + 1) * W2) := by
          rw [add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * W2))]
          exact Nat.mul_lt_mul_of_pos_right hrow (Nat.two_pow_pos _)
        have hq_lt : q * (x * 2 ^ sh) < 2 ^ (n * W2) := by
          apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * W2))
          rw [← mul_assoc, ← hq, ← pow_add,
              show (i0 + 1) * W2 + n * W2 = (i0 + 1 + n) * W2 by ring]
          exact hrec
        have hle_q : q * (x * 2 ^ sh) ≤ 2 ^ (n * W2) - 1 := by omega
        have hp1 : 1 ≤ 2 ^ ((i0 + 1) * W2) := Nat.two_pow_pos _
        have hp2 : 1 ≤ 2 ^ (n * W2) := Nat.two_pow_pos _
        rw [show (i0 + (n + 1)) * W2 = (i0 + 1) * W2 + n * W2 by ring, pow_add]
        nlinarith
    simpa [t23, W3] using hsum 8 0 (by decide)
  have ht23_lt : t23 * x < 2 ^ W3 := by simpa using ht23_sh 0 (Nat.zero_le _)
  refine ⟨fun hf => by unfold M; rw [hf]; simp only [Bool.false_eq_true, ↓reduceIte]; exact stripes_mul_lt ht23_lt, ?_⟩
  intro i4 hi4 i3 hi3 i2 hi2 e he
  have hlt3 : i3 * W2 + i2 * s + e < W3 := by
    have h1 : (i2 + 1) * s ≤ 8 * s := Nat.mul_le_mul_right s hi2
    have h2 : (i3 + 1) * W2 ≤ 8 * W2 := Nat.mul_le_mul_right W2 hi3
    unfold W3 W2 at *; nlinarith
  cases shift4
  · simp only [M, Bool.false_eq_true, ↓reduceIte]
    rw [show i4 * W3 + i3 * W2 + i2 * s + e = W3 * i4 + (i3 * W2 + i2 * s + e) by ring,
        stripes_mul_testBit hi4 hlt3 ht23_lt,
        hspec.2.2 i3 i2 e (Nat.zero_le _) hi3 hi2 he]
  · simp only [M, ↓reduceIte]
    rw [show i4 * W3 + i3 * W2 + i2 * s + e = i4 * W3 + (i3 * W2 + i2 * s + e) by ring,
        stripes_shift_mul_testBit hi4 hlt3 (ht23_sh 7 le_rfl)]
    by_cases hle : i4 ≤ e
    · have hle3 : i4 ≤ i3 * W2 + i2 * s + e := by omega
      have hsub : i3 * W2 + i2 * s + e - i4 = i3 * W2 + i2 * s + (e - i4) := by omega
      simp only [decide_eq_true hle, decide_eq_true hle3, Bool.true_and, hsub]
      rw [hspec.2.2 i3 i2 (e - i4) (Nat.zero_le _) hi3 hi2 (by omega)]
    · simp only [decide_eq_false hle, Bool.false_and]
      have hx_small : x < 2 ^ (s - 7) := by
        apply Nat.lt_of_mul_lt_mul_right (a := 2 ^ 7)
        rw [← pow_add, Nat.sub_add_cancel (by omega : 7 ≤ s)]
        simpa using hx
      by_cases h0 : i3 * W2 + i2 * s = 0
      · rw [h0, zero_add, decide_eq_false hle, Bool.false_and, Bool.and_false]
      · have hle3 : i4 ≤ i3 * W2 + i2 * s + e := by
          have : s ≤ i3 * W2 + i2 * s := by
            cases i3 with
            | zero =>
              cases i2 with
              | zero => simp at h0
              | succ i2 => rw [zero_mul, zero_add, add_mul, one_mul]; omega
            | succ i3 =>
              rw [add_mul, one_mul]; unfold W2; omega
          omega
        simp only [decide_eq_true hle3, Bool.true_and]
        have hprev_e : s - 7 ≤ s + e - i4 := by omega
        have hlt_prev : s + e - i4 < s := by omega
        have hx0 : x.testBit (s + e - i4) = false :=
          Nat.testBit_lt_two_pow (hx_small.trans_le (Nat.pow_le_pow_right (by decide) hprev_e))
        cases i2 with
        | zero =>
          cases i3 with
          | zero => simp at h0
          | succ i3 =>
            have hsub : (i3 + 1) * W2 + 0 * s + e - i4 = i3 * W2 + 7 * s + (s + e - i4) := by
              rw [add_mul, one_mul, zero_mul, add_zero]; unfold W2; omega
            rw [hsub, hspec.2.2 i3 7 (s + e - i4) (Nat.zero_le _) (by omega) (by decide) hlt_prev,
                hx0, Bool.and_false, Bool.and_false]
        | succ i2 =>
          have hsub : i3 * W2 + (i2 + 1) * s + e - i4 = i3 * W2 + i2 * s + (s + e - i4) := by
            rw [add_mul, one_mul]; omega
          rw [hsub, hspec.2.2 i3 i2 (s + e - i4) (Nat.zero_le _) hi3 (by omega) hlt_prev,
              hx0, Bool.and_false, Bool.and_false]

/-- Complete specification of `triMaskEff` and `tv0` for a 3D tile `(b2, b3, b4)`. -/
lemma tile4_masks_spec {p w shLow b2 b3 b4 l1Batch : ℕ}
    (hsh : shLow ≤ p) (hl1 : l1Batch ≤ p - shLow) :
    let g := mkTileGeom p w shLow
    let pred := fun i2 i3 i4 =>
      (if b2 = b3 then decide (i2 < i3) else true) &&
      (if b3 = b4 then decide (i3 < i4) else true)
    let triMaskEff :=
      if b2 == b3 then (if b3 == b4 then g.triMask234 else g.triMask23)
      else (if b3 == b4 then g.triMask34 else g.triMaskFull)
    let tri4 :=
      if b2 == b3 then (if b3 == b4 then g.tri4_234 else g.tri4_23)
      else (if b3 == b4 then g.tri4_34 else g.tri4Full)
    let vUnit0 := ((1 <<< l1Batch) - 1) <<< (g.pEff - l1Batch)
    let tv0 := (tri4 * vUnit0) &&& triMaskEff
    triMaskEff < 2 ^ g.W4 ∧
    (∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
      triMaskEff.testBit (i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e) =
        (pred i2 i3 i4 && decide (e < g.pEff))) ∧
    (∀ q e, g.pEff ≤ e → e < g.stride → triMaskEff.testBit (q * g.stride + e) = false) ∧
    (∀ q e1 e2, e1 ≤ e2 → e2 < g.stride →
      triMaskEff.testBit (q * g.stride + e2) = true → triMaskEff.testBit (q * g.stride + e1) = true) ∧
    tv0 < 2 ^ g.W4 ∧
    (∀ pos, tv0.testBit pos = true → triMaskEff.testBit pos = true) ∧
    (∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
      tv0.testBit (i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e) =
        (pred i2 i3 i4 && decide (e < g.pEff) && decide (g.pEff - l1Batch + i4 ≤ e))) := by
  intro g pred triMaskEff tri4 vUnit0 tv0
  have hpEff : g.pEff = p - shLow := rfl
  have hst_ge : g.pEff + 10 ≤ g.stride := by
    change p - shLow + 10 ≤ if shLow == 0 then p + w + 10 else p - shLow + 10
    split <;> omega
  have hs8 : 8 ≤ g.stride := by omega
  have hmask_lt : g.maskEff < 2 ^ g.pEff := by
    change (1 <<< g.pEff) - 1 < 2 ^ g.pEff
    rw [Nat.shiftLeft_eq, one_mul]; exact Nat.sub_lt (Nat.two_pow_pos _) Nat.zero_lt_one
  have hmask_s : g.maskEff < 2 ^ g.stride :=
    hmask_lt.trans (Nat.pow_lt_pow_right (by decide) (by omega))
  have hmask_bit : ∀ e, g.maskEff.testBit e = decide (e < g.pEff) := by
    intro e; change ((1 <<< g.pEff) - 1).testBit e = decide (e < g.pEff)
    rw [Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one]
  have hvu_lt : vUnit0 < 2 ^ g.pEff := by
    unfold vUnit0
    rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
    have h1 := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos l1Batch) Nat.zero_lt_one)
      (Nat.two_pow_pos (g.pEff - l1Batch))
    rwa [← pow_add, Nat.add_sub_of_le (hpEff.symm ▸ hl1)] at h1
  have hvu_s7 : vUnit0 * 2 ^ 7 < 2 ^ g.stride := by
    calc vUnit0 * 2 ^ 7 < 2 ^ g.pEff * 2 ^ 7 := Nat.mul_lt_mul_of_pos_right hvu_lt (Nat.two_pow_pos _)
      _ = 2 ^ (g.pEff + 7) := (pow_add 2 _ _).symm
      _ < 2 ^ g.stride := Nat.pow_lt_pow_right (by decide) (by omega)
  have hvu_bit : ∀ i4 e, e < g.pEff →
      (decide (i4 ≤ e) && vUnit0.testBit (e - i4)) = decide (g.pEff - l1Batch + i4 ≤ e) := by
    intro i4 e he
    unfold vUnit0
    rw [Nat.testBit_shiftLeft, Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one]
    by_cases h : g.pEff - l1Batch + i4 ≤ e
    · simp only [decide_eq_true h, decide_eq_true (by omega : i4 ≤ e),
        decide_eq_true (by omega : g.pEff - l1Batch ≤ e - i4),
        decide_eq_true (by omega : e - i4 - (g.pEff - l1Batch) < l1Batch), Bool.and_self]
    · simp only [decide_eq_false h]
      by_cases hi : i4 ≤ e
      · simp [hi, show ¬ g.pEff - l1Batch ≤ e - i4 by omega]
      · simp [hi]
  have hW2 : g.W2 = 8 * g.stride := rfl
  have hW3 : g.W3 = 8 * g.W2 := rfl
  have hW4 : g.W4 = 8 * g.W3 := rfl
  -- Core specs for `triMaskEff` and `tri4 * vUnit0` across the 4 `(b2 == b3, b3 == b4)` branches
  have hcore : triMaskEff < 2 ^ g.W4 ∧
      (∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
        triMaskEff.testBit (i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e) =
          (pred i2 i3 i4 && decide (e < g.pEff))) ∧
      (∀ i4 < 8, ∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
        (tri4 * vUnit0).testBit (i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e) =
          (pred i2 i3 i4 && (decide (i4 ≤ e) && vUnit0.testBit (e - i4)))) := by
    by_cases h23 : b2 = b3 <;> by_cases h34 : b3 = b4
    · -- `b2 = b3 = b4`: `triMask234`, `tri4_234`
      have hm := tri234Aux_mul_spec (s := g.stride) (W2 := g.W2) (W3 := g.W3) (x := g.maskEff)
        false hs8 le_rfl le_rfl (by simpa using hmask_s) 8 0 (by decide)
      have hv := tri234Aux_mul_spec (s := g.stride) (W2 := g.W2) (W3 := g.W3) (x := vUnit0)
        true hs8 le_rfl le_rfl (by simpa using hvu_s7) 8 0 (by decide)
      dsimp only at hm hv
      simp only [zero_add, Bool.false_eq_true, ↓reduceIte] at hm hv
      have htm_eq : triMaskEff = tri234Aux g.stride g.W2 g.W3 false 8 0 * g.maskEff := by
        rw [show triMaskEff = g.triMask234 by simp [triMaskEff, h23, h34]]; rfl
      have ht4_eq : tri4 = tri234Aux g.stride g.W2 g.W3 true 8 0 := by
        rw [show tri4 = g.tri4_234 by simp [tri4, h23, h34]]; rfl
      have htm_lt : triMaskEff < 2 ^ g.W4 := by
        rw [htm_eq]
        have hsum : ∀ n i0, i0 + n ≤ 8 →
            tri234Aux g.stride g.W2 g.W3 false n i0 * g.maskEff < 2 ^ ((i0 + n) * g.W3) := by
          intro n
          induction n with
          | zero => intro i0 _; simp [tri234Aux]
          | succ n ihn =>
            intro i0 hle
            have hrec := ihn (i0 + 1) (by omega)
            have hR := tri234Aux_mul_spec (s := g.stride) (W2 := g.W2) (W3 := g.W3) (x := 1)
              false hs8 le_rfl le_rfl (by simp; omega) n (i0 + 1) (by omega)
            obtain ⟨q, hq⟩ := hR.1
            have hsl1 := tri8Aux_mul_spec (s := g.stride) (W := g.W2) (x := 1) false hs8 le_rfl
              (by simp; omega) i0 0 (by omega)
            have hsl_lt : tri8Aux g.stride g.W2 false i0 0 * g.maskEff < 2 ^ g.W3 := by
              calc tri8Aux g.stride g.W2 false i0 0 * g.maskEff
                  < 2 ^ (i0 * g.W2) * 2 ^ g.stride :=
                    Nat.mul_lt_mul'' (by simpa using hsl1.2.1) hmask_s
                _ = 2 ^ (i0 * g.W2 + g.stride) := (pow_add 2 _ _).symm
                _ ≤ 2 ^ g.W3 := Nat.pow_le_pow_right (by decide) (by
                    have : i0 * g.W2 ≤ 7 * g.W2 := Nat.mul_le_mul_right g.W2 (by omega)
                    rw [hW3, hW2] at *; omega)
            have hunf : tri234Aux g.stride g.W2 g.W3 false (n + 1) i0 * g.maskEff =
                (tri8Aux g.stride g.W2 false i0 0 * g.maskEff) * 2 ^ (i0 * g.W3) +
                2 ^ ((i0 + 1) * g.W3) * (q * g.maskEff) := by
              unfold tri234Aux; rw [add_mul, Nat.shiftLeft_eq]
              simp only [Bool.false_eq_true, ↓reduceIte, add_zero]; rw [hq]; ring
            rw [hunf]
            have hhead : (tri8Aux g.stride g.W2 false i0 0 * g.maskEff) * 2 ^ (i0 * g.W3) <
                2 ^ ((i0 + 1) * g.W3) := by
              rw [add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * g.W3))]
              exact Nat.mul_lt_mul_of_pos_right hsl_lt (Nat.two_pow_pos _)
            have hq_lt : q * g.maskEff < 2 ^ (n * g.W3) := by
              apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * g.W3))
              rw [← mul_assoc, ← hq, ← pow_add,
                  show (i0 + 1) * g.W3 + n * g.W3 = (i0 + 1 + n) * g.W3 by ring]
              exact hrec
            have hle_q : q * g.maskEff ≤ 2 ^ (n * g.W3) - 1 := by omega
            have hp1 : 1 ≤ 2 ^ ((i0 + 1) * g.W3) := Nat.two_pow_pos _
            have hp2 : 1 ≤ 2 ^ (n * g.W3) := Nat.two_pow_pos _
            rw [show (i0 + (n + 1)) * g.W3 = (i0 + 1) * g.W3 + n * g.W3 by ring, pow_add]
            nlinarith
        simpa [hW4] using hsum 8 0 (by decide)
      refine ⟨htm_lt, fun i4 hi4 i3 hi3 i2 hi2 e he => ?_, fun i4 hi4 i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hm.2.2 i4 i3 i2 e (Nat.zero_le _) hi4 hi3 hi2 he, hmask_bit]
        by_cases h1 : i2 < i3 <;> by_cases h2 : i3 < i4 <;> simp [pred, h23, h34, h1, h2]
      · rw [ht4_eq, hv.2.2 i4 i3 i2 e (Nat.zero_le _) hi4 hi3 hi2 he]
        by_cases h1 : i2 < i3 <;> by_cases h2 : i3 < i4 <;> simp [pred, h23, h34, h1, h2]
    · -- `b2 = b3`, `b3 ≠ b4`: `triMask23`, `tri4_23`
      have hm := tri23_mul_spec (s := g.stride) (x := g.maskEff) false hs8 (by simpa using hmask_s)
      have hv := tri23_mul_spec (s := g.stride) (x := vUnit0) true hs8 (by simpa using hvu_s7)
      dsimp only at hm hv
      simp only [Bool.false_eq_true, ↓reduceIte] at hm hv
      have htm_eq : triMaskEff = stripes g.W3 8 * (tri8Aux g.stride g.W2 false 8 0 * g.maskEff) := by
        rw [show triMaskEff = g.triMask23 by simp [triMaskEff, h23, h34]]
        change fastStripes g.W3 8 * (tri8Aux g.stride g.W2 false 8 0 * g.maskEff) = _
        rw [fastStripes_eq]
      have ht4_eq : tri4 * vUnit0 = stripes (g.W3 + 1) 8 * (tri8Aux g.stride g.W2 false 8 0 * vUnit0) := by
        rw [show tri4 = g.tri4_23 by simp [tri4, h23, h34]]
        change (fastStripes (g.W3 + 1) 8 * tri8Aux g.stride g.W2 false 8 0) * vUnit0 = _
        rw [fastStripes_eq, mul_assoc]
      refine ⟨htm_eq ▸ (by simpa only [hW4, hW3, hW2] using hm.1 trivial),
              fun i4 hi4 i3 hi3 i2 hi2 e he => ?_, fun i4 hi4 i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hW3, hW2, hm.2 i4 hi4 i3 hi3 i2 hi2 e he, hmask_bit]
        simp [pred, h23, h34]
      · rw [ht4_eq, hW3, hW2, hv.2 i4 hi4 i3 hi3 i2 hi2 e he]
        simp [pred, h23, h34]
    · -- `b2 ≠ b3`, `b3 = b4`: `triMask34`, `tri4_34`
      have hm := tri34_mul_spec (s := g.stride) (x := g.maskEff) false hs8 (by simpa using hmask_s)
      have hv := tri34_mul_spec (s := g.stride) (x := vUnit0) true hs8 (by simpa using hvu_s7)
      dsimp only at hm hv
      simp only [Bool.false_eq_true, ↓reduceIte] at hm hv
      have hb23 : (b2 == b3) = false := beq_false_of_ne h23
      have hb34 : (b3 == b4) = true := beq_iff_eq.mpr h34
      have htm_eq : triMaskEff = (tri8Aux g.W2 g.W3 false 8 0 * stripes g.stride 8) * g.maskEff := by
        rw [show triMaskEff = g.triMask34 by simp only [triMaskEff, hb23, hb34, Bool.false_eq_true, ↓reduceIte]]
        change (tri8Aux g.W2 g.W3 false 8 0 * fastStripes g.stride 8) * g.maskEff = _
        rw [fastStripes_eq]
      have ht4_eq : tri4 * vUnit0 = (tri8Aux g.W2 g.W3 true 8 0 * stripes g.stride 8) * vUnit0 := by
        rw [show tri4 = g.tri4_34 by simp only [tri4, hb23, hb34, Bool.false_eq_true, ↓reduceIte]]
        change (tri8Aux g.W2 g.W3 true 8 0 * fastStripes g.stride 8) * vUnit0 = _
        rw [fastStripes_eq]
      refine ⟨htm_eq ▸ (by simpa only [hW4, hW3, hW2] using hm.1),
              fun i4 hi4 i3 hi3 i2 hi2 e he => ?_, fun i4 hi4 i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hW3, hW2, hm.2 i4 hi4 i3 hi3 i2 hi2 e he, hmask_bit]
        simp only [pred, h34, show ¬ b2 = b4 by omega, ↓reduceIte, Bool.true_and]
      · rw [ht4_eq, hW3, hW2, hv.2 i4 hi4 i3 hi3 i2 hi2 e he]
        simp only [pred, h34, show ¬ b2 = b4 by omega, ↓reduceIte, Bool.true_and]
    · -- `b2 ≠ b3`, `b3 ≠ b4`: `triMaskFull`, `tri4Full`
      have hm := stripes_3d_mul_spec (s := g.stride) (x := g.maskEff) (by omega) hmask_s
      have h2d := stripes_2d_mul_spec (s := g.stride) (x := vUnit0) (by omega) (by
        have : 1 ≤ 2 ^ 7 := Nat.two_pow_pos 7; nlinarith)
      dsimp only at hm h2d
      have htm_eq : triMaskEff =
          stripes g.W3 8 * (stripes g.W2 8 * (stripes g.stride 8 * g.maskEff)) := by
        rw [show triMaskEff = g.triMaskFull by simp [triMaskEff, h23, h34]]
        change fastStripes g.W3 8 * ((fastStripes g.W2 8 * fastStripes g.stride 8) * g.maskEff) = _
        rw [fastStripes_eq, fastStripes_eq, fastStripes_eq, mul_assoc]
      have ht4_eq : tri4 * vUnit0 =
          stripes (g.W3 + 1) 8 * (stripes g.W2 8 * (stripes g.stride 8 * vUnit0)) := by
        rw [show tri4 = g.tri4Full by simp [tri4, h23, h34]]
        change (fastStripes (g.W3 + 1) 8 * (fastStripes g.W2 8 * fastStripes g.stride 8)) * vUnit0 = _
        rw [fastStripes_eq, fastStripes_eq, fastStripes_eq, mul_assoc, mul_assoc]
      have h2d_sh : (stripes g.W2 8 * (stripes g.stride 8 * vUnit0)) * 2 ^ 7 < 2 ^ g.W3 := by
        rw [mul_assoc, mul_assoc]
        exact stripes_mul_lt (stripes_mul_lt hvu_s7)
      refine ⟨htm_eq ▸ (by simpa only [hW4, hW3, hW2] using hm.1),
              fun i4 hi4 i3 hi3 i2 hi2 e he => ?_, fun i4 hi4 i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hW3, hW2, hm.2 i4 hi4 i3 hi3 i2 hi2 e he, hmask_bit]
        simp [pred, h23, h34]
      · rw [ht4_eq, show i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e =
              i4 * g.W3 + (i3 * g.W2 + i2 * g.stride + e) by ring]
        have hlt3 : i3 * g.W2 + i2 * g.stride + e < g.W3 := by
          have h1 : (i2 + 1) * g.stride ≤ 8 * g.stride := Nat.mul_le_mul_right g.stride hi2
          have h2 : (i3 + 1) * g.W2 ≤ 8 * g.W2 := Nat.mul_le_mul_right g.W2 hi3
          rw [hW3, hW2] at *; nlinarith
        rw [stripes_shift_mul_testBit hi4 hlt3 h2d_sh]
        simp only [pred, h23, h34, ↓reduceIte, Bool.true_and]
        by_cases hle : i4 ≤ e
        · have hle3 : i4 ≤ i3 * g.W2 + i2 * g.stride + e := by omega
          have hsub : i3 * g.W2 + i2 * g.stride + e - i4 = i3 * g.W2 + i2 * g.stride + (e - i4) := by omega
          simp only [decide_eq_true hle, decide_eq_true hle3, Bool.true_and, hsub]
          rw [hW2, h2d.2 i3 hi3 i2 hi2 (e - i4) (by omega)]
        · simp only [decide_eq_false hle, Bool.false_and]
          have hvu_small : vUnit0 < 2 ^ (g.stride - 7) := by
            apply Nat.lt_of_mul_lt_mul_right (a := 2 ^ 7)
            rw [← pow_add, Nat.sub_add_cancel (by omega : 7 ≤ g.stride)]
            exact hvu_s7
          by_cases h0 : i3 * g.W2 + i2 * g.stride = 0
          · rw [h0, zero_add, decide_eq_false hle, Bool.false_and]
          · have hle3 : i4 ≤ i3 * g.W2 + i2 * g.stride + e := by
              have : g.stride ≤ i3 * g.W2 + i2 * g.stride := by
                cases i3 with
                | zero =>
                  cases i2 with
                  | zero => simp at h0
                  | succ i2 => rw [zero_mul, zero_add, add_mul, one_mul]; omega
                | succ i3 =>
                  rw [add_mul, one_mul, hW2]; omega
              omega
            simp only [decide_eq_true hle3, Bool.true_and]
            have hvu0 : vUnit0.testBit (g.stride + e - i4) = false :=
              Nat.testBit_lt_two_pow (hvu_small.trans_le
                (Nat.pow_le_pow_right (by decide) (by omega)))
            cases i2 with
            | zero =>
              cases i3 with
              | zero => simp at h0
              | succ i3 =>
                have hsub : (i3 + 1) * g.W2 + 0 * g.stride + e - i4 =
                    i3 * g.W2 + 7 * g.stride + (g.stride + e - i4) := by
                  rw [add_mul, one_mul, zero_mul, add_zero, hW2]; omega
                rw [hsub, hW2, h2d.2 i3 (by omega) 7 (by decide) (g.stride + e - i4) (by omega), hvu0]
            | succ i2 =>
              have hsub : i3 * g.W2 + (i2 + 1) * g.stride + e - i4 =
                  i3 * g.W2 + i2 * g.stride + (g.stride + e - i4) := by
                rw [add_mul, one_mul]; omega
              rw [hsub, hW2, h2d.2 i3 hi3 i2 (by omega) (g.stride + e - i4) (by omega), hvu0]
  obtain ⟨htm_lt, htm_bit, ht4_bit⟩ := hcore
  have hq_decomp : ∀ q < 512,
      q * g.stride = (q / 64) * g.W3 + ((q % 64) / 8) * g.W2 + (q % 8) * g.stride := by
    intro q _
    have hqd : q = (q / 64) * 64 + ((q % 64) / 8) * 8 + q % 8 := by omega
    conv_lhs => rw [hqd]
    rw [hW3, hW2]; ring
  refine ⟨htm_lt, htm_bit, ?_, ?_, ?_, ?_, ?_⟩
  · intro q e he1 he2
    by_cases hq : q < 512
    · rw [hq_decomp q hq, htm_bit (q / 64) (by omega) ((q % 64) / 8) (by omega) (q % 8) (by omega) e he2]
      simp [show ¬ e < g.pEff by omega]
    · have hge : g.W4 ≤ q * g.stride + e := by
        have hW4 : g.W4 = 512 * g.stride := by change 8 * (8 * (8 * g.stride)) = 512 * g.stride; ring
        have : 512 * g.stride ≤ q * g.stride := Nat.mul_le_mul_right g.stride (by omega)
        omega
      exact Nat.testBit_lt_two_pow (htm_lt.trans_le (Nat.pow_le_pow_right (by decide) hge))
  · intro q e1 e2 he12 he2 hm2
    by_cases hq : q < 512
    · rw [hq_decomp q hq, htm_bit (q / 64) (by omega) ((q % 64) / 8) (by omega) (q % 8) (by omega) e2 he2] at hm2
      rw [hq_decomp q hq, htm_bit (q / 64) (by omega) ((q % 64) / 8) (by omega) (q % 8) (by omega) e1 (by omega)]
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hm2 ⊢
      exact ⟨hm2.1, by omega⟩
    · exfalso
      have hge : g.W4 ≤ q * g.stride + e2 := by
        have hW4 : g.W4 = 512 * g.stride := by change 8 * (8 * (8 * g.stride)) = 512 * g.stride; ring
        have : 512 * g.stride ≤ q * g.stride := Nat.mul_le_mul_right g.stride (by omega)
        omega
      have hf := Nat.testBit_lt_two_pow (htm_lt.trans_le (Nat.pow_le_pow_right (by decide) hge))
      rw [hf] at hm2; cases hm2
  · exact (Nat.and_le_right).trans_lt htm_lt
  · intro pos hpos; rw [Nat.testBit_and, Bool.and_eq_true] at hpos; exact hpos.2
  · intro i4 hi4 i3 hi3 i2 hi2 e he
    unfold tv0
    rw [Nat.testBit_and, ht4_bit i4 hi4 i3 hi3 i2 hi2 e he, htm_bit i4 hi4 i3 hi3 i2 hi2 e he]
    by_cases he_lt : e < g.pEff
    · rw [hvu_bit i4 e he_lt, decide_eq_true he_lt]
      cases pred i2 i3 i4 <;> simp
    · simp [he_lt]

/-- Complete specification of `triMaskEff` and `tv0` for a 2D Subcase `3g` tile `(b2, b3)`. -/
lemma tile2_masks_spec {p w shLow b2 b3 l1Batch : ℕ}
    (hsh : shLow ≤ p) (hl1 : l1Batch ≤ p - shLow) :
    let g := mkTileGeom p w shLow
    let pred := fun i2 i3 => if b2 = b3 then decide (i2 < i3) else true
    let triMaskEff := if b2 == b3 then g.triMask2D_23 else g.triMask2DFull
    let tri3 := if b2 == b3 then g.tri3_23 else g.tri3Full
    let vUnit0 := ((1 <<< l1Batch) - 1) <<< (g.pEff - l1Batch)
    let tv0 := (tri3 * vUnit0) &&& triMaskEff
    triMaskEff < 2 ^ g.W3 ∧
    (∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
      triMaskEff.testBit (i3 * g.W2 + i2 * g.stride + e) = (pred i2 i3 && decide (e < g.pEff))) ∧
    (∀ q e, g.pEff ≤ e → e < g.stride → triMaskEff.testBit (q * g.stride + e) = false) ∧
    (∀ q e1 e2, e1 ≤ e2 → e2 < g.stride →
      triMaskEff.testBit (q * g.stride + e2) = true → triMaskEff.testBit (q * g.stride + e1) = true) ∧
    tv0 < 2 ^ g.W3 ∧
    (∀ pos, tv0.testBit pos = true → triMaskEff.testBit pos = true) ∧
    (∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
      tv0.testBit (i3 * g.W2 + i2 * g.stride + e) =
        (pred i2 i3 && decide (e < g.pEff) && decide (g.pEff - l1Batch + i3 ≤ e))) := by
  intro g pred triMaskEff tri3 vUnit0 tv0
  have hpEff : g.pEff = p - shLow := rfl
  have hst_ge : g.pEff + 10 ≤ g.stride := by
    change p - shLow + 10 ≤ if shLow == 0 then p + w + 10 else p - shLow + 10
    split <;> omega
  have hs8 : 8 ≤ g.stride := by omega
  have hmask_lt : g.maskEff < 2 ^ g.pEff := by
    change (1 <<< g.pEff) - 1 < 2 ^ g.pEff
    rw [Nat.shiftLeft_eq, one_mul]; exact Nat.sub_lt (Nat.two_pow_pos _) Nat.zero_lt_one
  have hmask_s : g.maskEff < 2 ^ g.stride :=
    hmask_lt.trans (Nat.pow_lt_pow_right (by decide) (by omega))
  have hmask_bit : ∀ e, g.maskEff.testBit e = decide (e < g.pEff) := by
    intro e; change ((1 <<< g.pEff) - 1).testBit e = decide (e < g.pEff)
    rw [Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one]
  have hvu_lt : vUnit0 < 2 ^ g.pEff := by
    unfold vUnit0
    rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
    have h1 := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos l1Batch) Nat.zero_lt_one)
      (Nat.two_pow_pos (g.pEff - l1Batch))
    rwa [← pow_add, Nat.add_sub_of_le (hpEff.symm ▸ hl1)] at h1
  have hvu_s7 : vUnit0 * 2 ^ 7 < 2 ^ g.stride := by
    calc vUnit0 * 2 ^ 7 < 2 ^ g.pEff * 2 ^ 7 := Nat.mul_lt_mul_of_pos_right hvu_lt (Nat.two_pow_pos _)
      _ = 2 ^ (g.pEff + 7) := (pow_add 2 _ _).symm
      _ < 2 ^ g.stride := Nat.pow_lt_pow_right (by decide) (by omega)
  have hvu_bit : ∀ i3 e, e < g.pEff →
      (decide (i3 ≤ e) && vUnit0.testBit (e - i3)) = decide (g.pEff - l1Batch + i3 ≤ e) := by
    intro i3 e he
    unfold vUnit0
    rw [Nat.testBit_shiftLeft, Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one]
    by_cases h : g.pEff - l1Batch + i3 ≤ e
    · simp only [decide_eq_true h, decide_eq_true (by omega : i3 ≤ e),
        decide_eq_true (by omega : g.pEff - l1Batch ≤ e - i3),
        decide_eq_true (by omega : e - i3 - (g.pEff - l1Batch) < l1Batch), Bool.and_self]
    · simp only [decide_eq_false h]
      by_cases hi : i3 ≤ e
      · simp [hi, show ¬ g.pEff - l1Batch ≤ e - i3 by omega]
      · simp [hi]
  have hcore : triMaskEff < 2 ^ g.W3 ∧
      (∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
        triMaskEff.testBit (i3 * g.W2 + i2 * g.stride + e) = (pred i2 i3 && decide (e < g.pEff))) ∧
      (∀ i3 < 8, ∀ i2 < 8, ∀ e < g.stride,
        (tri3 * vUnit0).testBit (i3 * g.W2 + i2 * g.stride + e) =
          (pred i2 i3 && (decide (i3 ≤ e) && vUnit0.testBit (e - i3)))) := by
    by_cases h23 : b2 = b3
    · have hm := tri8Aux_mul_spec (s := g.stride) (W := g.W2) (x := g.maskEff) false hs8 le_rfl
        (by simpa using hmask_s) 8 0 (by decide)
      have hv := tri8Aux_mul_spec (s := g.stride) (W := g.W2) (x := vUnit0) true hs8 le_rfl
        (by simpa using hvu_s7) 8 0 (by decide)
      dsimp only at hm hv
      simp only [zero_add, Bool.false_eq_true, ↓reduceIte] at hm hv
      have htm_eq : triMaskEff = tri8Aux g.stride g.W2 false 8 0 * g.maskEff := by
        simp [triMaskEff, h23, g, mkTileGeom]
      have ht3_eq : tri3 = tri8Aux g.stride g.W2 true 8 0 := by
        simp [tri3, h23, g, mkTileGeom]
      have htm_lt : triMaskEff < 2 ^ g.W3 := by
        rw [htm_eq]
        have hsum : ∀ n i0, i0 + n ≤ 8 →
            tri8Aux g.stride g.W2 false n i0 * g.maskEff < 2 ^ ((i0 + n) * g.W2) := by
          intro n
          induction n with
          | zero => intro i0 _; simp [tri8Aux]
          | succ n ihn =>
            intro i0 hle
            have hrec := ihn (i0 + 1) (by omega)
            have hR := tri8Aux_mul_spec (s := g.stride) (W := g.W2) (x := 1) false hs8 le_rfl
              (by simp; omega) n (i0 + 1) (by omega)
            obtain ⟨q, hq⟩ := hR.1
            have hrow : stripes g.stride i0 * g.maskEff < 2 ^ g.W2 := by
              have h1 : stripes g.stride i0 * g.maskEff < 2 ^ (i0 * g.stride) := stripes_mul_lt hmask_s
              have h2 : i0 * g.stride ≤ g.W2 := Nat.mul_le_mul_right g.stride (by omega)
              exact h1.trans_le (Nat.pow_le_pow_right (by decide) h2)
            have hunf : tri8Aux g.stride g.W2 false (n + 1) i0 * g.maskEff =
                (stripes g.stride i0 * g.maskEff) * 2 ^ (i0 * g.W2) +
                2 ^ ((i0 + 1) * g.W2) * (q * g.maskEff) := by
              unfold tri8Aux; rw [fastStripes_eq, add_mul, Nat.shiftLeft_eq]
              simp only [Bool.false_eq_true, ↓reduceIte, add_zero]; rw [hq]; ring
            rw [hunf]
            have hhead : (stripes g.stride i0 * g.maskEff) * 2 ^ (i0 * g.W2) < 2 ^ ((i0 + 1) * g.W2) := by
              rw [add_mul, one_mul, pow_add, mul_comm (2 ^ (i0 * g.W2))]
              exact Nat.mul_lt_mul_of_pos_right hrow (Nat.two_pow_pos _)
            have hq_lt : q * g.maskEff < 2 ^ (n * g.W2) := by
              apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ ((i0 + 1) * g.W2))
              rw [← mul_assoc, ← hq, ← pow_add,
                  show (i0 + 1) * g.W2 + n * g.W2 = (i0 + 1 + n) * g.W2 by ring]
              exact hrec
            have hle_q : q * g.maskEff ≤ 2 ^ (n * g.W2) - 1 := by omega
            have hp1 : 1 ≤ 2 ^ ((i0 + 1) * g.W2) := Nat.two_pow_pos _
            have hp2 : 1 ≤ 2 ^ (n * g.W2) := Nat.two_pow_pos _
            rw [show (i0 + (n + 1)) * g.W2 = (i0 + 1) * g.W2 + n * g.W2 by ring, pow_add]
            nlinarith
        simpa [g, mkTileGeom] using hsum 8 0 (by decide)
      refine ⟨htm_lt, fun i3 hi3 i2 hi2 e he => ?_, fun i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hm.2.2 i3 i2 e (Nat.zero_le _) hi3 hi2 he, hmask_bit]
        simp [pred, h23]
      · rw [ht3_eq, hv.2.2 i3 i2 e (Nat.zero_le _) hi3 hi2 he]
        simp [pred, h23]
    · have hm := stripes_2d_mul_spec (s := g.stride) (x := g.maskEff) (by omega) hmask_s
      dsimp only at hm
      have hW2 : g.W2 = 8 * g.stride := rfl
      have hW3 : g.W3 = 8 * g.W2 := rfl
      have htm_eq : triMaskEff = stripes g.W2 8 * (stripes g.stride 8 * g.maskEff) := by
        rw [show triMaskEff = g.triMask2DFull by simp [triMaskEff, h23]]
        change (fastStripes g.W2 8 * fastStripes g.stride 8) * g.maskEff = _
        rw [fastStripes_eq, fastStripes_eq, mul_assoc]
      have ht3_eq : tri3 * vUnit0 = stripes (g.W2 + 1) 8 * (stripes g.stride 8 * vUnit0) := by
        rw [show tri3 = g.tri3Full by simp [tri3, h23]]
        change (fastStripes (g.W2 + 1) 8 * fastStripes g.stride 8) * vUnit0 = _
        rw [fastStripes_eq, fastStripes_eq, mul_assoc]
      have h1d_sh : (stripes g.stride 8 * vUnit0) * 2 ^ 7 < 2 ^ g.W2 := by
        rw [mul_assoc]; exact stripes_mul_lt hvu_s7
      have hvu_s : vUnit0 < 2 ^ g.stride := by
        have : 1 ≤ 2 ^ 7 := Nat.two_pow_pos 7; nlinarith
      refine ⟨htm_eq ▸ (by simpa only [hW3, hW2] using hm.1),
              fun i3 hi3 i2 hi2 e he => ?_, fun i3 hi3 i2 hi2 e he => ?_⟩
      · rw [htm_eq, hW2, hm.2 i3 hi3 i2 hi2 e he, hmask_bit]
        simp [pred, h23]
      · rw [ht3_eq, show i3 * g.W2 + i2 * g.stride + e = i3 * g.W2 + (i2 * g.stride + e) by ring]
        have hlt2 : i2 * g.stride + e < g.W2 := by
          have : (i2 + 1) * g.stride ≤ 8 * g.stride := Nat.mul_le_mul_right g.stride hi2
          change i2 * g.stride + e < 8 * g.stride; nlinarith
        rw [stripes_shift_mul_testBit hi3 hlt2 h1d_sh]
        simp only [pred, h23, ↓reduceIte, Bool.true_and]
        by_cases hle : i3 ≤ e
        · have hle2 : i3 ≤ i2 * g.stride + e := by omega
          have hsub : i2 * g.stride + e - i3 = g.stride * i2 + (e - i3) := by rw [mul_comm i2 g.stride]; omega
          simp only [decide_eq_true hle, decide_eq_true hle2, Bool.true_and, hsub]
          rw [stripes_mul_testBit hi2 (by omega) hvu_s]
        · simp only [decide_eq_false hle, Bool.false_and]
          have hvu_small : vUnit0 < 2 ^ (g.stride - 7) := by
            apply Nat.lt_of_mul_lt_mul_right (a := 2 ^ 7)
            rw [← pow_add, Nat.sub_add_cancel (by omega : 7 ≤ g.stride)]
            exact hvu_s7
          cases i2 with
          | zero => simp [hle]
          | succ i2 =>
            have hle2 : i3 ≤ (i2 + 1) * g.stride + e := by rw [add_mul, one_mul]; omega
            have hsub : (i2 + 1) * g.stride + e - i3 = g.stride * i2 + (g.stride + e - i3) := by
              rw [add_mul, one_mul, mul_comm i2 g.stride]; omega
            simp only [decide_eq_true hle2, Bool.true_and, hsub]
            rw [stripes_mul_testBit (by omega) (by omega) hvu_s]
            exact Nat.testBit_lt_two_pow (hvu_small.trans_le
              (Nat.pow_le_pow_right (by decide) (by omega)))
  obtain ⟨htm_lt, htm_bit, ht3_bit⟩ := hcore
  have hq_decomp : ∀ q < 64, q * g.stride = (q / 8) * g.W2 + (q % 8) * g.stride := by
    intro q _
    have hqd : q = (q / 8) * 8 + q % 8 := by omega
    conv_lhs => rw [hqd]
    have hW2 : g.W2 = 8 * g.stride := rfl
    rw [hW2]; ring
  refine ⟨htm_lt, htm_bit, ?_, ?_, ?_, ?_, ?_⟩
  · intro q e he1 he2
    by_cases hq : q < 64
    · rw [hq_decomp q hq, htm_bit (q / 8) (by omega) (q % 8) (by omega) e he2]
      simp [show ¬ e < g.pEff by omega]
    · have hge : g.W3 ≤ q * g.stride + e := by
        have hW3 : g.W3 = 64 * g.stride := by change 8 * (8 * g.stride) = 64 * g.stride; ring
        have : 64 * g.stride ≤ q * g.stride := Nat.mul_le_mul_right g.stride (by omega)
        omega
      exact Nat.testBit_lt_two_pow (htm_lt.trans_le (Nat.pow_le_pow_right (by decide) hge))
  · intro q e1 e2 he12 he2 hm2
    by_cases hq : q < 64
    · rw [hq_decomp q hq, htm_bit (q / 8) (by omega) (q % 8) (by omega) e2 he2] at hm2
      rw [hq_decomp q hq, htm_bit (q / 8) (by omega) (q % 8) (by omega) e1 (by omega)]
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hm2 ⊢
      exact ⟨hm2.1, by omega⟩
    · exfalso
      have hge : g.W3 ≤ q * g.stride + e2 := by
        have hW3 : g.W3 = 64 * g.stride := by change 8 * (8 * g.stride) = 64 * g.stride; ring
        have : 64 * g.stride ≤ q * g.stride := Nat.mul_le_mul_right g.stride (by omega)
        omega
      have hf := Nat.testBit_lt_two_pow (htm_lt.trans_le (Nat.pow_le_pow_right (by decide) hge))
      rw [hf] at hm2; cases hm2
  · exact (Nat.and_le_right).trans_lt htm_lt
  · intro pos hpos; rw [Nat.testBit_and, Bool.and_eq_true] at hpos; exact hpos.2
  · intro i3 hi3 i2 hi2 e he
    unfold tv0
    rw [Nat.testBit_and, ht3_bit i3 hi3 i2 hi2 e he, htm_bit i3 hi3 i2 hi2 e he]
    by_cases he_lt : e < g.pEff
    · rw [hvu_bit i3 e he_lt, decide_eq_true he_lt]
      cases pred i2 i3 <;> simp
    · simp [he_lt]

/-- Complete specification of `buildVTree triMaskEff W d len tv`. -/
lemma buildVTree_spec {stride pEff W triMaskEff : ℕ}
    (hpad : pEff + 8 ≤ stride) (hmask_lt : triMaskEff < 2 ^ W)
    (hmask_pad : ∀ q e, pEff ≤ e → e < stride → triMaskEff.testBit (q * stride + e) = false)
    (hmask_down : ∀ q e1 e2, e1 ≤ e2 → e2 < stride →
      triMaskEff.testBit (q * stride + e2) = true → triMaskEff.testBit (q * stride + e1) = true) :
    ∀ d len tv, len ≤ 2 ^ d →
      (∀ pos, tv.testBit pos = true → triMaskEff.testBit pos = true) →
      tv < 2 ^ W →
      buildVTree triMaskEff W d len tv < 2 ^ (2 ^ d * W) ∧
      (∀ j < len, ∀ q e, q * stride + e < W → e < stride →
        (buildVTree triMaskEff W d len tv).testBit (j * W + (q * stride + e)) =
          (triMaskEff.testBit (q * stride + e) && decide (j ≤ e) &&
            tv.testBit (q * stride + (e - j)))) := by
  intro d
  induction d with
  | zero =>
    intro len tv hlen hsub htv_lt
    cases len with
    | zero =>
      refine ⟨by simp [buildVTree], fun j hj => by omega⟩
    | succ len =>
      have hlen0 : len = 0 := by omega
      subst hlen0
      simp only [buildVTree, pow_zero, one_mul]
      refine ⟨htv_lt, fun j hj q e _ _ => ?_⟩
      have hj0 : j = 0 := by omega
      subst hj0
      simp only [zero_mul, zero_add, Nat.zero_le, decide_true, Bool.and_true, Nat.sub_zero]
      cases h : tv.testBit (q * stride + e)
      · simp
      · simp [hsub _ h]
  | succ d ih =>
    intro len tv hlen hsub htv_lt
    cases len with
    | zero =>
      refine ⟨by simp [buildVTree], fun j hj => by omega⟩
    | succ len' =>
      by_cases htv0 : tv = 0
      · subst htv0
        simp only [buildVTree, beq_self_eq_true, ↓reduceIte, Nat.zero_testBit, Bool.and_false]
        exact ⟨Nat.two_pow_pos _, fun _ _ _ _ _ _ => trivial⟩
      · simp only [buildVTree]
        set len := len' + 1
        have htvb : (tv == 0) = false := by simp [htv0]
        simp only [htvb, Bool.false_eq_true, ↓reduceIte, Nat.shiftLeft_eq, one_mul]
        by_cases hhalf : len ≤ 2 ^ d
        · simp only [hhalf, ↓reduceIte]
          have hrec := ih len tv hhalf hsub htv_lt
          refine ⟨hrec.1.trans_le (Nat.pow_le_pow_right (by decide)
            (Nat.mul_le_mul_right W (Nat.pow_le_pow_right (by decide) (by omega)))), hrec.2⟩
        · simp only [hhalf, ↓reduceIte]
          have hL := ih (2 ^ d) tv le_rfl hsub htv_lt
          have hsh := shiftPow2_spec hpad hmask_pad hmask_down d tv hsub
          set tvR := shiftPow2 triMaskEff d tv
          have htvR_lt : tvR < 2 ^ W := by
            by_contra! hge
            -- Every set bit of `tvR` is `< W` because `triMaskEff < 2 ^ W`!
            have hlt' : tvR < 2 ^ W := by
              have hmod : tvR % 2 ^ W = tvR := by
                apply Nat.eq_of_testBit_eq; intro k
                rw [Nat.testBit_mod_two_pow]
                by_cases hk : k < W
                · simp [hk]
                · simp only [decide_eq_false hk, Bool.false_and]
                  cases htk : tvR.testBit k
                  · rfl
                  · exfalso
                    have hm := hsh.1 k htk
                    have h0 := Nat.testBit_lt_two_pow (hmask_lt.trans_le
                      (Nat.pow_le_pow_right (by decide) (by omega : W ≤ k)))
                    rw [h0] at hm; cases hm
              rw [← hmod]; exact Nat.mod_lt _ (Nat.two_pow_pos W)
            omega
          have hR := ih (len - 2 ^ d) tvR (by omega) hsh.1 htvR_lt
          have hpowW : 2 ^ (d + 1) * W = 2 ^ d * W + 2 ^ d * W := by rw [pow_succ, mul_two, add_mul]
          have hWsh : W * 2 ^ d = 2 ^ d * W := mul_comm W (2 ^ d)
          refine ⟨?_, ?_⟩
          · rw [hWsh, hpowW, pow_add]
            have h1 := hL.1
            have h2 : buildVTree triMaskEff W d (len - 2 ^ d) tvR ≤ 2 ^ (2 ^ d * W) - 1 := by omega
            have hp := Nat.two_pow_pos (2 ^ d * W)
            nlinarith
          · intro j hj q e hqe he
            rw [← Nat.shiftLeft_eq, hWsh, testBit_add_shiftLeft hL.1]
            by_cases hjL : j < 2 ^ d
            · have hidx : j * W + (q * stride + e) < 2 ^ d * W := by
                have : (j + 1) * W ≤ 2 ^ d * W := Nat.mul_le_mul_right W hjL
                nlinarith
              simp only [hidx, ↓reduceIte]
              exact hL.2 j hjL q e hqe he
            · have hidx : ¬ j * W + (q * stride + e) < 2 ^ d * W := by
                have : 2 ^ d * W ≤ j * W := Nat.mul_le_mul_right W (by omega)
                nlinarith
              have hsubW : j * W + (q * stride + e) - 2 ^ d * W =
                  (j - 2 ^ d) * W + (q * stride + e) := by
                have : 2 ^ d * W ≤ j * W := Nat.mul_le_mul_right W (by omega)
                rw [Nat.sub_add_comm this, ← Nat.mul_sub_right_distrib]
              simp only [hidx, ↓reduceIte, hsubW]
              rw [hR.2 (j - 2 ^ d) (by omega) q e hqe he]
              by_cases hm : triMaskEff.testBit (q * stride + e) = true
              · simp only [hm, Bool.true_and]
                by_cases hj1 : j - 2 ^ d ≤ e
                · simp only [decide_eq_true hj1, Bool.true_and]
                  rw [hsh.2 q (e - (j - 2 ^ d)) (by omega)]
                  by_cases hj2 : 2 ^ d ≤ e - (j - 2 ^ d)
                  · have hjle : j ≤ e := by omega
                    have hmd := hmask_down q (e - (j - 2 ^ d)) e (by omega) he hm
                    simp only [decide_eq_true hj2, decide_eq_true hjle, hmd, Bool.true_and,
                      show e - (j - 2 ^ d) - 2 ^ d = e - j by omega]
                  · have hnot : ¬ j ≤ e := by omega
                    simp [hj2, hnot]
                · have hnot : ¬ j ≤ e := by omega
                  simp [hj1, hnot]
              · have hmf : triMaskEff.testBit (q * stride + e) = false := by
                  cases h : triMaskEff.testBit (q * stride + e) <;> simp_all
                simp [hmf]

/-- Structural relation describing the leaves of a balanced `U3Tree`. -/
inductive TreeRel : ℕ → ℕ → (ℕ → ℕ → ℕ → Prop) → U3Tree → Prop
  | nil {d P} : TreeRel d 0 P .nil
  | leaf {P m3 u3} : P 0 m3 u3 → TreeRel 0 1 P (.leaf m3 u3)
  | node {d len l r P} (hlen : len ≤ 2 ^ (d + 1)) (hpos : 0 < len)
      (hl : TreeRel d (min (2 ^ d) len) P l)
      (hr : TreeRel d (len - 2 ^ d) (fun j m u => P (j + 2 ^ d) m u) r) :
      TreeRel (d + 1) len P (.node l r)

lemma TreeRel.le_pow {d len P tree} (h : TreeRel d len P tree) : len ≤ 2 ^ d := by
  cases h with
  | nil => exact Nat.zero_le _
  | leaf => exact le_rfl
  | node hlen _ _ _ => exact hlen

lemma TreeRel.mono {d len P Q tree} (h : TreeRel d len P tree)
    (hPQ : ∀ j m u, P j m u → Q j m u) : TreeRel d len Q tree := by
  induction h generalizing Q with
  | nil => exact .nil
  | leaf hp => exact .leaf (hPQ _ _ _ hp)
  | @node d len l r P hlen hpos _ _ ihl ihr =>
    exact .node hlen hpos (ihl hPQ) (ihr (fun j m u h => hPQ (j + 2 ^ d) m u h))

lemma mkU3Tree_spec {p a s2 : ℕ} :
    ∀ d rem m3_0 u3_0,
      rem ≤ 2 ^ d → s2 + m3_0 + rem ≤ p + 1 →
      (0 < rem → u3_0 < 2 ^ p ∧ 2 ^ (s2 + m3_0) ∣ u3_0 ∧
        3 ^ (a + (s2 + m3_0)) * u3_0 ≡ 2 ^ (s2 + m3_0) [MOD 2 ^ p]) →
      let res := mkU3Tree p (2 ^ p - 1) (p % 2 == 0) d rem m3_0 u3_0
      TreeRel d rem (fun j m3 u3 =>
        m3 = m3_0 + j ∧ u3 < 2 ^ p ∧ 2 ^ (s2 + m3) ∣ u3 ∧
        3 ^ (a + (s2 + m3)) * u3 ≡ 2 ^ (s2 + m3) [MOD 2 ^ p]) res.1 ∧
      (0 < rem → s2 + m3_0 + rem ≤ p →
        res.2 < 2 ^ p ∧ 2 ^ (s2 + (m3_0 + rem)) ∣ res.2 ∧
        3 ^ (a + (s2 + (m3_0 + rem))) * res.2 ≡ 2 ^ (s2 + (m3_0 + rem)) [MOD 2 ^ p]) := by
  intro d
  induction d with
  | zero =>
    intro rem m3_0 u3_0 hrem hlim h0
    cases rem with
    | zero =>
      refine ⟨by simpa [mkU3Tree] using TreeRel.nil, fun h => by omega⟩
    | succ rem' =>
      have hr0 : rem' = 0 := by omega
      subst hr0
      obtain ⟨hu_lt, hu_dvd, hu_mod⟩ := h0 (by omega)
      simp only [mkU3Tree, Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, beq_iff_eq]
      refine ⟨TreeRel.leaf ⟨by omega, hu_lt, hu_dvd, hu_mod⟩, fun _ hle => ?_⟩
      have hsc := Top2p.stepC_sound (a := a) (m := s2 + m3_0) (by omega) hu_dvd hu_mod
      refine ⟨hsc.1, ?_, ?_⟩
      · rw [show s2 + (m3_0 + (0 + 1)) = s2 + m3_0 + 1 by omega]; exact hsc.2.1
      · rw [show s2 + (m3_0 + (0 + 1)) = s2 + m3_0 + 1 by omega]; exact hsc.2.2
  | succ d ih =>
    intro rem m3_0 u3_0 hrem hlim h0
    cases rem with
    | zero =>
      refine ⟨by simpa [mkU3Tree] using TreeRel.nil, fun h => by omega⟩
    | succ rem' =>
      set rem := rem' + 1
      have hrem_pos : 0 < rem := by omega
      have hsh : (1 <<< d) = 2 ^ d := by rw [Nat.shiftLeft_eq, one_mul]
      set takeL := min (2 ^ d) rem
      have hL := ih takeL m3_0 u3_0 (Nat.min_le_left _ _) (by omega) (fun _ => h0 hrem_pos)
      set rL := mkU3Tree p (2 ^ p - 1) (p % 2 == 0) d takeL m3_0 u3_0
      have hR := ih (rem - takeL) (m3_0 + takeL) rL.2 (by omega) (by omega) (fun hpos =>
        hL.2 (by omega) (by omega))
      set rR := mkU3Tree p (2 ^ p - 1) (p % 2 == 0) d (rem - takeL) (m3_0 + takeL) rL.2
      have hunf : mkU3Tree p (2 ^ p - 1) (p % 2 == 0) (d + 1) rem m3_0 u3_0 = (.node rL.1 rR.1, rR.2) := by
        unfold mkU3Tree
        have hb : (rem == 0) = false := by simp [rem]
        simp only [hb, Bool.false_eq_true, ↓reduceIte, hsh]
        rfl
      rw [hunf]
      refine ⟨?_, ?_⟩
      · apply TreeRel.node hrem hrem_pos hL.1
        by_cases hle : rem ≤ 2 ^ d
        · have hsub0 : rem - takeL = 0 := by unfold takeL; omega
          have hsub0' : rem - 2 ^ d = 0 := by omega
          have hrR1 : rR.1 = .nil := by
            unfold rR; rw [hsub0]; cases d <;> simp [mkU3Tree]
          rw [hsub0', hrR1]; exact .nil
        · have htL : takeL = 2 ^ d := by unfold takeL; omega
          rw [htL] at hR
          exact hR.1.mono fun j m3 u3 ⟨hm, h1, h2, h3⟩ =>
            ⟨by omega, h1, h2, h3⟩
      · intro _ hle
        by_cases hle2 : rem ≤ 2 ^ d
        · have hsub0 : rem - takeL = 0 := by unfold takeL; omega
          have htL : takeL = rem := by unfold takeL; omega
          have hrR2 : rR.2 = rL.2 := by
            unfold rR; rw [hsub0]
            cases d <;> simp [mkU3Tree]
          rw [hrR2, ← htL]
          exact hL.2 (by omega) (by omega)
        · have hposR : 0 < rem - takeL := by unfold takeL; omega
          have hr2 := hR.2 hposR (by omega)
          rwa [show m3_0 + takeL + (rem - takeL) = m3_0 + rem by omega] at hr2

lemma maskU3Tree_spec {maskB d len P tree} (h : TreeRel d len P tree) :
    TreeRel d len (fun j m3 u3 => ∃ uFull, P j m3 uFull ∧ u3 = uFull &&& maskB)
      (maskU3Tree maskB tree) := by
  induction h with
  | nil => exact .nil
  | leaf hp => exact .leaf ⟨_, hp, rfl⟩
  | node hlen hpos _ _ ihl ihr => exact .node hlen hpos ihl ihr

lemma allU3Tree_spec {f d len P tree} (h : TreeRel d len P tree)
    (hall : allU3Tree f tree = true) :
    ∀ j < len, ∃ m3 u3, P j m3 u3 ∧ f m3 u3 = true := by
  induction h with
  | nil => intro j hj; omega
  | leaf hp =>
    intro j hj
    have : j = 0 := by omega
    subst this
    exact ⟨_, _, hp, hall⟩
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    simp only [allU3Tree, Bool.and_eq_true] at hall
    intro j hj
    by_cases hjL : j < 2 ^ d
    · exact ihl hall.1 j (by omega)
    · obtain ⟨m3, u3, hp, hf⟩ := ihr hall.2 (j - 2 ^ d) (by omega)
      rw [Nat.sub_add_cancel (by omega)] at hp
      exact ⟨m3, u3, hp, hf⟩

/-- Exact leaf lookup at index `j` in a depth-`d` `U3Tree`. -/
def U3Tree.getLeaf : ℕ → ℕ → U3Tree → Option (ℕ × ℕ)
  | _, _, .nil => none
  | 0, 0, .leaf m3 u3 => some (m3, u3)
  | _, _, .leaf _ _ => none
  | d + 1, j, .node l r =>
    if j < 2 ^ d then U3Tree.getLeaf d j l else U3Tree.getLeaf d (j - 2 ^ d) r
  | 0, _, .node _ _ => none

lemma TreeRel.getLeaf_exists {d len P tree} (h : TreeRel d len P tree) :
    ∀ j < len, ∃ m3 u3, tree.getLeaf d j = some (m3, u3) ∧ P j m3 u3 := by
  induction h with
  | nil => intro j hj; omega
  | leaf hp =>
    intro j hj
    have : j = 0 := by omega
    subst this
    exact ⟨_, _, rfl, hp⟩
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    intro j hj
    by_cases hjL : j < 2 ^ d
    · obtain ⟨m3, u3, hget, hp⟩ := ihl j (by omega)
      exact ⟨m3, u3, by simp [U3Tree.getLeaf, hjL, hget], hp⟩
    · obtain ⟨m3, u3, hget, hp⟩ := ihr (j - 2 ^ d) (by omega)
      rw [Nat.sub_add_cancel (by omega)] at hp
      exact ⟨m3, u3, by simp [U3Tree.getLeaf, hjL, hget], hp⟩

lemma maskU3Tree_getLeaf {maskB : ℕ} :
    ∀ d j tree m3 u3, tree.getLeaf d j = some (m3, u3) →
      (maskU3Tree maskB tree).getLeaf d j = some (m3, u3 &&& maskB) := by
  intro d
  induction d with
  | zero =>
    intro j tree m3 u3 h
    cases tree <;> cases j <;> simp [U3Tree.getLeaf, maskU3Tree] at h ⊢
    exact ⟨h.1, congrArg (· &&& maskB) h.2⟩
  | succ d ih =>
    intro j tree m3 u3 h
    cases tree with
    | nil => simp [U3Tree.getLeaf] at h
    | leaf _ _ => simp [U3Tree.getLeaf] at h
    | node l r =>
      simp only [U3Tree.getLeaf, maskU3Tree] at h ⊢
      split at h
      · rename_i hlt; simp only [hlt, ↓reduceIte]; exact ih j l m3 u3 h
      · rename_i hge; simp only [hge, ↓reduceIte]; exact ih (j - 2 ^ d) r m3 u3 h

/-- Specification of `buildZ4`: bounded by `2^(2^d * W4)` and slot `j` equals the `j`-th leaf tile. -/
lemma buildZ4_spec {p maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 : ℕ}
    (hmask_lt : maskTile4 < 2 ^ W4) :
    ∀ {d len P tree}, TreeRel d len P tree →
      let Z := buildZ4 p (2 ^ p) maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 d tree
      Z < 2 ^ (2 ^ d * W4) ∧
      (∀ j m3 u3, tree.getLeaf d j = some (m3, u3) → ∀ e < W4,
        Z.testBit (j * W4 + e) =
          (let s3 := s2 + m3
           let l1_j :=
             if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
             else (if p ≤ s3 + d4_0 + 1 then 0 else p - s3 - d4_0 - 1)
           if l1_j == 0 then 0
           else
             let negU3 := (2 ^ p - u3) &&& maskP
             let t3 := ((negU3 <<< d3_0) &&& maskP) >>> shLow
             let t4 := ((u3 <<< d4_0) &&& maskP) >>> shLow
             (base012 + tPos4 * t4 + tNeg4 * t3) &&& maskTile4).testBit e) ∧
      (∀ j e, len ≤ j → e < W4 → Z.testBit (j * W4 + e) = false) := by
  intro d len P tree hrel
  induction hrel with
  | nil =>
    refine ⟨by simp [buildZ4], fun j m3 u3 h => by simp [U3Tree.getLeaf] at h,
            fun _ _ _ _ => by simp [buildZ4]⟩
  | @leaf P m3 u3 hp =>
    dsimp only [buildZ4]
    have hlt : (if (if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
        else (if p ≤ s2 + m3 + d4_0 + 1 then 0 else p - (s2 + m3) - d4_0 - 1)) == 0 then 0
        else (base012 + tPos4 * (((u3 <<< d4_0) &&& maskP) >>> shLow) +
          tNeg4 * (((((2 ^ p - u3) &&& maskP) <<< d3_0) &&& maskP) >>> shLow)) &&& maskTile4) <
        2 ^ (2 ^ 0 * W4) := by
      simp only [pow_zero, one_mul]
      by_cases h0 : ((if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
          else (if p ≤ s2 + m3 + d4_0 + 1 then 0 else p - (s2 + m3) - d4_0 - 1)) == 0) = true
      · simp only [h0, ↓reduceIte]; exact Nat.two_pow_pos _
      · simp only [h0, Bool.false_eq_true, ↓reduceIte]; exact (Nat.and_le_right).trans_lt hmask_lt
    refine ⟨hlt, fun j m3' u3' hget e _ => ?_, fun j e hj _ => ?_⟩
    · cases j with
      | zero =>
        simp only [U3Tree.getLeaf, Option.some.injEq, Prod.mk.injEq] at hget
        obtain ⟨rfl, rfl⟩ := hget
        simp
      | succ _ => simp [U3Tree.getLeaf] at hget
    · have hge : W4 ≤ j * W4 + e := by
        have : 1 * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 hj; omega
      exact Nat.testBit_lt_two_pow (by
        simp only [pow_zero, one_mul] at hlt
        exact hlt.trans_le (Nat.pow_le_pow_right (by decide) hge))
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    dsimp only [buildZ4] at ihl ihr ⊢
    set zL := buildZ4 p (2 ^ p) maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 d l
    set zR := buildZ4 p (2 ^ p) maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 d r
    have hWsh : W4 <<< d = 2 ^ d * W4 := by rw [Nat.shiftLeft_eq, mul_comm]
    have hpow : 2 ^ (d + 1) * W4 = 2 ^ d * W4 + 2 ^ d * W4 := by rw [pow_succ, mul_two, add_mul]
    refine ⟨?_, ?_, ?_⟩
    · rw [hWsh, Nat.shiftLeft_eq, hpow, pow_add]
      have h1 := ihl.1
      have h2 : zR ≤ 2 ^ (2 ^ d * W4) - 1 := by omega
      have hp := Nat.two_pow_pos (2 ^ d * W4)
      nlinarith
    · intro j m3 u3 hget e he
      simp only [U3Tree.getLeaf] at hget
      rw [hWsh, testBit_add_shiftLeft ihl.1]
      by_cases hjL : j < 2 ^ d
      · simp only [hjL, ↓reduceIte] at hget
        have hidx : j * W4 + e < 2 ^ d * W4 := by
          have : (j + 1) * W4 ≤ 2 ^ d * W4 := Nat.mul_le_mul_right W4 hjL; nlinarith
        simp only [hidx, ↓reduceIte]
        exact ihl.2.1 j m3 u3 hget e he
      · simp only [hjL, ↓reduceIte] at hget
        have hidx : ¬ j * W4 + e < 2 ^ d * W4 := by
          have : 2 ^ d * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 (by omega); nlinarith
        have hsub : j * W4 + e - 2 ^ d * W4 = (j - 2 ^ d) * W4 + e := by
          have : 2 ^ d * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 (by omega)
          rw [Nat.sub_add_comm this, ← Nat.mul_sub_right_distrib]
        simp only [hidx, ↓reduceIte, hsub]
        exact ihr.2.1 (j - 2 ^ d) m3 u3 hget e he
    · intro j e hj he
      rw [hWsh, testBit_add_shiftLeft ihl.1]
      by_cases hjL : j < 2 ^ d
      · have hidx : j * W4 + e < 2 ^ d * W4 := by
          have : (j + 1) * W4 ≤ 2 ^ d * W4 := Nat.mul_le_mul_right W4 hjL; nlinarith
        simp only [hidx, ↓reduceIte]
        exact ihl.2.2 j e (by omega) he
      · have hidx : ¬ j * W4 + e < 2 ^ d * W4 := by
          have : 2 ^ d * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 (by omega); nlinarith
        have hsub : j * W4 + e - 2 ^ d * W4 = (j - 2 ^ d) * W4 + e := by
          have : 2 ^ d * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 (by omega)
          rw [Nat.sub_add_comm this, ← Nat.mul_sub_right_distrib]
        simp only [hidx, ↓reduceIte, hsub]
        exact ihr.2.2 (j - 2 ^ d) e (by omega) he

/-- Specification of `buildZ2` (2D Subcase `3g` counterpart of `buildZ4_spec`). -/
lemma buildZ2_spec {p maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 : ℕ}
    (hmask_lt : maskTile3 < 2 ^ W3) :
    ∀ {d len P tree}, TreeRel d len P tree →
      let Z := buildZ2 p (2 ^ p) maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 d tree
      Z < 2 ^ (2 ^ d * W3) ∧
      (∀ j m3 u3, tree.getLeaf d j = some (m3, u3) → ∀ e < W3,
        Z.testBit (j * W3 + e) =
          (if p ≤ s2 + m3 + d3_0 + 1 then 0
           else
             let negU3 := (2 ^ p - u3) &&& maskP
             let t3 := ((negU3 <<< d3_0) &&& maskP) >>> shLow
             (base012 + tNeg3 * t3) &&& maskTile3).testBit e) ∧
      (∀ j e, len ≤ j → e < W3 → Z.testBit (j * W3 + e) = false) := by
  intro d len P tree hrel
  induction hrel with
  | nil =>
    refine ⟨by simp [buildZ2], fun j m3 u3 h => by simp [U3Tree.getLeaf] at h,
            fun _ _ _ _ => by simp [buildZ2]⟩
  | @leaf P m3 u3 hp =>
    dsimp only [buildZ2]
    have hlt : (if p ≤ s2 + m3 + d3_0 + 1 then 0
        else (base012 + tNeg3 * (((((2 ^ p - u3) &&& maskP) <<< d3_0) &&& maskP) >>> shLow)) &&&
          maskTile3) < 2 ^ (2 ^ 0 * W3) := by
      simp only [pow_zero, one_mul]
      split
      · exact Nat.two_pow_pos _
      · exact (Nat.and_le_right).trans_lt hmask_lt
    refine ⟨hlt, fun j m3' u3' hget e _ => ?_, fun j e hj _ => ?_⟩
    · cases j with
      | zero =>
        simp only [U3Tree.getLeaf, Option.some.injEq, Prod.mk.injEq] at hget
        obtain ⟨rfl, rfl⟩ := hget
        simp
      | succ _ => simp [U3Tree.getLeaf] at hget
    · have hge : W3 ≤ j * W3 + e := by
        have : 1 * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 hj; omega
      exact Nat.testBit_lt_two_pow (by
        simp only [pow_zero, one_mul] at hlt
        exact hlt.trans_le (Nat.pow_le_pow_right (by decide) hge))
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    dsimp only [buildZ2] at ihl ihr ⊢
    set zL := buildZ2 p (2 ^ p) maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 d l
    set zR := buildZ2 p (2 ^ p) maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 d r
    have hWsh : W3 <<< d = 2 ^ d * W3 := by rw [Nat.shiftLeft_eq, mul_comm]
    have hpow : 2 ^ (d + 1) * W3 = 2 ^ d * W3 + 2 ^ d * W3 := by rw [pow_succ, mul_two, add_mul]
    refine ⟨?_, ?_, ?_⟩
    · rw [hWsh, Nat.shiftLeft_eq, hpow, pow_add]
      have h1 := ihl.1
      have h2 : zR ≤ 2 ^ (2 ^ d * W3) - 1 := by omega
      have hp := Nat.two_pow_pos (2 ^ d * W3)
      nlinarith
    · intro j m3 u3 hget e he
      simp only [U3Tree.getLeaf] at hget
      rw [hWsh, testBit_add_shiftLeft ihl.1]
      by_cases hjL : j < 2 ^ d
      · simp only [hjL, ↓reduceIte] at hget
        have hidx : j * W3 + e < 2 ^ d * W3 := by
          have : (j + 1) * W3 ≤ 2 ^ d * W3 := Nat.mul_le_mul_right W3 hjL; nlinarith
        simp only [hidx, ↓reduceIte]
        exact ihl.2.1 j m3 u3 hget e he
      · simp only [hjL, ↓reduceIte] at hget
        have hidx : ¬ j * W3 + e < 2 ^ d * W3 := by
          have : 2 ^ d * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 (by omega); nlinarith
        have hsub : j * W3 + e - 2 ^ d * W3 = (j - 2 ^ d) * W3 + e := by
          have : 2 ^ d * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 (by omega)
          rw [Nat.sub_add_comm this, ← Nat.mul_sub_right_distrib]
        simp only [hidx, ↓reduceIte, hsub]
        exact ihr.2.1 (j - 2 ^ d) m3 u3 hget e he
    · intro j e hj he
      rw [hWsh, testBit_add_shiftLeft ihl.1]
      by_cases hjL : j < 2 ^ d
      · have hidx : j * W3 + e < 2 ^ d * W3 := by
          have : (j + 1) * W3 ≤ 2 ^ d * W3 := Nat.mul_le_mul_right W3 hjL; nlinarith
        simp only [hidx, ↓reduceIte]
        exact ihl.2.2 j e (by omega) he
      · have hidx : ¬ j * W3 + e < 2 ^ d * W3 := by
          have : 2 ^ d * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 (by omega); nlinarith
        have hsub : j * W3 + e - 2 ^ d * W3 = (j - 2 ^ d) * W3 + e := by
          have : 2 ^ d * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 (by omega)
          rw [Nat.sub_add_comm this, ← Nat.mul_sub_right_distrib]
        simp only [hidx, ↓reduceIte, hsub]
        exact ihr.2.2 (j - 2 ^ d) e (by omega) he

/-- Soundness of binary-search axis extraction (`searchAxis`). -/
lemma searchAxis_sound {stride : ℕ} {leaf : ℕ → ℕ → Bool} :
    ∀ d idx bits, searchAxis stride leaf d idx bits = true →
      ∀ k < 2 ^ d, ∀ e < stride, bits.testBit (k * stride + e) = true →
        ∃ laneHits, laneHits.testBit e = true ∧ leaf (idx + k) laneHits = true := by
  intro d
  induction d with
  | zero =>
    intro idx bits h k hk e _ hbit
    have hk0 : k = 0 := by omega
    subst hk0
    simp only [zero_mul, zero_add, add_zero] at hbit ⊢
    unfold searchAxis at h
    have hne : bits ≠ 0 := by intro h0; rw [h0] at hbit; simp at hbit
    have hnb : (bits == 0) = false := by simp [hne]
    simp only [hnb, Bool.false_eq_true, ↓reduceIte] at h
    exact ⟨bits, hbit, h⟩
  | succ d ih =>
    intro idx bits h k hk e he hbit
    unfold searchAxis at h
    have hne : bits ≠ 0 := by intro h0; rw [h0] at hbit; simp at hbit
    have hnb : (bits == 0) = false := by simp [hne]
    simp only [hnb, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at h
    have hhalf : stride <<< d = 2 ^ d * stride := by rw [Nat.shiftLeft_eq, mul_comm]
    have hsh : (1 <<< (stride <<< d)) - 1 = 2 ^ (2 ^ d * stride) - 1 := by
      rw [hhalf, Nat.shiftLeft_eq, one_mul]
    by_cases hkL : k < 2 ^ d
    · have hlt : k * stride + e < 2 ^ d * stride := by
        have : (k + 1) * stride ≤ 2 ^ d * stride := Nat.mul_le_mul_right stride hkL; nlinarith
      have hlo : (bits &&& ((1 <<< (stride <<< d)) - 1)).testBit (k * stride + e) = true := by
        rw [hsh, Nat.and_two_pow_sub_one_eq_mod, Nat.testBit_mod_two_pow,
            decide_eq_true hlt, Bool.true_and, hbit]
      exact ih idx _ h.1 k hkL e he hlo
    · have hge : 2 ^ d * stride ≤ k * stride := Nat.mul_le_mul_right stride (by omega)
      have hhi : (bits >>> (stride <<< d)).testBit ((k - 2 ^ d) * stride + e) = true := by
        rw [Nat.testBit_shiftRight, hhalf,
            show 2 ^ d * stride + ((k - 2 ^ d) * stride + e) = k * stride + e by
              rw [Nat.mul_sub_right_distrib]; omega]
        exact hbit
      obtain ⟨lh, hlh, hleaf⟩ := ih (idx + (1 <<< d)) _ h.2 (k - 2 ^ d) (by omega) e he hhi
      rw [Nat.shiftLeft_eq, one_mul, show idx + 2 ^ d + (k - 2 ^ d) = idx + k by omega] at hleaf
      exact ⟨lh, hlh, hleaf⟩

/-- Soundness of `verifyTree4D` on any `TreeRel`-structured `U3Tree`. -/
lemma verifyTree4D_sound {wl : List ℕ} {a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
    s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 : ℕ} :
    ∀ {d len P tree bits}, TreeRel d len P tree →
      verifyTree4D wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
        s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 d tree bits = true →
      ∀ j m3 u3, tree.getLeaf d j = some (m3, u3) → ∀ pos < W4, bits.testBit (j * W4 + pos) = true →
        ∃ tileHits, tileHits.testBit pos = true ∧
          verifyTile4DHits wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
            s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 m3 u3 tileHits = true := by
  intro d len P tree bits hrel
  induction hrel generalizing bits with
  | nil => intro _ j m3 u3 hget; simp [U3Tree.getLeaf] at hget
  | @leaf P m3 u3 hp =>
    intro h j m3' u3' hget pos _ hbit
    cases j with
    | zero =>
      simp only [U3Tree.getLeaf, Option.some.injEq, Prod.mk.injEq] at hget
      obtain ⟨rfl, rfl⟩ := hget
      simp only [zero_mul, zero_add] at hbit
      exact ⟨bits, hbit, h⟩
    | succ _ => simp [U3Tree.getLeaf] at hget
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    intro h j m3 u3 hget pos hposW hbit
    unfold verifyTree4D at h
    have hne : bits ≠ 0 := by intro h0; rw [h0] at hbit; simp at hbit
    have hnb : (bits == 0) = false := by simp [hne]
    simp only [hnb, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at h
    simp only [U3Tree.getLeaf] at hget
    have hhalf : W4 <<< d = 2 ^ d * W4 := by rw [Nat.shiftLeft_eq, mul_comm]
    have hsh : (1 <<< (W4 <<< d)) - 1 = 2 ^ (2 ^ d * W4) - 1 := by
      rw [hhalf, Nat.shiftLeft_eq, one_mul]
    by_cases hjL : j < 2 ^ d
    · simp only [hjL, ↓reduceIte] at hget
      have hlt : j * W4 + pos < 2 ^ d * W4 := by
        have : (j + 1) * W4 ≤ 2 ^ d * W4 := Nat.mul_le_mul_right W4 hjL; nlinarith
      have hlo : (bits &&& ((1 <<< (W4 <<< d)) - 1)).testBit (j * W4 + pos) = true := by
        rw [hsh, Nat.and_two_pow_sub_one_eq_mod, Nat.testBit_mod_two_pow,
            decide_eq_true hlt, Bool.true_and, hbit]
      exact ihl h.1 j m3 u3 hget pos hposW hlo
    · simp only [hjL, ↓reduceIte] at hget
      have hge : 2 ^ d * W4 ≤ j * W4 := Nat.mul_le_mul_right W4 (by omega)
      have hhi : (bits >>> (W4 <<< d)).testBit ((j - 2 ^ d) * W4 + pos) = true := by
        rw [Nat.testBit_shiftRight, hhalf,
            show 2 ^ d * W4 + ((j - 2 ^ d) * W4 + pos) = j * W4 + pos by
              rw [Nat.mul_sub_right_distrib]; omega]
        exact hbit
      exact ihr h.2 (j - 2 ^ d) m3 u3 hget pos hposW hhi

/-- Soundness of `verifyTree2D` on any `TreeRel`-structured `U3Tree`. -/
lemma verifyTree2D_sound {wl : List ℕ} {a b lim K fuel p M maskP T g1max g2max g3max
    s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 : ℕ} :
    ∀ {d len P tree bits}, TreeRel d len P tree →
      verifyTree2D wl a b lim K fuel p M maskP T g1max g2max g3max
        s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 d tree bits = true →
      ∀ j m3 u3, tree.getLeaf d j = some (m3, u3) → ∀ pos < W3, bits.testBit (j * W3 + pos) = true →
        ∃ tileHits, tileHits.testBit pos = true ∧
          verifyTile2DHits wl a b lim K fuel p M maskP T g1max g2max g3max
            s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 m3 u3 tileHits = true := by
  intro d len P tree bits hrel
  induction hrel generalizing bits with
  | nil => intro _ j m3 u3 hget; simp [U3Tree.getLeaf] at hget
  | @leaf P m3 u3 hp =>
    intro h j m3' u3' hget pos _ hbit
    cases j with
    | zero =>
      simp only [U3Tree.getLeaf, Option.some.injEq, Prod.mk.injEq] at hget
      obtain ⟨rfl, rfl⟩ := hget
      simp only [zero_mul, zero_add] at hbit
      exact ⟨bits, hbit, h⟩
    | succ _ => simp [U3Tree.getLeaf] at hget
  | @node d len l r P hlen hpos hl hr ihl ihr =>
    intro h j m3 u3 hget pos hposW hbit
    unfold verifyTree2D at h
    have hne : bits ≠ 0 := by intro h0; rw [h0] at hbit; simp at hbit
    have hnb : (bits == 0) = false := by simp [hne]
    simp only [hnb, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at h
    simp only [U3Tree.getLeaf] at hget
    have hhalf : W3 <<< d = 2 ^ d * W3 := by rw [Nat.shiftLeft_eq, mul_comm]
    have hsh : (1 <<< (W3 <<< d)) - 1 = 2 ^ (2 ^ d * W3) - 1 := by
      rw [hhalf, Nat.shiftLeft_eq, one_mul]
    by_cases hjL : j < 2 ^ d
    · simp only [hjL, ↓reduceIte] at hget
      have hlt : j * W3 + pos < 2 ^ d * W3 := by
        have : (j + 1) * W3 ≤ 2 ^ d * W3 := Nat.mul_le_mul_right W3 hjL; nlinarith
      have hlo : (bits &&& ((1 <<< (W3 <<< d)) - 1)).testBit (j * W3 + pos) = true := by
        rw [hsh, Nat.and_two_pow_sub_one_eq_mod, Nat.testBit_mod_two_pow,
            decide_eq_true hlt, Bool.true_and, hbit]
      exact ihl h.1 j m3 u3 hget pos hposW hlo
    · simp only [hjL, ↓reduceIte] at hget
      have hge : 2 ^ d * W3 ≤ j * W3 := Nat.mul_le_mul_right W3 (by omega)
      have hhi : (bits >>> (W3 <<< d)).testBit ((j - 2 ^ d) * W3 + pos) = true := by
        rw [Nat.testBit_shiftRight, hhalf,
            show 2 ^ d * W3 + ((j - 2 ^ d) * W3 + pos) = j * W3 + pos by
              rw [Nat.mul_sub_right_distrib]; omega]
        exact hbit
      exact ihr h.2 (j - 2 ^ d) m3 u3 hget pos hposW hhi

/-- Helper: `(u0 + M - ((X <<< l1) &&& (2^E - 1))) &&& (2^E - 1)` satisfies `val < 2^E` and
`val + X * 2^l1 ≡ u0 [MOD 2^E]`. -/
private lemma exact_val_mod_five {E M u0 X l1 : ℕ} (hdvd : 2 ^ E ∣ M) (hM : 2 ^ E ≤ M) :
    let val := (u0 + M - ((X <<< l1) &&& (2 ^ E - 1))) &&& (2 ^ E - 1)
    val < 2 ^ E ∧ val + X * 2 ^ l1 ≡ u0 [MOD 2 ^ E] := by
  intro val
  have hval_eq : val = (u0 + M - (X * 2 ^ l1) % 2 ^ E) % 2 ^ E := by
    unfold val
    rw [Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
  refine ⟨by rw [hval_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos E), ?_⟩
  rw [hval_eq]
  have hrem_lt : (X * 2 ^ l1) % 2 ^ E < 2 ^ E := Nat.mod_lt _ (Nat.two_pow_pos E)
  calc
    (u0 + M - (X * 2 ^ l1) % 2 ^ E) % 2 ^ E + X * 2 ^ l1
        ≡ (u0 + M - (X * 2 ^ l1) % 2 ^ E) + (X * 2 ^ l1) % 2 ^ E [MOD 2 ^ E] :=
          (Nat.mod_modEq _ _).add (Nat.mod_modEq _ _).symm
    _ = u0 + M := Nat.sub_add_cancel (by omega)
    _ ≡ u0 [MOD 2 ^ E] := by
          simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr hdvd).add_left u0

/-- Helper: if `z ≤ T < 2^E` and `z + X ≡ u0 [MOD 2^E]` and `val + X ≡ u0 [MOD 2^E]`
with `val < 2^E`, then `val = z`. -/
private lemma val_eq_z {E T u0 z X val : ℕ}
    (hzT : z ≤ T) (hT : T < 2 ^ E) (hval_lt : val < 2 ^ E)
    (hval_mod : val + X ≡ u0 [MOD 2 ^ E]) (heq : z + X ≡ u0 [MOD 2 ^ E]) : val = z := by
  have hzv : val ≡ z [MOD 2 ^ E] := Nat.ModEq.add_right_cancel' X (hval_mod.trans heq.symm)
  change val % 2 ^ E = z % 2 ^ E at hzv
  rwa [Nat.mod_eq_of_lt hval_lt, Nat.mod_eq_of_lt (hzT.trans_lt hT)] at hzv

/-- Helper: `(a + 2^E - b) &&& (2^E - 1) + b ≡ a [MOD 2^E]` when `b ≤ 2^E`. -/
private lemma sub_mod_add_five {E a b : ℕ} (hb : b ≤ 2 ^ E) :
    ((a + 2 ^ E - b) &&& (2 ^ E - 1)) + b ≡ a [MOD 2 ^ E] := by
  rw [Nat.and_two_pow_sub_one_eq_mod]
  calc
    (a + 2 ^ E - b) % 2 ^ E + b ≡ (a + 2 ^ E - b) + b [MOD 2 ^ E] :=
      (Nat.mod_modEq _ _).add_right b
    _ = a + 2 ^ E := Nat.sub_add_cancel (by omega)
    _ ≡ a [MOD 2 ^ E] := by
      simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr (dvd_refl (2 ^ E))).add_left a

/-- Helper: slim-lane error bound from `findGuard` condition + `needA1` definition. -/
private lemma slim_err_bounds {bT gGuard T u0 l1Batch l1 shLow rem needA1 z : ℕ}
    (hT_bT : T < 2 ^ bT)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hsh_eq : shLow = 8 * ((if 7 ≤ (if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0)
        then (if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0) - 7 else 0) / 8))
    (hl1_le : l1 ≤ l1Batch)
    (hrem_lt : rem < 5 * 2 ^ (shLow + 7))
    (hrem0 : shLow = 0 → rem = 0)
    (hzT : z ≤ T) :
    shLow ≤ bT ∧
    (shLow > 0 → l1Batch + gGuard ≤ bT ∧ shLow + 7 + l1Batch ≤ bT - gGuard) ∧
    z + rem * 2 ^ l1 < 2 ^ bT ∧
    (needA1 = 0 → z + rem * 2 ^ l1 ≤ u0 % 2 ^ bT) := by
  by_cases hsh0 : shLow = 0
  · have hr0 : rem = 0 := hrem0 hsh0
    refine ⟨by omega, fun h => by omega, by rw [hr0]; omega, fun h0 => ?_⟩
    have hn := hneed h0
    rw [hr0, zero_mul, add_zero]
    split at hn <;> omega
  · set sh := if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0
    have h7 : 7 ≤ sh := by
      by_contra! hlt
      have : shLow = 0 := by rw [hsh_eq]; simp [show ¬ 7 ≤ sh by omega]
      omega
    have hlg : l1Batch + gGuard ≤ bT := by
      by_contra! hgt
      have : sh = 0 := by unfold sh; simp [show ¬ l1Batch + gGuard ≤ bT by omega]
      omega
    have hsh_val : sh = bT - l1Batch - gGuard := by unfold sh; simp [hlg]
    have hsh_le : shLow ≤ sh - 7 := by
      rw [hsh_eq]; simp only [h7, ↓reduceIte]
      exact Nat.mul_div_le (sh - 7) 8
    have hsum_le : shLow + 7 + l1Batch ≤ bT - gGuard := by omega
    have hg_le : gGuard ≤ bT := by omega
    have hrem2 : rem * 2 ^ l1 < 5 * 2 ^ (bT - gGuard) := by
      calc rem * 2 ^ l1 < (5 * 2 ^ (shLow + 7)) * 2 ^ l1 :=
            Nat.mul_lt_mul_of_pos_right hrem_lt (Nat.two_pow_pos _)
        _ = 5 * 2 ^ (shLow + 7 + l1) := by rw [mul_assoc, ← pow_add]
        _ ≤ 5 * 2 ^ (bT - gGuard) :=
            Nat.mul_le_mul_left 5 (Nat.pow_le_pow_right (by decide) (by omega))
    have hrem_gap : rem * 2 ^ l1 < 2 ^ bT - T := by
      apply Nat.lt_of_mul_lt_mul_right (a := 2 ^ gGuard)
      calc (rem * 2 ^ l1) * 2 ^ gGuard < (5 * 2 ^ (bT - gGuard)) * 2 ^ gGuard :=
            Nat.mul_lt_mul_of_pos_right hrem2 (Nat.two_pow_pos _)
        _ = 5 * 2 ^ bT := by rw [mul_assoc, ← pow_add, Nat.sub_add_cancel hg_le]
        _ ≤ (2 ^ bT - T) * 2 ^ gGuard := hguard
    refine ⟨by omega, fun _ => ⟨hlg, hsum_le⟩, by omega, fun h0 => ?_⟩
    have hn := hneed h0
    simp only [hg_le, ↓reduceIte] at hn
    omega

/-- Unified bit lookup in `(rawZ <<< w)` for both 4D (`checkTile4D`) and 2D (`checkTile2D`) tiles. -/
private lemma readBit_packed_shifted {pEff stride w l1 qIdx rawZ Xslim i : ℕ}
    (hl1 : 1 ≤ l1) (hl1_le : l1 ≤ pEff) (hw : w ≤ pEff) (hi : i < w)
    (hpad_guard : pEff - l1 + i < w → pEff + w ≤ stride)
    (hzero_pad : ∀ q e, pEff ≤ e → e < stride → rawZ.testBit (q * stride + e) = false)
    (hlane : ∀ e < pEff, rawZ.testBit (qIdx * stride + e) = Xslim.testBit e) :
    (rawZ <<< w).testBit (qIdx * stride + (pEff - l1) + i) =
      (((Xslim <<< l1) % 2 ^ pEff) >>> (pEff - w)).testBit i := by
  have hdi : pEff - w + i < pEff := by omega
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and,
      Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ pEff - w + i
  · have hge : w ≤ qIdx * stride + (pEff - l1) + i := by omega
    have hidx : qIdx * stride + (pEff - l1) + i - w = qIdx * stride + (pEff - w + i - l1) := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and, hidx]
    exact hlane (pEff - w + i - l1) (by omega)
  · rw [decide_eq_false h, Bool.false_and]
    have hst : pEff + w ≤ stride := hpad_guard (by omega)
    cases qIdx with
    | zero =>
      simp only [zero_mul, zero_add]
      rw [decide_eq_false (by omega : ¬ w ≤ pEff - l1 + i), Bool.false_and]
    | succ q' =>
      have hge : w ≤ (q' + 1) * stride + (pEff - l1) + i := by rw [add_mul, one_mul]; omega
      have hidx : (q' + 1) * stride + (pEff - l1) + i - w =
          q' * stride + (stride + (pEff - l1) + i - w) := by rw [add_mul, one_mul]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx]
      exact hzero_pad q' (stride + (pEff - l1) + i - w) (by omega) (by omega)

/-- Soundness of `checkTile4D` (covering both `smallFive` bands with `q4Hi < p` and Subcase `3h`
with `q4Hi = p`). -/
lemma checkTile4D_sound {wl : List ℕ} {a b C B K fuel p T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max g3max g4max q4Lo q4Hi s2 u0 x0 x1 u2 b2 b3 b4 effLog len m3_0
    k r x m3 u3 q1 d2 d3 d4 : ℕ} {tbl : List TileGeom} {tree : U3Tree} {P : ℕ → ℕ → ℕ → Prop}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p) (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p)
    (hw_eq : w = p - bT) (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w)
    (haEq : aTop = u0 >>> bT) (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (_hx1 : x1 < 2 ^ p) (_hu2 : u2 < 2 ^ p)
    (hu3 : u3 < 2 ^ p)
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hrel : TreeRel effLog len P tree)
    (hget : tree.getLeaf effLog (m3 - m3_0) = some (m3, u3))
    (hm3_lo : m3_0 ≤ m3) (hm3_hi : m3 < m3_0 + len)
    (hq1 : 1 ≤ q1) (hq1_le : q1 ≤ g1max)
    (hd2_eq : d2 = 1 + 8 * b2 + (d2 - (1 + 8 * b2))) (hi2 : d2 - (1 + 8 * b2) < 8)
    (hd3_eq : d3 = 1 + 8 * b3 + (d3 - (1 + 8 * b3))) (hi3 : d3 - (1 + 8 * b3) < 8)
    (hd4_eq : d4 = 1 + 8 * b4 + (d4 - (1 + 8 * b4))) (hi4 : d4 - (1 + 8 * b4) < 8)
    (hd23 : d2 < d3) (hd34 : d3 < d4)
    (hd2_lt : d2 < g2max) (hd3_lt : d3 < g3max) (hd4_lt : d4 < g4max)
    (hq4_lo : q4Lo ≤ q1 + d4)
    (hq4_case : (q4Hi < p ∧ q1 + d4 < q4Hi) ∨ (q4Hi = p ∧ s2 + m3 + q1 + d4 < p))
    (hcong : 3 ^ (k - a) * r +
      (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 ≡
      u0 [MOD 2 ^ p])
    (hok : checkTile4D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop kDiff aShared
      needA1 gGuard g1max g2max g3max g4max q4Lo q4Hi s2 u0 x0 x1 u2 b2 b3 b4 effLog len m3_0
      tbl tree = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  set z := 3 ^ (k - a) * r
  have hz0 : 0 < z := Nat.mul_pos (by positivity) (by omega)
  set d2_0 := 1 + 8 * b2
  set d3_0 := 1 + 8 * b3
  set d4_0 := 1 + 8 * b4
  set i2 := d2 - d2_0
  set i3 := d3 - d3_0
  set i4 := d4 - d4_0
  set j := m3 - m3_0
  have hj_lt : j < len := by omega
  have hlen_ne : (len == 0) = false := by simp; omega
  set l1Batch :=
    if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
    else (if p ≤ s2 + m3_0 + d4_0 + 1 then 0 else p - (s2 + m3_0) - d4_0 - 1)
  have hl1_bounds : 1 ≤ l1Batch ∧ q1 + i4 ≤ l1Batch ∧ l1Batch ≤ p ∧
      (q4Hi = p → q1 + j + i4 ≤ l1Batch) := by
    rcases hq4_case with ⟨hlt, hq⟩ | ⟨heq, hq⟩
    · have hl : l1Batch = q4Hi - d4_0 - 1 := by
        unfold l1Batch; simp [hlt, show ¬ q4Hi ≤ d4_0 + 1 by omega]
      refine ⟨by omega, by omega, by omega, fun h => by omega⟩
    · have hl : l1Batch = p - (s2 + m3_0) - d4_0 - 1 := by
        unfold l1Batch; simp [heq, show ¬ p ≤ s2 + m3_0 + d4_0 + 1 by omega]
      refine ⟨by omega, by omega, by omega, fun _ => by omega⟩
  have hl1B_ne : (l1Batch == 0) = false := by simp; omega
  set sh := if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0
  set shLowRaw := if 7 ≤ sh then sh - 7 else 0
  set q := shLowRaw / 8
  have hq_lt : q < p / 8 + 1 := by
    have : shLowRaw ≤ p := by unfold shLowRaw sh; split <;> split <;> omega
    unfold q; omega
  have hgeom : getGeom tbl q = mkTileGeom p w (8 * q) := by
    rw [htbl]; exact getGeom_buildGeomTable hq_lt
  set shLow := 8 * q
  set g := mkTileGeom p w shLow with hg_def
  have hsh_le_bT : shLow ≤ bT := by
    have : shLow ≤ sh := by
      unfold shLow q shLowRaw; split
      · exact (Nat.mul_div_le (sh - 7) 8).trans (Nat.sub_le sh 7)
      · exact Nat.zero_le _
    have : sh ≤ bT := by unfold sh; split <;> omega
    omega
  have hsh_le_p : shLow ≤ p := hsh_le_bT.trans hbTp
  have hpEff_eq : g.pEff = p - shLow := rfl
  obtain ⟨rem, hrem_lt, hrem0, hmodX⟩ := slim_trunc_5 (p := p) (shLow := shLow)
    (x0 := x0) (x1 := x1) (u2 := u2) (u3 := u3) (d2_0 := d2_0) (d3_0 := d3_0) (d4_0 := d4_0)
    (i2 := i2) (i3 := i3) (i4 := i4) hsh_le_p hi2 hi3 hi4 hu3
  rw [← hd2_eq, ← hd3_eq, ← hd4_eq] at hmodX
  obtain ⟨_, hsh_pos_bnd, herr_lt, hneed0⟩ := slim_err_bounds (shLow := shLow) hTbT hguard hneed rfl
    (by omega : q1 ≤ l1Batch) hrem_lt hrem0 hzT
  have hl1B_le_pEff : l1Batch ≤ g.pEff := by
    by_cases h0 : shLow = 0
    · rw [hpEff_eq, h0, Nat.sub_zero]; exact hl1_bounds.2.2.1
    · obtain ⟨_, hsum⟩ := hsh_pos_bnd (Nat.pos_of_ne_zero h0)
      rw [hpEff_eq]; omega
  have hq1_le_pEff : q1 ≤ g.pEff := le_trans (by omega : q1 ≤ l1Batch) hl1B_le_pEff
  have hq1_lt_pEff : g.pEff - q1 < g.pEff := Nat.sub_lt (by omega) hq1
  have hW2 : g.W2 = 8 * g.stride := rfl
  have hW3 : g.W3 = 8 * g.W2 := rfl
  have hW4 : g.W4 = 8 * g.W3 := rfl
  have hst_ge : g.pEff + 10 ≤ g.stride := by
    change p - shLow + 10 ≤ if shLow == 0 then p + w + 10 else p - shLow + 10
    split <;> omega
  have hmasks := tile4_masks_spec (p := p) (w := w) (shLow := shLow) (b2 := b2) (b3 := b3)
    (b4 := b4) (l1Batch := l1Batch) hsh_le_p (hpEff_eq ▸ hl1B_le_pEff)
  dsimp only at hmasks
  simp only [← hg_def] at hmasks
  obtain ⟨htm_lt, htm_bit, htm_pad, htm_down, htv0_lt, htv0_sub, htv0_bit⟩ := hmasks
  set triMaskEff :=
    if b2 == b3 then (if b3 == b4 then g.triMask234 else g.triMask23)
    else (if b3 == b4 then g.triMask34 else g.triMaskFull)
  set tri4 :=
    if b2 == b3 then (if b3 == b4 then g.tri4_234 else g.tri4_23)
    else (if b3 == b4 then g.tri4_34 else g.tri4Full)
  set vUnit0 := ((1 <<< l1Batch) - 1) <<< (g.pEff - l1Batch)
  set tv0 := (tri4 * vUnit0) &&& triMaskEff
  have hpred_true : ((if b2 = b3 then decide (i2 < i3) else true) &&
      (if b3 = b4 then decide (i3 < i4) else true)) = true := by
    have h1 : (if b2 = b3 then decide (i2 < i3) else true) = true := by
      split
      · rename_i h; rw [decide_eq_true_eq]; omega
      · rfl
    have h2 : (if b3 = b4 then decide (i3 < i4) else true) = true := by
      split
      · rename_i h; rw [decide_eq_true_eq]; omega
      · rfl
    rw [h1, h2]; rfl
  unfold checkTile4D at hok
  simp only [hlen_ne, Bool.false_eq_true, ↓reduceIte] at hok
  change (if l1Batch == 0 then true else _) = true at hok
  simp only [hl1B_ne, Bool.false_eq_true, ↓reduceIte] at hok
  change (match getGeom tbl q with | _ => _) = true at hok
  rw [hgeom] at hok
  dsimp only at hok
  set t0 := x0 >>> shLow
  set t1 := ((x1 <<< d2_0) &&& (2 ^ p - 1)) >>> shLow
  set t2 := ((u2 <<< d3_0) &&& (2 ^ p - 1)) >>> shLow
  set base012 := g.t0_4 * t0 + g.t1_4 * t1 + g.t2_4 * t2
  set rawZ := buildZ4 p (2 ^ p) (2 ^ p - 1) s2 d3_0 d4_0 q4Hi base012 shLow g.tPos4 g.t2_4
    g.maskTile4 g.W4 effLog tree
  set rawV :=
    if q4Hi < p then fastStripes g.W4 len * tv0
    else buildVTree triMaskEff g.W4 effLog len tv0
  set hits := liveBoth (rawZ <<< w) (rawV <<< w) w aTop kDiff aShared needA1
  set laneBase := i4 * g.W3 + i3 * g.W2 + i2 * g.stride
  set pos := j * g.W4 + laneBase + (g.pEff - q1)
  have hlane_lt_of : ∀ e < g.stride, laneBase + e < g.W4 := by
    intro e he
    have h1 : i2 * g.stride + g.stride ≤ g.W2 := by
      rw [hW2, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.stride hi2
    have h2 : i3 * g.W2 + g.W2 ≤ g.W3 := by
      rw [hW3, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.W2 hi3
    have h3 : i4 * g.W3 + g.W3 ≤ g.W4 := by
      rw [hW4, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.W3 hi4
    unfold laneBase; omega
  have hlane_lt : laneBase + (g.pEff - q1) < g.W4 := hlane_lt_of _ (by omega)
  have hpos_v : (rawV <<< w).testBit (pos + w) = true := by
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel]
    rcases hq4_case with ⟨hlt, hq⟩ | ⟨heq, hq⟩
    · have hrv : rawV = stripes g.W4 len * tv0 := by
        unfold rawV; simp only [hlt, ↓reduceIte, fastStripes_eq]
      rw [hrv, show pos = g.W4 * j + (laneBase + (g.pEff - q1)) by unfold pos; ring,
          stripes_mul_testBit hj_lt hlane_lt htv0_lt,
          show laneBase + (g.pEff - q1) = i4 * g.W3 + i3 * g.W2 + i2 * g.stride + (g.pEff - q1) by rfl,
          htv0_bit i4 hi4 i3 hi3 i2 hi2 (g.pEff - q1) (by omega), hpred_true]
      have hge_l1 : g.pEff - l1Batch + i4 ≤ g.pEff - q1 := by have := hl1_bounds.2.1; omega
      simp only [Bool.true_and, decide_eq_true hq1_lt_pEff, decide_eq_true hge_l1]
    · have hrv : rawV = buildVTree triMaskEff g.W4 effLog len tv0 := by
        unfold rawV; simp [heq]
      rw [hrv]
      have hbv := buildVTree_spec (stride := g.stride) (pEff := g.pEff) (W := g.W4)
        (by omega) htm_lt htm_pad htm_down effLog len tv0 hrel.le_pow htv0_sub htv0_lt
      set qLane := i4 * 64 + i3 * 8 + i2
      have hql : qLane * g.stride = laneBase := by unfold qLane laneBase; rw [hW3, hW2]; ring
      rw [show pos = j * g.W4 + (qLane * g.stride + (g.pEff - q1)) by unfold pos; rw [hql]; ring,
          hbv.2 j hj_lt qLane (g.pEff - q1) (by rw [hql]; exact hlane_lt) (by omega), hql]
      have hjl1 := hl1_bounds.2.2.2 heq
      have hje : j ≤ g.pEff - q1 := by omega
      have hlt_j : g.pEff - q1 - j < g.pEff := by omega
      have hge_j : g.pEff - l1Batch + i4 ≤ g.pEff - q1 - j := by omega
      rw [show laneBase + (g.pEff - q1) = i4 * g.W3 + i3 * g.W2 + i2 * g.stride + (g.pEff - q1) by rfl,
          htm_bit i4 hi4 i3 hi3 i2 hi2 (g.pEff - q1) (by omega),
          show laneBase + (g.pEff - q1 - j) =
            i4 * g.W3 + i3 * g.W2 + i2 * g.stride + (g.pEff - q1 - j) by rfl,
          htv0_bit i4 hi4 i3 hi3 i2 hi2 (g.pEff - q1 - j) (by omega), hpred_true]
      simp only [Bool.true_and, decide_eq_true hq1_lt_pEff, decide_eq_true hje,
        decide_eq_true hlt_j, decide_eq_true hge_j]
  have hmaskTile4_spec := stripes_3d_mul_spec (s := g.stride) (x := g.maskEff) (by omega)
    (by change (1 <<< g.pEff) - 1 < 2 ^ g.stride
        rw [Nat.shiftLeft_eq, one_mul]
        exact (Nat.sub_lt (Nat.two_pow_pos _) Nat.zero_lt_one).trans
          (Nat.pow_lt_pow_right (by decide) (by omega)))
  have hmt4_eq : g.maskTile4 =
      stripes g.W3 8 * (stripes g.W2 8 * (stripes g.stride 8 * g.maskEff)) := by
    change fastStripes g.W3 8 * ((fastStripes g.W2 8 * fastStripes g.stride 8) * g.maskEff) = _
    rw [fastStripes_eq, fastStripes_eq, fastStripes_eq, mul_assoc]
  have hmt4_lt : g.maskTile4 < 2 ^ g.W4 := hmt4_eq ▸ (by simpa only [hW4, hW3, hW2] using hmaskTile4_spec.1)
  have hbz := buildZ4_spec (p := p) (maskP := 2 ^ p - 1) (s2 := s2) (d3_0 := d3_0) (d4_0 := d4_0)
    (q4Hi := q4Hi) (base012 := base012) (shLow := shLow) (tPos4 := g.tPos4) (tNeg4 := g.t2_4)
    (maskTile4 := g.maskTile4) (W4 := g.W4) hmt4_lt hrel
  dsimp only at hbz
  have hrawZ_pad : ∀ q0 e0, g.pEff ≤ e0 → e0 < g.stride → rawZ.testBit (q0 * g.stride + e0) = false := by
    intro q0 e0 he1 he2
    set j0 := q0 / 512
    set qRem := q0 % 512
    have hW4_s : g.W4 = 512 * g.stride := by rw [hW4, hW3, hW2]; ring
    have hq0_eq : q0 * g.stride + e0 = j0 * g.W4 + (qRem * g.stride + e0) := by
      have hqd : q0 = j0 * 512 + qRem := by unfold j0 qRem; omega
      conv_lhs => rw [hqd]
      rw [hW4_s]; ring
    have hqRem_lt : qRem * g.stride + e0 < g.W4 := by
      rw [hW4_s]
      have h1 : qRem * g.stride + g.stride ≤ 512 * g.stride := by
        rw [← Nat.succ_mul]; exact Nat.mul_le_mul_right _ (by omega)
      omega
    rw [hq0_eq]
    by_cases hj0 : j0 < len
    · obtain ⟨m3', u3', hget', _⟩ := hrel.getLeaf_exists j0 hj0
      rw [hbz.2.1 j0 m3' u3' hget' _ hqRem_lt]
      by_cases h0 : ((if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
          else (if p ≤ s2 + m3' + d4_0 + 1 then 0 else p - (s2 + m3') - d4_0 - 1)) == 0) = true
      · simp only [h0, ↓reduceIte, Nat.zero_testBit]
      · simp only [h0, Bool.false_eq_true, ↓reduceIte, Nat.testBit_and]
        have hmt0 : g.maskTile4.testBit (qRem * g.stride + e0) = false := by
          have hqd : qRem = (qRem / 64) * 64 + ((qRem % 64) / 8) * 8 + qRem % 8 := by omega
          have hd : qRem * g.stride = (qRem / 64) * g.W3 + ((qRem % 64) / 8) * g.W2 +
              (qRem % 8) * g.stride := by
            conv_lhs => rw [hqd]
            rw [hW3, hW2]; ring
          rw [hd, hmt4_eq, hW3, hW2, hmaskTile4_spec.2 (qRem / 64) (by omega) ((qRem % 64) / 8)
              (by omega) (qRem % 8) (by omega) e0 he2]
          change ((1 <<< g.pEff) - 1).testBit e0 = false
          rw [Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_false (by omega)]
        rw [hmt0, Bool.and_false]
    · exact hbz.2.2 j0 _ (by omega) hqRem_lt
  set negU3 := (2 ^ p - u3) % 2 ^ p
  set t3 := ((negU3 <<< d3_0) % 2 ^ p) >>> shLow
  set t4 := ((u3 <<< d4_0) % 2 ^ p) >>> shLow
  set Xslim := (t0 + t1 * 2 ^ i2 + t2 * 2 ^ i3 + t3 * 2 ^ i3 + t4 * 2 ^ i4) % 2 ^ g.pEff
  have ht_lt : ∀ A, A < 2 ^ p → A >>> shLow < 2 ^ g.pEff := by
    intro A hA
    rw [Nat.shiftRight_eq_div_pow, Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add,
        hpEff_eq, Nat.sub_add_cancel hsh_le_p]
    exact hA
  have ht0_lt : t0 < 2 ^ g.pEff := ht_lt x0 hx0
  have ht1_lt : t1 < 2 ^ g.pEff :=
    ht_lt _ (by rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _))
  have ht2_lt : t2 < 2 ^ g.pEff :=
    ht_lt _ (by rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _))
  have ht3_lt : t3 < 2 ^ g.pEff := ht_lt _ (Nat.mod_lt _ (Nat.two_pow_pos _))
  have ht4_lt : t4 < 2 ^ g.pEff := ht_lt _ (Nat.mod_lt _ (Nat.two_pow_pos _))
  have h3d_bnd : ∀ a0 < 8, ∀ b0 < 8, ∀ c0 < 8,
      t0 + t1 * 2 ^ a0 + (t2 + t3) * 2 ^ b0 + t4 * 2 ^ c0 < 2 ^ g.stride := by
    intro a0 ha0 b0 hb0 c0 hc0
    have hpow : 2 ^ (g.pEff + 10) ≤ 2 ^ g.stride := Nat.pow_le_pow_right (by decide) hst_ge
    rw [pow_add] at hpow
    have ha : 2 ^ a0 ≤ 128 := Nat.pow_le_pow_right (by decide) (by omega : a0 ≤ 7)
    have hb : 2 ^ b0 ≤ 128 := Nat.pow_le_pow_right (by decide) (by omega : b0 ≤ 7)
    have hc : 2 ^ c0 ≤ 128 := Nat.pow_le_pow_right (by decide) (by omega : c0 ≤ 7)
    have h1 : t1 * 2 ^ a0 ≤ 2 ^ g.pEff * 128 := Nat.mul_le_mul ht1_lt.le ha
    have h2 : (t2 + t3) * 2 ^ b0 ≤ (2 * 2 ^ g.pEff) * 128 := Nat.mul_le_mul (by omega) hb
    have h3 : t4 * 2 ^ c0 ≤ 2 ^ g.pEff * 128 := Nat.mul_le_mul ht4_lt.le hc
    nlinarith
  set qIdx := j * 512 + i4 * 64 + i3 * 8 + i2
  have hqIdx_eq : qIdx * g.stride = j * g.W4 + laneBase := by
    unfold qIdx laneBase; rw [hW4, hW3, hW2]; ring
  have hrawZ_lane : ∀ e < g.pEff, rawZ.testBit (qIdx * g.stride + e) = Xslim.testBit e := by
    intro e he
    rw [hqIdx_eq, add_assoc]
    have hle : laneBase + e < g.W4 := hlane_lt_of e (by omega)
    rw [hbz.2.1 j m3 u3 hget _ hle]
    have hl1j_ne : ((if q4Hi < p then (if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1)
        else (if p ≤ s2 + m3 + d4_0 + 1 then 0 else p - (s2 + m3) - d4_0 - 1)) == 0) = false := by
      rcases hq4_case with ⟨hlt, hq⟩ | ⟨heq, hq⟩
      · simp [hlt, show ¬ q4Hi ≤ d4_0 + 1 by omega]; omega
      · simp [heq, show ¬ p ≤ s2 + m3 + d4_0 + 1 by omega]; omega
    simp only [hl1j_ne, Bool.false_eq_true, ↓reduceIte, Nat.testBit_and]
    have hmt1 : g.maskTile4.testBit (laneBase + e) = true := by
      rw [hmt4_eq, show laneBase + e = i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e by rfl,
          hW3, hW2, hmaskTile4_spec.2 i4 hi4 i3 hi3 i2 hi2 e (by omega)]
      have hme : g.maskEff = (1 <<< g.pEff) - 1 := rfl
      rw [hme, Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true he]
    rw [hmt1, Bool.and_true]
    have ht3_eq : ((((2 ^ p - u3) &&& (2 ^ p - 1)) <<< d3_0) &&& (2 ^ p - 1)) >>> shLow = t3 := by
      unfold t3 negU3; simp only [Nat.and_two_pow_sub_one_eq_mod]
    have ht4_eq : ((u3 <<< d4_0) &&& (2 ^ p - 1)) >>> shLow = t4 := by
      unfold t4; simp only [Nat.and_two_pow_sub_one_eq_mod]
    rw [ht3_eq, ht4_eq]
    have h3d := lanes_3d_extract (s := g.stride) (t0 := t0) (t1 := t1) (t2 := t2) (t3 := t3)
      (t4 := t4) (e := e) hi2 hi3 hi4 (show e < g.stride by omega) h3d_bnd
    dsimp only at h3d
    have hsum_eq : base012 + g.tPos4 * t4 + g.t2_4 * t3 =
        (stripes g.W3 8 * (stripes g.W2 8 * stripes g.stride 8)) * t0 +
        (stripes g.W3 8 * (stripes g.W2 8 * stripes (g.stride + 1) 8)) * t1 +
        (stripes g.W3 8 * (stripes (g.W2 + 1) 8 * stripes g.stride 8)) * t2 +
        (stripes (g.W3 + 1) 8 * (stripes g.W2 8 * stripes g.stride 8)) * t4 +
        (stripes g.W3 8 * (stripes (g.W2 + 1) 8 * stripes g.stride 8)) * t3 := by
      unfold base012
      change (fastStripes g.W3 8 * (fastStripes g.W2 8 * fastStripes g.stride 8)) * t0 +
        (fastStripes g.W3 8 * (fastStripes g.W2 8 * fastStripes (g.stride + 1) 8)) * t1 +
        (fastStripes g.W3 8 * (fastStripes (g.W2 + 1) 8 * fastStripes g.stride 8)) * t2 +
        (fastStripes (g.W3 + 1) 8 * (fastStripes g.W2 8 * fastStripes g.stride 8)) * t4 +
        (fastStripes g.W3 8 * (fastStripes (g.W2 + 1) 8 * fastStripes g.stride 8)) * t3 = _
      simp only [fastStripes_eq]
    rw [hsum_eq, show laneBase + e = i4 * g.W3 + i3 * g.W2 + i2 * g.stride + e by rfl,
        hW3, hW2, h3d]
    unfold Xslim
    rw [Nat.testBit_mod_two_pow, decide_eq_true he, Bool.true_and]
    congr 1; ring
  have htop := slim_top_match hsh_le_bT hbTp hw_eq hu0 (haEq ▸ haTop_gt) hz0 hmodX
    (by have hx2 : (u2 + 2 ^ p - u3) &&& (2 ^ p - 1) = (u2 + 2 ^ p - u3) % 2 ^ p :=
          Nat.and_two_pow_sub_one_eq_mod _ _
        rwa [← hx2])
    herr_lt hneed0
  dsimp only at htop
  rw [← haEq] at htop
  have ht1_mod : ((x1 <<< d2_0) % 2 ^ p) >>> shLow = t1 := by
    unfold t1; rw [Nat.and_two_pow_sub_one_eq_mod]
  have ht2_mod : ((u2 <<< d3_0) % 2 ^ p) >>> shLow = t2 := by
    unfold t2; rw [Nat.and_two_pow_sub_one_eq_mod]
  rw [ht1_mod, ht2_mod, ← hpEff_eq] at htop
  set topX := ((Xslim <<< q1) % 2 ^ g.pEff) >>> (g.pEff - w)
  have hw_le_pEff : w ≤ g.pEff := by rw [hw_eq, hpEff_eq]; exact Nat.sub_le_sub_left hsh_le_bT p
  have hbits : ∀ i < w, (rawZ <<< w).testBit (pos + i) = topX.testBit i := by
    intro i hi
    unfold pos; rw [← hqIdx_eq]
    refine readBit_packed_shifted hq1 hq1_le_pEff hw_le_pEff hi ?_ hrawZ_pad hrawZ_lane
    intro hlt_w
    have hsh0 : shLow = 0 := by
      by_contra hne
      obtain ⟨_, hsum⟩ := hsh_pos_bnd (Nat.pos_of_ne_zero hne)
      have hle_l1 : q1 ≤ l1Batch := by have := hl1_bounds.2.1; omega
      rw [hpEff_eq, hw_eq] at hlt_w
      have : p - shLow - q1 + i ≥ p - bT := by
        have : shLow + q1 ≤ bT := by omega
        omega
      exact absurd hlt_w (not_lt_of_ge this)
    have hst_def : g.stride = if shLow == 0 then p + w + 10 else p - shLow + 10 := rfl
    rw [hst_def, hpEff_eq]; simp [hsh0]
  have hhit_bit : hits.testBit pos = true :=
    liveBoth_survives hkDiff hs1 hs2 htop hpos_v hbits
  have hhits_ne : (hits == 0) = false := by
    have : hits ≠ 0 := by intro h0; rw [h0] at hhit_bit; simp at hhit_bit
    simp [this]
  change (if hits == 0 then true else verifyTree4D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T
    g1max g2max g3max g4max q4Lo q4Hi s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 g.pEff g.stride g.W2 g.W3 g.W4
    effLog tree hits) = true at hok
  simp only [hhits_ne, Bool.false_eq_true, ↓reduceIte] at hok
  obtain ⟨tileHits, hth_bit, hth_ok⟩ := verifyTree4D_sound hrel hok j m3 u3 hget
    (laneBase + (g.pEff - q1)) hlane_lt (by simpa [pos, add_assoc] using hhit_bit)
  unfold verifyTile4DHits at hth_ok
  have hth_ne : (tileHits == 0) = false := by
    have : tileHits ≠ 0 := by intro h0; rw [h0] at hth_bit; simp at hth_bit
    simp [this]
  simp only [hth_ne, Bool.false_eq_true, ↓reduceIte] at hth_ok
  have hlt2 : i2 * g.stride + (g.pEff - q1) < g.W2 := by
    have h1 : i2 * g.stride + g.stride ≤ g.W2 := by
      rw [hW2, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.stride hi2
    omega
  have hlt3 : i3 * g.W2 + i2 * g.stride + (g.pEff - q1) < g.W3 := by
    have h2 : i3 * g.W2 + g.W2 ≤ g.W3 := by
      rw [hW3, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.W2 hi3
    omega
  obtain ⟨bits4, hb4_bit, hb4_ok⟩ := searchAxis_sound 3 0 tileHits hth_ok i4 hi4 _ hlt3
    (by simpa [laneBase, add_assoc] using hth_bit)
  obtain ⟨bits3, hb3_bit, hb3_ok⟩ := searchAxis_sound 3 0 bits4 hb4_ok i3 hi3 _ hlt2
    (by simpa [add_assoc] using hb4_bit)
  obtain ⟨laneHits, hlh_bit, hlh_ok⟩ := searchAxis_sound 3 0 bits3 hb3_ok i2 hi2
    (g.pEff - q1) (by omega) hb3_bit
  simp only [zero_add, ← hd2_eq, ← hd3_eq, ← hd4_eq] at hlh_ok
  unfold verifyLane4D at hlh_ok
  have hlh_ne : (laneHits == 0) = false := by
    have : laneHits ≠ 0 := by intro h0; rw [h0] at hlh_bit; simp at hlh_bit
    simp [this]
  have hcond_lane : (decide (d2 < d3) && decide (d3 < d4) && decide (d2 < g2max) &&
      decide (d3 < g3max) && decide (d4 < g4max)) = true := by
    simp [hd23, hd34, hd2_lt, hd3_lt, hd4_lt]
  simp only [hlh_ne, Bool.false_eq_true, ↓reduceIte, hcond_lane, Bool.not_true] at hlh_ok
  set l1Max :=
    if q4Hi < p then (if q4Hi ≤ d4 + 1 then 0 else min g1max (q4Hi - d4 - 1))
    else (if p ≤ s2 + m3 + d4 + 1 then 0 else min g1max (p - (s2 + m3) - d4 - 1))
  have hq1_le_max : q1 ≤ l1Max := by
    rcases hq4_case with ⟨hlt, hq⟩ | ⟨heq, hq⟩
    · unfold l1Max; simp [hlt, show ¬ q4Hi ≤ d4 + 1 by omega]; omega
    · unfold l1Max; simp [heq, show ¬ p ≤ s2 + m3 + d4 + 1 by omega]; omega
  have hl1M_ne : (l1Max == 0) = false := by simp; omega
  change (if l1Max == 0 then true else _) = true at hlh_ok
  simp only [hl1M_ne, Bool.false_eq_true, ↓reduceIte, List.all_eq_true, List.mem_range] at hlh_ok
  have hcheck := hlh_ok (q1 - 1) (by omega)
  rw [Nat.sub_add_cancel hq1] at hcheck
  have hq4lo_f : ¬ q1 + d4 < q4Lo := by omega
  simp only [hq4lo_f, ↓reduceIte, hlh_bit, Bool.not_true, Bool.false_eq_true] at hcheck
  set x2 := (u2 + 2 ^ p - u3) &&& (2 ^ p - 1)
  set X := (x0 + ((x1 <<< d2) &&& (2 ^ p - 1)) + ((x2 <<< d3) &&& (2 ^ p - 1)) +
            ((u3 <<< d4) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
  have hX_mod : X ≡ x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3 * 2 ^ d4 [MOD 2 ^ p] := by
    unfold X
    simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).trans
      ((((Nat.mod_modEq _ _).add_left x0).add (Nat.mod_modEq _ _)).add (Nat.mod_modEq _ _))
  have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
  have hcong' : z + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
    ((hX_mod.mul_right (2 ^ q1)).add_left z).trans hcong
  have hval_eq := val_eq_z hzT hTp hv.1 hv.2 hcong'
  exact rejectOrRecover_sound hcheck ha hb hr hxr hx hval_eq hzT

/-- Soundness of `checkTile2D` (Subcase `3g`: `s3 + q3 < p ≤ s3 + q4`). -/
lemma checkTile2D_sound {wl : List ℕ} {a b C B K fuel p T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max g3max s2 u0 x0 x1 u2 b2 b3 effLog len m3_0
    k r x m3 u3 q1 d2 d3 : ℕ} {tbl : List TileGeom} {tree : U3Tree} {P : ℕ → ℕ → ℕ → Prop}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p) (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p)
    (hw_eq : w = p - bT) (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w)
    (haEq : aTop = u0 >>> bT) (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (_hx1 : x1 < 2 ^ p) (_hu2 : u2 < 2 ^ p)
    (hu3 : u3 < 2 ^ p)
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hrel : TreeRel effLog len P tree)
    (hget : tree.getLeaf effLog (m3 - m3_0) = some (m3, u3))
    (hm3_lo : m3_0 ≤ m3) (hm3_hi : m3 < m3_0 + len)
    (hq1 : 1 ≤ q1) (hq1_le : q1 ≤ g1max)
    (hd2_eq : d2 = 1 + 8 * b2 + (d2 - (1 + 8 * b2))) (hi2 : d2 - (1 + 8 * b2) < 8)
    (hd3_eq : d3 = 1 + 8 * b3 + (d3 - (1 + 8 * b3))) (hi3 : d3 - (1 + 8 * b3) < 8)
    (hd23 : d2 < d3) (hd2_lt : d2 < g2max) (hd3_lt : d3 < g3max)
    (hlim : s2 + m3 + q1 + d3 < p)
    (hcong : 3 ^ (k - a) * r +
      (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3) * 2 ^ q1 ≡
      u0 [MOD 2 ^ p])
    (hok : checkTile2D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop kDiff aShared
      needA1 gGuard g1max g2max g3max s2 u0 x0 x1 u2 b2 b3 effLog len m3_0 tbl tree = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  set z := 3 ^ (k - a) * r
  have hz0 : 0 < z := Nat.mul_pos (by positivity) (by omega)
  set d2_0 := 1 + 8 * b2
  set d3_0 := 1 + 8 * b3
  set i2 := d2 - d2_0
  set i3 := d3 - d3_0
  set j := m3 - m3_0
  have hj_lt : j < len := by omega
  have hlen_ne : (len == 0) = false := by simp; omega
  have hp_gt : ¬ p ≤ s2 + m3_0 + d3_0 + 1 := by omega
  set l1Batch := p - (s2 + m3_0) - d3_0 - 1
  have hl1_bounds : 1 ≤ l1Batch ∧ q1 + j + i3 ≤ l1Batch ∧ l1Batch ≤ p := by
    unfold l1Batch; omega
  set sh := if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0
  set shLowRaw := if 7 ≤ sh then sh - 7 else 0
  set q := shLowRaw / 8
  have hq_lt : q < p / 8 + 1 := by
    have : shLowRaw ≤ p := by unfold shLowRaw sh; split <;> split <;> omega
    unfold q; omega
  have hgeom : getGeom tbl q = mkTileGeom p w (8 * q) := by
    rw [htbl]; exact getGeom_buildGeomTable hq_lt
  set shLow := 8 * q
  set g := mkTileGeom p w shLow with hg_def
  have hsh_le_bT : shLow ≤ bT := by
    have : shLow ≤ sh := by
      unfold shLow q shLowRaw; split
      · exact (Nat.mul_div_le (sh - 7) 8).trans (Nat.sub_le sh 7)
      · exact Nat.zero_le _
    have : sh ≤ bT := by unfold sh; split <;> omega
    omega
  have hsh_le_p : shLow ≤ p := hsh_le_bT.trans hbTp
  have hpEff_eq : g.pEff = p - shLow := rfl
  obtain ⟨rem, hrem_lt, hrem0, hmodX⟩ := slim_trunc_4 (p := p) (shLow := shLow)
    (x0 := x0) (x1 := x1) (u2 := u2) (u3 := u3) (d2_0 := d2_0) (d3_0 := d3_0)
    (i2 := i2) (i3 := i3) hsh_le_p hi2 hi3 hu3
  rw [← hd2_eq, ← hd3_eq] at hmodX
  obtain ⟨_, hsh_pos_bnd, herr_lt, hneed0⟩ := slim_err_bounds (shLow := shLow) hTbT hguard hneed rfl
    (by omega : q1 ≤ l1Batch) hrem_lt hrem0 hzT
  have hl1B_le_pEff : l1Batch ≤ g.pEff := by
    by_cases h0 : shLow = 0
    · rw [hpEff_eq, h0, Nat.sub_zero]; exact hl1_bounds.2.2
    · obtain ⟨_, hsum⟩ := hsh_pos_bnd (Nat.pos_of_ne_zero h0)
      rw [hpEff_eq]; omega
  have hq1_le_pEff : q1 ≤ g.pEff := le_trans (by omega : q1 ≤ l1Batch) hl1B_le_pEff
  have hq1_lt_pEff : g.pEff - q1 < g.pEff := Nat.sub_lt (by omega) hq1
  have hW2 : g.W2 = 8 * g.stride := rfl
  have hW3 : g.W3 = 8 * g.W2 := rfl
  have hst_ge : g.pEff + 10 ≤ g.stride := by
    change p - shLow + 10 ≤ if shLow == 0 then p + w + 10 else p - shLow + 10
    split <;> omega
  have hmasks := tile2_masks_spec (p := p) (w := w) (shLow := shLow) (b2 := b2) (b3 := b3)
    (l1Batch := l1Batch) hsh_le_p (hpEff_eq ▸ hl1B_le_pEff)
  dsimp only at hmasks
  simp only [← hg_def] at hmasks
  obtain ⟨htm_lt, htm_bit, htm_pad, htm_down, htv0_lt, htv0_sub, htv0_bit⟩ := hmasks
  set triMaskEff := if b2 == b3 then g.triMask2D_23 else g.triMask2DFull
  set tri3 := if b2 == b3 then g.tri3_23 else g.tri3Full
  set vUnit0 := ((1 <<< l1Batch) - 1) <<< (g.pEff - l1Batch)
  set tv0 := (tri3 * vUnit0) &&& triMaskEff
  have hpred_true : (if b2 = b3 then decide (i2 < i3) else true) = true := by
    split
    · rename_i h; rw [decide_eq_true_eq]; omega
    · rfl
  unfold checkTile2D at hok
  simp only [hlen_ne, Bool.false_eq_true, ↓reduceIte] at hok
  change (if p ≤ s2 + m3_0 + d3_0 + 1 then true else _) = true at hok
  simp only [hp_gt, ↓reduceIte] at hok
  change (match getGeom tbl q with | _ => _) = true at hok
  rw [hgeom] at hok
  dsimp only at hok
  set t0 := x0 >>> shLow
  set t1 := ((x1 <<< d2_0) &&& (2 ^ p - 1)) >>> shLow
  set t2 := ((u2 <<< d3_0) &&& (2 ^ p - 1)) >>> shLow
  set base012 := g.t0_3 * t0 + g.t1_3 * t1 + g.t2_3 * t2
  set rawZ := buildZ2 p (2 ^ p) (2 ^ p - 1) s2 d3_0 base012 shLow g.t2_3 g.maskTile3 g.W3 effLog tree
  set rawV := buildVTree triMaskEff g.W3 effLog len tv0
  set hits := liveBoth (rawZ <<< w) (rawV <<< w) w aTop kDiff aShared needA1
  set laneBase := i3 * g.W2 + i2 * g.stride
  set pos := j * g.W3 + laneBase + (g.pEff - q1)
  have hlane_lt_of : ∀ e < g.stride, laneBase + e < g.W3 := by
    intro e he
    have h1 : i2 * g.stride + g.stride ≤ g.W2 := by
      rw [hW2, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.stride hi2
    have h2 : i3 * g.W2 + g.W2 ≤ g.W3 := by
      rw [hW3, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.W2 hi3
    unfold laneBase; omega
  have hlane_lt : laneBase + (g.pEff - q1) < g.W3 := hlane_lt_of _ (by omega)
  have hpos_v : (rawV <<< w).testBit (pos + w) = true := by
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel]
    have hbv := buildVTree_spec (stride := g.stride) (pEff := g.pEff) (W := g.W3)
      (by omega) htm_lt htm_pad htm_down effLog len tv0 hrel.le_pow htv0_sub htv0_lt
    set qLane := i3 * 8 + i2
    have hql : qLane * g.stride = laneBase := by unfold qLane laneBase; rw [hW2]; ring
    rw [show pos = j * g.W3 + (qLane * g.stride + (g.pEff - q1)) by unfold pos; rw [hql]; ring,
        hbv.2 j hj_lt qLane (g.pEff - q1) (by rw [hql]; exact hlane_lt) (by omega), hql]
    have hje : j ≤ g.pEff - q1 := by have := hl1_bounds.2.1; omega
    have hlt_j : g.pEff - q1 - j < g.pEff := by omega
    have hge_j : g.pEff - l1Batch + i3 ≤ g.pEff - q1 - j := by have := hl1_bounds.2.1; omega
    rw [show laneBase + (g.pEff - q1) = i3 * g.W2 + i2 * g.stride + (g.pEff - q1) by rfl,
        htm_bit i3 hi3 i2 hi2 (g.pEff - q1) (by omega),
        show laneBase + (g.pEff - q1 - j) = i3 * g.W2 + i2 * g.stride + (g.pEff - q1 - j) by rfl,
        htv0_bit i3 hi3 i2 hi2 (g.pEff - q1 - j) (by omega), hpred_true]
    simp only [Bool.true_and, decide_eq_true hq1_lt_pEff, decide_eq_true hje,
      decide_eq_true hlt_j, decide_eq_true hge_j]
  have hmaskTile3_spec := stripes_2d_mul_spec (s := g.stride) (x := g.maskEff) (by omega)
    (by change (1 <<< g.pEff) - 1 < 2 ^ g.stride
        rw [Nat.shiftLeft_eq, one_mul]
        exact (Nat.sub_lt (Nat.two_pow_pos _) Nat.zero_lt_one).trans
          (Nat.pow_lt_pow_right (by decide) (by omega)))
  have hmt3_eq : g.maskTile3 = stripes g.W2 8 * (stripes g.stride 8 * g.maskEff) := by
    change (fastStripes g.W2 8 * fastStripes g.stride 8) * g.maskEff = _
    rw [fastStripes_eq, fastStripes_eq, mul_assoc]
  have hmt3_lt : g.maskTile3 < 2 ^ g.W3 := hmt3_eq ▸ (by simpa only [hW3, hW2] using hmaskTile3_spec.1)
  have hbz := buildZ2_spec (p := p) (maskP := 2 ^ p - 1) (s2 := s2) (d3_0 := d3_0)
    (base012 := base012) (shLow := shLow) (tNeg3 := g.t2_3)
    (maskTile3 := g.maskTile3) (W3 := g.W3) hmt3_lt hrel
  dsimp only at hbz
  have hrawZ_pad : ∀ q0 e0, g.pEff ≤ e0 → e0 < g.stride → rawZ.testBit (q0 * g.stride + e0) = false := by
    intro q0 e0 he1 he2
    set j0 := q0 / 64
    set qRem := q0 % 64
    have hW3_s : g.W3 = 64 * g.stride := by rw [hW3, hW2]; ring
    have hq0_eq : q0 * g.stride + e0 = j0 * g.W3 + (qRem * g.stride + e0) := by
      have hqd : q0 = j0 * 64 + qRem := by unfold j0 qRem; omega
      conv_lhs => rw [hqd]
      rw [hW3_s]; ring
    have hqRem_lt : qRem * g.stride + e0 < g.W3 := by
      rw [hW3_s]
      have h1 : qRem * g.stride + g.stride ≤ 64 * g.stride := by
        rw [← Nat.succ_mul]; exact Nat.mul_le_mul_right _ (by omega)
      omega
    rw [hq0_eq]
    by_cases hj0 : j0 < len
    · obtain ⟨m3', u3', hget', _⟩ := hrel.getLeaf_exists j0 hj0
      rw [hbz.2.1 j0 m3' u3' hget' _ hqRem_lt]
      split
      · simp
      · rw [Nat.testBit_and]
        have hmt0 : g.maskTile3.testBit (qRem * g.stride + e0) = false := by
          have hqd : qRem = (qRem / 8) * 8 + qRem % 8 := by omega
          have hd : qRem * g.stride = (qRem / 8) * g.W2 + (qRem % 8) * g.stride := by
            conv_lhs => rw [hqd]
            rw [hW2]; ring
          rw [hd, hmt3_eq, hW2, hmaskTile3_spec.2 (qRem / 8) (by omega) (qRem % 8) (by omega) e0 he2]
          change ((1 <<< g.pEff) - 1).testBit e0 = false
          rw [Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_false (by omega)]
        rw [hmt0, Bool.and_false]
    · exact hbz.2.2 j0 _ (by omega) hqRem_lt
  set negU3 := (2 ^ p - u3) % 2 ^ p
  set t3 := ((negU3 <<< d3_0) % 2 ^ p) >>> shLow
  set Xslim := (t0 + t1 * 2 ^ i2 + t2 * 2 ^ i3 + t3 * 2 ^ i3) % 2 ^ g.pEff
  have ht_lt : ∀ A, A < 2 ^ p → A >>> shLow < 2 ^ g.pEff := by
    intro A hA
    rw [Nat.shiftRight_eq_div_pow, Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add,
        hpEff_eq, Nat.sub_add_cancel hsh_le_p]
    exact hA
  have ht0_lt : t0 < 2 ^ g.pEff := ht_lt x0 hx0
  have ht1_lt : t1 < 2 ^ g.pEff :=
    ht_lt _ (by rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _))
  have ht2_lt : t2 < 2 ^ g.pEff :=
    ht_lt _ (by rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _))
  have ht3_lt : t3 < 2 ^ g.pEff := ht_lt _ (Nat.mod_lt _ (Nat.two_pow_pos _))
  have h2d_bnd : ∀ a0 < 8, ∀ b0 < 8, t0 + t1 * 2 ^ a0 + (t2 + t3) * 2 ^ b0 < 2 ^ g.stride := by
    intro a0 ha0 b0 hb0
    have hpow : 2 ^ (g.pEff + 10) ≤ 2 ^ g.stride := Nat.pow_le_pow_right (by decide) hst_ge
    rw [pow_add] at hpow
    have ha : 2 ^ a0 ≤ 128 := Nat.pow_le_pow_right (by decide) (by omega : a0 ≤ 7)
    have hb : 2 ^ b0 ≤ 128 := Nat.pow_le_pow_right (by decide) (by omega : b0 ≤ 7)
    have h1 : t1 * 2 ^ a0 ≤ 2 ^ g.pEff * 128 := Nat.mul_le_mul ht1_lt.le ha
    have h2 : (t2 + t3) * 2 ^ b0 ≤ (2 * 2 ^ g.pEff) * 128 := Nat.mul_le_mul (by omega) hb
    nlinarith
  set qIdx := j * 64 + i3 * 8 + i2
  have hqIdx_eq : qIdx * g.stride = j * g.W3 + laneBase := by
    unfold qIdx laneBase; rw [hW3, hW2]; ring
  have hrawZ_lane : ∀ e < g.pEff, rawZ.testBit (qIdx * g.stride + e) = Xslim.testBit e := by
    intro e he
    rw [hqIdx_eq, add_assoc]
    have hle : laneBase + e < g.W3 := hlane_lt_of e (by omega)
    rw [hbz.2.1 j m3 u3 hget _ hle]
    have hp_gt_m3 : ¬ p ≤ s2 + m3 + d3_0 + 1 := by omega
    simp only [hp_gt_m3, ↓reduceIte, Nat.testBit_and]
    have hmt1 : g.maskTile3.testBit (laneBase + e) = true := by
      rw [hmt3_eq, show laneBase + e = i3 * g.W2 + i2 * g.stride + e by rfl,
          hW2, hmaskTile3_spec.2 i3 hi3 i2 hi2 e (by omega)]
      have hme : g.maskEff = (1 <<< g.pEff) - 1 := rfl
      rw [hme, Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true he]
    rw [hmt1, Bool.and_true]
    have ht3_eq : ((((2 ^ p - u3) &&& (2 ^ p - 1)) <<< d3_0) &&& (2 ^ p - 1)) >>> shLow = t3 := by
      unfold t3 negU3; simp only [Nat.and_two_pow_sub_one_eq_mod]
    rw [ht3_eq]
    have h2d := lanes_2d_tile_extract (s := g.stride) (t0 := t0) (t1 := t1) (t2 := t2) (t3 := t3)
      (e := e) hi2 hi3 (show e < g.stride by omega) h2d_bnd
    dsimp only at h2d
    have hsum_eq : base012 + g.t2_3 * t3 =
        (stripes g.W2 8 * stripes g.stride 8) * t0 +
        (stripes g.W2 8 * stripes (g.stride + 1) 8) * t1 +
        (stripes (g.W2 + 1) 8 * stripes g.stride 8) * t2 +
        (stripes (g.W2 + 1) 8 * stripes g.stride 8) * t3 := by
      unfold base012
      change (fastStripes g.W2 8 * fastStripes g.stride 8) * t0 +
        (fastStripes g.W2 8 * fastStripes (g.stride + 1) 8) * t1 +
        (fastStripes (g.W2 + 1) 8 * fastStripes g.stride 8) * t2 +
        (fastStripes (g.W2 + 1) 8 * fastStripes g.stride 8) * t3 = _
      simp only [fastStripes_eq]
    rw [hsum_eq, show laneBase + e = i3 * g.W2 + i2 * g.stride + e by rfl, hW2, h2d]
    unfold Xslim
    rw [Nat.testBit_mod_two_pow, decide_eq_true he, Bool.true_and]
    congr 1; ring
  have htop := slim_top_match hsh_le_bT hbTp hw_eq hu0 (haEq ▸ haTop_gt) hz0 hmodX
    (by have hx2 : (u2 + 2 ^ p - u3) &&& (2 ^ p - 1) = (u2 + 2 ^ p - u3) % 2 ^ p :=
          Nat.and_two_pow_sub_one_eq_mod _ _
        rwa [← hx2])
    herr_lt hneed0
  dsimp only at htop
  rw [← haEq] at htop
  have ht1_mod : ((x1 <<< d2_0) % 2 ^ p) >>> shLow = t1 := by
    unfold t1; rw [Nat.and_two_pow_sub_one_eq_mod]
  have ht2_mod : ((u2 <<< d3_0) % 2 ^ p) >>> shLow = t2 := by
    unfold t2; rw [Nat.and_two_pow_sub_one_eq_mod]
  rw [ht1_mod, ht2_mod, ← hpEff_eq] at htop
  set topX := ((Xslim <<< q1) % 2 ^ g.pEff) >>> (g.pEff - w)
  have hw_le_pEff : w ≤ g.pEff := by rw [hw_eq, hpEff_eq]; exact Nat.sub_le_sub_left hsh_le_bT p
  have hbits : ∀ i < w, (rawZ <<< w).testBit (pos + i) = topX.testBit i := by
    intro i hi
    unfold pos; rw [← hqIdx_eq]
    refine readBit_packed_shifted hq1 hq1_le_pEff hw_le_pEff hi ?_ hrawZ_pad hrawZ_lane
    intro hlt_w
    have hsh0 : shLow = 0 := by
      by_contra hne
      obtain ⟨_, hsum⟩ := hsh_pos_bnd (Nat.pos_of_ne_zero hne)
      have hle_l1 : q1 ≤ l1Batch := by have := hl1_bounds.2.1; omega
      rw [hpEff_eq, hw_eq] at hlt_w
      have : p - shLow - q1 + i ≥ p - bT := by
        have : shLow + q1 ≤ bT := by omega
        omega
      exact absurd hlt_w (not_lt_of_ge this)
    have hst_def : g.stride = if shLow == 0 then p + w + 10 else p - shLow + 10 := rfl
    rw [hst_def, hpEff_eq]; simp [hsh0]
  have hhit_bit : hits.testBit pos = true :=
    liveBoth_survives hkDiff hs1 hs2 htop hpos_v hbits
  have hhits_ne : (hits == 0) = false := by
    have : hits ≠ 0 := by intro h0; rw [h0] at hhit_bit; simp at hhit_bit
    simp [this]
  change (if hits == 0 then true else verifyTree2D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T
    g1max g2max g3max s2 u0 x0 x1 u2 d2_0 d3_0 g.pEff g.stride g.W2 g.W3 effLog tree hits) = true at hok
  simp only [hhits_ne, Bool.false_eq_true, ↓reduceIte] at hok
  obtain ⟨tileHits, hth_bit, hth_ok⟩ := verifyTree2D_sound hrel hok j m3 u3 hget
    (laneBase + (g.pEff - q1)) hlane_lt (by simpa [pos, add_assoc] using hhit_bit)
  unfold verifyTile2DHits at hth_ok
  have hth_ne : (tileHits == 0) = false := by
    have : tileHits ≠ 0 := by intro h0; rw [h0] at hth_bit; simp at hth_bit
    simp [this]
  simp only [hth_ne, Bool.false_eq_true, ↓reduceIte] at hth_ok
  have hlt2 : i2 * g.stride + (g.pEff - q1) < g.W2 := by
    have h1 : i2 * g.stride + g.stride ≤ g.W2 := by
      rw [hW2, ← Nat.succ_mul]; exact Nat.mul_le_mul_right g.stride hi2
    omega
  obtain ⟨bits3, hb3_bit, hb3_ok⟩ := searchAxis_sound 3 0 tileHits hth_ok i3 hi3 _ hlt2
    (by simpa [laneBase, add_assoc] using hth_bit)
  obtain ⟨laneHits, hlh_bit, hlh_ok⟩ := searchAxis_sound 3 0 bits3 hb3_ok i2 hi2
    (g.pEff - q1) (by omega) hb3_bit
  simp only [zero_add, ← hd2_eq, ← hd3_eq] at hlh_ok
  unfold verifyLane2D at hlh_ok
  have hlh_ne : (laneHits == 0) = false := by
    have : laneHits ≠ 0 := by intro h0; rw [h0] at hlh_bit; simp at hlh_bit
    simp [this]
  have hcond_lane : (decide (d2 < d3) && decide (d2 < g2max) && decide (d3 < g3max) &&
      decide (s2 + m3 + d3 + 1 < p)) = true := by
    simp [hd23, hd2_lt, hd3_lt, show s2 + m3 + d3 + 1 < p by omega]
  simp only [hlh_ne, Bool.false_eq_true, ↓reduceIte, hcond_lane, Bool.not_true] at hlh_ok
  set l1Max := min g1max (p - (s2 + m3) - d3 - 1)
  have hq1_le_max : q1 ≤ l1Max := by unfold l1Max; omega
  have hl1M_ne : (l1Max == 0) = false := by simp; omega
  change (if l1Max == 0 then true else _) = true at hlh_ok
  simp only [hl1M_ne, Bool.false_eq_true, ↓reduceIte, List.all_eq_true, List.mem_range] at hlh_ok
  have hcheck := hlh_ok (q1 - 1) (by omega)
  rw [Nat.sub_add_cancel hq1] at hcheck
  simp only [hlh_bit, Bool.not_true, Bool.false_eq_true, ↓reduceIte] at hcheck
  set x2 := (u2 + 2 ^ p - u3) &&& (2 ^ p - 1)
  set X := (x0 + ((x1 <<< d2) &&& (2 ^ p - 1)) + ((x2 <<< d3) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
  have hX_mod : X ≡ x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 [MOD 2 ^ p] := by
    unfold X
    simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).trans (((Nat.mod_modEq _ _).add_left x0).add (Nat.mod_modEq _ _))
  have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
  have hcong' : z + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
    ((hX_mod.mul_right (2 ^ q1)).add_left z).trans hcong
  have hval_eq := val_eq_z hzT hTp hv.1 hv.2 hcong'
  exact rejectOrRecover_sound hcheck ha hb hr hxr hx hval_eq hzT

-- =============================================================================
-- Part 5: `checkBoth` prefilters, exact fallbacks, `smallFive`, batch/outer loops,
--         `FiveGroupCleared`, and top-level certification theorems
-- =============================================================================

private lemma lt_two_pow_log2_succ_five (n : ℕ) : n < 2 ^ (n.log2 + 1) := by
  by_cases hn : n = 0
  · subst hn; decide
  · exact (Nat.log2_lt hn).mp (Nat.lt_succ_self _)

/-- Unified rejection lemma for `checkBoth` prefilters (`ok3c`, `ok3d`, `check2eRect`, `check2fRect`). -/
private lemma checkBoth_reject_five {E T w aTop kDiff aShared needA1 u0 z l1 X zBits validBits pos : ℕ}
    (hu0 : u0 < 2 ^ E) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (E - w)) (haEq : aTop = u0 >>> (E - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (E - w))
    (hz0 : 0 < z) (hz : z ≤ T)
    (hcb : checkBoth zBits validBits w aTop kDiff aShared needA1 = true)
    (hval : validBits.testBit (pos + w) = true)
    (hbits : ∀ i < w, zBits.testBit (pos + i) = (((X <<< l1) % 2 ^ E) >>> (E - w)).testBit i)
    (heq : z + X * 2 ^ l1 ≡ u0 [MOD 2 ^ E]) : False := by
  obtain ⟨h0, h1⟩ := Top2p.checkBoth_eq_zero hk hs1 hs2 hcb
  have htop := slim_top_match (p := E) (shLow := 0) (bT := E - w) (w := w) (l1 := l1)
    (z := z) (u0 := u0) (Xexact := X) (Xslim := X) (rem := 0) (needA1 := needA1)
    (Nat.zero_le _) (Nat.sub_le E w) (by
      have hwE : w ≤ E := by
        by_contra! hgt
        have hEw : E - w = 0 := by omega
        rw [hEw, pow_zero] at hT; omega
      omega) hu0 (haEq ▸ haTop) hz0 (by simp; rfl) heq (by simpa using hz.trans_lt hT)
    (fun h0 => by simpa using hz.trans (hneed h0))
  dsimp only at htop
  rw [Nat.sub_zero, ← haEq] at htop
  have kill (target : ℕ) (ht : ((X <<< l1) % 2 ^ E) >>> (E - w) = target)
      (hzero : liveTop zBits target w validBits = 0) : False := by
    have hsurv := Top2p.liveTop_survives (v := target) (pos := pos) hval fun i hi => by
      rw [hbits i hi, ht]
    rw [hzero, Nat.zero_testBit] at hsurv
    exact Bool.false_ne_true hsurv
  rcases htop with hEq | ⟨hne, hEq⟩
  · exact kill aTop hEq h0
  · rcases h1 with hzero | hlive
    · exact hne hzero
    · exact kill (aTop - 1) hEq hlive

private lemma readBit_0d_five {E w x0 l1 i : ℕ}
    (hl' : l1 ≤ E) (hw : w ≤ E) (hi : i < w) :
    (x0 <<< w).testBit ((E - l1) + i) = (((x0 <<< l1) % 2 ^ E) >>> (E - w)).testBit i := by
  have hdi : E - w + i < E := by omega
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and,
      Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ E - w + i
  · rw [decide_eq_true (by omega : w ≤ E - l1 + i), decide_eq_true h, Bool.true_and, Bool.true_and,
        show E - l1 + i - w = E - w + i - l1 by omega]
  · rw [decide_eq_false (by omega : ¬ w ≤ E - l1 + i), decide_eq_false h,
        Bool.false_and, Bool.false_and]

private lemma readBit_1d_five {E n w x0 v1 j l1 i : ℕ}
    (hj : j < n) (hl : 1 ≤ l1) (hl' : l1 ≤ E) (hw : w ≤ E) (hi : i < w)
    (bound : ∀ a < n, x0 + 2 * v1 * 2 ^ a < 2 ^ (2 * E + 2)) :
    let s := 2 * E + 2
    let rowMask := stripes s n * (2 ^ E - 1)
    let zBits := ((stripes s n * x0 + stripes (s + 1) n * (v1 <<< 1)) &&& rowMask) <<< w
    zBits.testBit (s * j + (E - l1) + i) =
      ((((x0 + 2 * v1 * 2 ^ j) <<< l1) % 2 ^ E) >>> (E - w)).testBit i := by
  intro s rowMask zBits
  have hv1 : v1 <<< 1 = 2 * v1 := by rw [Nat.shiftLeft_eq, pow_one, mul_comm]
  have hdi : E - w + i < E := by omega
  have hmaskBit : ∀ {a e : ℕ}, a < n → e < s → rowMask.testBit (s * a + e) = decide (e < E) := by
    intro a e ha he
    have hlt : 2 ^ E - 1 < 2 ^ s := by
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ s by omega)
      have := Nat.two_pow_pos E; omega
    rw [stripes_mul_testBit ha he hlt, Nat.testBit_two_pow_sub_one]
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and]
  dsimp only [zBits]
  rw [Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ E - w + i
  · have hge : w ≤ s * j + (E - l1) + i := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and,
        show s * j + (E - l1) + i - w = s * j + (E - w + i - l1) by omega,
        Nat.testBit_and, hmaskBit hj (by omega),
        decide_eq_true (by omega : E - w + i - l1 < E), Bool.and_true, hv1]
    exact PackedTriple.extract hj (by omega) bound
  · rw [decide_eq_false h, Bool.false_and]
    cases j with
    | zero =>
      simp only [mul_zero, zero_add]
      rw [decide_eq_false (by omega : ¬ w ≤ E - l1 + i), Bool.false_and]
    | succ j =>
      have hge : w ≤ s * (j + 1) + (E - l1) + i := by rw [Nat.mul_succ]; omega
      have hidx : s * (j + 1) + (E - l1) + i - w = s * j + (s + (E - l1) + i - w) := by
        rw [Nat.mul_succ]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
          hmaskBit (by omega) (by omega), decide_eq_false (by omega : ¬ s + (E - l1) + i - w < E),
          Bool.and_false]

private lemma readBit_2d_five {E D2 D3 w x0 x1 u2 r2 r3 l1 i : ℕ}
    (hr2 : r2 < D2) (hr3 : r3 < D3) (hl : 1 ≤ l1) (hl' : l1 ≤ E) (hw : w ≤ E) (hi : i < w)
    (bound : ∀ a < D2, ∀ b < D3, x0 + 2 * x1 * 2 ^ a + 2 * u2 * 2 ^ b < 2 ^ (2 * E + 2)) :
    let s := 2 * E + 2
    let W := D3 * s
    let raw := stripes W D2 * (stripes s D3 * x0 + stripes (s + 1) D3 * (u2 <<< 1)) +
      stripes (W + 1) D2 * (stripes s D3 * (x1 <<< 1))
    let rectMask := stripes W D2 * (stripes s D3 * (2 ^ E - 1))
    let zBits := (raw &&& rectMask) <<< w
    zBits.testBit (W * r2 + s * r3 + (E - l1) + i) =
      ((((x0 + 2 * x1 * 2 ^ r2 + 2 * u2 * 2 ^ r3) <<< l1) % 2 ^ E) >>> (E - w)).testBit i := by
  intro s W raw rectMask zBits
  have hdi : E - w + i < E := by omega
  have hmaskBit : ∀ {a b e : ℕ}, a < D2 → b < D3 → e < s →
      rectMask.testBit (W * a + s * b + e) = decide (e < E) := by
    intro a b e ha hb he
    have hltE : 2 ^ E - 1 < 2 ^ s := by
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ s by omega)
      have := Nat.two_pow_pos E; omega
    have hrow_lt : stripes s D3 * (2 ^ E - 1) < 2 ^ W := stripes_mul_lt hltE
    have hcol_lt : s * b + e < W := by
      have : (b + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s hb; unfold W; nlinarith
    rw [Nat.add_assoc, stripes_mul_testBit ha hcol_lt hrow_lt,
        stripes_mul_testBit hb he hltE, Nat.testBit_two_pow_sub_one]
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and]
  dsimp only [zBits]
  rw [Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ E - w + i
  · have hge : w ≤ W * r2 + s * r3 + (E - l1) + i := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and,
        show W * r2 + s * r3 + (E - l1) + i - w = W * r2 + s * r3 + (E - w + i - l1) by omega,
        Nat.testBit_and, hmaskBit hr2 hr3 (by omega),
        decide_eq_true (by omega : E - w + i - l1 < E), Bool.and_true]
    exact lanes_2d_extract hr2 hr3 (by omega) bound
  · rw [decide_eq_false h, Bool.false_and]
    cases r3 with
    | zero =>
      cases r2 with
      | zero =>
        simp only [mul_zero, zero_add]
        rw [decide_eq_false (by omega : ¬ w ≤ E - l1 + i), Bool.false_and]
      | succ r2 =>
        have hWge : s ≤ W := Nat.le_mul_of_pos_left s (by omega)
        have hge : w ≤ W * (r2 + 1) + s * 0 + (E - l1) + i := by rw [Nat.mul_succ]; omega
        have hidx : W * (r2 + 1) + s * 0 + (E - l1) + i - w =
            W * r2 + s * (D3 - 1) + (s + (E - l1) + i - w) := by
          have h1 : W * (r2 + 1) = W * r2 + W := by rw [Nat.mul_succ]
          have h2 : s * (D3 - 1) + s = W := by
            have := mul_add s (D3 - 1) 1
            rw [mul_one, show D3 - 1 + 1 = D3 by omega, mul_comm] at this
            exact this.symm
          omega
        rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
            hmaskBit (by omega) (by omega) (by omega),
            decide_eq_false (by omega : ¬ s + (E - l1) + i - w < E), Bool.and_false]
    | succ r3 =>
      have hge : w ≤ W * r2 + s * (r3 + 1) + (E - l1) + i := by rw [Nat.mul_succ]; omega
      have hidx : W * r2 + s * (r3 + 1) + (E - l1) + i - w =
          W * r2 + s * r3 + (s + (E - l1) + i - w) := by rw [Nat.mul_succ]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
          hmaskBit hr2 (by omega) (by omega),
          decide_eq_false (by omega : ¬ s + (E - l1) + i - w < E), Bool.and_false]

private lemma check2eRect_sound_five {p T w aTop kDiff aShared needA1 u0 x0 x1 s2 d2hi z q1 d2 : ℕ}
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (hx1 : x1 < 2 ^ p)
    (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u0 >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (p - w))
    (hz0 : 0 < z) (hz : z ≤ T) (hq1 : 1 ≤ q1) (hd2 : 1 ≤ d2) (hd2_lt : d2 ≤ d2hi)
    (hlim : s2 + q1 + d2 < p) (hd2p : d2hi ≤ p)
    (heq : z + (x0 + x1 * 2 ^ d2) * 2 ^ q1 ≡ u0 [MOD 2 ^ p])
    (hok : check2eRect p (2 ^ p - 1) (2 * p + 2) (fastStripes (2 * p + 2) p)
      (fastStripes (2 * p + 2 + 1) p) w aTop kDiff aShared needA1 x0 x1 s2 d2hi = true) :
    False := by
  have hd2hi_ne : (d2hi == 0) = false := by simp; omega
  simp only [check2eRect, hd2hi_ne, Bool.false_eq_true, ↓reduceIte, fastStripes_eq] at hok
  set s := 2 * p + 2
  rw [stripes_mod s p d2hi (by omega) hd2p, stripes_mod (s + 1) p d2hi (by omega) hd2p] at hok
  set j := d2 - 1
  have hj : j < d2hi := by omega
  have hbound : ∀ a < d2hi, x0 + 2 * x1 * 2 ^ a < 2 ^ s := by
    intro a ha
    have h1 : 2 * x1 * 2 ^ a ≤ 2 ^ p * 2 ^ p := by
      have ha' : 2 * 2 ^ a ≤ 2 ^ p := by rw [← pow_succ']; exact Nat.pow_le_pow_right (by decide) (by omega)
      calc 2 * x1 * 2 ^ a = x1 * (2 * 2 ^ a) := by ring
        _ ≤ 2 ^ p * 2 ^ p := Nat.mul_le_mul hx1.le ha'
    have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
    have hpos : 0 < 2 ^ p := Nat.two_pow_pos _
    have hpos2 : 2 ^ p ≤ 2 ^ p * 2 ^ p := Nat.le_mul_of_pos_right _ hpos
    nlinarith
  set l1hi0 := p - s2 - 2
  set vUnit := ((1 <<< l1hi0) - 1) <<< (p - l1hi0)
  have hval : (((stripes (s + 1) d2hi * vUnit) &&& (stripes s d2hi * (2 ^ p - 1))) <<< w).testBit
      (s * j + (p - q1) + w) = true := by
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
        Nat.testBit_and]
    have hmask : (stripes s d2hi * (2 ^ p - 1)).testBit (s * j + (p - q1)) = true := by
      have hlt : 2 ^ p - 1 < 2 ^ s := by
        have := Nat.pow_le_pow_right (by decide : 0 < 2) (show p ≤ s by omega)
        have := Nat.two_pow_pos p; omega
      rw [stripes_mul_testBit hj (by omega) hlt, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
    rw [hmask, Bool.and_true]
    have hvu_lt : vUnit < 2 ^ p := by
      unfold vUnit; rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
      have := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos l1hi0) Nat.zero_lt_one)
        (Nat.two_pow_pos (p - l1hi0))
      rwa [← pow_add, show l1hi0 + (p - l1hi0) = p by omega] at this
    have hvb : ∀ a < d2hi, 0 + vUnit * 2 ^ a < 2 ^ s := fun a ha => by
      simp only [zero_add]
      have ha' : 2 ^ a < 2 ^ p := Nat.pow_lt_pow_right (by decide) (by omega)
      have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
      have : vUnit * 2 ^ a < 2 ^ p * 2 ^ p := Nat.mul_lt_mul'' hvu_lt ha'
      nlinarith
    have hex := PackedTriple.extract (w := s) (p := d2hi) (x := 0) (v := vUnit) hj (by omega : p - q1 < s) hvb
    simp only [lanes, mul_zero, zero_add] at hex
    rw [hex, ← Nat.shiftLeft_eq]
    unfold vUnit
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : j ≤ p - q1), Bool.true_and,
        Nat.testBit_shiftLeft, decide_eq_true (by omega : p - l1hi0 ≤ p - q1 - j), Bool.true_and,
        Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
  have h2j : 2 * x1 * 2 ^ j = x1 * 2 ^ d2 := by
    rw [mul_comm 2 x1, mul_assoc, ← pow_succ', show j + 1 = d2 by omega]
  have hbits : ∀ i < w,
      (((stripes s d2hi * x0 + stripes (s + 1) d2hi * (x1 <<< 1)) &&&
        (stripes s d2hi * (2 ^ p - 1))) <<< w).testBit (s * j + (p - q1) + i) =
      ((((x0 + x1 * 2 ^ d2) <<< q1) % 2 ^ p) >>> (p - w)).testBit i := by
    intro i hi; rw [← h2j]
    exact readBit_1d_five hj hq1 (by omega) hw hi hbound
  exact checkBoth_reject_five hu0 haTop hk hT haEq hs1 hs2 hneed hz0 hz hok hval hbits heq

private lemma check2fRect_sound_five {p T w aTop kDiff aShared needA1 u0 x0 x1 u2 s2 d2hi d3hi z q1 d2 d3 : ℕ}
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (hx1 : x1 < 2 ^ p) (hu2 : u2 < 2 ^ p)
    (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u0 >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (p - w))
    (hz0 : 0 < z) (hz : z ≤ T) (hq1 : 1 ≤ q1) (hd2 : 1 ≤ d2) (hd23 : d2 < d3)
    (hd2_le : d2 ≤ d2hi) (hd3_le : d3 ≤ d3hi)
    (hlim : s2 + q1 + d3 < p) (hd23hi : d2hi ≤ d3hi) (hd3p : d3hi ≤ p)
    (heq : z + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 ≡ u0 [MOD 2 ^ p])
    (hok : check2fRect p (2 ^ p - 1) (2 * p + 2) (fastStripes (2 * p + 2) p)
      (fastStripes (2 * p + 2 + 1) p) w aTop kDiff aShared needA1 x0 x1 u2 s2 d2hi d3hi = true) :
    False := by
  have hcond : (d2hi == 0 || decide (d3hi ≤ 1)) = false := by simp; omega
  simp only [check2fRect, hcond, Bool.false_eq_true, ↓reduceIte, fastStripes_eq] at hok
  set s := 2 * p + 2
  set W := d3hi * s
  rw [stripes_mod s p d3hi (by omega) hd3p, stripes_mod (s + 1) p d3hi (by omega) hd3p] at hok
  obtain ⟨hcolW_eq, _, htri_sp, htri_bit⟩ := triAuxSafe_spec (s := s) (D3 := d3hi) (by omega)
    (d2hi.log2 + 1) d2hi hd23hi (lt_two_pow_log2_succ_five d2hi)
  set triPair := triAuxSafe s W d3hi (stripes s d3hi) (d2hi.log2 + 1) d2hi
  set r2 := d2 - 1
  set r3 := d3 - 1
  have hr2 : r2 < d2hi := by omega
  have hr3 : r3 < d3hi := by omega
  have hr23 : r2 < r3 := by omega
  have hbound : ∀ a < d2hi, ∀ b < d3hi, x0 + 2 * x1 * 2 ^ a + 2 * u2 * 2 ^ b < 2 ^ s := by
    intro a ha b hb
    have h1 : 2 * x1 * 2 ^ a ≤ 2 ^ p * 2 ^ p := by
      have ha' : 2 * 2 ^ a ≤ 2 ^ p := by rw [← pow_succ']; exact Nat.pow_le_pow_right (by decide) (by omega)
      calc 2 * x1 * 2 ^ a = x1 * (2 * 2 ^ a) := by ring
        _ ≤ 2 ^ p * 2 ^ p := Nat.mul_le_mul hx1.le ha'
    have h2 : 2 * u2 * 2 ^ b ≤ 2 ^ p * 2 ^ p := by
      have hb' : 2 * 2 ^ b ≤ 2 ^ p := by rw [← pow_succ']; exact Nat.pow_le_pow_right (by decide) (by omega)
      calc 2 * u2 * 2 ^ b = u2 * (2 * 2 ^ b) := by ring
        _ ≤ 2 ^ p * 2 ^ p := Nat.mul_le_mul hu2.le hb'
    have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
    have hpos : 0 < 2 ^ p := Nat.two_pow_pos _
    have hpos2 : 2 ^ p ≤ 2 ^ p * 2 ^ p := Nat.le_mul_of_pos_right _ hpos
    nlinarith
  set l1hi0 := p - s2 - 2
  set vUnit := ((1 <<< l1hi0) - 1) <<< (p - l1hi0)
  set pos := W * r2 + s * r3 + (p - q1)
  have hval : (((triPair.2 * (stripes (s + 1) d3hi * vUnit)) &&&
      (triPair.1 * (2 ^ p - 1))) <<< w).testBit (pos + w) = true := by
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
        Nat.testBit_and]
    have htri_mask : (triPair.1 * (2 ^ p - 1)).testBit pos = true := by
      have hlt : 2 ^ p - 1 < 2 ^ s := by
        have := Nat.pow_le_pow_right (by decide : 0 < 2) (show p ≤ s by omega)
        have := Nat.two_pow_pos p; omega
      have hpe : pos = s * (d3hi * r2 + r3) + (p - q1) := by unfold pos W; ring
      rw [hpe, sparse_mul_testBit (by omega) hlt triPair.1 htri_sp (d3hi * r2 + r3) (p - q1) (by omega),
          show s * (d3hi * r2 + r3) = W * r2 + s * r3 by unfold W; ring,
          htri_bit r2 hr2 r3 hr3, decide_eq_true hr23, Bool.true_and,
          Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
    rw [htri_mask, Bool.and_true]
    have hvu_lt : vUnit < 2 ^ p := by
      unfold vUnit; rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
      have := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos l1hi0) Nat.zero_lt_one)
        (Nat.two_pow_pos (p - l1hi0))
      rwa [← pow_add, show l1hi0 + (p - l1hi0) = p by omega] at this
    have hvb : ∀ a < d3hi, 0 + vUnit * 2 ^ a < 2 ^ s := fun a ha => by
      simp only [zero_add]
      have ha' : 2 ^ a < 2 ^ p := Nat.pow_lt_pow_right (by decide) (by omega)
      have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
      have : vUnit * 2 ^ a < 2 ^ p * 2 ^ p := Nat.mul_lt_mul'' hvu_lt ha'
      nlinarith
    have hrow_lt : stripes (s + 1) d3hi * vUnit < 2 ^ W := by
      have : stripes (s + 1) d3hi * vUnit = lanes s d3hi 0 vUnit := by simp [lanes]
      rw [this]; exact lanes_lt hvb
    have hcol_lt : s * r3 + (p - q1) < W := by
      have h1 : (r3 + 1) * s ≤ d3hi * s := Nat.mul_le_mul_right s hr3
      have h2 : p - q1 < s := by omega
      have h3 : s * r3 + s = (r3 + 1) * s := by ring
      unfold W; omega
    rw [show pos = W * r2 + (s * r3 + (p - q1)) by unfold pos; ring,
        hcolW_eq, stripes_mul_testBit hr2 hcol_lt hrow_lt]
    have hex := PackedTriple.extract (w := s) (p := d3hi) (x := 0) (v := vUnit) hr3 (by omega : p - q1 < s) hvb
    simp only [lanes, mul_zero, zero_add] at hex
    rw [hex, ← Nat.shiftLeft_eq]
    unfold vUnit
    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : r3 ≤ p - q1), Bool.true_and,
        Nat.testBit_shiftLeft, decide_eq_true (by omega : p - l1hi0 ≤ p - q1 - r3), Bool.true_and,
        Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
  have h2r2 : 2 * x1 * 2 ^ r2 = x1 * 2 ^ d2 := by
    rw [mul_comm 2 x1, mul_assoc, ← pow_succ', show r2 + 1 = d2 by omega]
  have h2r3 : 2 * u2 * 2 ^ r3 = u2 * 2 ^ d3 := by
    rw [mul_comm 2 u2, mul_assoc, ← pow_succ', show r3 + 1 = d3 by omega]
  have hbits : ∀ i < w,
      (((triPair.2 * (stripes s d3hi * x0 + stripes (s + 1) d3hi * (u2 <<< 1)) +
        stripes (W + 1) d2hi * (stripes s d3hi * (x1 <<< 1))) &&&
        (triPair.2 * (stripes s d3hi * (2 ^ p - 1)))) <<< w).testBit (pos + i) =
      ((((x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) <<< q1) % 2 ^ p) >>> (p - w)).testBit i := by
    intro i hi; rw [hcolW_eq, ← h2r2, ← h2r3]
    exact readBit_2d_five hr2 hr3 hq1 (by omega) hw hi hbound
  exact checkBoth_reject_five hu0 haTop hk hT haEq hs1 hs2 hneed hz0 hz hok hval hbits heq

/-- Soundness of exact `smallFiveExact` fallback. -/
private lemma smallFiveExact_sound {wl : List ℕ} {a b C B K fuel D q4Lo q4Hi T u0 u1 u2 u3
    g1max g2max g3max g4max k r x q1 q2 q3 q4 : ℕ}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTE : T < 2 ^ (D + q4))
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hq4_lo : q4Lo ≤ q4) (hq4_hi : q4 < q4Hi)
    (hg1 : q1 ≤ g1max) (hg2 : q2 ≤ g2max) (hg3 : q3 ≤ g3max) (hg4 : q4 ≤ g4max)
    (heq : 3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ (D + q4)])
    (hok : smallFiveExact wl a b (C <<< B) K fuel D q4Lo q4Hi T u0 u1 u2 u3
      g1max g2max g3max g4max = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  unfold smallFiveExact at hok
  simp only [List.all_eq_true, List.mem_range] at hok
  have h1 := hok (q4 - q4Lo) (by omega)
  rw [Nat.add_sub_cancel' hq4_lo] at h1
  have hg4f : ¬ g4max < q4 := by omega
  simp only [hg4f, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
  set d2 := q2 - q1
  set d3 := q3 - q1
  set d4 := q4 - q1
  have h2 := h1 (q1 - 1) (by omega)
  rw [Nat.sub_add_cancel hq1] at h2
  have hd3hi : 2 ≤ min (g3max - q1) (d4 - 1) := by omega
  have hd3f : ¬ min (g3max - q1) (d4 - 1) < 2 := by omega
  rw [show q4 - q1 = d4 from rfl] at h2
  simp only [hd3f, ↓reduceIte] at h2
  have h3 := h2 (d3 - 2) (by omega)
  rw [show d3 - 2 + 2 = d3 by omega] at h3
  have hcheck := h3 (d2 - 1) (by omega)
  rw [show d2 - 1 + 1 = d2 by omega] at hcheck
  set E := D + q4
  have hMe : (1 <<< E) = 2 ^ E := by rw [Nat.shiftLeft_eq, one_mul]
  rw [hMe] at hcheck
  set maskE := 2 ^ E - 1
  set u0e := u0 &&& maskE
  set u1e := u1 &&& maskE
  set u2e := u2 &&& maskE
  set u3e := u3 &&& maskE
  have hu1e_lt : u1e < 2 ^ E := by
    unfold u1e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
  have hu2e_lt : u2e < 2 ^ E := by
    unfold u2e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
  have hu3e_lt : u3e < 2 ^ E := by
    unfold u3e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
  have hu0m : u0e ≡ u0 [MOD 2 ^ E] := by
    unfold u0e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
  have hu1m : u1e ≡ u1 [MOD 2 ^ E] := by
    unfold u1e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
  have hu2m : u2e ≡ u2 [MOD 2 ^ E] := by
    unfold u2e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
  have hu3m : u3e ≡ u3 [MOD 2 ^ E] := by
    unfold u3e maskE; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
  set x0 := (u0e + 2 ^ E - u1e) &&& maskE
  set x1 := (u1e + 2 ^ E - u2e) &&& maskE
  set x2 := (u2e + 2 ^ E - u3e) &&& maskE
  have hx0m : x0 + u1e ≡ u0e [MOD 2 ^ E] := sub_mod_add_five hu1e_lt.le
  have hx1m : x1 + u2e ≡ u1e [MOD 2 ^ E] := sub_mod_add_five hu2e_lt.le
  have hx2m : x2 + u3e ≡ u2e [MOD 2 ^ E] := sub_mod_add_five hu3e_lt.le
  have heq_e : 3 ^ (k - a) * r + u0e * 2 ^ q1 + u1e * 2 ^ (q1 + d2) + u2e * 2 ^ (q1 + d3) +
      u3e * 2 ^ (q1 + d4) ≡ u0e + u1e * 2 ^ q1 + u2e * 2 ^ (q1 + d2) + u3e * 2 ^ (q1 + d3) [MOD 2 ^ E] := by
    rw [show q1 + d2 = q2 by omega, show q1 + d3 = q3 by omega, show q1 + d4 = q4 by omega]
    have hL := ((((Nat.ModEq.refl (n := 2 ^ E) (3 ^ (k - a) * r)).add (hu0m.mul_right (2 ^ q1))).add
      (hu1m.mul_right (2 ^ q2))).add (hu2m.mul_right (2 ^ q3))).add (hu3m.mul_right (2 ^ q4))
    have hR := ((hu0m.add (hu1m.mul_right (2 ^ q1))).add (hu2m.mul_right (2 ^ q2))).add
      (hu3m.mul_right (2 ^ q3))
    exact hL.trans (heq.trans hR.symm)
  have hre := rearrange_five hx0m hx1m hx2m heq_e
  set X := (x0 + ((x1 <<< d2) &&& maskE) + ((x2 <<< d3) &&& maskE) + ((u3e <<< d4) &&& maskE)) &&& maskE
  have hX_mod : X ≡ x0 + x1 * 2 ^ d2 + x2 * 2 ^ d3 + u3e * 2 ^ d4 [MOD 2 ^ E] := by
    unfold X maskE
    simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).trans
      ((((Nat.mod_modEq _ _).add_left x0).add (Nat.mod_modEq _ _)).add (Nat.mod_modEq _ _))
  have hv := exact_val_mod_five (E := E) (M := 2 ^ E) (u0 := u0e) (X := X) (l1 := q1) (dvd_refl _) le_rfl
  have hcong' : 3 ^ (k - a) * r + X * 2 ^ q1 ≡ u0e [MOD 2 ^ E] :=
    ((hX_mod.mul_right (2 ^ q1)).add_left _).trans hre
  have hval_eq := val_eq_z hzT hTE hv.1 hv.2 hcong'
  exact rejectOrRecover_sound hcheck ha hb hr hxr hx hval_eq hzT

/-- Soundness of exact `exact3e` fallback. -/
private lemma exact3e_sound {wl : List ℕ} {a b C B K fuel p T u0 u1 u2 s2 d2max g1max
    k r x q1 d2 : ℕ}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p)
    (hq1 : 1 ≤ q1) (hq1_le : q1 ≤ g1max) (hd2 : 1 ≤ d2) (hd2_le : d2 ≤ d2max)
    (hlim : s2 + q1 + d2 < p)
    (hcong : 3 ^ (k - a) * r +
      (((u0 + 2 ^ p - u1) &&& (2 ^ p - 1)) + ((u1 + 2 ^ p - u2) &&& (2 ^ p - 1)) * 2 ^ d2) * 2 ^ q1 ≡
      u0 [MOD 2 ^ p])
    (hok : exact3e wl a b (C <<< B) K fuel p (2 ^ p - 1) T u0 u1 u2 s2 d2max g1max = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  unfold exact3e at hok
  simp only [List.all_eq_true, List.mem_range] at hok
  have hcheck := hok (d2 - 1) (by omega) (q1 - 1) (by omega)
  rw [Nat.sub_add_cancel hd2, Nat.sub_add_cancel hq1,
      show (1 <<< p) = 2 ^ p by rw [Nat.shiftLeft_eq, one_mul]] at hcheck
  set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
  set x1 := (u1 + 2 ^ p - u2) &&& (2 ^ p - 1)
  set X := (x0 + ((x1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
  have hX_mod : X ≡ x0 + x1 * 2 ^ d2 [MOD 2 ^ p] := by
    unfold X; simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).trans ((Nat.mod_modEq _ _).add_left x0)
  have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
  have hcong' : 3 ^ (k - a) * r + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
    ((hX_mod.mul_right (2 ^ q1)).add_left _).trans hcong
  have hval_eq := val_eq_z hzT hTp hv.1 hv.2 hcong'
  exact rejectOrRecover_sound hcheck ha hb hr hxr hx hval_eq hzT

/-- Soundness of exact `exact3f` fallback. -/
private lemma exact3f_sound {wl : List ℕ} {a b C B K fuel p T u0 u1 u2 s2 d2max g1max
    k r x q1 d2 d3 : ℕ}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p)
    (hq1 : 1 ≤ q1) (hq1_le : q1 ≤ g1max) (hd2 : 1 ≤ d2) (hd23 : d2 < d3) (hd2_le : d2 ≤ d2max)
    (hlim : s2 + q1 + d3 < p)
    (hcong : 3 ^ (k - a) * r +
      (((u0 + 2 ^ p - u1) &&& (2 ^ p - 1)) + ((u1 + 2 ^ p - u2) &&& (2 ^ p - 1)) * 2 ^ d2 +
        u2 * 2 ^ d3) * 2 ^ q1 ≡ u0 [MOD 2 ^ p])
    (hok : exact3f wl a b (C <<< B) K fuel p (2 ^ p - 1) T u0 u1 u2 s2 d2max g1max = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  unfold exact3f at hok
  simp only [List.all_eq_true, List.mem_range] at hok
  have hd3hi_ne : (p - s2 - 2 == 0) = false := by simp; omega
  simp only [hd3hi_ne, Bool.false_eq_true, ↓reduceIte] at hok
  have hcheck := hok (d2 - 1) (by omega) (d3 - d2 - 1) (by omega) (q1 - 1) (by omega)
  rw [Nat.sub_add_cancel hd2, show d2 + 1 + (d3 - d2 - 1) = d3 by omega,
      Nat.sub_add_cancel hq1, show (1 <<< p) = 2 ^ p by rw [Nat.shiftLeft_eq, one_mul]] at hcheck
  set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
  set x1 := (u1 + 2 ^ p - u2) &&& (2 ^ p - 1)
  set X := (((x0 + ((x1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)) +
            ((u2 <<< d3) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
  have hX_mod : X ≡ x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3 [MOD 2 ^ p] := by
    unfold X; simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    exact (Nat.mod_modEq _ _).trans (((Nat.mod_modEq _ _).trans
      ((Nat.mod_modEq _ _).add_left x0)).add (Nat.mod_modEq _ _))
  have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
  have hcong' : 3 ^ (k - a) * r + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
    ((hX_mod.mul_right (2 ^ q1)).add_left _).trans hcong
  have hval_eq := val_eq_z hzT hTp hv.1 hv.2 hcong'
  exact rejectOrRecover_sound hcheck ha hb hr hxr hx hval_eq hzT

/-- Soundness of `checkSmallBandBatch` (for both fast 4D tile path and `smallFiveExact` fallback). -/
private lemma checkSmallBandBatch_sound {wl : List ℕ} {a b C B K fuel D T bT gGuard
    g1max g2max g3MaxBatch g4MaxBatch s2 u0 u1 u2 effLog len m3_0
    k r x m3 u3 q1 q2 q3 q4 q4Lo q4Hi : ℕ} {tree : U3Tree} {P : ℕ → ℕ → ℕ → Prop}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hzT : 3 ^ (k - a) * r ≤ T) (hT_D4 : T < 2 ^ (D + 4)) (hTbT : T < 2 ^ bT)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hrel : TreeRel effLog len P tree)
    (hget : tree.getLeaf effLog (m3 - m3_0) = some (m3, u3))
    (hm3_lo : m3_0 ≤ m3) (hm3_hi : m3 < m3_0 + len)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hq4_lo : q4Lo ≤ q4) (hq4_hi : q4 < q4Hi) (hq4_ge4 : 4 ≤ q4)
    (hg1 : q1 ≤ g1max) (hg2 : q2 ≤ g2max) (hg3 : q3 ≤ g3MaxBatch) (hg4 : q4 ≤ g4MaxBatch)
    (hP_match : ∀ m' u', P (m3 - m3_0) m' u' → m' = m3 ∧ u' = u3)
    (heq : 3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ (D + q4)])
    (hok : checkSmallBandBatch wl a b (C <<< B) K fuel D T bT gGuard g1max g2max g3MaxBatch
      g4MaxBatch s2 u0 u1 u2 effLog len m3_0 (mkSmallBand D T bT gGuard u0 q4Lo q4Hi) tree = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  set sb := mkSmallBand D T bT gGuard u0 q4Lo q4Hi
  have hlo_lt : ¬ sb.q4Hi ≤ sb.q4Lo := by change ¬ q4Hi ≤ q4Lo; omega
  unfold checkSmallBandBatch at hok
  simp only [hlo_lt, ↓reduceIte] at hok
  cases huse : sb.useFast
  · simp only [huse, Bool.not_false, ↓reduceIte] at hok
    obtain ⟨m3', u3', hp', hsm⟩ := allU3Tree_spec hrel hok (m3 - m3_0) (by omega)
    obtain ⟨rfl, rfl⟩ := hP_match m3' u3' hp'
    have hTE : T < 2 ^ (D + q4) := hT_D4.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
    exact smallFiveExact_sound ha hb hr hxr hx hzT hTE hq1 hq12 hq23 hq34 hq4_lo hq4_hi
      hg1 hg2 hg3 hg4 heq hsm
  · simp only [huse, Bool.not_true, Bool.false_eq_true, ↓reduceIte] at hok
    have hsb_ok : q4Lo < q4Hi ∧ q4Hi ≤ q4Lo + 8 ∧ q4Hi < D + q4Lo ∧ bT ≤ D + q4Lo ∧
        6 ≤ (D + q4Lo) - bT ∧ (D + q4Lo) - bT ≤ D + q4Lo ∧
        1 < sb.aTopB ∧ sb.kDiffB ≤ sb.wB ∧ (sb.aTopB - 1) >>> sb.kDiffB = sb.aShB ∧
        T < 2 ^ (D + q4Lo) := by
      have h1 : sb.useFast = true := huse
      simp only [sb, mkSmallBand, decide_eq_true_eq] at h1
      obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩ := h1
      rw [Nat.shiftLeft_eq, one_mul] at c10
      exact ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩
    obtain ⟨_, _, hq4Hi_lt, hbTpB, _, _, haTopB, hkDiffB, hs2B, hTpB⟩ := hsb_ok
    set pB := D + q4Lo
    set d2 := q2 - q1
    set d3 := q3 - q1
    set d4 := q4 - q1
    set d4lim := min (g4MaxBatch - 1) (q4Hi - 2)
    set d3lim := min (g3MaxBatch - 1) (d4lim - 1)
    set d2lim := min (g2max - 1) (d3lim - 1)
    have hd4_ge3 : ¬ d4lim < 3 := by unfold d4lim; omega
    have hd23_ge : (decide (d2lim < 1) || decide (d3lim < 2)) = false := by
      unfold d2lim d3lim d4lim; simp; omega
    have hsb_fields : sb.q4Lo = q4Lo ∧ sb.q4Hi = q4Hi ∧ sb.pB = pB ∧ sb.MB = 2 ^ pB ∧
        sb.maskB = 2 ^ pB - 1 ∧ sb.wB = pB - bT ∧
        sb.tblB = buildGeomTable pB sb.wB (pB / 8 + 1) := by
      refine ⟨rfl, rfl, rfl, by simp [sb, mkSmallBand, pB, Nat.shiftLeft_eq],
              by simp [sb, mkSmallBand, pB, Nat.shiftLeft_eq], rfl, ?_⟩
      change (if sb.useFast then buildGeomTable pB sb.wB (if sb.useFast then pB / 8 + 1 else 0) else []) = _
      simp [huse]
    obtain ⟨hqLo_eq, hqHi_eq, hpB_eq, hMB_eq, hmaskB_eq, hwB_eq, htblB_eq⟩ := hsb_fields
    rw [hqHi_eq] at hok
    change (if d4lim < 3 then true else _) = true at hok
    simp only [hd4_ge3, ↓reduceIte] at hok
    change (if (decide (d2lim < 1) || decide (d3lim < 2)) = true then true else _) = true at hok
    simp only [hd23_ge, Bool.false_eq_true, ↓reduceIte, List.all_eq_true, List.mem_range] at hok
    set b4 := (d4 - 1) / 8
    set b3 := (d3 - 1) / 8
    set b2 := (d2 - 1) / 8
    have htile := hok b4 (by unfold b4 d4; omega) b3 (by unfold b3 b4 d3 d4; omega)
      b2 (by unfold b2 b3 d2 d3; omega)
    rw [hpB_eq, hMB_eq, hmaskB_eq, hqLo_eq] at htile
    set u0B := u0 &&& (2 ^ pB - 1)
    set u1B := u1 &&& (2 ^ pB - 1)
    set u2B := u2 &&& (2 ^ pB - 1)
    set u3B := u3 &&& (2 ^ pB - 1)
    set x0B := (u0B + 2 ^ pB - u1B) &&& (2 ^ pB - 1)
    set x1B := (u1B + 2 ^ pB - u2B) &&& (2 ^ pB - 1)
    have hu0B_lt : u0B < 2 ^ pB := by unfold u0B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hu1B_lt : u1B < 2 ^ pB := by unfold u1B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hu2B_lt : u2B < 2 ^ pB := by unfold u2B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hu3B_lt : u3B < 2 ^ pB := by unfold u3B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hx0B_lt : x0B < 2 ^ pB := by unfold x0B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hx1B_lt : x1B < 2 ^ pB := by unfold x1B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hneedB : sb.needA1B = 0 →
        (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0B % 2 ^ bT else T ≤ u0B % 2 ^ bT) := by
      intro h0
      have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
      have h0' : (if gGuard ≤ bT then
          if 5 * (1 <<< (bT - gGuard)) + T ≤ (u0 &&& ((1 <<< (D + q4Lo)) - 1)) % (1 <<< bT) then 0 else 1
        else if T ≤ (u0 &&& ((1 <<< (D + q4Lo)) - 1)) % (1 <<< bT) then 0 else 1) = 0 := h0
      rw [hsh (bT - gGuard), hsh bT, hsh (D + q4Lo)] at h0'
      change (if gGuard ≤ bT then if 5 * 2 ^ (bT - gGuard) + T ≤ u0B % 2 ^ bT then 0 else 1
              else if T ≤ u0B % 2 ^ bT then 0 else 1) = 0 at h0'
      by_cases hg : gGuard ≤ bT
      · simp only [hg, ↓reduceIte] at h0' ⊢
        by_contra hlt
        simp only [hlt, ↓reduceIte] at h0'
        exact Nat.one_ne_zero h0'
      · simp only [hg, ↓reduceIte] at h0' ⊢
        by_contra hlt
        simp only [hlt, ↓reduceIte] at h0'
        exact Nat.one_ne_zero h0'
    have haEqB : sb.aTopB = u0B >>> bT := by
      have hsh : (1 <<< pB) = 2 ^ pB := by rw [Nat.shiftLeft_eq, one_mul]
      change (u0 &&& ((1 <<< pB) - 1)) >>> bT = u0B >>> bT
      rw [hsh]
    have hcongB : 3 ^ (k - a) * r +
        (x0B + x1B * 2 ^ d2 + ((u2B + 2 ^ pB - u3B) &&& (2 ^ pB - 1)) * 2 ^ d3 + u3B * 2 ^ d4) *
          2 ^ q1 ≡ u0B [MOD 2 ^ pB] := by
      have hdiv : 2 ^ pB ∣ 2 ^ (D + q4) := pow_dvd_pow 2 (by unfold pB; omega)
      have heqB := heq.of_dvd hdiv
      have hu0m : u0B ≡ u0 [MOD 2 ^ pB] := by unfold u0B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
      have hu1m : u1B ≡ u1 [MOD 2 ^ pB] := by unfold u1B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
      have hu2m : u2B ≡ u2 [MOD 2 ^ pB] := by unfold u2B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
      have hu3m : u3B ≡ u3 [MOD 2 ^ pB] := by unfold u3B; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq _ _
      have heqB' : 3 ^ (k - a) * r + u0B * 2 ^ q1 + u1B * 2 ^ (q1 + d2) + u2B * 2 ^ (q1 + d3) +
          u3B * 2 ^ (q1 + d4) ≡ u0B + u1B * 2 ^ q1 + u2B * 2 ^ (q1 + d2) + u3B * 2 ^ (q1 + d3) [MOD 2 ^ pB] := by
        rw [show q1 + d2 = q2 by omega, show q1 + d3 = q3 by omega, show q1 + d4 = q4 by omega]
        have hL := ((((Nat.ModEq.refl (n := 2 ^ pB) (3 ^ (k - a) * r)).add (hu0m.mul_right (2 ^ q1))).add
          (hu1m.mul_right (2 ^ q2))).add (hu2m.mul_right (2 ^ q3))).add (hu3m.mul_right (2 ^ q4))
        have hR := ((hu0m.add (hu1m.mul_right (2 ^ q1))).add (hu2m.mul_right (2 ^ q2))).add
          (hu3m.mul_right (2 ^ q3))
        exact hL.trans (heqB.trans hR.symm)
      exact rearrange_five (sub_mod_add_five hu1B_lt.le) (sub_mod_add_five hu2B_lt.le)
        (sub_mod_add_five hu3B_lt.le) heqB'
    exact checkTile4D_sound ha hb hr hxr hx hzT hTpB hTbT hbTpB hwB_eq haTopB hkDiffB haEqB
      rfl hs2B hguard hneedB hu0B_lt hx0B_lt hx1B_lt hu2B_lt hu3B_lt htblB_eq
      (maskU3Tree_spec hrel) (maskU3Tree_getLeaf _ _ _ _ _ hget) hm3_lo hm3_hi hq1 hg1
      (by unfold b2 d2; omega) (by unfold b2 d2; omega)
      (by unfold b3 d3; omega) (by unfold b3 d3; omega)
      (by unfold b4 d4; omega) (by unfold b4 d4; omega)
      (by omega) (by omega) (by omega) (by omega) (by omega)
      (by unfold d4; omega) (.inl ⟨hq4Hi_lt, by unfold d4; omega⟩) hcongB htile

/-- Soundness of `checkM3Batch` covering `smallFive`, Subcase `3g`, and Subcase `3h`. -/
private lemma checkM3Batch_sound {wl : List ℕ} {a b c3 B D L C K fuel p T bT w aTop kDiff aShared
    needA1 gGuard g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 effLog len m3_0
    k r x m3 u3 q1 q2 q3 q4 : ℕ} {tbl : List TileGeom} {tree : U3Tree} {P : ℕ → ℕ → ℕ → Prop}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hp : p = D + L) (hL4 : 4 ≤ L)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p) (hT_D4 : T < 2 ^ (D + 4))
    (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hu1 : u1 < 2 ^ p) (hu2 : u2 < 2 ^ p) (hu3 : u3 < 2 ^ p)
    (hx0_def : x0 = (u0 + 2 ^ p - u1) &&& (2 ^ p - 1))
    (hx1_def : x1 = (u1 + 2 ^ p - u2) &&& (2 ^ p - 1))
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hrel : TreeRel effLog len P tree)
    (hget : tree.getLeaf effLog (m3 - m3_0) = some (m3, u3))
    (hP_match : ∀ m' u', P (m3 - m3_0) m' u' → m' = m3 ∧ u' = u3)
    (hm3_lo : m3_0 ≤ m3) (hm3_hi : m3 < m3_0 + len)
    (hu3_dvd : 2 ^ (s2 + m3) ∣ u3)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hg1 : q1 ≤ g1max) (hg2 : q2 ≤ g2max)
    (hG3 : q3 + (s2 + m3) ≤ logC0_3s2 + 2)
    (hG4 : q4 + D ≤ (B - b) + (485 * (b + c3 + (s2 + m3)) + 305) / 306 + 3)
    (hcase : q4 < L ∨ s2 + m3 + q3 < p)
    (hres : ∀ E, E ≤ D + q4 → E ≤ p →
      3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
        u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ E])
    (hok : checkM3Batch wl a b c3 B D L (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop
      kDiff aShared needA1 gGuard g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 effLog len m3_0 tbl
      (mkSmallBand D T bT gGuard u0 4 (min L 8))
      (mkSmallBand D T bT gGuard u0 8 (min L 12)) tree = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  have hm3_last_ge : m3 ≤ m3_0 + len - 1 := by omega
  have hlog_mono : (B - b) + (485 * (b + c3 + (s2 + m3)) + 305) / 306 ≤
      (B - b) + (485 * (b + c3 + (s2 + (m3_0 + len - 1))) + 305) / 306 := by
    apply Nat.add_le_add_left; apply Nat.div_le_div_right; apply Nat.add_le_add_right
    exact Nat.mul_le_mul_left 485 (by omega)
  have hskip1 : (len == 0 || decide (logC0_3s2 + 2 < s2 + m3_0 + 3)) = false := by simp; omega
  have hskip2 : ¬ (B - b) + (485 * (b + c3 + (s2 + (m3_0 + len - 1))) + 305) / 306 + 3 < D + 4 := by omega
  unfold checkM3Batch at hok
  simp only [hskip1, Bool.false_eq_true, ↓reduceIte, hskip2, Bool.and_eq_true] at hok
  obtain ⟨⟨⟨⟨hsm1, hsm2⟩, hsmTail⟩, h3g⟩, h3h⟩ := hok
  set g3MaxBatch := logC0_3s2 + 2 - (s2 + m3_0)
  set g4MaxBatch := (B - b) + (485 * (b + c3 + (s2 + (m3_0 + len - 1))) + 305) / 306 + 3 - D
  have hg3_le : q3 ≤ g3MaxBatch := by unfold g3MaxBatch; omega
  have hg4_le : q4 ≤ g4MaxBatch := by unfold g4MaxBatch; omega
  by_cases hq4L : q4 < L
  · -- Case 1: `smallFive` (`4 ≤ q4 < L`)
    have hE_le : D + q4 ≤ p := by omega
    have hcong := hres (D + q4) le_rfl hE_le
    by_cases h8 : q4 < min L 8
    · exact checkSmallBandBatch_sound ha hb hr hxr hx hzT hT_D4 hTbT hguard hrel hget hm3_lo hm3_hi
        hq1 hq12 hq23 hq34 (by omega) h8 (by omega) hg1 hg2 hg3_le hg4_le hP_match hcong hsm1
    · by_cases h12 : q4 < min L 12
      · exact checkSmallBandBatch_sound ha hb hr hxr hx hzT hT_D4 hTbT hguard hrel hget hm3_lo hm3_hi
          hq1 hq12 hq23 hq34 (by omega) h12 (by omega) hg1 hg2 hg3_le hg4_le hP_match hcong hsm2
      · have hL12 : ¬ L ≤ 12 := by omega
        simp only [hL12, ↓reduceIte] at hsmTail
        obtain ⟨m3', u3', hp', htail⟩ := allU3Tree_spec hrel hsmTail (m3 - m3_0) (by omega)
        obtain ⟨hm3_eq, hu3_eq⟩ := hP_match m3' u3' hp'
        subst m3'; subst u3'
        have hnot_skip : ¬ logC0_3s2 + 2 < s2 + m3 + 3 := by omega
        simp only [hnot_skip, ↓reduceIte] at htail
        have hTE : T < 2 ^ (D + q4) := hT_D4.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
        exact smallFiveExact_sound ha hb hr hxr hx hzT hTE hq1 hq12 hq23 hq34
          (by omega) hq4L hg1 hg2 (by omega) hg4_le hcong htail
  · -- Case 2: `L ≤ q4` and `s2 + m3 + q3 < p` → Subcase `3g` or `3h`
    have hs3q3 : s2 + m3 + q3 < p := by rcases hcase with h | h; exact absurd h hq4L; exact h
    have hcongP := hres p (by omega) le_rfl
    have hx0_lt : x0 < 2 ^ p := by rw [hx0_def, Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    have hx1_lt : x1 < 2 ^ p := by rw [hx1_def, Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
    set d2 := q2 - q1
    set d3 := q3 - q1
    set d4 := q4 - q1
    have hre : 3 ^ (k - a) * r +
        (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3 + u3 * 2 ^ d4) * 2 ^ q1 ≡
        u0 [MOD 2 ^ p] := by
      rw [show q2 = q1 + d2 by omega, show q3 = q1 + d3 by omega, show q4 = q1 + d4 by omega] at hcongP
      exact rearrange_five (hx0_def ▸ sub_mod_add_five hu1.le) (hx1_def ▸ sub_mod_add_five hu2.le)
        (sub_mod_add_five hu3.le) hcongP
    by_cases hs3q4 : s2 + m3 + q4 < p
    · -- Subcase 3h (3D tile)
      have hp_gt : ¬ p ≤ s2 + m3_0 + 2 := by omega
      set d4hi3h := min (g4MaxBatch - 1) (p - (s2 + m3_0) - 2)
      set d3hi3h := min (g3MaxBatch - 1) (d4hi3h - 1)
      set d2hi3h := min (g2max - 1) (d3hi3h - 1)
      have hd4_gt2 : ¬ d4hi3h ≤ 2 := by unfold d4hi3h; omega
      have hd3_gt1 : ¬ d3hi3h ≤ 1 := by unfold d3hi3h d4hi3h; omega
      have hd2_ne0 : (d2hi3h == 0) = false := by unfold d2hi3h d3hi3h d4hi3h; simp; omega
      simp only [hp_gt, ↓reduceIte] at h3h
      change (if ((if (if d4hi3h ≤ 2 then 0 else d3hi3h) ≤ 1 then 0
          else min (g2max - 1) ((if d4hi3h ≤ 2 then 0 else d3hi3h) - 1)) == 0 ||
          decide ((if d4hi3h ≤ 2 then 0 else d3hi3h) ≤ 1) ||
          decide (d4hi3h ≤ 2)) = true then true else
          (List.range ((d4hi3h + 7) / 8)).all fun b4 =>
            (List.range (min (((if d4hi3h ≤ 2 then 0 else d3hi3h) + 7) / 8) (b4 + 1))).all fun b3 =>
              (List.range (min (((if (if d4hi3h ≤ 2 then 0 else d3hi3h) ≤ 1 then 0
                else min (g2max - 1) ((if d4hi3h ≤ 2 then 0 else d3hi3h) - 1)) + 7) / 8) (b3 + 1))).all
                fun b2 => checkTile4D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop
                  kDiff aShared needA1 gGuard g1max g2max g3MaxBatch g4MaxBatch 0 p s2 u0 x0 x1 u2
                  b2 b3 b4 effLog len m3_0 tbl tree) = true at h3h
      simp only [hd4_gt2, hd3_gt1, ↓reduceIte] at h3h
      change (if (d2hi3h == 0 || decide False || decide False) = true then true else
          (List.range ((d4hi3h + 7) / 8)).all fun b4 =>
            (List.range (min ((d3hi3h + 7) / 8) (b4 + 1))).all fun b3 =>
              (List.range (min ((d2hi3h + 7) / 8) (b3 + 1))).all fun b2 =>
                checkTile4D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop
                  kDiff aShared needA1 gGuard g1max g2max g3MaxBatch g4MaxBatch 0 p s2 u0 x0 x1 u2
                  b2 b3 b4 effLog len m3_0 tbl tree) = true at h3h
      simp only [hd2_ne0, decide_false, Bool.or_false, Bool.false_eq_true, ↓reduceIte,
        List.all_eq_true, List.mem_range] at h3h
      set b4 := (d4 - 1) / 8
      set b3 := (d3 - 1) / 8
      set b2 := (d2 - 1) / 8
      have htile := h3h b4 (by unfold d4hi3h b4 d4; omega) b3 (by unfold d3hi3h d4hi3h b3 b4 d3 d4; omega)
        b2 (by unfold d2hi3h d3hi3h d4hi3h b2 b3 d2 d3; omega)
      exact checkTile4D_sound ha hb hr hxr hx hzT hTp hTbT hbTp hw_eq haTop_gt hkDiff haEq
        hs1 hs2 hguard hneed hu0 hx0_lt hx1_lt hu2 hu3 htbl hrel hget hm3_lo hm3_hi hq1 hg1
        (by unfold b2 d2; omega) (by unfold b2 d2; omega)
        (by unfold b3 d3; omega) (by unfold b3 d3; omega)
        (by unfold b4 d4; omega) (by unfold b4 d4; omega)
        (by omega) (by omega) (by omega) (by omega) (by omega)
        (Nat.zero_le _) (.inr ⟨rfl, by unfold d4; omega⟩) hre htile
    · -- Subcase 3g (2D tile): `u3 * 2^q4 ≡ 0 [MOD 2^p]`
      have hu3_zero : u3 * 2 ^ (q1 + d4) ≡ 0 [MOD 2 ^ p] := zero_term_pow hu3_dvd (by omega)
      have h3g_cong : 3 ^ (k - a) * r +
          (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3) * 2 ^ q1 ≡
          u0 [MOD 2 ^ p] := by
        have hsp : (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3 + u3 * 2 ^ d4) *
            2 ^ q1 = (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3) * 2 ^ q1 +
            u3 * 2 ^ (q1 + d4) := by rw [pow_add]; ring
        rw [hsp, ← add_assoc] at hre
        have h0 := hu3_zero.add_left (3 ^ (k - a) * r +
          (x0 + x1 * 2 ^ d2 + ((u2 + 2 ^ p - u3) &&& (2 ^ p - 1)) * 2 ^ d3) * 2 ^ q1)
        rw [add_zero] at h0
        exact h0.symm.trans hre
      have hp_gt : ¬ p ≤ s2 + m3_0 + 2 := by omega
      set d3hi3g := min (min (g3MaxBatch - 1) (g4MaxBatch - 2)) (p - (s2 + m3_0) - 2)
      set d2hi3g := min (g2max - 1) (d3hi3g - 1)
      have hd3_gt1 : ¬ d3hi3g ≤ 1 := by unfold d3hi3g; omega
      have hd2_ne0 : (d2hi3g == 0) = false := by unfold d2hi3g d3hi3g; simp; omega
      simp only [hp_gt, ↓reduceIte] at h3g
      change (if ((if d3hi3g ≤ 1 then 0 else d2hi3g) == 0 || decide (d3hi3g ≤ 1)) = true then true else
          (List.range ((d3hi3g + 7) / 8)).all fun b3 =>
            (List.range (min (((if d3hi3g ≤ 1 then 0 else d2hi3g) + 7) / 8) (b3 + 1))).all fun b2 =>
              checkTile2D wl a b (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop kDiff aShared
                needA1 gGuard g1max g2max g3MaxBatch s2 u0 x0 x1 u2 b2 b3 effLog len m3_0 tbl tree) =
        true at h3g
      simp only [hd3_gt1, hd2_ne0, ↓reduceIte, decide_false, Bool.or_false, Bool.false_eq_true,
        List.all_eq_true, List.mem_range] at h3g
      set b3 := (d3 - 1) / 8
      set b2 := (d2 - 1) / 8
      have htile := h3g b3 (by unfold d3hi3g b3 d3; omega) b2 (by unfold d2hi3g d3hi3g b2 b3 d2 d3; omega)
      exact checkTile2D_sound ha hb hr hxr hx hzT hTp hTbT hbTp hw_eq haTop_gt hkDiff haEq
        hs1 hs2 hguard hneed hu0 hx0_lt hx1_lt hu2 hu3 htbl hrel hget hm3_lo hm3_hi hq1 hg1
        (by unfold b2 d2; omega) (by unfold b2 d2; omega)
        (by unfold b3 d3; omega) (by unfold b3 d3; omega)
        (by omega) (by omega) (by omega) (by unfold d3; omega) h3g_cong htile

/-- Helper: `take ≤ 2 ^ (if take ≤ 1 then 0 else min batchLog ((take - 1).log2 + 1))` when `take ≤ 2 ^ batchLog`. -/
private lemma take_le_two_pow_effLog {take batchLog : ℕ} (ht : take ≤ 2 ^ batchLog) :
    take ≤ 2 ^ (if take ≤ 1 then 0 else min batchLog ((take - 1).log2 + 1)) := by
  by_cases h1 : take ≤ 1
  · simp [h1]
  · simp only [h1, ↓reduceIte]
    by_cases hm : batchLog ≤ (take - 1).log2 + 1
    · rw [Nat.min_eq_left hm]; exact ht
    · rw [Nat.min_eq_right (by omega)]
      have := lt_two_pow_log2_succ_five (take - 1); omega

/-- Soundness of `loopM3Batches`. -/
private lemma loopM3Batches_sound {wl : List ℕ} {a b c3 B D L C K fuel p T bT w aTop kDiff aShared
    needA1 gGuard g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 batchLog
    k r x m3 q1 q2 q3 q4 : ℕ} {tbl : List TileGeom}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hp : p = D + L) (hL4 : 4 ≤ L)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p) (hT_D4 : T < 2 ^ (D + 4))
    (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hu1 : u1 < 2 ^ p) (hu2 : u2 < 2 ^ p)
    (hx0_def : x0 = (u0 + 2 ^ p - u1) &&& (2 ^ p - 1))
    (hx1_def : x1 = (u1 + 2 ^ p - u2) &&& (2 ^ p - 1))
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hg1 : q1 ≤ g1max) (hg2 : q2 ≤ g2max)
    (hG3 : q3 + (s2 + m3) ≤ logC0_3s2 + 2)
    (hG4 : q4 + D ≤ (B - b) + (485 * (b + c3 + (s2 + m3)) + 305) / 306 + 3)
    (hcase : q4 < L ∨ s2 + m3 + q3 < p)
    (hres : ∀ E u3, E ≤ D + q4 → E ≤ p → 3 ^ (a + (s2 + m3)) * u3 ≡ 2 ^ (s2 + m3) [MOD 2 ^ E] →
      3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
        u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ E]) :
    ∀ nb rem m3_0 u3_0,
      rem ≤ nb * (2 ^ batchLog) → m3_0 ≤ m3 → m3 < m3_0 + rem → s2 + m3_0 + rem ≤ p + 1 →
      u3_0 < 2 ^ p → 2 ^ (s2 + m3_0) ∣ u3_0 →
      3 ^ (a + (s2 + m3_0)) * u3_0 ≡ 2 ^ (s2 + m3_0) [MOD 2 ^ p] →
      loopM3Batches wl a b c3 B D L (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) T bT w aTop kDiff
        aShared needA1 gGuard g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 batchLog (p % 2 == 0) tbl
        (mkSmallBand D T bT gGuard u0 4 (min L 8))
        (mkSmallBand D T bT gGuard u0 8 (min L 12)) nb rem m3_0 u3_0 = true →
      RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  intro nb
  induction nb with
  | zero => intro rem m3_0 _ hrem hlo hhi; simp at hrem; omega
  | succ nb ih =>
    intro rem m3_0 u3_0 hrem hlo hhi hlim hu3_lt hu3_dvd hu3_mod hloop
    have hskip : (rem == 0 || decide (logC0_3s2 + 2 < s2 + m3_0 + 3)) = false := by simp; omega
    unfold loopM3Batches at hloop
    simp only [hskip, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hloop
    set bSize := 1 <<< batchLog
    have hbSize : bSize = 2 ^ batchLog := by unfold bSize; rw [Nat.shiftLeft_eq, one_mul]
    set take := min bSize rem
    set effLog := if take ≤ 1 then 0 else min batchLog ((take - 1).log2 + 1)
    have htake_le : take ≤ 2 ^ effLog := take_le_two_pow_effLog (hbSize ▸ Nat.min_le_left _ _)
    have hmk := mkU3Tree_spec (p := p) (a := a) (s2 := s2) effLog take m3_0 u3_0 htake_le
      (by unfold take; omega) (fun _ => ⟨hu3_lt, hu3_dvd, hu3_mod⟩)
    dsimp only at hmk
    set res := mkU3Tree p (2 ^ p - 1) (p % 2 == 0) effLog take m3_0 u3_0
    by_cases hin : m3 < m3_0 + take
    · obtain ⟨m3', u3, hget, hm3_eq, hu3'_lt, hu3'_dvd, hu3'_mod⟩ :=
        hmk.1.getLeaf_exists (m3 - m3_0) (by omega)
      have hm3_sub : m3_0 + (m3 - m3_0) = m3 := by omega
      have hm3_eq' : m3' = m3 := by omega
      rw [hm3_eq'] at hget hu3'_dvd hu3'_mod
      have hP_match : ∀ m'' u'',
          (m'' = m3_0 + (m3 - m3_0) ∧ u'' < 2 ^ p ∧ 2 ^ (s2 + m'') ∣ u'' ∧
           3 ^ (a + (s2 + m'')) * u'' ≡ 2 ^ (s2 + m'') [MOD 2 ^ p]) → m'' = m3 ∧ u'' = u3 := by
        intro m'' u'' ⟨hm'', hu''_lt, _, hu''_mod⟩
        have hmeq : m'' = m3 := by omega
        rw [hmeq] at hu''_mod
        refine ⟨hmeq, ?_⟩
        have hcop : Nat.Coprime (2 ^ p) (3 ^ (a + (s2 + m3))) := Nat.Coprime.pow _ _ (by decide)
        have hmod := Nat.ModEq.cancel_left_of_coprime hcop (hu''_mod.trans hu3'_mod.symm)
        change u'' % 2 ^ p = u3 % 2 ^ p at hmod
        rwa [Nat.mod_eq_of_lt hu''_lt, Nat.mod_eq_of_lt hu3'_lt] at hmod
      exact checkM3Batch_sound ha hb hr hxr hx hp hL4 hzT hTp hT_D4 hTbT hbTp hw_eq haTop_gt
        hkDiff haEq hs1 hs2 hguard hneed hu0 hu1 hu2 hu3'_lt hx0_def hx1_def htbl hmk.1 hget
        hP_match hlo hin hu3'_dvd hq1 hq12 hq23 hq34 hg1 hg2 hG3 hG4 hcase
        (fun E hE hEp => hres E u3 hE hEp (hu3'_mod.of_dvd (pow_dvd_pow 2 hEp))) hloop.1
    · have htake_pos : 0 < take := by unfold take; rw [hbSize]; have := Nat.two_pow_pos batchLog; omega
      have htake_eq : take = 2 ^ batchLog := by unfold take; rw [hbSize]; omega
      have hnext := hmk.2 htake_pos (by omega)
      exact ih (rem - take) (m3_0 + take) res.2 (by rw [Nat.succ_mul] at hrem; omega)
        (by omega) (by omega) (by omega) hnext.1 hnext.2.1 hnext.2.2 hloop.2

/-- Helper: construct `u` at `s` (`s0 ≤ s ≤ p`) by iterating `Top2p.stepC_sound`. -/
private lemma exists_stepC_u {p a s0 u0 : ℕ} (hu0_lt : u0 < 2 ^ p) (hu0_dvd : 2 ^ s0 ∣ u0)
    (hu0_mod : 3 ^ (a + s0) * u0 ≡ 2 ^ s0 [MOD 2 ^ p]) :
    ∀ s, s0 ≤ s → s ≤ p → ∃ u < 2 ^ p, 2 ^ s ∣ u ∧ 3 ^ (a + s) * u ≡ 2 ^ s [MOD 2 ^ p] := by
  intro s hs0 hsp
  have hiter : ∀ t, s0 + t ≤ p → ∃ u < 2 ^ p, 2 ^ (s0 + t) ∣ u ∧
      3 ^ (a + (s0 + t)) * u ≡ 2 ^ (s0 + t) [MOD 2 ^ p] := by
    intro t
    induction t with
    | zero => intro _; exact ⟨u0, hu0_lt, hu0_dvd, hu0_mod⟩
    | succ t iht =>
      intro hlt
      obtain ⟨u, _, hd, hm⟩ := iht (by omega)
      have hsc := Top2p.stepC_sound (a := a) (m := s0 + t) (by omega) hd hm
      exact ⟨_, hsc.1, by rw [show s0 + (t + 1) = s0 + t + 1 by omega]; exact hsc.2.1,
        by rw [show s0 + (t + 1) = s0 + t + 1 by omega]; exact hsc.2.2⟩
  obtain ⟨u, h1, h2, h3⟩ := hiter (s - s0) (by omega)
  rw [Nat.add_sub_cancel' hs0] at h2 h3
  exact ⟨u, h1, h2, h3⟩

/-- Soundness of `loopM2Five`. -/
private lemma loopM2Five_sound {wl : List ℕ} {a b c3 B D L C K fuel p T bT w aTop kDiff aShared
    needA1 gGuard u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog
    k r x m2 m3 q1 q2 q3 q4 : ℕ} {tbl : List TileGeom}
    (ha : a ≤ k) (hb : k ≤ b) (hr : r % 2 = 1) (hxr : x + 1 = 2 ^ k * r) (hx : x < C * 2 ^ B)
    (hp : p = D + L) (hL4 : 4 ≤ L)
    (hzT : 3 ^ (k - a) * r ≤ T) (hTp : T < 2 ^ p) (hT_D4 : T < 2 ^ (D + 4))
    (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hu1 : u1 < 2 ^ p) (hx0_def : x0 = (u0 + 2 ^ p - u1) &&& (2 ^ p - 1))
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hm3_pos : 1 ≤ m3) (hs3_le : m1 + m2 + m3 ≤ maxS3) (hmaxS3p : maxS3 ≤ p)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hg1 : q1 ≤ g1max)
    (hG2 : q2 + (m1 + m2) ≤ logC0_3m1 + 1)
    (hG3 : q3 + (m1 + m2 + m3) ≤ (B - b) + (485 * (b + c3 + (m1 + m2)) + 305) / 306 + 2)
    (hG4 : q4 + D ≤ (B - b) + (485 * (b + c3 + (m1 + m2 + m3)) + 305) / 306 + 3)
    (hcase : q4 < L ∨ m1 + m2 + q2 < p)
    (hres : ∀ E u2 u3, E ≤ D + q4 → E ≤ p →
      3 ^ (a + (m1 + m2)) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E] →
      3 ^ (a + (m1 + m2 + m3)) * u3 ≡ 2 ^ (m1 + m2 + m3) [MOD 2 ^ E] →
      3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 + u3 * 2 ^ q4 ≡
        u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 + u3 * 2 ^ q3 [MOD 2 ^ E]) :
    ∀ rem m2c u2,
      m2c ≤ m2 → m2 < m2c + rem → m1 + m2c + rem ≤ maxS3 + 1 →
      u2 < 2 ^ p → 2 ^ (m1 + m2c) ∣ u2 →
      3 ^ (a + (m1 + m2c)) * u2 ≡ 2 ^ (m1 + m2c) [MOD 2 ^ p] →
      let s2d := 2 * p + 2
      loopM2Five wl a b c3 B D L (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) s2d
        (fastStripes s2d p) (fastStripes (s2d + 1) p) T bT w aTop kDiff aShared needA1 gGuard
        u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog (p % 2 == 0) tbl
        (mkSmallBand D T bT gGuard u0 4 (min L 8))
        (mkSmallBand D T bT gGuard u0 8 (min L 12)) rem m2c u2 = true →
      RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  intro rem
  induction rem with
  | zero => intro m2c _ hlo hhi; omega
  | succ rem ih =>
    intro m2c u2 hlo hhi hlim hu2 hu2_dvd hu2_mod
    dsimp only
    intro hloop
    have hskip : ¬ logC0_3m1 + 1 < m1 + m2c + 2 := by omega
    unfold loopM2Five at hloop
    simp only [hskip, ↓reduceIte, Bool.and_eq_true, Bool.or_eq_true] at hloop
    obtain ⟨⟨⟨heOk, hfOk⟩, hm3Ok⟩, hnext⟩ := hloop
    by_cases heq : m2 = m2c
    · subst heq
      set s2 := m1 + m2
      set g2max := logC0_3m1 + 1 - s2
      set x1 := (u1 + 2 ^ p - u2) &&& (2 ^ p - 1)
      have hx0_lt : x0 < 2 ^ p := by rw [hx0_def, Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      have hx1_lt : x1 < 2 ^ p := by unfold x1; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      by_cases hsub : q4 < L ∨ s2 + m3 + q3 < p
      · have hs2_lt : s2 < p := by omega
        have hsc := Top2p.stepC_sound (a := a) (m := s2) hs2_lt hu2_dvd hu2_mod
        set m3cnt := maxS3 - s2
        set bSize := 1 <<< batchLog
        have hbSize : bSize = 2 ^ batchLog := by unfold bSize; rw [Nat.shiftLeft_eq, one_mul]
        have hnb : m3cnt ≤ ((m3cnt + bSize - 1) / bSize) * (2 ^ batchLog) := by
          rw [← hbSize]
          have hbpos : 0 < bSize := hbSize ▸ Nat.two_pow_pos batchLog
          have hdm := Nat.div_add_mod (m3cnt + bSize - 1) bSize
          have hmlt := Nat.mod_lt (m3cnt + bSize - 1) hbpos
          rw [mul_comm] at hdm; omega
        exact loopM3Batches_sound ha hb hr hxr hx hp hL4 hzT hTp hT_D4 hTbT hbTp hw_eq haTop_gt
          hkDiff haEq hs1 hs2 hguard hneed hu0 hu1 hu2 hx0_def rfl htbl hq1 hq12 hq23 hq34 hg1
          (by unfold g2max; omega) hG3 hG4 hsub
          (fun E u3 hE hEp hu3m => hres E u2 u3 hE hEp (hu2_mod.of_dvd (pow_dvd_pow 2 hEp)) hu3m)
          ((m3cnt + bSize - 1) / bSize) m3cnt 1 (stepC p (2 ^ p - 1) (p % 2 == 0) u2)
          hnb hm3_pos (by unfold m3cnt; omega) (by unfold m3cnt; omega)
          hsc.1 hsc.2.1 hsc.2.2 hm3Ok
      · -- `L ≤ q4` AND `p ≤ s2 + m3 + q3`, so `u3 * 2^q3 ≡ 0` and `u3 * 2^q4 ≡ 0 [MOD 2^p]`!
        have hq4L : L ≤ q4 := by omega
        have hs3q3 : p ≤ s2 + m3 + q3 := by omega
        have hs2q2 : s2 + q2 < p := by rcases hcase with h | h; exact absurd h (by omega); exact h
        obtain ⟨u3, hu3_lt, hu3_dvd, hu3_mod⟩ := exists_stepC_u hu2 hu2_dvd hu2_mod (s2 + m3)
          (by omega) (by omega)
        have hcongP := hres p u2 u3 (by omega) le_rfl hu2_mod hu3_mod
        have hu3q3 : u3 * 2 ^ q3 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu3_dvd hs3q3
        have hu3q4 : u3 * 2 ^ q4 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu3_dvd (by omega)
        have hno3 : 3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
            u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ p] := by
          have hL := hu3q4.add_left (3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3)
          have hR := hu3q3.add_left (u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2)
          rw [add_zero] at hL hR
          exact hL.symm.trans (hcongP.trans hR)
        set d2 := q2 - q1
        set d3 := q3 - q1
        have h3f_cong : 3 ^ (k - a) * r + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
          have hre := rearrange_five (u3 := 0) (x2 := u2) (d2 := d2) (d3 := d3) (d4 := d3 + 1)
            (hx0_def ▸ sub_mod_add_five hu1.le) (sub_mod_add_five hu2.le)
            (by simpa using Nat.ModEq.refl u2)
            (by rw [show q1 + d2 = q2 by omega, show q1 + d3 = q3 by omega]
                simpa using hno3)
          simpa only [zero_mul, add_zero] using hre
        have hneed_simple : needA1 = 0 → T ≤ u0 % 2 ^ (p - w) := by
          intro h0
          have hn := hneed h0
          rw [show p - w = bT by omega]
          split at hn <;> omega
        have hpw : p - w = bT := by omega
        have hz0 : 0 < 3 ^ (k - a) * r := Nat.mul_pos (by positivity) (by omega)
        by_cases hs2q3 : s2 + q3 < p
        · -- Subcase 3f
          rcases hfOk with hfast | hexact
          · have hgt : p > s2 + 2 := by omega
            have hd3_gt1 : p - s2 - 2 > 1 := by omega
            simp only [hgt, ↓reduceIte, hd3_gt1] at hfast
            exact False.elim (check2fRect_sound_five hu0 hx0_lt hx1_lt hu2 (by omega) haTop_gt hkDiff
              (hpw ▸ hTbT) (hpw ▸ haEq) hs1 hs2 hneed_simple hz0 hzT hq1 (by omega) (by omega)
              (by unfold g2max d2; omega) (by unfold d3; omega) (by unfold d3; omega)
              (by omega) (by omega) h3f_cong hfast)
          · exact exact3f_sound ha hb hr hxr hx hzT hTp hq1 hg1 (by omega) (by omega)
              (by unfold g2max d2; omega) (by unfold d3; omega) (hx0_def ▸ h3f_cong) hexact
        · -- Subcase 3e: `u2 * 2^q3 ≡ 0 [MOD 2^p]`
          have hu2q3 : u2 * 2 ^ (q1 + d3) ≡ 0 [MOD 2 ^ p] := zero_term_pow hu2_dvd (by omega)
          have h3e_cong : 3 ^ (k - a) * r + (x0 + x1 * 2 ^ d2) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
            have hsp : (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 =
                (x0 + x1 * 2 ^ d2) * 2 ^ q1 + u2 * 2 ^ (q1 + d3) := by rw [pow_add]; ring
            rw [hsp, ← add_assoc] at h3f_cong
            have h0 := hu2q3.add_left (3 ^ (k - a) * r + (x0 + x1 * 2 ^ d2) * 2 ^ q1)
            rw [add_zero] at h0
            exact h0.symm.trans h3f_cong
          rcases heOk with hfast | hexact
          · have hgt : p > s2 + 2 := by omega
            simp only [hgt, ↓reduceIte] at hfast
            exact False.elim (check2eRect_sound_five hu0 hx0_lt hx1_lt (by omega) haTop_gt hkDiff
              (hpw ▸ hTbT) (hpw ▸ haEq) hs1 hs2 hneed_simple hz0 hzT hq1 (by omega)
              (by unfold g2max d2; omega) (by unfold d2; omega) (by omega) h3e_cong hfast)
          · exact exact3e_sound ha hb hr hxr hx hzT hTp hq1 hg1 (by omega)
              (by unfold g2max d2; omega) (by unfold d2; omega) (hx0_def ▸ h3e_cong) hexact
    · have hsc := Top2p.stepC_sound (a := a) (m := m1 + m2c) (by omega) hu2_dvd hu2_mod
      exact ih (m2c + 1) (stepC p (2 ^ p - 1) (p % 2 == 0) u2) (by omega) (by omega) (by omega)
        hsc.1 (by rw [show m1 + (m2c + 1) = m1 + m2c + 1 by omega]; exact hsc.2.1)
        (by rw [show m1 + (m2c + 1) = m1 + m2c + 1 by omega]; exact hsc.2.2) hnext

/-- Shared soundness of Subcases `3a`, `3b`, `3c`, `3d` (`L ≤ q4 ∧ p ≤ m1 + m2 + q2`). -/
private lemma subcases_3abcd_sound {wl : List ℕ} {a b B D L C K fuel p T bT w aTop kDiff aShared
    needA1 gGuard u0 u1 maxS3 logC0 x r q1 q2 q3 q4 : ℕ}
    (hx : x < C * 2 ^ B)
    (ha : a ≤ klen x 0) (hb : klen x 0 ≤ b)
    (hr_odd : r % 2 = 1) (hxr : x + 1 = 2 ^ klen x 0 * r)
    (hz0 : 0 < 3 ^ (klen x 0 - a) * r) (hzT : 3 ^ (klen x 0 - a) * r ≤ T)
    (hTp : T < 2 ^ p) (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hu0_mod : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p])
    (h3a : rejectOrRecover wl a b (C <<< B) K fuel T u0 = true)
    (h3b : ∀ idx < p - 1,
      let val := (u0 + 2 ^ p - ((u0 <<< (idx + 1)) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
      rejectOrRecover wl a b (C <<< B) K fuel T val = true)
    (hu1 : u1 < 2 ^ p) (hu1_dvd : 2 ^ klen x 1 ∣ u1)
    (hu1_mod : 3 ^ (a + klen x 1) * u1 ≡ 2 ^ klen x 1 [MOD 2 ^ p])
    (hm2_pos : 1 ≤ klen x 2) (hm3_pos : 1 ≤ klen x 3)
    (hmaxS3 : klen x 1 + klen x 2 + klen x 3 ≤ maxS3) (hmaxS3p : maxS3 ≤ p)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq34 : q3 < q4)
    (hG1 : q1 + klen x 1 ≤ logC0) (hq4L : L ≤ q4) (hs2q2 : p ≤ klen x 1 + klen x 2 + q2)
    (hres0 : ∀ E u0' u1' u2' u3', E ≤ D + q4 →
      3 ^ a * u0' ≡ 1 [MOD 2 ^ E] →
      3 ^ (a + klen x 1) * u1' ≡ 2 ^ klen x 1 [MOD 2 ^ E] →
      3 ^ (a + klen x 1 + klen x 2) * u2' ≡ 2 ^ (klen x 1 + klen x 2) [MOD 2 ^ E] →
      3 ^ (a + klen x 1 + klen x 2 + klen x 3) * u3' ≡
        2 ^ (klen x 1 + klen x 2 + klen x 3) [MOD 2 ^ E] →
      3 ^ (klen x 0 - a) * r + u0' * 2 ^ q1 + u1' * 2 ^ q2 + u2' * 2 ^ q3 + u3' * 2 ^ q4 ≡
        u0' + u1' * 2 ^ q1 + u2' * 2 ^ q2 + u3' * 2 ^ q3 [MOD 2 ^ E])
    (hp : p = D + L)
    (hok3c :
      let m1 := klen x 1
      let x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
      let l1hi := min (p - m1 - 1) (logC0 - m1)
      (if l1hi == 0 then true
       else
         let v := (((2 ^ l1hi) - 1) <<< (p - l1hi)) <<< w
         checkBoth (x0 <<< w) v w aTop kDiff aShared needA1 ||
         (List.range l1hi).all fun idx =>
           let val := (u0 + 2 ^ p - ((x0 <<< (idx + 1)) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
           rejectOrRecover wl a b (C <<< B) K fuel T val) = true)
    (hok3d :
      let m1 := klen x 1
      let x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
      let s2d := 2 * p + 2
      (if p ≤ m1 + 2 then true
       else
         let n3d := p - m1 - 2
         let rowS := fastStripes s2d p &&& ((2 ^ (n3d * s2d)) - 1)
         let rowS1 := fastStripes (s2d + 1) p &&& ((2 ^ (n3d * (s2d + 1))) - 1)
         let rowMask := rowS * (2 ^ p - 1)
         let z := ((rowS * x0 + rowS1 * (u1 <<< 1)) &&& rowMask) <<< w
         let v := ((rowS1 * (((2 ^ n3d) - 1) <<< (p - n3d))) &&& rowMask) <<< w
         checkBoth z v w aTop kDiff aShared needA1 ||
         (List.range n3d).all fun i2 =>
           let d2 := i2 + 1
           let X := (x0 + ((u1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
           let lh := min (p - m1 - d2 - 1) (logC0 - m1)
           (List.range lh).all fun i1 =>
             let val := (u0 + 2 ^ p - ((X <<< (i1 + 1)) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
             rejectOrRecover wl a b (C <<< B) K fuel T val) = true) :
    RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  set k := klen x 0
  set m1 := klen x 1
  set m2 := klen x 2
  set m3 := klen x 3
  set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
  have hx0_lt : x0 < 2 ^ p := by unfold x0; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
  obtain ⟨u2, hu2_lt, hu2_dvd, hu2_mod⟩ := exists_stepC_u hu1 hu1_dvd hu1_mod (m1 + m2)
    (by omega) (by omega)
  obtain ⟨u3, hu3_lt, hu3_dvd, hu3_mod⟩ := exists_stepC_u hu2_lt hu2_dvd hu2_mod (m1 + m2 + m3)
    (by omega) (by omega)
  have hcongP := hres0 p u0 u1 u2 u3 (by omega) hu0_mod hu1_mod
    (by rwa [← add_assoc] at hu2_mod)
    (by rwa [← add_assoc, ← add_assoc] at hu3_mod)
  have hu2q2 : u2 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu2_dvd hs2q2
  have hu2q3 : u2 * 2 ^ q3 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu2_dvd (by omega)
  have hu3q3 : u3 * 2 ^ q3 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu3_dvd (by omega)
  have hu3q4 : u3 * 2 ^ q4 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu3_dvd (by omega)
  have hno23 : 3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
    have hL := ((hu2q3.add_left (3 ^ (k - a) * r + u0 * 2 ^ q1 + u1 * 2 ^ q2)).add hu3q4)
    have hR := ((hu2q2.add_left (u0 + u1 * 2 ^ q1)).add hu3q3)
    rw [add_zero, add_zero] at hL hR
    exact hL.symm.trans (hcongP.trans hR)
  have hneed_simple : needA1 = 0 → T ≤ u0 % 2 ^ (p - w) := by
    intro h0; have hn := hneed h0; rw [show p - w = bT by omega]; split at hn <;> omega
  have hpw : p - w = bT := by omega
  by_cases h3a_c : p ≤ q1
  · -- Subcase 3a: `z ≡ u0 [MOD 2^p]`
    have hq1u0 : u0 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] :=
      Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 h3a_c) u0)
    have hq1u1 : u1 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] :=
      Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 h3a_c) u1)
    have hq2u1 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] :=
      Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 (by omega)) u1)
    have hzu0 : 3 ^ (k - a) * r ≡ u0 [MOD 2 ^ p] := by
      have hL := (hq1u0.add_left (3 ^ (k - a) * r)).add hq2u1
      have hR := hq1u1.add_left u0
      rw [add_zero, add_zero] at hL; rw [add_zero] at hR
      exact hL.symm.trans (hno23.trans hR)
    have hu0_eq : u0 = 3 ^ (k - a) * r := by
      change (3 ^ (k - a) * r) % 2 ^ p = u0 % 2 ^ p at hzu0
      rw [Nat.mod_eq_of_lt (hzT.trans_lt hTp), Nat.mod_eq_of_lt hu0] at hzu0
      exact hzu0.symm
    exact rejectOrRecover_sound h3a ha hb hr_odd hxr hx hu0_eq hzT
  · by_cases h3b_c : p ≤ m1 + q1
    · -- Subcase 3b: `z + u0 * 2^q1 ≡ u0 [MOD 2^p]`
      have hu1q1 : u1 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu1_dvd h3b_c
      have hu1q2 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu1_dvd (by omega)
      have hred : 3 ^ (k - a) * r + u0 * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
        have hL := hu1q2.add_left (3 ^ (k - a) * r + u0 * 2 ^ q1)
        have hR := hu1q1.add_left u0
        rw [add_zero] at hL hR
        exact hL.symm.trans (hno23.trans hR)
      have hok := h3b (q1 - 1) (by omega)
      rw [Nat.sub_add_cancel hq1] at hok
      have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := u0) (l1 := q1) (dvd_refl _) le_rfl
      have hveq := val_eq_z hzT hTp hv.1 hv.2 hred
      exact rejectOrRecover_sound hok ha hb hr_odd hxr hx hveq hzT
    · have hx0_mod : x0 + u1 ≡ u0 [MOD 2 ^ p] := sub_mod_add_five hu1.le
      by_cases h3c_c : p ≤ m1 + q2
      · -- Subcase 3c: `z + x0 * 2^q1 ≡ u0 [MOD 2^p]`
        have hu1q2 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term_pow hu1_dvd h3c_c
        have h3c : 3 ^ (k - a) * r + x0 * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
          have h1 : 3 ^ (k - a) * r + u0 * 2 ^ q1 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
            have hL := hu1q2.add_left (3 ^ (k - a) * r + u0 * 2 ^ q1)
            rw [add_zero] at hL; exact hL.symm.trans hno23
          have h2 : (3 ^ (k - a) * r + x0 * 2 ^ q1) + u1 * 2 ^ q1 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
            rw [add_assoc, ← add_mul]
            exact ((hx0_mod.mul_right (2 ^ q1)).add_left _).trans h1
          exact Nat.ModEq.add_right_cancel' (u1 * 2 ^ q1) h2
        dsimp only at hok3c
        set l1hi := min (p - m1 - 1) (logC0 - m1)
        have hl1hi_ne : (l1hi == 0) = false := by simp [l1hi]; omega
        simp only [hl1hi_ne, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true] at hok3c
        rcases hok3c with hcb | hex
        · have hval : ((((2 ^ l1hi) - 1) <<< (p - l1hi)) <<< w).testBit ((p - q1) + w) = true := by
            rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
                Nat.testBit_shiftLeft, decide_eq_true (by omega : p - l1hi ≤ p - q1), Bool.true_and,
                Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
          have hbits : ∀ i < w, (x0 <<< w).testBit ((p - q1) + i) =
              (((x0 <<< q1) % 2 ^ p) >>> (p - w)).testBit i :=
            fun i hi => readBit_0d_five (by omega) (by omega) hi
          exact False.elim (checkBoth_reject_five hu0 haTop_gt hkDiff (hpw ▸ hTbT)
            (hpw ▸ haEq) hs1 hs2 hneed_simple hz0 hzT hcb hval hbits h3c)
        · simp only [List.all_eq_true, List.mem_range] at hex
          have hcheck := hex (q1 - 1) (by omega)
          rw [Nat.sub_add_cancel hq1] at hcheck
          have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := x0) (l1 := q1) (dvd_refl _) le_rfl
          have hveq := val_eq_z hzT hTp hv.1 hv.2 h3c
          exact rejectOrRecover_sound hcheck ha hb hr_odd hxr hx hveq hzT
      · -- Subcase 3d: `z + (x0 + u1 * 2^d2) * 2^q1 ≡ u0 [MOD 2^p]`
        set d2 := q2 - q1
        have h3d : 3 ^ (k - a) * r + (x0 + u1 * 2 ^ d2) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
          have h1 : (3 ^ (k - a) * r + (x0 + u1 * 2 ^ d2) * 2 ^ q1) + u1 * 2 ^ q1 =
              3 ^ (k - a) * r + (x0 + u1) * 2 ^ q1 + u1 * 2 ^ q2 := by
            rw [show q2 = q1 + d2 by omega, pow_add]; ring
          have h2 : (3 ^ (k - a) * r + (x0 + u1 * 2 ^ d2) * 2 ^ q1) + u1 * 2 ^ q1 ≡
              u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
            rw [h1]
            exact (((hx0_mod.mul_right (2 ^ q1)).add_left _).add_right _).trans hno23
          exact Nat.ModEq.add_right_cancel' (u1 * 2 ^ q1) h2
        dsimp only at hok3d
        have hp_gt : ¬ p ≤ m1 + 2 := by omega
        simp only [hp_gt, ↓reduceIte, Bool.or_eq_true, fastStripes_eq] at hok3d
        set n3d := p - m1 - 2
        set s := 2 * p + 2
        rcases hok3d with hcb | hex
        · have hsh2 : ∀ e, 2 ^ e = 1 <<< e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
          rw [hsh2 (n3d * s), hsh2 (n3d * (s + 1)),
              stripes_mod s p n3d (by omega) (by omega),
              stripes_mod (s + 1) p n3d (by omega) (by omega)] at hcb
          set j2 := d2 - 1
          have hj2 : j2 < n3d := by omega
          have hbound : ∀ a0 < n3d, x0 + 2 * u1 * 2 ^ a0 < 2 ^ s := by
            intro a0 ha0
            have h1 : 2 * u1 * 2 ^ a0 ≤ 2 ^ p * 2 ^ p := by
              have ha' : 2 * 2 ^ a0 ≤ 2 ^ p := by
                rw [← pow_succ']; exact Nat.pow_le_pow_right (by decide) (by omega)
              calc 2 * u1 * 2 ^ a0 = u1 * (2 * 2 ^ a0) := by ring
                _ ≤ 2 ^ p * 2 ^ p := Nat.mul_le_mul hu1.le ha'
            have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
            have hpos : 0 < 2 ^ p := Nat.two_pow_pos _
            have hpos2 : 2 ^ p ≤ 2 ^ p * 2 ^ p := Nat.le_mul_of_pos_right _ hpos
            nlinarith
          set vUnit := ((2 ^ n3d) - 1) <<< (p - n3d)
          have hval : (((stripes (s + 1) n3d * vUnit) &&& (stripes s n3d * (2 ^ p - 1))) <<< w).testBit
              (s * j2 + (p - q1) + w) = true := by
            rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
                Nat.testBit_and]
            have hmask : (stripes s n3d * (2 ^ p - 1)).testBit (s * j2 + (p - q1)) = true := by
              have hlt : 2 ^ p - 1 < 2 ^ s := by
                have := Nat.pow_le_pow_right (by decide : 0 < 2) (show p ≤ s by omega)
                have := Nat.two_pow_pos p; omega
              rw [stripes_mul_testBit hj2 (by omega) hlt, Nat.testBit_two_pow_sub_one,
                  decide_eq_true (by omega)]
            rw [hmask, Bool.and_true]
            have hvu_lt : vUnit < 2 ^ p := by
              unfold vUnit; rw [Nat.shiftLeft_eq]
              have := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos n3d) Nat.zero_lt_one)
                (Nat.two_pow_pos (p - n3d))
              rwa [← pow_add, show n3d + (p - n3d) = p by omega] at this
            have hvb : ∀ a0 < n3d, 0 + vUnit * 2 ^ a0 < 2 ^ s := fun a0 ha0 => by
              simp only [zero_add]
              have ha' : 2 ^ a0 < 2 ^ p := Nat.pow_lt_pow_right (by decide) (by omega)
              have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
              have : vUnit * 2 ^ a0 < 2 ^ p * 2 ^ p := Nat.mul_lt_mul'' hvu_lt ha'
              nlinarith
            have hex2 := PackedTriple.extract (w := s) (p := n3d) (x := 0) (v := vUnit)
              hj2 (by omega : p - q1 < s) hvb
            simp only [lanes, mul_zero, zero_add] at hex2
            rw [hex2, ← Nat.shiftLeft_eq]
            unfold vUnit
            rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : j2 ≤ p - q1), Bool.true_and,
                Nat.testBit_shiftLeft, decide_eq_true (by omega : p - n3d ≤ p - q1 - j2), Bool.true_and,
                Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
          have h2j : 2 * u1 * 2 ^ j2 = u1 * 2 ^ d2 := by
            rw [mul_comm 2 u1, mul_assoc, ← pow_succ', show j2 + 1 = d2 by omega]
          have hbits : ∀ i < w,
              (((stripes s n3d * x0 + stripes (s + 1) n3d * (u1 <<< 1)) &&&
                (stripes s n3d * (2 ^ p - 1))) <<< w).testBit (s * j2 + (p - q1) + i) =
              ((((x0 + u1 * 2 ^ d2) <<< q1) % 2 ^ p) >>> (p - w)).testBit i := by
            intro i hi; rw [← h2j]
            exact readBit_1d_five hj2 hq1 (by omega) (by omega) hi hbound
          exact False.elim (checkBoth_reject_five hu0 haTop_gt hkDiff (hpw ▸ hTbT)
            (hpw ▸ haEq) hs1 hs2 hneed_simple hz0 hzT hcb hval hbits h3d)
        · simp only [List.all_eq_true, List.mem_range] at hex
          have hcheck := hex (d2 - 1) (by omega) (q1 - 1) (by omega)
          rw [show d2 - 1 + 1 = d2 by omega, Nat.sub_add_cancel hq1] at hcheck
          set X := (x0 + ((u1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
          have hX_mod : X ≡ x0 + u1 * 2 ^ d2 [MOD 2 ^ p] := by
            unfold X; simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
            exact (Nat.mod_modEq _ _).trans ((Nat.mod_modEq _ _).add_left x0)
          have hv := exact_val_mod_five (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
          have h3d' : 3 ^ (k - a) * r + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
            ((hX_mod.mul_right (2 ^ q1)).add_left _).trans h3d
          have hveq := val_eq_z hzT hTp hv.1 hv.2 h3d'
          exact rejectOrRecover_sound hcheck ha hb hr_odd hxr hx hveq hzT

/-- Soundness of outer `loopM1Five`. -/
private lemma loopM1Five_sound {wl : List ℕ} {a b c3 B D L C K fuel p T bT w aTop kDiff aShared
    needA1 gGuard u0 maxS2 maxS3 logC0 batchLog x : ℕ} {tbl : List TileGeom}
    (hx_odd : x % 2 = 1) (hC : C ≤ 3 ^ c3) (hx : x < C * 2 ^ B)
    (ha : a ≤ klen x 0) (hb : klen x 0 ≤ b) (hB : b ≤ B)
    (hh : D + b ≤ klen x 0 + klen x 1 + klen x 2 + klen x 3 + klen x 4)
    (hp : p = D + L) (hL4 : 4 ≤ L)
    (hT_eq : T = C * 3 ^ (b - a) * 2 ^ (B - b))
    (hTp : T < 2 ^ p) (hT_D4 : T < 2 ^ (D + 4))
    (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (haTop_gt : 1 < aTop) (hkDiff : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hguard : 5 * 2 ^ bT ≤ (2 ^ bT - T) * 2 ^ gGuard)
    (hneed : needA1 = 0 →
      (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT))
    (hu0 : u0 < 2 ^ p) (hu0_mod : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p])
    (h3a : rejectOrRecover wl a b (C <<< B) K fuel T u0 = true)
    (h3b : ∀ idx < p - 1,
      let val := (u0 + 2 ^ p - ((u0 <<< (idx + 1)) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
      rejectOrRecover wl a b (C <<< B) K fuel T val = true)
    (htbl : tbl = buildGeomTable p w (p / 8 + 1))
    (hlog_eq : logC0 = (B - b) + (485 * (b + c3) + 305) / 306)
    (hmaxS2 : klen x 1 + klen x 2 ≤ maxS2)
    (hmaxS3 : klen x 1 + klen x 2 + klen x 3 ≤ maxS3)
    (hmaxS23 : maxS2 ≤ maxS3) (hmaxS3p : maxS3 ≤ p) :
    ∀ rem m1c u1,
      m1c ≤ klen x 1 → klen x 1 < m1c + rem → m1c + rem ≤ maxS2 + 1 →
      u1 < 2 ^ p → 2 ^ m1c ∣ u1 → 3 ^ (a + m1c) * u1 ≡ 2 ^ m1c [MOD 2 ^ p] →
      let s2d := 2 * p + 2
      loopM1Five wl a b c3 B D L (C <<< B) K fuel p (2 ^ p) (2 ^ p - 1) s2d
        (fastStripes s2d p) (fastStripes (s2d + 1) p) T bT w aTop kDiff aShared needA1 gGuard
        u0 maxS2 maxS3 logC0 batchLog (p % 2 == 0) tbl
        (mkSmallBand D T bT gGuard u0 4 (min L 8))
        (mkSmallBand D T bT gGuard u0 8 (min L 12)) rem m1c u1 = true →
      RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  intro rem
  induction rem with
  | zero => intro m1c _ hlo hhi; omega
  | succ rem ih =>
    intro m1c u1 hlo hhi hlim hu1 hu1_dvd hu1_mod
    dsimp only
    intro hloop
    set k := klen x 0
    set m1 := klen x 1
    set m2 := klen x 2
    set m3 := klen x 3
    change m1c ≤ m1 at hlo
    change m1 < m1c + (rem + 1) at hhi
    change m1 + m2 ≤ maxS2 at hmaxS2
    change m1 + m2 + m3 ≤ maxS3 at hmaxS3
    have hm1_pos : 1 ≤ m1 := (FullModulus.block_data hx_odd 1).1
    have hm2_pos : 1 ≤ m2 := (FullModulus.block_data hx_odd 2).1
    have hm3_pos : 1 ≤ m3 := (FullModulus.block_data hx_odd 3).1
    obtain ⟨r, q1, q2, q3, q4, hr_odd, hxr, hz0, hzT', hq1, hq12, hq23, hq34,
      hG1, hG2, hG3, hG4, hres0⟩ :=
      FiveRuns.five_condition (y := x) (j := 0) (H := D + b) hx_odd hC (by simpa [start_zero] using hx)
        ha hb hB hh
    rw [start_zero] at hxr
    simp only [zero_add] at hG1 hG2 hG3 hG4 hres0
    have hzT : 3 ^ (k - a) * r ≤ T := hT_eq ▸ hzT'
    have hDsub : D + b - b = D := by omega
    rw [hDsub] at hG4 hres0
    have hskip : ¬ logC0 < m1c + 1 := by omega
    unfold loopM1Five at hloop
    simp only [hskip, ↓reduceIte, Bool.and_eq_true] at hloop
    obtain ⟨⟨⟨hok3c, hok3d⟩, hokM2⟩, hnext⟩ := hloop
    by_cases heq : m1 = m1c
    · subst m1c
      set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
      have hx0_lt : x0 < 2 ^ p := by unfold x0; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      by_cases hcase : q4 < L ∨ m1 + m2 + q2 < p
      · have hsc := Top2p.stepC_sound (a := a) (m := m1) (by omega) hu1_dvd hu1_mod
        exact loopM2Five_sound ha hb hr_odd hxr hx hp hL4 hzT hTp hT_D4 hTbT hbTp hw_eq haTop_gt
          hkDiff haEq hs1 hs2 hguard hneed hu0 hu1 rfl htbl hm3_pos hmaxS3 hmaxS3p
          hq1 hq12 hq23 hq34 (by omega) hG2 hG3 hG4 hcase
          (fun E u2 u3 hE hEp hu2m hu3m =>
            hres0 E u0 u1 u2 u3 hE (hu0_mod.of_dvd (pow_dvd_pow 2 hEp))
              (hu1_mod.of_dvd (pow_dvd_pow 2 hEp))
              (by rwa [← add_assoc] at hu2m)
              (by rwa [← add_assoc, ← add_assoc] at hu3m))
          (maxS2 - m1) 1 (stepC p (2 ^ p - 1) (p % 2 == 0) u1)
          hm2_pos (by omega) (by omega) hsc.1 hsc.2.1 hsc.2.2 hokM2
      · -- `L ≤ q4` AND `p ≤ m1 + m2 + q2`: Subcases 3a, 3b, 3c, 3d!
        have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
        simp only [hsh] at hok3c hok3d
        exact subcases_3abcd_sound hx ha hb hr_odd hxr hz0 hzT hTp hTbT hbTp hw_eq haTop_gt hkDiff
          haEq hs1 hs2 hneed hu0 hu0_mod h3a h3b hu1 hu1_dvd hu1_mod hm2_pos hm3_pos hmaxS3 hmaxS3p
          hq1 hq12 hq23 hq34 (by omega) (by omega) (by omega) hres0 hp hok3c hok3d
    · have hsc := Top2p.stepC_sound (a := a) (m := m1c) (by omega) hu1_dvd hu1_mod
      exact ih (m1c + 1) (stepC p (2 ^ p - 1) (p % 2 == 0) u1) (by omega) (by omega) (by omega)
        hsc.1 hsc.2.1 hsc.2.2 hnext

/-- Per-group 5-run clearance proposition (supports mixing whole-group and `m1`-sliced shards,
with optional whitelist `wl`). -/
def FiveGroupCleared (wl : List ℕ) (C B K G P2 P3 P4 i : ℕ) : Prop :=
  ∀ {x : ℕ}, x % 2 = 1 → x < C * 2 ^ B →
    i * B / G + 1 ≤ klen x 0 → klen x 0 ≤ (i + 1) * B / G →
    klen x 0 + klen x 1 ≤ P2 →
    klen x 0 + klen x 1 + klen x 2 ≤ P3 →
    klen x 0 + klen x 1 + klen x 2 + klen x 3 ≤ P4 →
    RunBridge.count 5 x ≤ K ∨ x ∈ wl

/-- Per-`(group i, m1)` 5-run clearance proposition (supports mixing `m1`-slices and `m2`-slices). -/
def FiveM1Cleared (wl : List ℕ) (C B K G P2 P3 P4 i m1 : ℕ) : Prop :=
  ∀ {x : ℕ}, x % 2 = 1 → x < C * 2 ^ B →
    i * B / G + 1 ≤ klen x 0 → klen x 0 ≤ (i + 1) * B / G →
    klen x 1 = m1 →
    klen x 0 + klen x 1 ≤ P2 →
    klen x 0 + klen x 1 + klen x 2 ≤ P3 →
    klen x 0 + klen x 1 + klen x 2 + klen x 3 ≤ P4 →
    RunBridge.count 5 x ≤ K ∨ x ∈ wl

/-- Assemble `FiveGroupCleared` from per-`m1` clearances covering `[1, P2 - a]`. -/
theorem fiveGroupCleared_of_m1 {wl : List ℕ} {C B K G P2 P3 P4 i : ℕ}
    (hm1s : ∀ m1, 1 ≤ m1 → m1 ≤ P2 - (i * B / G + 1) → FiveM1Cleared wl C B K G P2 P3 P4 i m1) :
    FiveGroupCleared wl C B K G P2 P3 P4 i := by
  intro x hx hxs ha hb hp2 hp3 hp4
  have hm1_pos : 1 ≤ klen x 1 := (FullModulus.block_data hx 1).1
  exact hm1s (klen x 1) hm1_pos (by omega) hx hxs ha hb rfl hp2 hp3 hp4

/-- Prove `FiveM1Cleared` from `groupFiveHeader` plus a single covering `groupFiveSlice`. -/
theorem fiveM1Cleared_of_m1_slice {wl : List ℕ} {C c3 B K L G P2 P3 P4 fuel batchLog i m1 m1Start len : ℕ}
    (hhdr : groupFiveHeader wl C c3 B K L G P2 P3 P4 fuel i = true)
    (hlo : m1Start ≤ m1) (hhi : m1 < m1Start + len)
    (hsl : groupFiveSlice wl C c3 B K L G P2 P3 P4 fuel batchLog i m1Start len = true) :
    FiveM1Cleared wl C B K G P2 P3 P4 i m1 := by
  intro x hx_odd hxs ha hb hm1_eq hp2 hp3 hp4
  by_cases hcnt : RunBridge.count 5 x ≤ K
  · exact .inl hcnt
  · have hsum5 : K + 1 ≤ klen x 0 + klen x 1 + klen x 2 + klen x 3 + klen x 4 := by
      have hce := RunBridge.count_eq hx_odd 5 0
      rw [start_zero] at hce
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hce
      omega
    have hab : ¬ (i + 1) * B / G < i * B / G + 1 := by omega
    have hlen0 : (len == 0) = false := by simp; omega
    unfold groupFiveHeader at hhdr
    simp only [hab, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
      List.mem_range] at hhdr
    obtain ⟨⟨⟨hL4, hC, hbB, hbH, hP23, hP34, hP4p, hbTp, hw0, hw, haTop, hkDiff,
      hTp, hTD4, hTbT, hguard, hs2, hu0_lt, hu0_mod⟩, h3a⟩, h3b⟩ := hhdr
    unfold groupFiveSlice at hsl
    simp only [hab, hlen0, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hsl
    obtain ⟨hsl_c, hloop⟩ := hsl
    simp only [decide_eq_true_eq] at hsl_c
    obtain ⟨hlim, hm1_pos_s, hu1_mod⟩ := hsl_c
    have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
    simp only [hsh] at hP4p hbTp hw0 hw haTop hkDiff hTp hTD4 hTbT hguard hs2 hu0_lt hu0_mod
    simp only [hsh] at h3a h3b hlim hu1_mod hloop
    set a := i * B / G + 1
    set b := (i + 1) * B / G
    set D := K + 1 - b
    set p := D + L
    set T := C * 3 ^ (b - a) * 2 ^ (B - b)
    set bT := T.log2 + 1
    set gGuard := findGuard bT T
    set u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    have hu0_mod' : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p] := hu0_mod
    set inv := FullModulus.inverse (3 ^ (a + m1Start)) p (p.log2 + 1)
    set u1_0 := (inv <<< m1Start) &&& (2 ^ p - 1)
    have hu1_eq : u1_0 = (inv * 2 ^ m1Start) % 2 ^ p := by
      unfold u1_0; rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    have hu1_lt : u1_0 < 2 ^ p := by rw [hu1_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
    have hu1_dvd : 2 ^ m1Start ∣ u1_0 := by
      rw [hu1_eq]
      exact (Nat.dvd_mod_iff (pow_dvd_pow 2 (by omega : m1Start ≤ p))).mpr (dvd_mul_left _ _)
    have hu1_mod' : 3 ^ (a + m1Start) * u1_0 ≡ 2 ^ m1Start [MOD 2 ^ p] := hu1_mod
    have hDb : D + b = K + 1 := by unfold D; omega
    have hneed : (if gGuard ≤ bT then if 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT then 0 else 1
        else if T ≤ u0 % 2 ^ bT then 0 else 1) = 0 →
        (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT) := by
      intro h0
      by_cases hg : gGuard ≤ bT
      · simp only [hg, ↓reduceIte] at h0 ⊢
        by_contra hlt; simp only [hlt, ↓reduceIte] at h0; exact Nat.one_ne_zero h0
      · simp only [hg, ↓reduceIte] at h0 ⊢
        by_contra hlt; simp only [hlt, ↓reduceIte] at h0; exact Nat.one_ne_zero h0
    exact loopM1Five_sound hx_odd hC hxs ha hb hbB (hDb.symm ▸ hsum5) rfl hL4 rfl
      hTp hTD4 hTbT hbTp rfl haTop hkDiff rfl rfl hs2 hguard hneed hu0_lt hu0_mod' h3a h3b rfl rfl
      (by omega) (by omega) (by omega) hP4p
      len m1Start u1_0 (hm1_eq ▸ hlo) (hm1_eq ▸ hhi) (by omega) hu1_lt hu1_dvd hu1_mod' hloop

/-- Prove `FiveM1Cleared` from `groupFiveHeader`, `groupFiveM1Header`, and covering `m2`-slices
`groupFiveSliceM2` (caps every single theorem at `≤ 1 Gb` / `≤ 8 GB` Peak RSS). -/
theorem fiveM1Cleared_of_m2_slices {wl : List ℕ} {C c3 B K L G P2 P3 P4 fuel batchLog i m1 : ℕ}
    (hhdr : groupFiveHeader wl C c3 B K L G P2 P3 P4 fuel i = true)
    (hm1hdr : groupFiveM1Header wl C c3 B K L G P2 P3 P4 fuel i m1 = true)
    (hslices : ∀ m2, 1 ≤ m2 → m2 ≤ P3 - (i * B / G + 1) - m1 →
      ∃ m2Start m2Len, m2Start ≤ m2 ∧ m2 < m2Start + m2Len ∧
        groupFiveSliceM2 wl C c3 B K L G P2 P3 P4 fuel batchLog i m1 m2Start m2Len = true) :
    FiveM1Cleared wl C B K G P2 P3 P4 i m1 := by
  intro x hx_odd hxs ha hb hm1_eq hp2 hp3 hp4
  by_cases hcnt : RunBridge.count 5 x ≤ K
  · exact .inl hcnt
  · have hsum5 : K + 1 ≤ klen x 0 + klen x 1 + klen x 2 + klen x 3 + klen x 4 := by
      have hce := RunBridge.count_eq hx_odd 5 0
      rw [start_zero] at hce
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hce
      omega
    have hab : ¬ (i + 1) * B / G < i * B / G + 1 := by omega
    have hm1_pos : 1 ≤ klen x 1 := (FullModulus.block_data hx_odd 1).1
    have hm2_pos : 1 ≤ klen x 2 := (FullModulus.block_data hx_odd 2).1
    have hm3_pos : 1 ≤ klen x 3 := (FullModulus.block_data hx_odd 3).1
    unfold groupFiveHeader at hhdr
    simp only [hab, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
      List.mem_range] at hhdr
    obtain ⟨⟨⟨hL4, hC, hbB, hbH, hP23, hP34, hP4p, hbTp, hw0, hw, haTop, hkDiff,
      hTp, hTD4, hTbT, hguard, hs2, hu0_lt, hu0_mod⟩, h3a⟩, h3b⟩ := hhdr
    have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
    simp only [hsh] at hP4p hbTp hw0 hw haTop hkDiff hTp hTD4 hTbT hguard hs2 hu0_lt hu0_mod h3a h3b
    set a := i * B / G + 1
    set b := (i + 1) * B / G
    set D := K + 1 - b
    set p := D + L
    set T := C * 3 ^ (b - a) * 2 ^ (B - b)
    set bT := T.log2 + 1
    set gGuard := findGuard bT T
    set u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    set logC0 := (B - b) + (485 * (b + c3) + 305) / 306
    have hu0_mod' : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p] := hu0_mod
    have hDb : D + b = K + 1 := by unfold D; omega
    obtain ⟨r, q1, q2, q3, q4, hr_odd, hxr, hz0, hzT', hq1, hq12, hq23, hq34,
      hG1, hG2, hG3, hG4, hres0⟩ :=
      FiveRuns.five_condition (y := x) (j := 0) (H := D + b) hx_odd hC
        (by simpa [start_zero] using hxs) ha hb hbB (hDb.symm ▸ hsum5)
    rw [start_zero] at hxr
    simp only [zero_add] at hG1 hG2 hG3 hG4 hres0
    have hzT : 3 ^ (klen x 0 - a) * r ≤ T := hzT'
    have hDsub : D + b - b = D := by omega
    rw [hDsub] at hG4 hres0
    have hskip : ¬ logC0 < m1 + 1 := by unfold logC0; omega
    have hab_raw : ¬ (i + 1) * B / G < i * B / G + 1 := hab
    have hskip_raw : ¬ (B - (i + 1) * B / G) + (485 * ((i + 1) * B / G + c3) + 305) / 306 < m1 + 1 := hskip
    have hneed : (if gGuard ≤ bT then if 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT then 0 else 1
        else if T ≤ u0 % 2 ^ bT then 0 else 1) = 0 →
        (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT) := by
      intro h0
      by_cases hg : gGuard ≤ bT
      · simp only [hg, ↓reduceIte] at h0 ⊢
        by_contra hlt; simp only [hlt, ↓reduceIte] at h0; exact Nat.one_ne_zero h0
      · simp only [hg, ↓reduceIte] at h0 ⊢
        by_contra hlt; simp only [hlt, ↓reduceIte] at h0; exact Nat.one_ne_zero h0
    by_cases hcase : q4 < L ∨ klen x 1 + klen x 2 + q2 < p
    · obtain ⟨m2Start, m2Len, hmlo, hmhi, hsl⟩ := hslices (klen x 2) hm2_pos (by omega)
      have hlen0 : (m2Len == 0) = false := by simp; omega
      unfold groupFiveSliceM2 at hsl
      simp only [hab_raw, hlen0, Bool.false_eq_true, hskip_raw, ↓reduceIte, Bool.and_eq_true] at hsl
      obtain ⟨hsl_c, hloop⟩ := hsl
      simp only [decide_eq_true_eq] at hsl_c
      obtain ⟨_, _, _, hlim2, hu1_mod, hu2_mod⟩ := hsl_c
      simp only [hsh] at hu1_mod hu2_mod hloop
      set inv1 := FullModulus.inverse (3 ^ (a + m1)) p (p.log2 + 1)
      set u1 := (inv1 <<< m1) &&& (2 ^ p - 1)
      have hu1_eq : u1 = (inv1 * 2 ^ m1) % 2 ^ p := by
        unfold u1; rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
      have hu1_lt : u1 < 2 ^ p := by rw [hu1_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
      have hu1_mod' : 3 ^ (a + klen x 1) * u1 ≡ 2 ^ klen x 1 [MOD 2 ^ p] := hm1_eq.symm ▸ hu1_mod
      set inv2 := FullModulus.inverse (3 ^ (a + (m1 + m2Start))) p (p.log2 + 1)
      set u2_0 := (inv2 <<< (m1 + m2Start)) &&& (2 ^ p - 1)
      have hu2_eq : u2_0 = (inv2 * 2 ^ (m1 + m2Start)) % 2 ^ p := by
        unfold u2_0; rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
      have hu2_lt : u2_0 < 2 ^ p := by rw [hu2_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
      have hu2_dvd : 2 ^ (klen x 1 + m2Start) ∣ u2_0 := by
        rw [hm1_eq, hu2_eq]
        exact (Nat.dvd_mod_iff (pow_dvd_pow 2 (by omega : m1 + m2Start ≤ p))).mpr (dvd_mul_left _ _)
      have hu2_mod' : 3 ^ (a + (klen x 1 + m2Start)) * u2_0 ≡ 2 ^ (klen x 1 + m2Start) [MOD 2 ^ p] :=
        hm1_eq.symm ▸ hu2_mod
      subst hm1_eq
      exact loopM2Five_sound ha hb hr_odd hxr hxs rfl hL4 hzT hTp hTD4 hTbT hbTp rfl haTop
        hkDiff rfl rfl hs2 hguard hneed hu0_lt hu1_lt rfl rfl hm3_pos (by omega) hP4p
        hq1 hq12 hq23 hq34 (by omega) hG2 hG3 hG4 hcase
        (fun E u2 u3 hE hEp hu2m hu3m =>
          hres0 E u0 u1 u2 u3 hE (hu0_mod'.of_dvd (pow_dvd_pow 2 hEp))
            (hu1_mod'.of_dvd (pow_dvd_pow 2 hEp))
            (by rwa [← add_assoc] at hu2m)
            (by rwa [← add_assoc, ← add_assoc] at hu3m))
        m2Len m2Start u2_0 hmlo hmhi (by omega) hu2_lt hu2_dvd hu2_mod' hloop
    · unfold groupFiveM1Header at hm1hdr
      simp only [hab_raw, hskip_raw, ↓reduceIte, Bool.and_eq_true] at hm1hdr
      obtain ⟨⟨h1c, hok3c⟩, hok3d⟩ := hm1hdr
      simp only [decide_eq_true_eq] at h1c
      obtain ⟨_, _, hu1_mod⟩ := h1c
      simp only [hsh] at hu1_mod hok3c hok3d
      set inv1 := FullModulus.inverse (3 ^ (a + m1)) p (p.log2 + 1)
      set u1 := (inv1 <<< m1) &&& (2 ^ p - 1)
      have hu1_eq : u1 = (inv1 * 2 ^ m1) % 2 ^ p := by
        unfold u1; rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
      have hu1_lt : u1 < 2 ^ p := by rw [hu1_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
      have hu1_dvd : 2 ^ klen x 1 ∣ u1 := by
        rw [hm1_eq, hu1_eq]
        exact (Nat.dvd_mod_iff (pow_dvd_pow 2 (by omega : m1 ≤ p))).mpr (dvd_mul_left _ _)
      have hu1_mod' : 3 ^ (a + klen x 1) * u1 ≡ 2 ^ klen x 1 [MOD 2 ^ p] := hm1_eq.symm ▸ hu1_mod
      subst hm1_eq
      exact subcases_3abcd_sound hxs ha hb hr_odd hxr hz0 hzT hTp hTbT hbTp rfl haTop hkDiff
        rfl rfl hs2 hneed hu0_lt hu0_mod' h3a h3b hu1_lt hu1_dvd hu1_mod' hm2_pos hm3_pos
        (by omega) hP4p hq1 hq12 hq23 hq34 (by omega) (by omega) (by omega)
        hres0 rfl hok3c hok3d

/-- Prove `FiveGroupCleared` from `groupFiveHeader` plus arbitrary `m1`-slices covering `[1, P2 - a]`. -/
theorem fiveGroupCleared_of_slices {wl : List ℕ} {C c3 B K L G P2 P3 P4 fuel batchLog i : ℕ}
    (hhdr : groupFiveHeader wl C c3 B K L G P2 P3 P4 fuel i = true)
    (hslices : ∀ m1, 1 ≤ m1 → m1 ≤ P2 - (i * B / G + 1) →
      ∃ m1Start len, m1Start ≤ m1 ∧ m1 < m1Start + len ∧
        groupFiveSlice wl C c3 B K L G P2 P3 P4 fuel batchLog i m1Start len = true) :
    FiveGroupCleared wl C B K G P2 P3 P4 i := by
  intro x hx_odd hxs ha hb hp2 hp3 hp4
  by_cases hcnt : RunBridge.count 5 x ≤ K
  · exact .inl hcnt
  · have hsum5 : K + 1 ≤ klen x 0 + klen x 1 + klen x 2 + klen x 3 + klen x 4 := by
      have hce := RunBridge.count_eq hx_odd 5 0
      rw [start_zero] at hce
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hce
      omega
    have hab : ¬ (i + 1) * B / G < i * B / G + 1 := by omega
    have hm1 := (FullModulus.block_data hx_odd 1).1
    obtain ⟨m1Start, len, hmlo, hmhi, hsl⟩ := hslices (klen x 1) hm1 (by omega)
    have hlen0 : (len == 0) = false := by simp; omega
    unfold groupFiveHeader at hhdr
    simp only [hab, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
      List.mem_range] at hhdr
    obtain ⟨⟨⟨hL4, hC, hbB, hbH, hP23, hP34, hP4p, hbTp, hw0, hw, haTop, hkDiff,
      hTp, hTD4, hTbT, hguard, hs2, hu0_lt, hu0_mod⟩, h3a⟩, h3b⟩ := hhdr
    unfold groupFiveSlice at hsl
    simp only [hab, hlen0, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hsl
    obtain ⟨hsl_c, hloop⟩ := hsl
    simp only [decide_eq_true_eq] at hsl_c
    obtain ⟨hlim, hm1_pos_s, hu1_mod⟩ := hsl_c
    have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
    simp only [hsh] at hP4p hbTp hw0 hw haTop hkDiff hTp hTD4 hTbT hguard hs2 hu0_lt hu0_mod
    simp only [hsh] at h3a h3b hlim hu1_mod hloop
    set a := i * B / G + 1
    set b := (i + 1) * B / G
    set D := K + 1 - b
    set p := D + L
    set T := C * 3 ^ (b - a) * 2 ^ (B - b)
    set bT := T.log2 + 1
    set gGuard := findGuard bT T
    set u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    have hu0_mod' : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p] := hu0_mod
    set inv := FullModulus.inverse (3 ^ (a + m1Start)) p (p.log2 + 1)
    set u1_0 := (inv <<< m1Start) &&& (2 ^ p - 1)
    have hu1_eq : u1_0 = (inv * 2 ^ m1Start) % 2 ^ p := by
      unfold u1_0; rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
    have hu1_lt : u1_0 < 2 ^ p := by rw [hu1_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
    have hu1_dvd : 2 ^ m1Start ∣ u1_0 := by
      rw [hu1_eq]
      exact (Nat.dvd_mod_iff (pow_dvd_pow 2 (by omega : m1Start ≤ p))).mpr (dvd_mul_left _ _)
    have hu1_mod' : 3 ^ (a + m1Start) * u1_0 ≡ 2 ^ m1Start [MOD 2 ^ p] := hu1_mod
    have hDb : D + b = K + 1 := by unfold D; omega
    have hneed : (if gGuard ≤ bT then if 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT then 0 else 1
        else if T ≤ u0 % 2 ^ bT then 0 else 1) = 0 →
        (if gGuard ≤ bT then 5 * 2 ^ (bT - gGuard) + T ≤ u0 % 2 ^ bT else T ≤ u0 % 2 ^ bT) := by
      intro h0; split at h0 <;> split at h0 <;> simp_all
    exact loopM1Five_sound hx_odd hC hxs ha hb hbB (hDb.symm ▸ hsum5) rfl hL4 rfl
      hTp hTD4 hTbT hbTp rfl haTop hkDiff rfl rfl hs2 hguard hneed hu0_lt hu0_mod' h3a h3b rfl rfl
      (by omega) (by omega) (by omega) hP4p
      len m1Start u1_0 hmlo hmhi (by omega) hu1_lt hu1_dvd hu1_mod' hloop

/-- Prove `FiveGroupCleared` from a single passing `groupFive` call. -/
theorem fiveGroupCleared_of_group {wl : List ℕ} {C c3 B K L G P2 P3 P4 fuel batchLog i : ℕ}
    (hrow : groupFive wl C c3 B K L G P2 P3 P4 fuel batchLog i = true) :
    FiveGroupCleared wl C B K G P2 P3 P4 i := by
  by_cases hab : (i + 1) * B / G < i * B / G + 1
  · intro x _ _ ha hb; omega
  · unfold groupFive at hrow
    simp only [hab, ↓reduceIte, Bool.and_eq_true] at hrow
    exact fiveGroupCleared_of_slices hrow.1 fun m1 hm1 hm2 =>
      ⟨1, P2 - (i * B / G + 1), hm1, by omega, hrow.2⟩

/-- Master 5-run fractional-cutoff certification theorem with whitelist (supports `m1`-sliced shards). -/
theorem certify_five_wl_of_groups {wl : List ℕ} {C B K G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G)
    (hP2 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 2 x ≤ P2)
    (hP3 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 3 x ≤ P3)
    (hP4 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 4 x ≤ P4)
    (hTail : checkTail wl C B K fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared wl C B K G P2 P3 P4 i) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  intro x hx hxs
  by_cases hk : B < RunBridge.rise x
  · exact checkTail_sound hTail hx hxs hk
  · have hrise : RunBridge.rise x = klen x 0 := by
      have := (RunBridge.agree hx 0).1; rwa [start_zero] at this
    have hk_pos : 1 ≤ klen x 0 := (FullModulus.block_data hx 0).1
    have hkb : klen x 0 ≤ B := by omega
    have hGeq : G * B / G = B := Nat.mul_div_cancel_left B hG
    obtain ⟨i, hi, ha, hb⟩ := Suffix.bucket (B := B) (g := G) (G := G) hk_pos (hGeq.symm ▸ hkb)
    have hp2 : klen x 0 + klen x 1 ≤ P2 := by
      have hc := RunBridge.count_eq hx 2 0
      rw [start_zero] at hc
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hc
      have := hP2 x hx hxs; omega
    have hp3 : klen x 0 + klen x 1 + klen x 2 ≤ P3 := by
      have hc := RunBridge.count_eq hx 3 0
      rw [start_zero] at hc
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hc
      have := hP3 x hx hxs; omega
    have hp4 : klen x 0 + klen x 1 + klen x 2 + klen x 3 ≤ P4 := by
      have hc := RunBridge.count_eq hx 4 0
      rw [start_zero] at hc
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at hc
      have := hP4 x hx hxs; omega
    exact hGroups i hi hx hxs ha hb hp2 hp3 hp4

/-- Whole-table 5-run fractional-cutoff certification theorem with whitelist. -/
theorem certify_five_wl {wl : List ℕ} {C c3 B K L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G)
    (hP2 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 2 x ≤ P2)
    (hP3 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 3 x ≤ P3)
    (hP4 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 4 x ≤ P4)
    (hTail : checkTail wl C B K fuel = true)
    (hGroups : (List.range G).all (groupFive wl C c3 B K L G P2 P3 P4 fuel batchLog) = true) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K ∨ x ∈ wl := by
  simp only [List.all_eq_true, List.mem_range] at hGroups
  exact certify_five_wl_of_groups hG hP2 hP3 hP4 hTail fun i hi =>
    fiveGroupCleared_of_group (hGroups i hi)

/-- Pure upper-bound 5-run certification (empty whitelist `wl = []`), e.g. for `RunBridge.FiveCut`. -/
theorem certify_five_cut_of_groups {C B K G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G)
    (hP2 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 2 x ≤ P2)
    (hP3 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 3 x ≤ P3)
    (hP4 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 4 x ≤ P4)
    (hTail : checkTail [] C B K fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared [] C B K G P2 P3 P4 i) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K := by
  intro x hx hxs
  rcases certify_five_wl_of_groups hG hP2 hP3 hP4 hTail hGroups x hx hxs with h | h
  · exact h
  · cases h

/-- Whole-table pure upper-bound 5-run certification (`wl = []`). -/
theorem certify_five_cut {C c3 B K L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G)
    (hP2 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 2 x ≤ P2)
    (hP3 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 3 x ≤ P3)
    (hP4 : ∀ x, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 4 x ≤ P4)
    (hTail : checkTail [] C B K fuel = true)
    (hGroups : (List.range G).all (groupFive [] C c3 B K L G P2 P3 P4 fuel batchLog) = true) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K := by
  intro x hx hxs
  rcases certify_five_wl hG hP2 hP3 hP4 hTail hGroups x hx hxs with h | h
  · exact h
  · cases h

#print axioms checkTile4D_sound
#print axioms checkTile2D_sound
#print axioms fiveGroupCleared_of_m1
#print axioms fiveM1Cleared_of_m1_slice
#print axioms fiveM1Cleared_of_m2_slices
#print axioms fiveGroupCleared_of_slices
#print axioms fiveGroupCleared_of_group
#print axioms certify_five_wl_of_groups
#print axioms certify_five_wl
#print axioms certify_five_cut_of_groups
#print axioms certify_five_cut
end FiveTile

