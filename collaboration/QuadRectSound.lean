import QuadRuns
import QuadRectCheck
import Top2pSound

/-!
# Soundness of `WindowQuadRect` (`QuadRect`)

Proves that a passing `QuadRect.groupQuadRect` table (or `m1`-sliced
`QuadRect.groupQuadSlice` shards, plus any 3-run bound `P3` below `2^B`) certifies
the 4-run bound `klen y j + klen y (j+1) + klen y (j+2) + klen y (j+3) ≤ K`
using only the standard axioms.

Includes:
- Exact O(log n) stripe and 2D upper-triangle (`triAuxSafe`) bit specifications,
- Two-level 2D rectangle extraction (`lanes_2d_extract`),
- Unified `checkBoth_reject` and `exact_reject` lemmas covering Cases 1 and 2a–2f,
- Self-contained `B = 18` (`M4(18) = 32`) end-to-end certificate, `m1`-sliced check,
  and planted counterexample at `K = 31` (`H = 32`, attained by `x = 159487`).
-/
namespace QuadRect
open Cycles Terras Top2p PackedTriple WindowTriple Suffix QuadRuns
set_option maxHeartbeats 80000000
set_option maxRecDepth 20000

-- =============================================================================
-- Part A: Stripes, disjoint shift-add, sparse multiplication, and 2D extraction
-- =============================================================================

lemma stripes_add (w a b : ℕ) :
    stripes w (a + b) = stripes w a + (stripes w b <<< (a * w)) := by
  induction a with
  | zero => simp [stripes]
  | succ a ih =>
    rw [Nat.succ_add, stripes, stripes, ih]
    simp only [Nat.shiftLeft_eq]
    rw [Nat.succ_mul, pow_add]
    ring

private lemma lt_two_pow_log2_succ (n : ℕ) : n < 2 ^ (n.log2 + 1) := by
  by_cases hn : n = 0
  · subst hn; decide
  · exact (Nat.log2_lt hn).mp (Nat.lt_succ_self _)

lemma stripesAux_eq (w fuel : ℕ) : ∀ n < 2 ^ fuel, stripesAux w fuel n = stripes w n := by
  induction fuel with
  | zero =>
    intro n hn
    have : n = 0 := by omega
    subst this; rfl
  | succ fuel ih =>
    intro n hn
    match n with
    | 0 => rfl
    | 1 => simp [stripesAux, stripes]
    | n + 2 =>
      set m := n + 2
      have hm_lt : m / 2 < 2 ^ fuel := by
        have : 2 ^ (fuel + 1) = 2 * 2 ^ fuel := by rw [pow_succ']
        omega
      unfold stripesAux
      change (if m % 2 == 0 then _ else _) = stripes w m
      rw [ih (m / 2) hm_lt]
      have h2 : stripes w (m / 2) + (stripes w (m / 2) <<< (m / 2 * w)) =
          stripes w (2 * (m / 2)) := by
        rw [two_mul, stripes_add]
      rw [h2]
      by_cases he : m % 2 = 0
      · have hbe : (m % 2 == 0) = true := by simp [he]
        simp only [hbe, ↓reduceIte]
        congr 1; omega
      · have hbe : (m % 2 == 0) = false := by simp [he]
        simp only [hbe, Bool.false_eq_true, ↓reduceIte]
        conv_rhs => rw [show m = 2 * (m / 2) + 1 by omega, stripes]

lemma fastStripes_eq (w n : ℕ) : fastStripes w n = stripes w n :=
  stripesAux_eq w (n.log2 + 1) n (lt_two_pow_log2_succ n)

lemma stripes_lt (w n : ℕ) (hw : 0 < w) : stripes w n < 2 ^ (n * w) := by
  induction n with
  | zero => simp [stripes]
  | succ n ih =>
    rw [stripes, Nat.shiftLeft_eq, Nat.succ_mul, pow_add]
    have h2w : 2 ≤ 2 ^ w := by
      simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hw
    have hle : stripes w n ≤ 2 ^ (n * w) - 1 := by omega
    have hpos : 1 ≤ 2 ^ (n * w) := Nat.two_pow_pos _
    nlinarith

lemma stripes_mod (w p n : ℕ) (hw : 0 < w) (hn : n ≤ p) :
    stripes w p &&& ((1 <<< (n * w)) - 1) = stripes w n := by
  rw [Nat.shiftLeft_eq, one_mul, Nat.and_two_pow_sub_one_eq_mod]
  rw [show p = n + (p - n) by omega, stripes_add, Nat.shiftLeft_eq]
  rw [Nat.add_mul_mod_self_right]
  exact Nat.mod_eq_of_lt (stripes_lt w n hw)

lemma stripes_mul_lt {w n x : ℕ} (hx : x < 2 ^ w) : stripes w n * x < 2 ^ (n * w) := by
  induction n with
  | zero => simp [stripes]
  | succ n ih =>
    rw [stripes, Nat.shiftLeft_eq, add_mul, one_mul, Nat.succ_mul, pow_add]
    have hle : stripes w n * x ≤ 2 ^ (n * w) - 1 := by omega
    have hpos : 1 ≤ 2 ^ (n * w) := Nat.two_pow_pos _
    have h2w : 1 ≤ 2 ^ w := Nat.two_pow_pos w
    nlinarith

lemma stripes_mul_testBit {w n x i e : ℕ} (hi : i < n) (he : e < w) (hx : x < 2 ^ w) :
    (stripes w n * x).testBit (w * i + e) = x.testBit e := by
  have hb (j : ℕ) (_ : j < n) : x + 0 * 2 ^ j < 2 ^ w := by simpa using hx
  have hex := PackedTriple.extract hi he hb
  simpa only [lanes, mul_zero, zero_mul, add_zero] using hex

lemma lanes_lt {w n x v : ℕ} (hb : ∀ j < n, x + v * 2 ^ j < 2 ^ w) :
    lanes w n x v < 2 ^ (n * w) := by
  induction n generalizing v with
  | zero => simp [lanes, stripes]
  | succ n ih =>
    rw [PackedTriple.next, Nat.succ_mul, pow_add, mul_comm (2 ^ (n * w))]
    have h0 : x + v < 2 ^ w := by simpa using hb 0 (by omega)
    have hsub : ∀ j < n, x + (v * 2) * 2 ^ j < 2 ^ w := fun j hj => by
      rw [mul_assoc, ← pow_succ']
      exact hb (j + 1) (by omega)
    have hih := ih hsub
    have hle : lanes w n x (v * 2) ≤ 2 ^ (n * w) - 1 := by omega
    have hpos : 1 ≤ 2 ^ (n * w) := Nat.two_pow_pos _
    have h2w : 1 ≤ 2 ^ w := Nat.two_pow_pos w
    nlinarith

/-- Two-level extraction for the 3-multiply 2D rectangle builder. -/
lemma lanes_2d_extract {s D2 D3 x0 x1 u2 r2 r3 e : ℕ}
    (hr2 : r2 < D2) (hr3 : r3 < D3) (he : e < s)
    (bound : ∀ a < D2, ∀ b < D3, x0 + 2 * x1 * 2 ^ a + 2 * u2 * 2 ^ b < 2 ^ s) :
    let W := D3 * s
    let raw := stripes W D2 * (stripes s D3 * x0 + stripes (s + 1) D3 * (u2 <<< 1)) +
      stripes (W + 1) D2 * (stripes s D3 * (x1 <<< 1))
    raw.testBit (W * r2 + s * r3 + e) = (x0 + 2 * x1 * 2 ^ r2 + 2 * u2 * 2 ^ r3).testBit e := by
  intro W raw
  have hx1 : x1 <<< 1 = 2 * x1 := by rw [Nat.shiftLeft_eq, pow_one, mul_comm]
  have hu2 : u2 <<< 1 = 2 * u2 := by rw [Nat.shiftLeft_eq, pow_one, mul_comm]
  set X := stripes s D3 * x0 + stripes (s + 1) D3 * (2 * u2)
  set V := stripes s D3 * (2 * x1)
  have hraw : raw = lanes W D2 X V := by
    unfold raw lanes; rw [hx1, hu2]
  have hrow (a : ℕ) : X + V * 2 ^ a = lanes s D3 (x0 + 2 * x1 * 2 ^ a) (2 * u2) := by
    unfold X V lanes; ring
  have hboundW (a : ℕ) (ha : a < D2) : X + V * 2 ^ a < 2 ^ W := by
    rw [hrow a]
    exact lanes_lt (bound a ha)
  have hcol_lt : s * r3 + e < W := by
    have : r3 + 1 ≤ D3 := hr3
    have : (r3 + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s this
    unfold W; nlinarith
  rw [hraw, Nat.add_assoc, PackedTriple.extract hr2 hcol_lt hboundW, hrow r2]
  exact PackedTriple.extract hr3 he (bound r2 hr2)

/-- Disjoint shift-addition bit lookup. -/
lemma testBit_add_shiftLeft {a c K i : ℕ} (ha : a < 2 ^ K) :
    (a + (c <<< K)).testBit i = if i < K then a.testBit i else c.testBit (i - K) := by
  rw [Nat.shiftLeft_eq]
  by_cases h : i < K
  · simp only [h, ↓reduceIte]
    have hmod : (a + c * 2 ^ K) % 2 ^ K = a := by
      rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt ha]
    have htb := congrArg (fun t => t.testBit i) hmod
    simpa only [Nat.testBit_mod_two_pow, decide_eq_true h, Bool.true_and] using htb
  · simp only [h, ↓reduceIte]
    have hdiv : (a + c * 2 ^ K) / 2 ^ K = c := by
      rw [Nat.add_mul_div_right _ _ (Nat.two_pow_pos K), Nat.div_eq_of_lt ha, zero_add]
    have htb := congrArg (fun t => t.testBit (i - K)) hdiv
    rw [← Nat.shiftRight_eq_div_pow, Nat.testBit_shiftRight,
      show K + (i - K) = i by omega] at htb
    exact htb

/-- Multiplying a sparse `s`-aligned unit-bit mask by `x < 2^s` replicates `x` into every marked slot. -/
lemma sparse_mul_testBit {s x : ℕ} (hs : 0 < s) (hx : x < 2 ^ s) :
    ∀ t, (∀ k, t.testBit k = true → s ∣ k) →
      ∀ q e, e < s → (t * x).testBit (s * q + e) = (t.testBit (s * q) && x.testBit e) := by
  intro t
  induction t using Nat.strongRecOn with
  | ind t ih =>
    intro hsp q e he
    by_cases ht : t = 0
    · subst ht; simp
    · set b0 := t % 2 ^ s
      set t' := t / 2 ^ s
      have hb0_eq : b0 = if t.testBit 0 then 1 else 0 := by
        apply Nat.eq_of_testBit_eq; intro i
        rw [Nat.testBit_mod_two_pow]
        cases i with
        | zero =>
          simp only [hs, decide_true, Bool.true_and]
          cases h0 : t.testBit 0 <;> simp
        | succ i =>
          by_cases hlt : i + 1 < s
          · have hnd : ¬ s ∣ (i + 1) := Nat.not_dvd_of_pos_of_lt (by omega) hlt
            have htf : t.testBit (i + 1) = false := by
              cases h1 : t.testBit (i + 1)
              · rfl
              · exact False.elim (hnd (hsp (i + 1) h1))
            simp only [decide_eq_true hlt, Bool.true_and, htf]
            cases h0 : t.testBit 0 <;> simp [Nat.testBit_succ]
          · simp only [decide_eq_false hlt, Bool.false_and]
            cases h0 : t.testBit 0 <;> simp [Nat.testBit_succ]
      have ht_eq : t = b0 + (t' <<< s) := by
        rw [Nat.shiftLeft_eq]
        have := Nat.div_add_mod t (2 ^ s)
        unfold b0 t'; linarith
      have htx : t * x = b0 * x + ((t' * x) <<< s) := by
        conv_lhs => rw [ht_eq]
        simp only [Nat.shiftLeft_eq]; ring
      have hb0x_lt : b0 * x < 2 ^ s := by
        rw [hb0_eq]; split <;> simp [hx]
      have ht'_lt : t' < t :=
        Nat.div_lt_self (by omega) (by simpa using Nat.pow_lt_pow_right (by decide : 1 < 2) hs)
      have ht'_sp : ∀ k, t'.testBit k = true → s ∣ k := by
        intro k hk
        have : t.testBit (s + k) = true := by
          rw [← Nat.testBit_shiftRight, Nat.shiftRight_eq_div_pow]; exact hk
        have hd := hsp (s + k) this
        exact (Nat.dvd_add_right (dvd_refl s)).mp hd
      rw [htx, testBit_add_shiftLeft hb0x_lt]
      cases q with
      | zero =>
        simp only [mul_zero, zero_add, he, ↓reduceIte, hb0_eq]
        cases h0 : t.testBit 0 <;> simp
      | succ q =>
        have hge : ¬ s * (q + 1) + e < s := by rw [Nat.mul_succ]; omega
        have hsub : s * (q + 1) + e - s = s * q + e := by rw [Nat.mul_succ]; omega
        simp only [hge, ↓reduceIte, hsub]
        rw [ih t' ht'_lt ht'_sp q e he]
        have : t'.testBit (s * q) = t.testBit (s * (q + 1)) := by
          unfold t'
          rw [← Nat.shiftRight_eq_div_pow, Nat.testBit_shiftRight,
            show s + s * q = s * (q + 1) by rw [Nat.mul_succ]; omega]
        rw [this]

/-- Complete bit-level specification of `triAuxSafe`. -/
theorem triAuxSafe_spec {s D3 : ℕ} (hs : 0 < s) :
    ∀ fuel n, n ≤ D3 → n < 2 ^ fuel →
      let W := D3 * s
      let row1 := stripes s D3
      let res := triAuxSafe s W D3 row1 fuel n
      res.2 = stripes W n ∧
      res.1 < 2 ^ (n * W) ∧
      (∀ k, res.1.testBit k = true → s ∣ k) ∧
      (∀ r2 < n, ∀ r3 < D3, res.1.testBit (W * r2 + s * r3) = decide (r2 < r3)) := by
  intro fuel
  induction fuel with
  | zero =>
    intro n _ hn
    have : n = 0 := by omega
    subst this
    simp [triAuxSafe, stripes]
  | succ fuel ih =>
    intro n hnD hn
    set W := D3 * s
    set row1 := stripes s D3
    have hrow_lt : row1 < 2 ^ W := stripes_lt s D3 hs
    have hrow_bit : ∀ r3 < D3, ∀ e < s, row1.testBit (s * r3 + e) = decide (e = 0) := by
      intro r3 hr3 e he
      have h1 : row1 = stripes s D3 * 1 := (mul_one _).symm
      rw [h1, stripes_mul_testBit hr3 he (by simpa using Nat.pow_lt_pow_right (by decide : 1 < 2) hs)]
      cases e <;> simp [Nat.testBit_succ]
    have hrow_sp : ∀ k, row1.testBit k = true → s ∣ k := by
      intro k hk
      by_cases hlt : k < W
      · have hq : k / s < D3 := (Nat.div_lt_iff_lt_mul hs).mpr hlt
        have hr : k % s < s := Nat.mod_lt k hs
        have hkm : s * (k / s) + k % s = k := Nat.div_add_mod k s
        rw [← hkm, hrow_bit (k / s) hq (k % s) hr] at hk
        have : k % s = 0 := of_decide_eq_true hk
        exact Nat.dvd_of_mod_eq_zero this
      · have := Nat.testBit_eq_false_of_lt (hrow_lt.trans_le (Nat.pow_le_pow_right (by decide) (by omega : W ≤ k)))
        rw [this] at hk; cases hk
    have hrow_shift : ∀ c,
        ((row1 <<< (c * s)) &&& row1) < 2 ^ W ∧
        (∀ k, ((row1 <<< (c * s)) &&& row1).testBit k = true → s ∣ k) ∧
        (∀ r3 < D3, ((row1 <<< (c * s)) &&& row1).testBit (s * r3) = decide (c ≤ r3)) := by
      intro c
      refine ⟨(Nat.and_le_right).trans_lt hrow_lt, fun k hk => ?_, fun r3 hr3 => ?_⟩
      · rw [Nat.testBit_and, Bool.and_eq_true] at hk
        exact hrow_sp k hk.2
      · rw [Nat.testBit_and, Nat.testBit_shiftLeft]
        have hr0 : row1.testBit (s * r3) = true := by
          simpa using hrow_bit r3 hr3 0 hs
        rw [hr0, Bool.and_true]
        by_cases hc : c ≤ r3
        · have hge : c * s ≤ s * r3 := by rw [mul_comm]; exact Nat.mul_le_mul_left s hc
          rw [decide_eq_true hc, decide_eq_true hge, Bool.true_and,
            show s * r3 - c * s = s * (r3 - c) by rw [Nat.mul_sub_left_distrib, mul_comm c s]]
          simpa using hrow_bit (r3 - c) (by omega) 0 hs
        · have hlt' : ¬ c * s ≤ s * r3 := by
            intro hle; rw [mul_comm] at hle
            exact hc (Nat.le_of_mul_le_mul_left hle hs)
          rw [decide_eq_false hc, decide_eq_false hlt', Bool.false_and]
    match n with
    | 0 => simp [triAuxSafe, stripes]
    | 1 =>
      simp only [triAuxSafe]
      have h1 := hrow_shift 1
      rw [one_mul] at h1
      refine ⟨by simp [stripes], by simpa using h1.1, h1.2.1, fun r2 hr2 r3 hr3 => ?_⟩
      have : r2 = 0 := by omega
      subst this
      have h3 := h1.2.2 r3 hr3
      simp only [mul_zero, zero_add]
      rw [h3, decide_eq_decide]; omega
    | n + 2 =>
      dsimp only
      have htri_step : triAuxSafe s W D3 row1 (fuel + 1) (n + 2) =
          let h := (n + 2) / 2
          let (th, ch) := triAuxSafe s W D3 row1 fuel h
          let keepCols := row1 &&& ((1 <<< ((D3 - h) * s)) - 1)
          let tBot := (th &&& (ch * keepCols)) <<< (h * s)
          let t2 := th + (tBot <<< (h * W))
          let c2 := ch + (ch <<< (h * W))
          if (n + 2) % 2 == 0 then (t2, c2)
          else
            let lastRow := (row1 <<< ((2 * h + 1) * s)) &&& row1
            (t2 + (lastRow <<< (2 * h * W)), c2 + (1 <<< (2 * h * W))) := rfl
      rw [htri_step]
      dsimp only
      set m := n + 2
      set h := m / 2
      have hhD : h ≤ D3 := by omega
      have hhn : h < 2 ^ fuel := by
        have : 2 ^ (fuel + 1) = 2 * 2 ^ fuel := by rw [pow_succ']
        omega
      have hWpos : 0 < W := Nat.mul_pos (by omega) hs
      obtain ⟨hch, hth_lt, hth_sp, hth_bit⟩ := ih h hhD hhn
      set res_h := triAuxSafe s W D3 row1 fuel h
      set th := res_h.1
      set ch := res_h.2
      have hch_eq : ch = stripes W h := hch
      set keepCols := row1 &&& ((1 <<< ((D3 - h) * s)) - 1)
      have hkeep_eq : keepCols = stripes s (D3 - h) :=
        stripes_mod s D3 (D3 - h) hs (by omega)
      have hkeep_lt : keepCols < 2 ^ W := by
        rw [hkeep_eq]
        exact (stripes_lt s (D3 - h) hs).trans_le
          (Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_right s (by omega)))
      have hch_keep_bit : ∀ r2 < h, ∀ r3 < D3,
          (ch * keepCols).testBit (W * r2 + s * r3) = decide (r3 < D3 - h) := by
        intro r2 hr2 r3 hr3
        have hr3W : s * r3 < W := by
          have : (r3 + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s hr3
          unfold W; nlinarith
        rw [hch_eq, stripes_mul_testBit hr2 hr3W hkeep_lt, hkeep_eq]
        by_cases hlt : r3 < D3 - h
        · rw [decide_eq_true hlt]
          have h1 : stripes s (D3 - h) = stripes s (D3 - h) * 1 := (mul_one _).symm
          rw [h1]
          simpa using stripes_mul_testBit (w := s) (n := D3 - h) (x := 1) hlt hs
            (by simpa using Nat.pow_lt_pow_right (by decide : 1 < 2) hs)
        · rw [decide_eq_false hlt]
          exact Nat.testBit_eq_false_of_lt ((stripes_lt s (D3 - h) hs).trans_le
            (Nat.pow_le_pow_right (by decide) (by
              have : (D3 - h) * s ≤ r3 * s := Nat.mul_le_mul_right s (by omega)
              rw [mul_comm r3 s] at this; exact this)))
      set masked := th &&& (ch * keepCols)
      have hmasked_lt : masked < 2 ^ (h * W) := (Nat.and_le_left).trans_lt hth_lt
      have hmasked_sp : ∀ k, masked.testBit k = true → s ∣ k := fun k hk => by
        rw [Nat.testBit_and, Bool.and_eq_true] at hk; exact hth_sp k hk.1
      set tBot := masked <<< (h * s)
      have htBot_lt : tBot < 2 ^ (h * W) := by
        by_contra! hge
        have hex : ∃ k ≥ h * W, tBot.testBit k = true := by
          refine ⟨tBot.log2, ?_, Nat.testBit_log2 (by
            have := Nat.two_pow_pos (h * W); omega)⟩
          exact (Nat.le_log2 (by have := Nat.two_pow_pos (h * W); omega)).mpr hge
        obtain ⟨k, hkge, hkb⟩ := hex
        rw [Nat.testBit_shiftLeft, Bool.and_eq_true] at hkb
        have hlt_hw : k - h * s < h * W := by
          by_contra! hge2
          have := Nat.testBit_eq_false_of_lt
            (hmasked_lt.trans_le (Nat.pow_le_pow_right (by decide) hge2))
          rw [this] at hkb; cases hkb.2
        have hdiv_s : s ∣ (k - h * s) := hmasked_sp _ hkb.2
        set idx := k - h * s
        set r2 := idx / W
        set rem := idx % W
        have hr2_lt : r2 < h := (Nat.div_lt_iff_lt_mul hWpos).mpr hlt_hw
        have hrem_lt : rem < W := Nat.mod_lt idx hWpos
        have h1W : (h - 1) * W + W = h * W := by
          have := add_mul (h - 1) 1 W
          rw [one_mul, show h - 1 + 1 = h by omega] at this
          exact this.symm
        have h2s : (D3 - h) * s + h * s = W := by
          rw [← add_mul, Nat.sub_add_cancel hhD]
        have hdm : W * r2 + rem = idx := Nat.div_add_mod idx W
        have hr2_eq : r2 = h - 1 := by
          have hidx_ge : (h - 1) * W + (D3 - h) * s ≤ idx := by omega
          have : (h - 1) * W ≤ idx := by omega
          have : h - 1 ≤ r2 := (Nat.le_div_iff_mul_le hWpos).mpr this
          omega
        have hrem_ge : (D3 - h) * s ≤ rem := by
          rw [hr2_eq, mul_comm W (h - 1)] at hdm
          omega
        have hrem_s : s ∣ rem := by
          have hW_s : s ∣ W := dvd_mul_left s D3
          have h1 : s ∣ W * r2 := dvd_mul_of_dvd_left hW_s r2
          exact (Nat.dvd_add_right h1).mp (hdm.symm ▸ hdiv_s)
        set r3 := rem / s
        have hr3_lt : r3 < D3 := (Nat.div_lt_iff_lt_mul hs).mpr hrem_lt
        have hr3_ge : D3 - h ≤ r3 := (Nat.le_div_iff_mul_le hs).mpr hrem_ge
        have hidx_decomp : idx = W * r2 + s * r3 := by
          have h2 : s * r3 = rem := Nat.mul_div_cancel' hrem_s
          omega
        have hm_bit := hkb.2
        change masked.testBit idx = true at hm_bit
        rw [hidx_decomp, Nat.testBit_and, hch_keep_bit r2 hr2_lt r3 hr3_lt,
          decide_eq_false (by omega : ¬ r3 < D3 - h), Bool.and_false] at hm_bit
        cases hm_bit
      set t2 := th + (tBot <<< (h * W))
      set c2 := ch + (ch <<< (h * W))
      have hc2_eq : c2 = stripes W (2 * h) := by
        unfold c2; rw [hch_eq, two_mul, stripes_add]
      have ht2_lt : t2 < 2 ^ (2 * h * W) := by
        unfold t2
        rw [Nat.shiftLeft_eq, two_mul, add_mul, pow_add]
        have hle : tBot ≤ 2 ^ (h * W) - 1 := by omega
        have hpos : 1 ≤ 2 ^ (h * W) := Nat.two_pow_pos _
        nlinarith
      have ht2_sp : ∀ k, t2.testBit k = true → s ∣ k := by
        intro k hk
        rw [testBit_add_shiftLeft hth_lt] at hk
        split at hk
        · exact hth_sp k hk
        · rw [Nat.testBit_shiftLeft, Bool.and_eq_true] at hk
          have h1 := hmasked_sp _ hk.2
          have h2 : s ∣ h * W := dvd_mul_of_dvd_right (dvd_mul_left s D3) h
          have h3 : s ∣ h * s := dvd_mul_left s h
          have hge1 : h * W ≤ k := by omega
          have hge2 : h * s ≤ k - h * W := of_decide_eq_true hk.1
          have : k = (k - h * W - h * s) + (h * W + h * s) := by omega
          rw [this]
          exact dvd_add h1 (dvd_add h2 h3)
      have ht2_bit : ∀ r2 < 2 * h, ∀ r3 < D3, t2.testBit (W * r2 + s * r3) = decide (r2 < r3) := by
        intro r2 hr2 r3 hr3
        have hr3W : s * r3 < W := by
          have : (r3 + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s hr3
          unfold W; nlinarith
        unfold t2
        rw [testBit_add_shiftLeft hth_lt]
        by_cases hlt : r2 < h
        · have hidx : W * r2 + s * r3 < h * W := by
            have : (r2 + 1) * W ≤ h * W := Nat.mul_le_mul_right W hlt
            nlinarith
          simp only [hidx, ↓reduceIte]
          exact hth_bit r2 hlt r3 hr3
        · have hge : ¬ W * r2 + s * r3 < h * W := by
            have : h * W ≤ r2 * W := Nat.mul_le_mul_right W (by omega)
            nlinarith
          simp only [hge, ↓reduceIte]
          rw [Nat.testBit_shiftLeft]
          have hsubW : W * r2 + s * r3 - h * W = W * (r2 - h) + s * r3 := by
            have hle : h * W ≤ W * r2 := by rw [mul_comm]; exact Nat.mul_le_mul_left W (by omega)
            rw [Nat.sub_add_comm hle, mul_comm h W, ← Nat.mul_sub_left_distrib]
          rw [hsubW]
          by_cases hr3h : h ≤ r3
          · have hgeS : h * s ≤ W * (r2 - h) + s * r3 := by
              rw [mul_comm h s]
              exact (Nat.mul_le_mul_left s hr3h).trans (Nat.le_add_left _ _)
            have hsubS : W * (r2 - h) + s * r3 - h * s = W * (r2 - h) + s * (r3 - h) := by
              have hle : h * s ≤ s * r3 := by rw [mul_comm]; exact Nat.mul_le_mul_left s hr3h
              rw [Nat.add_sub_assoc hle, mul_comm h s, ← Nat.mul_sub_left_distrib]
            rw [decide_eq_true hgeS, Bool.true_and, hsubS, Nat.testBit_and,
              hth_bit (r2 - h) (by omega) (r3 - h) (by omega),
              hch_keep_bit (r2 - h) (by omega) (r3 - h) (by omega),
              decide_eq_true (by omega : r3 - h < D3 - h), Bool.and_true, decide_eq_decide]
            omega
          · by_cases hr2h : r2 = h
            · subst hr2h
              simp only [Nat.sub_self, mul_zero, zero_add]
              have hltS : ¬ h * s ≤ s * r3 := by
                intro hle; rw [mul_comm] at hle
                exact hr3h (Nat.le_of_mul_le_mul_left hle hs)
              rw [decide_eq_false hltS, Bool.false_and, decide_eq_false (by omega)]
            · have hgeS : h * s ≤ W * (r2 - h) + s * r3 := by
                have h1 : h * s ≤ W := Nat.mul_le_mul_right s hhD
                have h2 : W ≤ W * (r2 - h) := Nat.le_mul_of_pos_right W (by omega)
                omega
              have hsubS : W * (r2 - h) + s * r3 - h * s =
                  W * (r2 - h - 1) + s * (D3 + r3 - h) := by
                have h1 : W * (r2 - h) = W * (r2 - h - 1) + W := by
                  have := mul_add W (r2 - h - 1) 1
                  rw [mul_one, show r2 - h - 1 + 1 = r2 - h by omega] at this
                  exact this
                have h2 : s * (D3 + r3 - h) + h * s = W + s * r3 := by
                  rw [Nat.mul_sub_left_distrib, mul_add, mul_comm h s]
                  have : s * h ≤ s * D3 := Nat.mul_le_mul_left s hhD
                  unfold W; rw [mul_comm D3 s]; omega
                omega
              rw [decide_eq_true hgeS, Bool.true_and, hsubS, Nat.testBit_and,
                hch_keep_bit (r2 - h - 1) (by omega) (D3 + r3 - h) (by omega),
                decide_eq_false (by omega : ¬ D3 + r3 - h < D3 - h), Bool.and_false,
                decide_eq_false (by omega)]
      by_cases he : m % 2 = 0
      · have hbe : (m % 2 == 0) = true := beq_iff_eq.mpr he
        have hm2 : 2 * h = m := by omega
        simp only [hbe, ↓reduceIte]
        rw [← hm2]
        exact ⟨hc2_eq, ht2_lt, ht2_sp, ht2_bit⟩
      · have hbe : (m % 2 == 0) = false := beq_false_of_ne he
        have hm2 : 2 * h + 1 = m := by omega
        simp only [hbe, Bool.false_eq_true, ↓reduceIte]
        obtain ⟨hl_lt, hl_sp, hl_bit⟩ := hrow_shift (2 * h + 1)
        set lastRow := (row1 <<< ((2 * h + 1) * s)) &&& row1
        refine ⟨?_, ?_, ?_, ?_⟩
        · rw [hc2_eq, ← hm2, stripes_add, show stripes W 1 = 1 by simp [stripes],
            Nat.shiftLeft_eq]
        · rw [← hm2, add_mul, one_mul, pow_add, Nat.shiftLeft_eq]
          have hpos : 1 ≤ 2 ^ (2 * h * W) := Nat.two_pow_pos _
          have hle : lastRow ≤ 2 ^ W - 1 := by omega
          nlinarith
        · intro k hk
          rw [testBit_add_shiftLeft ht2_lt] at hk
          split at hk
          · exact ht2_sp k hk
          · have h1 := hl_sp _ hk
            have h2 : s ∣ 2 * h * W := dvd_mul_of_dvd_right (dvd_mul_left s D3) (2 * h)
            have : k = (k - 2 * h * W) + 2 * h * W := by omega
            rw [this]; exact dvd_add h1 h2
        · intro r2 hr2 r3 hr3
          have hr3W : s * r3 < W := by
            have : (r3 + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s hr3
            unfold W; nlinarith
          rw [testBit_add_shiftLeft ht2_lt]
          by_cases hlt : r2 < 2 * h
          · have hidx : W * r2 + s * r3 < 2 * h * W := by
              have : (r2 + 1) * W ≤ 2 * h * W := Nat.mul_le_mul_right W hlt
              nlinarith
            simp only [hidx, ↓reduceIte]
            exact ht2_bit r2 hlt r3 hr3
          · have hr2_eq : r2 = 2 * h := by omega
            subst hr2_eq
            have hge : ¬ W * (2 * h) + s * r3 < 2 * h * W := by rw [mul_comm]; omega
            simp only [hge, ↓reduceIte, show W * (2 * h) + s * r3 - 2 * h * W = s * r3 by
              rw [mul_comm W (2 * h)]; omega]
            rw [hl_bit r3 hr3, decide_eq_decide]
            omega

-- =============================================================================
-- Part B: Unified window (`checkBoth_reject`) and exact (`exact_reject`) lemmas
-- =============================================================================

/-- Unified rejection lemma for every `checkBoth` prefilter (`ok2c`, `ok2d`, `2e`, `2f`, `small`). -/
private lemma checkBoth_reject {E T w aTop kDiff aShared needA1 u0 z l1 X zBits validBits pos : ℕ}
    (hu0 : u0 < 2 ^ E) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (E - w)) (haEq : aTop = u0 >>> (E - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (E - w))
    (hz : z ≤ T) (hcb : checkBoth zBits validBits w aTop kDiff aShared needA1 = true)
    (hval : validBits.testBit (pos + w) = true)
    (hbits : ∀ i < w, zBits.testBit (pos + i) = (((X <<< l1) % 2 ^ E) >>> (E - w)).testBit i)
    (heq : z + X * 2 ^ l1 ≡ u0 [MOD 2 ^ E]) : False := by
  obtain ⟨h0, h1⟩ := Top2p.checkBoth_eq_zero hk hs1 hs2 hcb
  let R := 2 ^ (E - w)
  let v := (X <<< l1) % 2 ^ E
  have hv : v < 2 ^ E := Nat.mod_lt _ (Nat.two_pow_pos E)
  have he : (z + v) % 2 ^ E = u0 := by
    unfold v
    rw [Nat.add_mod_mod, Nat.shiftLeft_eq]
    exact (show (z + X * 2 ^ l1) % 2 ^ E = u0 % 2 ^ E from heq).trans (Nat.mod_eq_of_lt hu0)
  have hr : 0 < R := Nat.two_pow_pos _
  have hr' : R ≤ 2 ^ E := Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _)
  have haDiv : aTop = u0 / R := by rw [haEq, Nat.shiftRight_eq_div_pow]
  have hru : R ≤ u0 := by
    by_contra! hlt
    rw [Nat.div_eq_of_lt hlt] at haDiv
    omega
  have e : z + v = u0 := by
    rcases split_mod hu0 ((hz.trans_lt hT).trans_le hr') hv he with h | h
    · exact h
    · omega
  have killed (target : ℕ) (htarg : target = v / R) (hzero : liveTop zBits target w validBits = 0) :
      False := by
    have hsurv := Top2p.liveTop_survives (v := target) (pos := pos) hval fun i hi => by
      rw [hbits i hi, Nat.shiftRight_eq_div_pow]
      exact congrArg (fun a => a.testBit i) htarg.symm
    rw [hzero, Nat.zero_testBit] at hsurv
    exact Bool.false_ne_true hsurv
  have lo : v / R ≤ u0 / R := Nat.div_le_div_right (by omega)
  have ne : u0 / R ≠ v / R := fun heq => killed aTop (haDiv.trans heq) h0
  rcases h1 with h1 | h1
  · have hmod : T ≤ u0 % R := hneed h1
    have := Nat.div_add_mod u0 R
    have hh : u0 / R ≤ v / R := (Nat.le_div_iff_mul_le hr).mpr (by rw [mul_comm]; omega)
    omega
  · have hi : u0 / R ≤ v / R + 1 := by
      rw [← Nat.add_div_right v hr]
      exact Nat.div_le_div_right (by omega)
    exact killed (aTop - 1) (by omega) h1

/-- Unified exact-fallback rejection lemma: if `0 < z ≤ T < 2^E` and `z + X ≡ u0 [MOD 2^E]`,
then `val = (u0 + M - (X % 2^E)) % 2^E` (with `2^E ∣ M`) equals `z`, contradicting `val = 0 ∨ T < val`. -/
private lemma exact_reject {E T u0 z X val : ℕ}
    (hz0 : 0 < z) (hzT : z ≤ T) (hT : T < 2 ^ E)
    (hval_lt : val < 2 ^ E) (hval_mod : val + X ≡ u0 [MOD 2 ^ E])
    (heq : z + X ≡ u0 [MOD 2 ^ E])
    (hok : decide (val == 0 || T < val) = true) : False := by
  have hz_lt : z < 2 ^ E := hzT.trans_lt hT
  have hzv : z ≡ val [MOD 2 ^ E] := Nat.ModEq.add_right_cancel' X (heq.trans hval_mod.symm)
  have hzeq : z = val := by
    change z % 2 ^ E = val % 2 ^ E at hzv
    rwa [Nat.mod_eq_of_lt hz_lt, Nat.mod_eq_of_lt hval_lt] at hzv
  simp only [decide_eq_true_eq, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hok
  omega

/-- Helper: `(u0 + M - ((X <<< l1) &&& (2^E - 1))) &&& (2^E - 1)` satisfies `val + X * 2^l1 ≡ u0 [MOD 2^E]`. -/
private lemma exact_val_mod {E M u0 X l1 : ℕ} (hdvd : 2 ^ E ∣ M) (hM : 2 ^ E ≤ M) :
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

/-- Helper: bit lookup in a 1D `<<< w` shifted packed array (`s = 2*E + 2`, `mask = stripes s n * (2^E - 1)`). -/
private lemma readBit_1d_shifted {E n w x0 v1 j l1 i : ℕ}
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
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and]
    have hidx : s * j + (E - l1) + i - w = s * j + (E - w + i - l1) := by omega
    rw [hidx, Nat.testBit_and, hmaskBit hj (by omega),
      decide_eq_true (by omega : E - w + i - l1 < E), Bool.and_true, hv1]
    exact PackedTriple.extract hj (by omega) bound
  · rw [decide_eq_false h, Bool.false_and]
    cases j with
    | zero =>
      simp only [mul_zero, zero_add]
      rw [decide_eq_false (by omega : ¬ w ≤ E - l1 + i), Bool.false_and]
    | succ j =>
      have hge : w ≤ s * (j + 1) + (E - l1) + i := by rw [Nat.mul_succ]; omega
      have he : E ≤ s + (E - l1) + i - w := by omega
      have hidx : s * (j + 1) + (E - l1) + i - w = s * j + (s + (E - l1) + i - w) := by
        rw [Nat.mul_succ]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
        hmaskBit (by omega) (by omega), decide_eq_false (not_lt_of_ge he), Bool.and_false]

/-- Helper: bit lookup in a 2D `<<< w` shifted packed rectangle (`s = 2*E + 2`, `W = D3 * s`). -/
private lemma readBit_2d_shifted {E D2 D3 w x0 x1 u2 r2 r3 l1 i : ℕ}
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
  have hs0 : 0 < s := by omega
  have hmaskBit : ∀ {a b e : ℕ}, a < D2 → b < D3 → e < s →
      rectMask.testBit (W * a + s * b + e) = decide (e < E) := by
    intro a b e ha hb he
    have hltE : 2 ^ E - 1 < 2 ^ s := by
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ s by omega)
      have := Nat.two_pow_pos E; omega
    have hrow_lt : stripes s D3 * (2 ^ E - 1) < 2 ^ W := stripes_mul_lt hltE
    have hcol_lt : s * b + e < W := by
      have : (b + 1) * s ≤ D3 * s := Nat.mul_le_mul_right s hb
      unfold W; nlinarith
    rw [Nat.add_assoc, stripes_mul_testBit ha hcol_lt hrow_lt,
      stripes_mul_testBit hb he hltE, Nat.testBit_two_pow_sub_one]
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and]
  dsimp only [zBits]
  rw [Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ E - w + i
  · have hge : w ≤ W * r2 + s * r3 + (E - l1) + i := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and]
    have hidx : W * r2 + s * r3 + (E - l1) + i - w = W * r2 + s * r3 + (E - w + i - l1) := by omega
    rw [hidx, Nat.testBit_and, hmaskBit hr2 hr3 (by omega),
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
        have he : E ≤ s + (E - l1) + i - w := by omega
        have hidx : W * (r2 + 1) + s * 0 + (E - l1) + i - w =
            W * r2 + s * (D3 - 1) + (s + (E - l1) + i - w) := by
          have h1 : W * (r2 + 1) = W * r2 + W := by rw [Nat.mul_succ]
          have h2 : s * (D3 - 1) + s = W := by
            have := mul_add s (D3 - 1) 1
            rw [mul_one, show D3 - 1 + 1 = D3 by omega, mul_comm] at this
            exact this.symm
          omega
        rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
          hmaskBit (by omega) (by omega) (by omega), decide_eq_false (not_lt_of_ge he), Bool.and_false]
    | succ r3 =>
      have hge : w ≤ W * r2 + s * (r3 + 1) + (E - l1) + i := by rw [Nat.mul_succ]; omega
      have he : E ≤ s + (E - l1) + i - w := by omega
      have hidx : W * r2 + s * (r3 + 1) + (E - l1) + i - w =
          W * r2 + s * r3 + (s + (E - l1) + i - w) := by rw [Nat.mul_succ]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
        hmaskBit hr2 (by omega) (by omega), decide_eq_false (not_lt_of_ge he), Bool.and_false]

/-- Helper: bit lookup in a single-lane `<<< w` shifted value `x0 <<< w` (for Subcase 2c). -/
private lemma readBit_0d_shifted {E w x0 l1 i : ℕ}
    (hl' : l1 ≤ E) (hw : w ≤ E) (hi : i < w) :
    (x0 <<< w).testBit ((E - l1) + i) = (((x0 <<< l1) % 2 ^ E) >>> (E - w)).testBit i := by
  have hdi : E - w + i < E := by omega
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and,
    Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  by_cases h : l1 ≤ E - w + i
  · have hge : w ≤ E - l1 + i := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and,
      show E - l1 + i - w = E - w + i - l1 by omega]
  · have hlt : ¬ w ≤ E - l1 + i := by omega
    rw [decide_eq_false hlt, decide_eq_false h, Bool.false_and, Bool.false_and]

-- =============================================================================
-- Part C: Soundness of Case 1 (`smallQuadRect`) and Subcases 2a–2f
-- =============================================================================

private lemma zero_term4 {p s u e : ℕ} (hu : 2 ^ s ∣ u) (he : p ≤ s + e) :
    u * 2 ^ e ≡ 0 [MOD 2 ^ p] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  apply dvd_trans (pow_dvd_pow 2 he)
  rw [pow_add]
  exact Nat.mul_dvd_mul_right hu _

/-- Algebraic rearrangement from `quad_condition` to the `(x0, x1, u2)` shift form. -/
private lemma rearrange_quad {E u0 u1 u2 x0 x1 z q1 d2 d3 : ℕ}
    (hx0 : x0 + u1 ≡ u0 [MOD 2 ^ E]) (hx1 : x1 + u2 ≡ u1 [MOD 2 ^ E])
    (heq : z + u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) [MOD 2 ^ E]) :
    z + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 ≡ u0 [MOD 2 ^ E] := by
  have h1 : (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 + u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) =
      (x0 + u1) * 2 ^ q1 + (x1 + u2) * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) := by
    rw [pow_add, pow_add]; ring
  have h2 : (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2)) ≡
      u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) [MOD 2 ^ E] := by
    rw [← add_assoc, h1]
    exact ((hx0.mul_right _).add (hx1.mul_right _)).add_right _
  have h3 : (z + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1) + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2)) ≡
      u0 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2)) [MOD 2 ^ E] := by
    calc
      (z + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1) + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2))
          = z + ((x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2))) := by ring
      _ ≡ z + (u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3)) [MOD 2 ^ E] := h2.add_left z
      _ = z + u0 * 2 ^ q1 + u1 * 2 ^ (q1 + d2) + u2 * 2 ^ (q1 + d3) := by ring
      _ ≡ u0 + u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2) [MOD 2 ^ E] := heq
      _ = u0 + (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2)) := by ring
  exact Nat.ModEq.add_right_cancel' (u1 * 2 ^ q1 + u2 * 2 ^ (q1 + d2)) h3

/-- Helper: `((a + M - b) &&& (2^E - 1)) + b ≡ a [MOD 2^E]` whenever `b ≤ M` and `2^E ∣ M`. -/
private lemma sub_mod_add {E M a b : ℕ} (hb : b ≤ M) (hd : 2 ^ E ∣ M) :
    ((a + M - b) &&& (2 ^ E - 1)) + b ≡ a [MOD 2 ^ E] := by
  rw [Nat.and_two_pow_sub_one_eq_mod]
  calc
    (a + M - b) % 2 ^ E + b ≡ (a + M - b) + b [MOD 2 ^ E] := (Nat.mod_modEq _ _).add_right b
    _ = a + M := Nat.sub_add_cancel (by omega)
    _ ≡ a [MOD 2 ^ E] := by
          simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr hd).add_left a

private lemma smallQuadExact_sound {D L T u0 u1 u2 z q1 q2 q3 : ℕ}
    (hu0 : u0 < 2 ^ (D + L)) (hu1 : u1 < 2 ^ (D + L))
    (hz0 : 0 < z) (hzT : z ≤ T) (hT : T < 2 ^ (D + 3))
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq3L : q3 < L)
    (heq : z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ (D + q3)])
    (hok : smallQuadExact D L T u0 u1 u2 = true) : False := by
  simp only [smallQuadExact, List.all_eq_true, List.mem_range] at hok
  have h1 := hok (q3 - 3) (by omega) (q2 - 2) (by omega) (q1 - 1) (by omega)
  rw [show q3 - 3 + 3 = q3 by omega, show q2 - 2 + 2 = q2 by omega,
    show q1 - 1 + 1 = q1 by omega] at h1
  set E := D + q3
  set M := 1 <<< (D + L)
  have hM_eq : M = 2 ^ (D + L) := by unfold M; rw [Nat.shiftLeft_eq, one_mul]
  have hdvd : 2 ^ E ∣ M := by rw [hM_eq]; exact pow_dvd_pow 2 (by omega)
  have hME : 2 ^ E ≤ M := Nat.le_of_dvd (by rw [hM_eq]; exact Nat.two_pow_pos _) hdvd
  set maskE := (1 <<< E) - 1
  have hmaskE : maskE = 2 ^ E - 1 := by unfold maskE; rw [Nat.shiftLeft_eq, one_mul]
  set d1 := u1 + M - u0
  set d2 := u2 + M - u1
  set base3 := (u0 + M - ((u2 <<< q3) &&& maskE)) &&& maskE
  set base2 := (base3 + ((d2 <<< q2) &&& maskE)) &&& maskE
  set val := (base2 + ((d1 <<< q1) &&& maskE)) &&& maskE
  have hval_lt : val < 2 ^ E := by
    unfold val; rw [hmaskE, Nat.and_two_pow_sub_one_eq_mod]
    exact Nat.mod_lt _ (Nat.two_pow_pos E)
  have hb3_mod : base3 + u2 * 2 ^ q3 ≡ u0 [MOD 2 ^ E] := by
    unfold base3; rw [hmaskE]; exact (exact_val_mod hdvd hME).2
  have hd1_mod : d1 + u0 ≡ u1 [MOD 2 ^ E] := by
    unfold d1
    rw [Nat.sub_add_cancel (by rw [hM_eq]; omega)]
    simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr hdvd).add_left u1
  have hd2_mod : d2 + u1 ≡ u2 [MOD 2 ^ E] := by
    unfold d2
    rw [Nat.sub_add_cancel (by rw [hM_eq]; omega)]
    simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr hdvd).add_left u2
  have hval_mod : val + (u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3) ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ E] := by
    have hval1 : val ≡ base3 + d2 * 2 ^ q2 + d1 * 2 ^ q1 [MOD 2 ^ E] := by
      unfold val base2
      rw [hmaskE, Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
        Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
        Nat.shiftLeft_eq, Nat.shiftLeft_eq]
      exact (Nat.mod_modEq _ _).trans (((Nat.mod_modEq _ _).trans
        ((Nat.mod_modEq _ _).add_left base3)).add (Nat.mod_modEq _ _))
    calc
      val + (u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3)
          ≡ (base3 + d2 * 2 ^ q2 + d1 * 2 ^ q1) + (u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3) [MOD 2 ^ E] :=
            hval1.add_right _
      _ = (base3 + u2 * 2 ^ q3) + (d1 + u0) * 2 ^ q1 + (d2 + u1) * 2 ^ q2 := by ring
      _ ≡ u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ E] :=
            (hb3_mod.add (hd1_mod.mul_right _)).add (hd2_mod.mul_right _)
  have heq' : z + (u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3) ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ E] := by
    rw [← add_assoc, ← add_assoc]; exact heq
  have hTE : T < 2 ^ E := hT.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  exact exact_reject hz0 hzT hTE hval_lt hval_mod heq' h1

private lemma smallQuadRect_sound {D L T bT wSm aSm kSm aSmSh needA1Sm u0 u1 u2 z q1 q2 q3 : ℕ}
    {useSm : Bool}
    (hu0 : u0 < 2 ^ (D + L)) (hu1 : u1 < 2 ^ (D + L))
    (hz0 : 0 < z) (hzT : z ≤ T) (hTD : T < 2 ^ D) (hTbT : T < 2 ^ bT)
    (hwSm_eq : wSm = D + 3 - bT)
    (haSm_eq : aSm = (u0 &&& (2 ^ (D + 3) - 1)) >>> bT)
    (hs1 : aSm >>> kSm = aSmSh)
    (hneed : needA1Sm = 0 → T ≤ u0 % 2 ^ bT)
    (huse : useSm = true → 3 < L ∧ L ≤ D + 5 ∧ bT ≤ D + 3 ∧ 8 ≤ wSm ∧ wSm ≤ D + 3 ∧
      1 < aSm ∧ kSm ≤ wSm ∧ (aSm - 1) >>> kSm = aSmSh)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3) (hq3L : q3 < L)
    (heq : z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
      u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ (D + q3)]) :
    let eSm := D + 3
    let maskSm := 2 ^ eSm - 1
    let sSm := 2 * eSm + 2
    let d3sm := L - 2
    let d2sm := L - 3
    let Wsm := d3sm * sSm
    let rowSsm := if useSm then fastStripes sSm d3sm else 0
    let rowS1sm := if useSm then fastStripes (sSm + 1) d3sm else 0
    let triPair := if useSm then triAuxSafe sSm Wsm d3sm rowSsm (d2sm.log2 + 1) d2sm else (0, 0)
    let triSm := triPair.1
    let colWsm := triPair.2
    let colW1sm := if useSm then fastStripes (Wsm + 1) d2sm else 0
    let maskRectSm := colWsm * (rowSsm * maskSm)
    let smValid := (triSm * (((2 ^ (L - 3)) - 1) <<< (eSm - (L - 3)))) <<< wSm
    smallQuadRect D L T wSm aSm kSm aSmSh needA1Sm maskSm
      rowSsm rowS1sm colWsm colW1sm maskRectSm smValid u0 u1 u2 useSm = true → False := by
  intro eSm maskSm sSm d3sm d2sm Wsm rowSsm rowS1sm triPair triSm colWsm colW1sm maskRectSm smValid hok
  have hT3 : T < 2 ^ eSm := hTD.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  cases huse_b : useSm
  · simp only [smallQuadRect, huse_b, Bool.not_false, ↓reduceIte] at hok
    exact smallQuadExact_sound hu0 hu1 hz0 hzT hT3 hq1 hq12 hq23 hq3L heq hok
  · simp only [smallQuadRect, huse_b, Bool.not_true, Bool.false_eq_true, ↓reduceIte] at hok
    split at hok
    · rename_i hcb
      obtain ⟨h3L, hLe, hbT_le, _, hwSm_le, haSm1, hkSm, hs2⟩ := huse huse_b
      have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
      have hMsm : (1 <<< eSm) = 2 ^ eSm := hsh eSm
      set u0m := u0 &&& maskSm
      set u1m := u1 &&& maskSm
      set u2m := u2 &&& maskSm
      have hu0m_lt : u0m < 2 ^ eSm := by
        unfold u0m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      have hu1m_lt : u1m < 2 ^ eSm := by
        unfold u1m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      have hu2m_lt : u2m < 2 ^ eSm := by
        unfold u2m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      set x0 := (u0 + 2 ^ eSm - u1m) &&& maskSm
      set x1 := (u1 + 2 ^ eSm - u2m) &&& maskSm
      have hx0_lt : x0 < 2 ^ eSm := by
        unfold x0 maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      have hx1_lt : x1 < 2 ^ eSm := by
        unfold x1 maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
      have hrowS_eq : rowSsm = stripes sSm d3sm := by
        unfold rowSsm; simp only [huse_b, ↓reduceIte, fastStripes_eq]
      have hrowS1_eq : rowS1sm = stripes (sSm + 1) d3sm := by
        unfold rowS1sm; simp only [huse_b, ↓reduceIte, fastStripes_eq]
      have hcolW1_eq : colW1sm = stripes (Wsm + 1) d2sm := by
        unfold colW1sm; simp only [huse_b, ↓reduceIte, fastStripes_eq]
      have htri_spec := triAuxSafe_spec (s := sSm) (D3 := d3sm) (by omega)
        (d2sm.log2 + 1) d2sm (by omega) (lt_two_pow_log2_succ d2sm)
      dsimp only at htri_spec
      have htri_eq : triPair = triAuxSafe sSm Wsm d3sm (stripes sSm d3sm) (d2sm.log2 + 1) d2sm := by
        unfold triPair; simp only [huse_b, ↓reduceIte, hrowS_eq]
      rw [← htri_eq] at htri_spec
      obtain ⟨hcolW_eq, _, htri_sp, htri_bit⟩ := htri_spec
      set d2 := q2 - q1
      set d3 := q3 - q1
      set r2 := d2 - 1
      set r3 := d3 - 1
      have hr2 : r2 < d2sm := by omega
      have hr3 : r3 < d3sm := by omega
      have hr23 : r2 < r3 := by omega
      have hbound : ∀ a < d2sm, ∀ b < d3sm, x0 + 2 * x1 * 2 ^ a + 2 * u2m * 2 ^ b < 2 ^ sSm := by
        intro a ha b hb
        have h1 : 2 * x1 * 2 ^ a ≤ 2 ^ eSm * 2 ^ eSm := by
          have ha' : 2 * 2 ^ a ≤ 2 ^ eSm := by
            rw [← pow_succ']
            exact Nat.pow_le_pow_right (by decide) (by omega)
          calc 2 * x1 * 2 ^ a = x1 * (2 * 2 ^ a) := by ring
            _ ≤ 2 ^ eSm * 2 ^ eSm := Nat.mul_le_mul hx1_lt.le ha'
        have h2 : 2 * u2m * 2 ^ b ≤ 2 ^ eSm * 2 ^ eSm := by
          have hb' : 2 * 2 ^ b ≤ 2 ^ eSm := by
            rw [← pow_succ']
            exact Nat.pow_le_pow_right (by decide) (by omega)
          calc 2 * u2m * 2 ^ b = u2m * (2 * 2 ^ b) := by ring
            _ ≤ 2 ^ eSm * 2 ^ eSm := Nat.mul_le_mul hu2m_lt.le hb'
        have hpow : 2 ^ sSm = 4 * (2 ^ eSm * 2 ^ eSm) := by
          unfold sSm; rw [pow_add, two_mul, pow_add]; ring
        have hpos : 0 < 2 ^ eSm := Nat.two_pow_pos _
        have hpos2 : 2 ^ eSm ≤ 2 ^ eSm * 2 ^ eSm := Nat.le_mul_of_pos_right _ hpos
        nlinarith
      -- Project congruence modulo 2^eSm
      have heq_sm : z + (x0 + 2 * x1 * 2 ^ r2 + 2 * u2m * 2 ^ r3) * 2 ^ q1 ≡ u0m [MOD 2 ^ eSm] := by
        have hdiv3 : 2 ^ eSm ∣ 2 ^ (D + q3) := pow_dvd_pow 2 (by omega)
        have hq := heq.of_dvd hdiv3
        have hu0_m : u0m ≡ u0 [MOD 2 ^ eSm] := by
          unfold u0m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq u0 _
        have hu1_m : u1m ≡ u1 [MOD 2 ^ eSm] := by
          unfold u1m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq u1 _
        have hu2_m : u2m ≡ u2 [MOD 2 ^ eSm] := by
          unfold u2m maskSm; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_modEq u2 _
        have hx0_m : x0 + u1m ≡ u0m [MOD 2 ^ eSm] :=
          (sub_mod_add hu1m_lt.le (dvd_refl _)).trans hu0_m.symm
        have hx1_m : x1 + u2m ≡ u1m [MOD 2 ^ eSm] :=
          (sub_mod_add hu2m_lt.le (dvd_refl _)).trans hu1_m.symm
        have hq' : z + u0m * 2 ^ q1 + u1m * 2 ^ (q1 + d2) + u2m * 2 ^ (q1 + d3) ≡
            u0m + u1m * 2 ^ q1 + u2m * 2 ^ (q1 + d2) [MOD 2 ^ eSm] := by
          rw [show q1 + d2 = q2 by omega, show q1 + d3 = q3 by omega]
          have hL := (((Nat.ModEq.refl z).add (hu0_m.mul_right (2 ^ q1))).add
            (hu1_m.mul_right (2 ^ q2))).add (hu2_m.mul_right (2 ^ q3))
          have hR := (hu0_m.add (hu1_m.mul_right (2 ^ q1))).add (hu2_m.mul_right (2 ^ q2))
          exact hL.trans (hq.trans hR.symm)
        have hre := rearrange_quad hx0_m hx1_m hq'
        have h2r2 : 2 * x1 * 2 ^ r2 = x1 * 2 ^ d2 := by
          rw [mul_comm 2 x1, mul_assoc, ← pow_succ', show r2 + 1 = d2 by omega]
        have h2r3 : 2 * u2m * 2 ^ r3 = u2m * 2 ^ d3 := by
          rw [mul_comm 2 u2m, mul_assoc, ← pow_succ', show r3 + 1 = d3 by omega]
        rw [h2r2, h2r3]; exact hre
      have hbT_sub : eSm - wSm = bT := by omega
      have hneed_sm : needA1Sm = 0 → T ≤ u0m % 2 ^ (eSm - wSm) := by
        intro h0
        have := hneed h0
        have hdiv : 2 ^ bT ∣ 2 ^ eSm := pow_dvd_pow 2 hbT_le
        have hmod : u0m % 2 ^ bT = u0 % 2 ^ bT := by
          unfold u0m maskSm
          rw [Nat.and_two_pow_sub_one_eq_mod, Nat.mod_mod_of_dvd u0 hdiv]
        rw [hbT_sub, hmod]; exact this
      -- Verify valid bit at pos + wSm
      set pos := Wsm * r2 + sSm * r3 + (eSm - q1)
      have hval : smValid.testBit (pos + wSm) = true := by
        unfold smValid
        rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : wSm ≤ pos + wSm),
          Bool.true_and, Nat.add_sub_cancel]
        set unit := ((2 ^ (L - 3)) - 1) <<< (eSm - (L - 3))
        have hunit_lt : unit < 2 ^ sSm := by
          unfold unit; rw [Nat.shiftLeft_eq]
          have h1 : (2 ^ (L - 3) - 1) * 2 ^ (eSm - (L - 3)) < 2 ^ eSm := by
            have := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos (L - 3)) Nat.zero_lt_one)
              (Nat.two_pow_pos (eSm - (L - 3)))
            rwa [← pow_add, show L - 3 + (eSm - (L - 3)) = eSm by omega] at this
          exact h1.trans (Nat.pow_lt_pow_right (by decide) (by omega))
        have hpos_eq : pos = sSm * (d3sm * r2 + r3) + (eSm - q1) := by
          unfold pos Wsm; ring
        rw [hpos_eq, sparse_mul_testBit (by omega) hunit_lt triPair.1 htri_sp (d3sm * r2 + r3)
          (eSm - q1) (by omega)]
        have htri_b : triPair.1.testBit (sSm * (d3sm * r2 + r3)) = true := by
          rw [show sSm * (d3sm * r2 + r3) = Wsm * r2 + sSm * r3 by unfold Wsm; ring,
            htri_bit r2 hr2 r3 hr3, decide_eq_true hr23]
        rw [htri_b, Bool.true_and]
        unfold unit
        rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : eSm - (L - 3) ≤ eSm - q1),
          Bool.true_and, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
      -- Verify zBits at pos + i
      rw [hMsm] at hcb
      change checkBoth
        (((colWsm * (rowSsm * x0 + rowS1sm * (u2m <<< 1)) + colW1sm * (rowSsm * (x1 <<< 1))) &&&
          maskRectSm) <<< wSm) smValid wSm aSm kSm aSmSh needA1Sm = true at hcb
      have hbits : ∀ i < wSm,
          (((colWsm * (rowSsm * x0 + rowS1sm * (u2m <<< 1)) + colW1sm * (rowSsm * (x1 <<< 1))) &&&
            maskRectSm) <<< wSm).testBit (pos + i) =
          ((((x0 + 2 * x1 * 2 ^ r2 + 2 * u2m * 2 ^ r3) <<< q1) % 2 ^ eSm) >>> (eSm - wSm)).testBit i := by
        intro i hi
        unfold maskRectSm colWsm
        rw [hcolW_eq, hrowS_eq, hrowS1_eq, hcolW1_eq]
        exact readBit_2d_shifted hr2 hr3 hq1 (by omega) hwSm_le hi hbound
      exact checkBoth_reject hu0m_lt haSm1 hkSm (hbT_sub ▸ hTbT)
        (hbT_sub ▸ haSm_eq) hs1 hs2 hneed_sm hzT hcb hval hbits heq_sm
    · exact smallQuadExact_sound hu0 hu1 hz0 hzT hT3 hq1 hq12 hq23 hq3L heq hok

private lemma check2eRect_sound {p T w aTop kDiff aShared needA1 u0 x0 x1 s2 d2hi z q1 d2 : ℕ}
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (hx1 : x1 < 2 ^ p)
    (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u0 >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (p - w))
    (hz : z ≤ T) (hq1 : 1 ≤ q1) (hd2 : 1 ≤ d2) (hd2_lt : d2 ≤ d2hi)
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
      have : vUnit * 2 ^ a < 2 ^ p * 2 ^ p := Nat.mul_lt_mul_of_lt_of_lt hvu_lt ha'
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
    intro i hi
    rw [← h2j]
    exact readBit_1d_shifted hj hq1 (by omega) hw hi hbound
  exact checkBoth_reject hu0 haTop hk hT haEq hs1 hs2 hneed hz hok hval hbits heq

private lemma check2fRect_sound {p T w aTop kDiff aShared needA1 u0 x0 x1 u2 s2 d2hi d3hi z q1 d2 d3 : ℕ}
    (hu0 : u0 < 2 ^ p) (hx0 : x0 < 2 ^ p) (hx1 : x1 < 2 ^ p) (hu2 : u2 < 2 ^ p)
    (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u0 >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ (p - w))
    (hz : z ≤ T) (hq1 : 1 ≤ q1) (hd2 : 1 ≤ d2) (hd23 : d2 < d3)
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
    (d2hi.log2 + 1) d2hi hd23hi (lt_two_pow_log2_succ d2hi)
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
      rw [hpe, sparse_mul_testBit (by omega) hlt triPair.1 htri_sp (d3hi * r2 + r3) (p - q1) (by omega)]
      rw [show s * (d3hi * r2 + r3) = W * r2 + s * r3 by unfold W; ring,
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
      have : vUnit * 2 ^ a < 2 ^ p * 2 ^ p := Nat.mul_lt_mul_of_lt_of_lt hvu_lt ha'
      nlinarith
    have hrow_lt : stripes (s + 1) d3hi * vUnit < 2 ^ W := by
      have : stripes (s + 1) d3hi * vUnit = lanes s d3hi 0 vUnit := by simp [lanes]
      rw [this]; exact lanes_lt hvb
    have hcol_lt : s * r3 + (p - q1) < W := by
      have h1 : (r3 + 1) * s ≤ d3hi * s := Nat.mul_le_mul_right s hr3
      have h2 : p - q1 < s := by omega
      have h3 : s * r3 + s = (r3 + 1) * s := by ring
      unfold W; omega
    rw [show pos = W * r2 + (s * r3 + (p - q1)) by unfold pos; ring]
    rw [hcolW_eq, stripes_mul_testBit hr2 hcol_lt hrow_lt]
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
    intro i hi
    rw [hcolW_eq, ← h2r2, ← h2r3]
    exact readBit_2d_shifted hr2 hr3 hq1 (by omega) hw hi hbound
  exact checkBoth_reject hu0 haTop hk hT haEq hs1 hs2 hneed hz hok hval hbits heq

-- =============================================================================
-- Part D: `loopM2R_sound`, `loopM1R_sound`, `QuadGroupCleared`, `certify_quad_upper`
-- =============================================================================

private lemma loopM2R_sound {B D L p T bT w aTop kDiff aShared needA1
    wSm aSm kSm aSmSh needA1Sm u0 u1 m1 g1max logC0_3m1 a b z q1 q2 q3 m2 : ℕ}
    {useSm : Bool}
    (hp : p = D + L) (hTD : T < 2 ^ D) (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (hu0 : u0 < 2 ^ p) (hu1 : u1 < 2 ^ p)
    (haTop : 1 < aTop) (hk : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ bT)
    (hwSm_eq : wSm = D + 3 - bT)
    (haSm_eq : aSm = (u0 &&& (2 ^ (D + 3) - 1)) >>> bT)
    (hs1Sm : aSm >>> kSm = aSmSh)
    (hneedSm : needA1Sm = 0 → T ≤ u0 % 2 ^ bT)
    (huse : useSm = true → 3 < L ∧ L ≤ D + 5 ∧ bT ≤ D + 3 ∧ 8 ≤ wSm ∧ wSm ≤ D + 3 ∧
      1 < aSm ∧ kSm ≤ wSm ∧ (aSm - 1) >>> kSm = aSmSh)
    (hz0 : 0 < z) (hzT : z ≤ T)
    (hq1 : 1 ≤ q1) (hq12 : q1 < q2) (hq23 : q2 < q3)
    (hg1_eq : g1max = (B - b) + (485 * b + 305) / 306 - m1)
    (hlog_eq : logC0_3m1 = (B - b) + (485 * (b + m1) + 305) / 306)
    (hG1 : q1 + m1 ≤ (B - b) + (485 * b + 305) / 306)
    (hG2 : q2 + (m1 + m2) ≤ (B - b) + (485 * (b + m1) + 305) / 306 + 1)
    (hG3 : q3 + D ≤ (B - b) + (485 * (b + (m1 + m2)) + 305) / 306 + 2)
    (hcase : q3 < L ∨ m1 + m2 + q2 < p)
    (hres : ∀ E u2, E ≤ D + min q3 L → 3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ E] →
      z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡ u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ E]) :
    ∀ rem m2c u2,
      m2c ≤ m2 → m2 < m2c + rem → m1 + m2c + rem ≤ p + 1 →
      u2 < 2 ^ p → 2 ^ (m1 + m2c) ∣ u2 →
      3 ^ (a + m1 + m2c) * u2 ≡ 2 ^ (m1 + m2c) [MOD 2 ^ p] →
      let s := 2 * p + 2
      let eSm := D + 3
      let maskSm := 2 ^ eSm - 1
      let sSm := 2 * eSm + 2
      let d3sm := L - 2
      let d2sm := L - 3
      let Wsm := d3sm * sSm
      let rowSsm := if useSm then fastStripes sSm d3sm else 0
      let rowS1sm := if useSm then fastStripes (sSm + 1) d3sm else 0
      let (triSm, colWsm) := if useSm then triAuxSafe sSm Wsm d3sm rowSsm (d2sm.log2 + 1) d2sm else (0, 0)
      let colW1sm := if useSm then fastStripes (Wsm + 1) d2sm else 0
      let maskRectSm := colWsm * (rowSsm * maskSm)
      let smValid := (triSm * (((2 ^ (L - 3)) - 1) <<< (eSm - (L - 3)))) <<< wSm
      loopM2R B D L p (2 ^ p) (2 ^ p - 1) s (fastStripes s p) (fastStripes (s + 1) p) T w
        aTop kDiff aShared needA1 wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm
        colW1sm maskRectSm smValid u0 u1 m1 g1max logC0_3m1 b (p % 2 == 0) useSm rem m2c u2 = true →
      False := by
  intro rem
  induction rem with
  | zero => intro m2c _ hlo hhi; omega
  | succ rem ih =>
    intro m2c u2 hlo hhi hlim hu2 hu2_dvd hu2_mod
    dsimp only
    intro hloop
    simp only [loopM2R, Bool.and_eq_true] at hloop
    obtain ⟨hok, hnext⟩ := hloop
    by_cases heq : m2 = m2c
    · subst heq
      set s2 := m1 + m2
      have hskip : (decide (logC0_3m1 + 1 < s2 + 2) ||
          decide ((B - b) + (485 * (b + s2) + 305) / 306 + 2 < D + 3)) = false := by
        simp; omega
      simp only [hskip, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true, Bool.or_eq_true] at hok
      obtain ⟨⟨hsm, heOk⟩, hfOk⟩ := hok
      by_cases hq3L : q3 < L
      · have hE : D + q3 ≤ D + min q3 L := by omega
        have hdiv : 2 ^ (D + q3) ∣ 2 ^ p := pow_dvd_pow 2 (by omega)
        have hcong := hres (D + q3) u2 hE (hu2_mod.of_dvd hdiv)
        exact smallQuadRect_sound (hp ▸ hu0) (hp ▸ hu1) hz0 hzT hTD hTbT hwSm_eq
          haSm_eq hs1Sm hneedSm huse hq1 hq12 hq23 hq3L hcong hsm
      · have hs2q2 : s2 + q2 < p := by rcases hcase with h | h; exact False.elim (hq3L h); exact h
        have hcong : z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
            u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ p] :=
          hres p u2 (by omega) hu2_mod
        set d2 := q2 - q1
        set d3 := q3 - q1
        set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
        set x1 := (u1 + 2 ^ p - u2) &&& (2 ^ p - 1)
        have hx0_lt : x0 < 2 ^ p := by
          unfold x0; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
        have hx1_lt : x1 < 2 ^ p := by
          unfold x1; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
        have hfull : z + (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
          have hx0m : x0 + u1 ≡ u0 [MOD 2 ^ p] := sub_mod_add hu1.le (dvd_refl _)
          have hx1m : x1 + u2 ≡ u1 [MOD 2 ^ p] := sub_mod_add hu2.le (dvd_refl _)
          rw [show q2 = q1 + d2 by omega, show q3 = q1 + d3 by omega] at hcong
          exact rearrange_quad hx0m hx1m hcong
        have hpw : p - w = bT := by omega
        by_cases hs2q3 : s2 + q3 < p
        · -- Subcase 2f
          have hd3_lt : d3 ≤ min (p - s2 - 2) ((B - b) + (485 * (b + s2) + 305) / 306 + 2 - D - 1) := by omega
          have hd2_lt : d2 ≤ min (min (p - s2 - 2) ((B - b) + (485 * (b + s2) + 305) / 306 + 2 - D - 1) - 1)
              (logC0_3m1 + 1 - s2 - 1) := by omega
          rcases hfOk with hfast | hexact
          · have hgt : p > s2 + 2 := by omega
            have hd3_gt1 : min (p - s2 - 2) ((B - b) + (485 * (b + s2) + 305) / 306 + 2 - D - 1) > 1 := by omega
            simp only [hgt, ↓reduceIte, hd3_gt1] at hfast
            exact check2fRect_sound (d2 := d2) (d3 := d3) hu0 hx0_lt hx1_lt hu2 (by omega) haTop hk
              (hpw ▸ hTbT) (hpw ▸ haEq) hs1 hs2 (hpw ▸ hneed) hzT hq1 (by omega) (by omega)
              hd2_lt hd3_lt (by omega) (by omega) (by omega) hfull hfast
          · simp only [exact2f, List.all_eq_true, List.mem_range] at hexact
            have hx := hexact (d2 - 1) (by omega) (d3 - d2 - 1) (by omega) (q1 - 1) (by omega)
            rw [show d2 - 1 + 1 = d2 by omega, show d2 + 1 + (d3 - d2 - 1) = d3 by omega,
              show q1 - 1 + 1 = q1 by omega] at hx
            have hM : (1 <<< p) = 2 ^ p := by rw [Nat.shiftLeft_eq, one_mul]
            rw [hM] at hx
            set X := (((x0 + ((x1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)) +
              ((u2 <<< d3) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
            have hX_mod : X ≡ x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3 [MOD 2 ^ p] := by
              unfold X
              rw [Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
                Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod,
                Nat.shiftLeft_eq, Nat.shiftLeft_eq]
              exact (Nat.mod_modEq _ _).trans (((Nat.mod_modEq _ _).trans
                ((Nat.mod_modEq _ _).add_left x0)).add (Nat.mod_modEq _ _))
            have hv := exact_val_mod (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
            have hfull' : z + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
              ((hX_mod.mul_right (2 ^ q1)).add_left z).trans hfull
            exact exact_reject hz0 hzT (hTbT.trans_le (Nat.pow_le_pow_right (by decide) hbTp))
              hv.1 hv.2 hfull' hx
        · -- Subcase 2e: `s2 + q3 ≥ p`, so `u2 * 2^q3 ≡ 0 [MOD 2^p]`
          have hu2_zero : u2 * 2 ^ (q1 + d3) ≡ 0 [MOD 2 ^ p] :=
            zero_term4 hu2_dvd (by omega)
          have h2e : z + (x0 + x1 * 2 ^ d2) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
            have hsplit : (x0 + x1 * 2 ^ d2 + u2 * 2 ^ d3) * 2 ^ q1 =
                (x0 + x1 * 2 ^ d2) * 2 ^ q1 + u2 * 2 ^ (q1 + d3) := by rw [pow_add]; ring
            rw [hsplit, ← add_assoc] at hfull
            have h0 := hu2_zero.add_left (z + (x0 + x1 * 2 ^ d2) * 2 ^ q1)
            rw [add_zero] at h0
            exact h0.symm.trans hfull
          rcases heOk with hfast | hexact
          · have hgt : p > s2 + 2 := by omega
            simp only [hgt, ↓reduceIte] at hfast
            exact check2eRect_sound (d2 := d2) hu0 hx0_lt hx1_lt (by omega) haTop hk (hpw ▸ hTbT)
              (hpw ▸ haEq) hs1 hs2 (hpw ▸ hneed) hzT hq1 (by omega) (by omega)
              (by omega) (by omega) h2e hfast
          · simp only [exact2e, List.all_eq_true, List.mem_range] at hexact
            have hx := hexact (d2 - 1) (by omega) (q1 - 1) (by omega)
            rw [show d2 - 1 + 1 = d2 by omega, show q1 - 1 + 1 = q1 by omega] at hx
            have hM : (1 <<< p) = 2 ^ p := by rw [Nat.shiftLeft_eq, one_mul]
            rw [hM] at hx
            set X := (x0 + ((x1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
            have hX_mod : X ≡ x0 + x1 * 2 ^ d2 [MOD 2 ^ p] := by
              unfold X
              rw [Nat.and_two_pow_sub_one_eq_mod, Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
              exact (Nat.mod_modEq _ _).trans ((Nat.mod_modEq _ _).add_left x0)
            have hv := exact_val_mod (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
            have h2e' : z + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
              ((hX_mod.mul_right (2 ^ q1)).add_left z).trans h2e
            exact exact_reject hz0 hzT (hTbT.trans_le (Nat.pow_le_pow_right (by decide) hbTp))
              hv.1 hv.2 h2e' (by simpa only [X, x0, x1] using hx)
    · have hstep_lt : m1 + m2c < p := by omega
      have hsc := Top2p.stepC_sound (a := a) (m := m1 + m2c) hstep_lt hu2_dvd
        (by rw [show a + (m1 + m2c) = a + m1 + m2c by omega]; exact hu2_mod)
      exact ih (m2c + 1) (stepC p (2 ^ p - 1) (p % 2 == 0) u2)
        (by omega) (by omega) (by omega) hsc.1
        (by rw [show m1 + (m2c + 1) = m1 + m2c + 1 by omega]; exact hsc.2.1)
        (by rw [show a + m1 + (m2c + 1) = a + (m1 + m2c + 1) by omega]; exact hsc.2.2) hnext

private lemma loopM1R_sound {B D L p T bT w aTop kDiff aShared needA1
    wSm aSm kSm aSmSh needA1Sm u0 a b maxS logC0 y j : ℕ}
    {useSm : Bool}
    (hy : y % 2 = 1) (hs : start y j < 2 ^ B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : D + b ≤ klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3))
    (hp : p = D + L) (hT_eq : T = 3 ^ (b - a) * 2 ^ (B - b))
    (hTD : T < 2 ^ D) (hTbT : T < 2 ^ bT) (hbTp : bT ≤ p) (hw_eq : w = p - bT)
    (hu0 : u0 < 2 ^ p) (hu0_mod : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p]) (hTu0 : T < u0)
    (haTop : 1 < aTop) (hk : kDiff ≤ w) (haEq : aTop = u0 >>> bT)
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u0 % 2 ^ bT)
    (h2b : ∀ idx < p - 1,
      let val := (u0 + 2 ^ p - ((u0 <<< (idx + 1)) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
      decide (val == 0 || T < val) = true)
    (hwSm_eq : wSm = D + 3 - bT)
    (haSm_eq : aSm = (u0 &&& (2 ^ (D + 3) - 1)) >>> bT)
    (hs1Sm : aSm >>> kSm = aSmSh)
    (hneedSm : needA1Sm = 0 → T ≤ u0 % 2 ^ bT)
    (huse : useSm = true → 3 < L ∧ L ≤ D + 5 ∧ bT ≤ D + 3 ∧ 8 ≤ wSm ∧ wSm ≤ D + 3 ∧
      1 < aSm ∧ kSm ≤ wSm ∧ (aSm - 1) >>> kSm = aSmSh)
    (hlog_eq : logC0 = (B - b) + (485 * b + 305) / 306)
    (hmaxS : klen y (j + 1) + klen y (j + 2) ≤ maxS) (hmaxSp : maxS ≤ p) :
    ∀ rem m1c u1,
      m1c ≤ klen y (j + 1) → klen y (j + 1) < m1c + rem → m1c + rem ≤ maxS →
      u1 < 2 ^ p → 2 ^ m1c ∣ u1 → 3 ^ (a + m1c) * u1 ≡ 2 ^ m1c [MOD 2 ^ p] →
      let s := 2 * p + 2
      let eSm := D + 3
      let maskSm := 2 ^ eSm - 1
      let sSm := 2 * eSm + 2
      let d3sm := L - 2
      let d2sm := L - 3
      let Wsm := d3sm * sSm
      let rowSsm := if useSm then fastStripes sSm d3sm else 0
      let rowS1sm := if useSm then fastStripes (sSm + 1) d3sm else 0
      let (triSm, colWsm) := if useSm then triAuxSafe sSm Wsm d3sm rowSsm (d2sm.log2 + 1) d2sm else (0, 0)
      let colW1sm := if useSm then fastStripes (Wsm + 1) d2sm else 0
      let maskRectSm := colWsm * (rowSsm * maskSm)
      let smValid := (triSm * (((2 ^ (L - 3)) - 1) <<< (eSm - (L - 3)))) <<< wSm
      loopM1R B D L p (2 ^ p) (2 ^ p - 1) s (fastStripes s p) (fastStripes (s + 1) p) T w
        aTop kDiff aShared needA1 wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm
        colW1sm maskRectSm smValid u0 b maxS logC0 (p % 2 == 0) useSm rem m1c u1 = true →
      False := by
  intro rem
  induction rem with
  | zero => intro m1c _ hlo hhi; omega
  | succ rem ih =>
    intro m1c u1 hlo hhi hlim hu1 hu1_dvd hu1_mod
    dsimp only
    intro hloop
    simp only [loopM1R] at hloop
    set m1 := klen y (j + 1)
    set m2 := klen y (j + 2)
    have hm1_pos : 1 ≤ m1 := (FullModulus.block_data hy (j + 1)).1
    have hm2_pos : 1 ≤ m2 := (FullModulus.block_data hy (j + 2)).1
    obtain ⟨z, q1, q2, q3, hz0, hzT', hq1, hq12, hq23, hG1, hG2, hG3, hres0⟩ :=
      QuadRuns.quad_condition (H := D + b) (L := L) hy hs ha hb hB hh
    have hzT : z ≤ T := hT_eq ▸ hzT'
    have hDsub : D + b - b = D := by omega
    rw [hDsub] at hG3 hres0
    by_cases hskip : logC0 < m1c + 1
    · -- `logC0 < m1c + 1 ≤ m1 + 1 ≤ m1 + q1`, contradicting `(G1)`!
      omega
    · simp only [hskip, ↓reduceIte, Bool.and_eq_true] at hloop
      obtain ⟨⟨⟨hok2c, hok2d⟩, hokM2⟩, hnext⟩ := hloop
      by_cases heq : m1 = m1c
      · subst heq
        have hpw : p - w = bT := by omega
        have hTp : T < 2 ^ p := hTbT.trans_le (Nat.pow_le_pow_right (by decide) hbTp)
        by_cases hcase : q3 < L ∨ m1 + m2 + q2 < p
        · -- Discharged by `loopM2R_sound`!
          have hm1_lt_p : m1 < p := by omega
          have hsc := Top2p.stepC_sound (a := a) (m := m1) hm1_lt_p hu1_dvd hu1_mod
          refine loopM2R_sound hp hTD hTbT hbTp hw_eq hu0 hu1 haTop hk haEq hs1 hs2
            hneed hwSm_eq haSm_eq hs1Sm hneedSm huse hz0 hzT hq1 hq12 hq23 (by omega) rfl
            hG1 hG2 hG3 hcase (fun E u2 hE hu2m => ?_) (maxS - m1) 1 _ hm2_pos (by omega)
            (by omega) hsc.1 hsc.2.1 hsc.2.2 hokM2
          have hdiv : 2 ^ E ∣ 2 ^ p := pow_dvd_pow 2 (by omega)
          exact hres0 E u0 u1 u2 hE (hu0_mod.of_dvd hdiv) (hu1_mod.of_dvd hdiv) hu2m
        · -- `q3 ≥ L` AND `m1 + m2 + q2 ≥ p`: Subcases 2a, 2b, 2c, 2d!
          have hq3L : L ≤ q3 := by omega
          have hs2q2 : p ≤ m1 + m2 + q2 := by omega
          -- Pick a dummy `u2` solving `3^(a+m1+m2) * u2 ≡ 2^(m1+m2) [MOD 2^p]` (actually we can construct
          -- `u2 = (inv * 2^(m1+m2)) % 2^p` or use `Nat.Coprime`!), so `2^(m1+m2) ∣ u2`!
          have hcop : Nat.Coprime (3 ^ (a + m1 + m2)) (2 ^ p) :=
            Nat.Coprime.pow _ _ (by decide)
          let inv2 := Nat.gcdA (3 ^ (a + m1 + m2)) (2 ^ p)
          -- Even simpler: use `Nat.ModEq` existence via `ZMod` or `FullModulus`? No, pure `Nat` via
          -- `u1` and `m2` steps of `stepC`! `stepC_sound` ALREADY exists!
          have hu2_ex : ∃ u2 < 2 ^ p, 2 ^ (m1 + m2) ∣ u2 ∧
              3 ^ (a + m1 + m2) * u2 ≡ 2 ^ (m1 + m2) [MOD 2 ^ p] := by
            have hiter : ∀ t, m1 + t ≤ p → ∃ u < 2 ^ p, 2 ^ (m1 + t) ∣ u ∧
                3 ^ (a + (m1 + t)) * u ≡ 2 ^ (m1 + t) [MOD 2 ^ p] := by
              intro t
              induction t with
              | zero => intro _; exact ⟨u1, hu1, hu1_dvd, hu1_mod⟩
              | succ t iht =>
                intro hlt
                obtain ⟨u, _, hud, hum⟩ := iht (by omega)
                have hst := Top2p.stepC_sound (a := a) (m := m1 + t) (by omega) hud hum
                exact ⟨_, hst.1, by rw [show m1 + (t + 1) = m1 + t + 1 by omega]; exact hst.2.1,
                  by rw [show m1 + (t + 1) = m1 + t + 1 by omega]; exact hst.2.2⟩
            obtain ⟨u, h1, h2, h3⟩ := hiter m2 (by omega)
            exact ⟨u, h1, h2, by rw [show a + m1 + m2 = a + (m1 + m2) by omega]; exact h3⟩
          obtain ⟨u2, hu2, hu2_dvd, hu2_mod⟩ := hu2_ex
          have hcong : z + u0 * 2 ^ q1 + u1 * 2 ^ q2 + u2 * 2 ^ q3 ≡
              u0 + u1 * 2 ^ q1 + u2 * 2 ^ q2 [MOD 2 ^ p] :=
            hres0 p u0 u1 u2 (by omega) hu0_mod hu1_mod hu2_mod
          -- Since `m1 + m2 + q2 ≥ p`, BOTH `u2 * 2^q2` and `u2 * 2^q3` vanish mod `2^p`!
          have hu2q2 : u2 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term4 hu2_dvd hs2q2
          have hu2q3 : u2 * 2 ^ q3 ≡ 0 [MOD 2 ^ p] := zero_term4 hu2_dvd (by omega)
          have hno2 : z + u0 * 2 ^ q1 + u1 * 2 ^ q2 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
            have hL := hu2q3.add_left (z + u0 * 2 ^ q1 + u1 * 2 ^ q2)
            have hR := hu2q2.add_left (u0 + u1 * 2 ^ q1)
            rw [add_zero] at hL hR
            exact hL.symm.trans (hcong.trans hR)
          by_cases h2a : p ≤ q1
          · -- Subcase 2a: `q1 ≥ p`, so `2^q1, 2^q2 ≡ 0 [MOD 2^p]`, giving `z ≡ u0 [MOD 2^p]`!
            have hq1z : u0 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] :=
              Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 h2a) u0)
            have hq1u1 : u1 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] :=
              Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 h2a) u1)
            have hq2u1 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] :=
              Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right (pow_dvd_pow 2 (by omega)) u1)
            have hzu0 : z ≡ u0 [MOD 2 ^ p] := by
              have hL := (hq1z.add_left z).add hq2u1
              have hR := hq1u1.add_left u0
              rw [add_zero, add_zero] at hL
              rw [add_zero] at hR
              exact hL.symm.trans (hno2.trans hR)
            change z % 2 ^ p = u0 % 2 ^ p at hzu0
            rw [Nat.mod_eq_of_lt (hzT.trans_lt hTp), Nat.mod_eq_of_lt hu0] at hzu0
            omega
          · by_cases h2b_c : p ≤ m1 + q1
            · -- Subcase 2b: `1 ≤ q1 < p` and `m1 + q1 ≥ p` → `z + u0 * 2^q1 ≡ u0 [MOD 2^p]`
              have hu1q1 : u1 * 2 ^ q1 ≡ 0 [MOD 2 ^ p] := zero_term4 hu1_dvd h2b_c
              have hu1q2 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term4 hu1_dvd (by omega)
              have hred : z + u0 * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
                have hL := hu1q2.add_left (z + u0 * 2 ^ q1)
                have hR := hu1q1.add_left u0
                rw [add_zero] at hL hR
                exact hL.symm.trans (hno2.trans hR)
              have hok := h2b (q1 - 1) (by omega)
              rw [show q1 - 1 + 1 = q1 by omega] at hok
              have hv := exact_val_mod (E := p) (M := 2 ^ p) (u0 := u0) (X := u0) (l1 := q1) (dvd_refl _) le_rfl
              exact exact_reject hz0 hzT hTp hv.1 hv.2 hred hok
            · set x0 := (u0 + 2 ^ p - u1) &&& (2 ^ p - 1)
              have hx0_lt : x0 < 2 ^ p := by
                unfold x0; rw [Nat.and_two_pow_sub_one_eq_mod]; exact Nat.mod_lt _ (Nat.two_pow_pos _)
              have hx0_mod : x0 + u1 ≡ u0 [MOD 2 ^ p] := sub_mod_add hu1.le (dvd_refl _)
              by_cases h2c_c : p ≤ m1 + q2
              · -- Subcase 2c: `m1 + q1 < p ≤ m1 + q2` → `z + x0 * 2^q1 ≡ u0 [MOD 2^p]`
                have hu1q2 : u1 * 2 ^ q2 ≡ 0 [MOD 2 ^ p] := zero_term4 hu1_dvd h2c_c
                have h2c : z + x0 * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
                  have h1 : z + u0 * 2 ^ q1 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
                    have hL := hu1q2.add_left (z + u0 * 2 ^ q1)
                    rw [add_zero] at hL; exact hL.symm.trans hno2
                  have h2 : (z + x0 * 2 ^ q1) + u1 * 2 ^ q1 ≡ u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
                    rw [add_assoc, ← add_mul]
                    exact ((hx0_mod.mul_right (2 ^ q1)).add_left z).trans h1
                  exact Nat.ModEq.add_right_cancel' (u1 * 2 ^ q1) h2
                set l1hi := min (p - m1 - 1) (logC0 - m1)
                have hl1hi_ne : (l1hi == 0) = false := by simp [l1hi]; omega
                simp only [hl1hi_ne, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true] at hok2c
                rcases hok2c with hcb | hex
                · have hval : ((((1 <<< l1hi) - 1) <<< (p - l1hi)) <<< w).testBit ((p - q1) + w) = true := by
                    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
                      Nat.testBit_shiftLeft, decide_eq_true (by omega : p - l1hi ≤ p - q1), Bool.true_and,
                      Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
                  have hbits : ∀ i < w, (x0 <<< w).testBit ((p - q1) + i) =
                      (((x0 <<< q1) % 2 ^ p) >>> (p - w)).testBit i :=
                    fun i hi => readBit_0d_shifted (by omega) (by omega) hi
                  exact checkBoth_reject hu0 haTop hk (hpw ▸ hTbT)
                    (hpw ▸ haEq) hs1 hs2 (hpw ▸ hneed) hzT hcb hval hbits h2c
                · simp only [List.all_eq_true, List.mem_range] at hex
                  have hx := hex (q1 - 1) (by omega)
                  rw [show q1 - 1 + 1 = q1 by omega] at hx
                  have hv := exact_val_mod (E := p) (M := 2 ^ p) (u0 := u0) (X := x0) (l1 := q1) (dvd_refl _) le_rfl
                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2c hx
              · -- Subcase 2d: `m1 + q2 < p ≤ m1 + m2 + q2` → `z + (x0 + u1 * 2^d2) * 2^q1 ≡ u0 [MOD 2^p]`
                set d2 := q2 - q1
                have h2d : z + (x0 + u1 * 2 ^ d2) * 2 ^ q1 ≡ u0 [MOD 2 ^ p] := by
                  have h1 : (z + (x0 + u1 * 2 ^ d2) * 2 ^ q1) + u1 * 2 ^ q1 =
                      z + (x0 + u1) * 2 ^ q1 + u1 * 2 ^ q2 := by
                    rw [show q2 = q1 + d2 by omega, pow_add]; ring
                  have h2 : (z + (x0 + u1 * 2 ^ d2) * 2 ^ q1) + u1 * 2 ^ q1 ≡
                      u0 + u1 * 2 ^ q1 [MOD 2 ^ p] := by
                    rw [h1]
                    exact (((hx0_mod.mul_right (2 ^ q1)).add_left z).add_right _).trans hno2
                  exact Nat.ModEq.add_right_cancel' (u1 * 2 ^ q1) h2
                have hp_gt : ¬ p ≤ m1 + 2 := by omega
                simp only [hp_gt, ↓reduceIte, Bool.or_eq_true, fastStripes_eq] at hok2d
                set n2d := p - m1 - 2
                set s := 2 * p + 2
                rcases hok2d with hcb | hex
                · rw [stripes_mod s p n2d (by omega) (by omega),
                    stripes_mod (s + 1) p n2d (by omega) (by omega)] at hcb
                  set j2 := d2 - 1
                  have hj2 : j2 < n2d := by omega
                  have hbound : ∀ a < n2d, x0 + 2 * u1 * 2 ^ a < 2 ^ s := by
                    intro a ha
                    have h1 : 2 * u1 * 2 ^ a ≤ 2 ^ p * 2 ^ p := by
                      have ha' : 2 * 2 ^ a ≤ 2 ^ p := by rw [← pow_succ']; exact Nat.pow_le_pow_right (by decide) (by omega)
                      calc 2 * u1 * 2 ^ a = u1 * (2 * 2 ^ a) := by ring
                        _ ≤ 2 ^ p * 2 ^ p := Nat.mul_le_mul hu1.le ha'
                    have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
                    have hpos : 0 < 2 ^ p := Nat.two_pow_pos _
                    have hpos2 : 2 ^ p ≤ 2 ^ p * 2 ^ p := Nat.le_mul_of_pos_right _ hpos
                    nlinarith
                  set vUnit := ((1 <<< n2d) - 1) <<< (p - n2d)
                  have hval : (((stripes (s + 1) n2d * vUnit) &&& (stripes s n2d * (2 ^ p - 1))) <<< w).testBit
                      (s * j2 + (p - q1) + w) = true := by
                    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega), Bool.true_and, Nat.add_sub_cancel,
                      Nat.testBit_and]
                    have hmask : (stripes s n2d * (2 ^ p - 1)).testBit (s * j2 + (p - q1)) = true := by
                      have hlt : 2 ^ p - 1 < 2 ^ s := by
                        have := Nat.pow_le_pow_right (by decide : 0 < 2) (show p ≤ s by omega)
                        have := Nat.two_pow_pos p; omega
                      rw [stripes_mul_testBit hj2 (by omega) hlt, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
                    rw [hmask, Bool.and_true]
                    have hvu_lt : vUnit < 2 ^ p := by
                      unfold vUnit; rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
                      have := Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos n2d) Nat.zero_lt_one)
                        (Nat.two_pow_pos (p - n2d))
                      rwa [← pow_add, show n2d + (p - n2d) = p by omega] at this
                    have hvb : ∀ a < n2d, 0 + vUnit * 2 ^ a < 2 ^ s := fun a ha => by
                      simp only [zero_add]
                      have ha' : 2 ^ a < 2 ^ p := Nat.pow_lt_pow_right (by decide) (by omega)
                      have hpow : 2 ^ s = 4 * (2 ^ p * 2 ^ p) := by unfold s; rw [pow_add, two_mul, pow_add]; ring
                      have : vUnit * 2 ^ a < 2 ^ p * 2 ^ p := Nat.mul_lt_mul_of_lt_of_lt hvu_lt ha'
                      nlinarith
                    have hex2 := PackedTriple.extract (w := s) (p := n2d) (x := 0) (v := vUnit) hj2 (by omega : p - q1 < s) hvb
                    simp only [lanes, mul_zero, zero_add] at hex2
                    rw [hex2, ← Nat.shiftLeft_eq]
                    unfold vUnit
                    rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : j2 ≤ p - q1), Bool.true_and,
                      Nat.testBit_shiftLeft, decide_eq_true (by omega : p - n2d ≤ p - q1 - j2), Bool.true_and,
                      Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]
                  have h2j : 2 * u1 * 2 ^ j2 = u1 * 2 ^ d2 := by
                    rw [mul_comm 2 u1, mul_assoc, ← pow_succ', show j2 + 1 = d2 by omega]
                  have hbits : ∀ i < w,
                      (((stripes s n2d * x0 + stripes (s + 1) n2d * (u1 <<< 1)) &&&
                        (stripes s n2d * (2 ^ p - 1))) <<< w).testBit (s * j2 + (p - q1) + i) =
                      ((((x0 + u1 * 2 ^ d2) <<< q1) % 2 ^ p) >>> (p - w)).testBit i := by
                    intro i hi
                    rw [← h2j]
                    exact readBit_1d_shifted hj2 hq1 (by omega) (by omega) hi hbound
                  exact checkBoth_reject hu0 haTop hk (hpw ▸ hTbT)
                    (hpw ▸ haEq) hs1 hs2 (hpw ▸ hneed) hzT hcb hval hbits h2d
                · simp only [List.all_eq_true, List.mem_range] at hex
                  have hx := hex (d2 - 1) (by omega) (q1 - 1) (by omega)
                  rw [show d2 - 1 + 1 = d2 by omega, show q1 - 1 + 1 = q1 by omega] at hx
                  set X := (x0 + ((u1 <<< d2) &&& (2 ^ p - 1))) &&& (2 ^ p - 1)
                  have hX_mod : X ≡ x0 + u1 * 2 ^ d2 [MOD 2 ^ p] := by
                    unfold X
                    simp only [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
                    exact (Nat.mod_modEq _ _).trans ((Nat.mod_modEq _ _).add_left x0)
                  have hv := exact_val_mod (E := p) (M := 2 ^ p) (u0 := u0) (X := X) (l1 := q1) (dvd_refl _) le_rfl
                  have h2d' : z + X * 2 ^ q1 ≡ u0 [MOD 2 ^ p] :=
                    ((hX_mod.mul_right (2 ^ q1)).add_left z).trans h2d
                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2d' hx
      · have hstep_lt : m1c < p := by omega
        have hsc := Top2p.stepC_sound (a := a) (m := m1c) hstep_lt hu1_dvd hu1_mod
        exact ih (m1c + 1) (stepC p (2 ^ p - 1) (p % 2 == 0) u1)
          (by omega) (by omega) (by omega) hsc.1 hsc.2.1 hsc.2.2 hnext

private lemma quadUseSm_spec {D L bT u0 : ℕ} (h : quadUseSm D L bT u0 = true) :
    let eSm := D + 3
    let wSm := eSm - bT
    let maskSm := 2 ^ eSm - 1
    let aSm := (u0 &&& maskSm) >>> bT
    let kSm := if aSm > 1 then (aSm ^^^ (aSm - 1)).log2 + 1 else 1
    let aSmSh := aSm >>> kSm
    3 < L ∧ L ≤ D + 5 ∧ bT ≤ D + 3 ∧ 8 ≤ wSm ∧ wSm ≤ D + 3 ∧
      1 < aSm ∧ kSm ≤ wSm ∧ (aSm - 1) >>> kSm = aSmSh := by
  dsimp only
  simp only [quadUseSm, decide_eq_true_eq, Nat.shiftLeft_eq, one_mul] at h
  exact h

/-- Per-group 4-run clearance proposition (supports mixing whole-group and `m1`-sliced shards). -/
def QuadGroupCleared (B H G P3 i : ℕ) : Prop :=
  ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
    i * B / G + 1 ≤ klen y j → klen y j ≤ (i + 1) * B / G →
    klen y j + klen y (j + 1) + klen y (j + 2) ≤ P3 →
    ¬ H ≤ klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3)

/-- Prove `QuadGroupCleared` from a single passing `groupQuadRect` call. -/
theorem quadGroupCleared_of_rect {B H L G P3 i : ℕ} (hbB : (i + 1) * B / G ≤ B)
    (hrow : groupQuadRect B H L G P3 i = true) : QuadGroupCleared B H G P3 i := by
  intro y j hy hs ha hb hp3 hbig
  have hab : ¬ (i + 1) * B / G < i * B / G + 1 := by omega
  simp only [groupQuadRect, hab, ↓reduceIte, Bool.and_eq_true] at hrow
  obtain ⟨hhdr, hloop⟩ := hrow
  simp only [groupQuadHeader, hab, ↓reduceIte, Bool.and_eq_true,
    decide_eq_true_eq, List.all_eq_true, List.mem_range] at hhdr
  obtain ⟨⟨hP3p, hbTp, hw0, hw, haTop, hkDiff, hTD, hTbT, hs2, hu0_lt, hu0_mod, hTu0⟩, h2b⟩ := hhdr
  have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
  simp only [hsh] at hP3p hbTp hw0 hw haTop hkDiff hTD hTbT hs2 hu0_lt hu0_mod hTu0 h2b hloop
  set a := i * B / G + 1
  set b := (i + 1) * B / G
  set D := H - b
  set p := D + L
  set T := 3 ^ (b - a) * 2 ^ (B - b)
  set bT := T.log2 + 1
  set u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
  have hu0_mod' : 3 ^ a * u0 ≡ 1 [MOD 2 ^ p] := hu0_mod
  have h0p : 0 < p := by omega
  have hsc1 := Top2p.stepC_sound (a := a) (m := 0) h0p (by simp) (by simpa using hu0_mod')
  have hm1 := (FullModulus.block_data hy (j + 1)).1
  have hm2 := (FullModulus.block_data hy (j + 2)).1
  have hT_pos : 0 < T := by unfold T; positivity
  have hD_pos : 1 ≤ D := by
    by_contra! h0
    have : D = 0 := by omega
    rw [this, pow_zero] at hTD; omega
  have hDb : D + b = H := by omega
  have hneed : (if T ≤ u0 % 2 ^ bT then 0 else 1) = 0 → T ≤ u0 % 2 ^ bT := by
    split <;> intro h <;> [assumption; omega]
  exact loopM1R_sound hy hs ha hb hbB (hDb.symm ▸ hbig) rfl rfl hTD hTbT hbTp rfl
    hu0_lt hu0_mod' hTu0 haTop hkDiff rfl rfl hs2 hneed
    (fun idx hidx => by simpa only [decide_eq_true_eq] using h2b idx hidx)
    rfl rfl rfl hneed quadUseSm_spec rfl (by omega) hP3p
    (P3 - a - 1) 1 _ hm1 (by omega) (by omega) hsc1.1 hsc1.2.1 hsc1.2.2 hloop

/-- Prove `QuadGroupCleared` from `groupQuadHeader` plus arbitrary `m1`-slices covering `[1, P3 - a - 1]`. -/
theorem quadGroupCleared_of_slices {B H L G P3 i : ℕ} (hbB : (i + 1) * B / G ≤ B)
    (hhdr : groupQuadHeader B H L G P3 i = true)
    (hslices : ∀ m1, 1 ≤ m1 → m1 < P3 - (i * B / G + 1) →
      ∃ m1Start len, m1Start ≤ m1 ∧ m1 < m1Start + len ∧
        groupQuadSlice B H L G P3 i m1Start len = true) :
    QuadGroupCleared B H G P3 i := by
  intro y j hy hs ha hb hp3 hbig
  have hab : ¬ (i + 1) * B / G < i * B / G + 1 := by omega
  have hm1 := (FullModulus.block_data hy (j + 1)).1
  have hm2 := (FullModulus.block_data hy (j + 2)).1
  obtain ⟨m1Start, len, hmlo, hmhi, hsl⟩ := hslices (klen y (j + 1)) hm1 (by omega)
  have hlen0 : (len == 0) = false := by simp; omega
  simp only [groupQuadHeader, hab, ↓reduceIte, Bool.and_eq_true,
    decide_eq_true_eq, List.all_eq_true, List.mem_range] at hhdr
  obtain ⟨⟨hP3p, hbTp, hw0, hw, haTop, hkDiff, hTD, hTbT, hs2, hu0_lt, hu0_mod, hTu0⟩, h2b⟩ := hhdr
  simp only [groupQuadSlice, hab, hlen0, Bool.false_eq_true, ↓reduceIte, Bool.and_eq_true] at hsl
  obtain ⟨hsl_c, hloop⟩ := hsl
  simp only [decide_eq_true_eq] at hsl_c
  obtain ⟨hlim, hu1_mod⟩ := hsl_c
  have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
  simp only [hsh] at hP3p hbTp hw0 hw haTop hkDiff hTD hTbT hs2 hu0_lt hu0_mod hTu0 h2b hlim hu1_mod hloop
  set a := i * B / G + 1
  set b := (i + 1) * B / G
  set D := H - b
  set p := D + L
  set T := 3 ^ (b - a) * 2 ^ (B - b)
  set bT := T.log2 + 1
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
  have hT_pos : 0 < T := by unfold T; positivity
  have hD_pos : 1 ≤ D := by
    by_contra! h0
    have : D = 0 := by omega
    rw [this, pow_zero] at hTD; omega
  have hDb : D + b = H := by omega
  have hneed : (if T ≤ u0 % 2 ^ bT then 0 else 1) = 0 → T ≤ u0 % 2 ^ bT := by
    split <;> intro h <;> [assumption; omega]
  exact loopM1R_sound hy hs ha hb hbB (hDb.symm ▸ hbig) rfl rfl hTD hTbT hbTp rfl
    hu0_lt hu0_mod' hTu0 haTop hkDiff rfl rfl hs2 hneed
    (fun idx hidx => by simpa only [decide_eq_true_eq] using h2b idx hidx)
    rfl rfl rfl hneed quadUseSm_spec rfl (by omega) hP3p
    len m1Start u1_0 hmlo hmhi hlim hu1_lt hu1_dvd hu1_mod' hloop

/-- Certify a 4-run upper bound from a 3-run cap `P3` plus per-group clearances. -/
theorem certify_quad_upper_of_groups {B K G P3 : ℕ} (hg : 0 < G)
    (h3 : ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ P3)
    (groups : ∀ i < G, QuadGroupCleared B (K + 1) G P3 i) :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) ≤ K := by
  intro y j hy hs
  have hp3 := h3 hy hs
  obtain ⟨hk, hd, -⟩ := FullModulus.block_data hy j
  have hkb : klen y j ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans hs)
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  obtain ⟨i, hi, ha, hb⟩ := Suffix.bucket (B := B) (g := G) (G := G) hk (hG.symm ▸ hkb)
  by_contra! hbig
  exact groups i hi hy hs ha hb hp3 (by omega)

/-- Certify a 4-run upper bound from a 3-run cap `P3` plus a passing `groupQuadRect` table. -/
theorem certify_quad_upper {B K L G P3 : ℕ} (hg : 0 < G)
    (h3 : ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ P3)
    (rows : (List.range G).all (groupQuadRect B (K + 1) L G P3) = true) :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) ≤ K := by
  intro y j hy hs
  simp only [List.all_eq_true, List.mem_range] at rows
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  exact certify_quad_upper_of_groups hg h3 (fun i hi =>
    quadGroupCleared_of_rect
      ((Nat.div_le_div_right (Nat.mul_le_mul_right B hi)).trans hG.le)
      (rows i hi)) hy hs

-- =============================================================================
-- Self-contained verification + planted counterexample at B = 18 (M4(18) = 32)
-- =============================================================================

/-- Auxiliary 3-run cap at `B = 18`: `M3(18) = 24`, certified via `Top2p`. -/
theorem demo_triple_18 :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ 18 →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ 24 :=
  Top2p.certify_upper (L := 12) (G := 18) (P := 22) (by decide)
    (by decide +kernel : FullModulus.checkPair 18 23 = true)
    (by decide +kernel)

/-- Passing 4-run certificate: proves the exact bound `M4(18) = 32` below `2^18` (`decide +kernel`). -/
theorem demo_quad_18 :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ 18 →
      klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) ≤ 32 :=
  certify_quad_upper (L := 12) (G := 18) (P3 := 24) (by decide) demo_triple_18
    (by decide +kernel)

/-- Passing `m1`-sliced check on group 0 of `B = 18` (2 slices covering `[1, 22]`). -/
theorem demo_quad_sliced_18_g0 : QuadGroupCleared 18 33 18 24 0 :=
  quadGroupCleared_of_slices (L := 12) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    by_cases h : m1 < 12
    · exact ⟨1, 11, by omega, by omega, by decide +kernel⟩
    · exact ⟨12, 11, by omega, by omega, by decide +kernel⟩

/-- Planted counterexample: since `M4(18) = 32` is attained by `x = 159487`, `K = 31` (`H = 32`) MUST fail. -/
theorem demo_quad_counterexample_18 :
    (List.range 18).all (groupQuadRect 18 32 12 18 24) = false := by
  decide +kernel

#print axioms triAuxSafe_spec
#print axioms certify_quad_upper
#print axioms certify_quad_upper_of_groups
#print axioms demo_quad_18
#print axioms demo_quad_sliced_18_g0
#print axioms demo_quad_counterexample_18
end QuadRect
