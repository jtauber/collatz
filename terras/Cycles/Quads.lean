import Cycles.Pairs

/-!
# Four runs at a time

`Cycles/Pairs.lean` charges two consecutive runs `3/(2N)`. Four consecutive runs cost at most
`11/(4N)` (`quad_le`), less than the `3/N` of two pairs and the `(97 · 4 + 73)/(162 N) ≈ 2.85/N`
of Hercher's Theorem 14. Write `a_j = 1/s_j` for the run starts, `u_j = (2/3)^(k_j)` and
`e = 1/N`, so that run `j` costs `g_j = (1 − u_j) a_j` and every `a_j ≤ e`. Each run either
halves twice or more, so `s_j ≥ 2N` and `a_j ≤ e/2` (Hercher's Lemma 9), or halves once, so
`s_j ≤ 2 u_j s_(j+1)` and `a_(j+1) ≤ 2 u_j a_j` (the block equation; `run_alt`). Nothing else is
used, and `quad_real` is a statement about real numbers:

* two runs: `(1 − u) a + b ≤ 3e/2`, and `≤ 5e/4` when `b ≤ e/2` (`pair_real`, `pair_real'`);
* three runs, the last two charged `W ≤ min (3e/2) (e + a₂)`: at most `a₁ + 5e/4` after one
  halving, since `W ≤ u₁ a₁ + 5e/4` either way round `u₁ a₁ = e/4`;
* four runs: if run 1 halves twice or more, runs 0 and 1 cost `≤ 5e/4` and runs 2 and 3 `≤ 3e/2`;
  if it halves once, runs 1 to 3 cost `≤ a₁ + 5e/4` and `(1 − u₀) a₀ + a₁ ≤ 3e/2`.

With a pair for what is left, `R` runs cost at most `quadCharge R / (4N)`,
`quadCharge R = 11 ⌊R/4⌋ + 2 pairCharge (R mod 4)` (`arc4_le`), and `thm21_quads`, `hokQ` and
`hsearchQ` are `thm21_pairs`, `hokP` and `hsearchP` with that charge. The frame is
`no_mcycles_of_pairs`.
-/

namespace Cycles

open Terras Real Finset

/-! ### Four runs -/

/-- Each run starts at `2N` or above, or within `2u` of the next start: `s_j ≤ 2 u_j s_(j+1)`,
`u_j = (2/3)^(k_j)`. -/
lemma run_alt {N y : ℕ} (hy : y % 2 = 1) (hu : Unreachable (N - 1) y) (j : ℕ) :
    2 * (N : ℝ) ≤ start y j ∨
      (start y j : ℝ) ≤ 2 * (2 / 3 : ℝ) ^ klen y j * start y (j + 1) := by
  set s := start y j with hsdef
  have hs := start_odd hy j
  obtain ⟨k, l, hk1, hl1, hodd, hev, -, hb⟩ := block_spec hs
  have hkl : klen y j = k := by
    change oddCount (blockLen s) s = k
    rw [hb, (even_run hev).2, oddCount_of_odd hodd]
  rcases (show l = 1 ∨ 2 ≤ l by omega) with rfl | hl2
  · right
    have he := block_exact hs
    have hoc : oddCount (blockLen s) s = k := hkl
    rw [hoc, hb] at he
    have hs' : T^[k + 1] s = start y (j + 1) := by rw [start_succ, ← hsdef, hb]
    rw [hs'] at he
    rw [hkl]
    set s' := start y (j + 1)
    set u : ℝ := (2 / 3) ^ k with hudef
    have hu1 : u ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    have heq : 2 * u * s' + u = s + 1 := by
      have h1 : (2 : ℝ) ^ (k + 1) * s' + 2 ^ k = 3 ^ k * ((s : ℝ) + 1) := by exact_mod_cast he
      have h3 : (3 : ℝ) ^ k * u = 2 ^ k := two_thirds_pow k
      have h3k : (0 : ℝ) < 3 ^ k := by positivity
      rw [pow_succ] at h1
      have : (3 : ℝ) ^ k * (2 * u * s' + u) = 3 ^ k * ((s : ℝ) + 1) := by
        rw [← h1, ← h3]
        ring
      exact mul_left_cancel₀ h3k.ne' this
    linarith
  · left
    have h0 : T^[k] s % 2 = 0 := by simpa using hev 0 (by omega)
    have h1 : T^[k + 1] s % 2 = 0 := hev 1 (by omega)
    have hf2 : 2 * (N - 1) + 3 ≤ s := (hu.shift (pos y j)).floor2 hk1 hodd h0 h1
    have : 2 * N ≤ s := by omega
    exact_mod_cast this

/-- Two runs: `(1 − u) a + b ≤ 3e/2` when `a, b ≤ e` and `a ≤ e/2` or `b ≤ 2 u a`. -/
lemma pair_real {e a b u : ℝ} (ha0 : 0 ≤ a) (ha : a ≤ e) (hb : b ≤ e) (hu0 : 0 ≤ u)
    (halt : a ≤ e / 2 ∨ b ≤ 2 * u * a) : (1 - u) * a + b ≤ 3 / 2 * e := by
  have hv : 0 ≤ u * a := mul_nonneg hu0 ha0
  have e1 : (1 - u) * a = a - u * a := by ring
  rw [e1]
  rcases halt with h | h
  · linarith
  · rcases le_or_gt (u * a) (e / 2) with h' | h'
    · nlinarith
    · linarith

/-- Two runs, the second starting at `2N` or above (`b ≤ e/2`): at most `5e/4`. -/
lemma pair_real' {e a b u : ℝ} (ha0 : 0 ≤ a) (ha : a ≤ e) (hb : b ≤ e / 2) (hu0 : 0 ≤ u)
    (halt : a ≤ e / 2 ∨ b ≤ 2 * u * a) : (1 - u) * a + b ≤ 5 / 4 * e := by
  have hv : 0 ≤ u * a := mul_nonneg hu0 ha0
  have e1 : (1 - u) * a = a - u * a := by ring
  rw [e1]
  rcases halt with h | h
  · linarith
  · rcases le_or_gt (u * a) (e / 4) with h' | h'
    · nlinarith
    · linarith

/-- **Four runs, as real numbers.** -/
theorem quad_real {e a0 a1 a2 a3 u0 u1 u2 : ℝ} (h0 : 0 ≤ a0) (h1 : 0 ≤ a1) (h2 : 0 ≤ a2)
    (h0e : a0 ≤ e) (h1e : a1 ≤ e) (h2e : a2 ≤ e) (h3e : a3 ≤ e)
    (hu0 : 0 ≤ u0) (hu1 : 0 ≤ u1) (hu2 : 0 ≤ u2)
    (alt0 : a0 ≤ e / 2 ∨ a1 ≤ 2 * u0 * a0) (alt1 : a1 ≤ e / 2 ∨ a2 ≤ 2 * u1 * a1)
    (alt2 : a2 ≤ e / 2 ∨ a3 ≤ 2 * u2 * a2) :
    (1 - u0) * a0 + (1 - u1) * a1 + (1 - u2) * a2 + a3 ≤ 11 / 4 * e := by
  -- the last two: `W ≤ 3e/2` and `W ≤ a₂ + e`
  have hW := pair_real h2 h2e h3e hu2 alt2
  have hW' : (1 - u2) * a2 + a3 ≤ a2 + e := by nlinarith
  have hv1 : 0 ≤ u1 * a1 := mul_nonneg hu1 h1
  rcases alt1 with h | h
  · -- run 1 halves twice or more
    have hP := pair_real' h0 h0e h hu0 alt0
    have : (1 - u1) * a1 ≤ a1 := by nlinarith
    linarith
  · -- run 1 halves once: runs 1 to 3 cost at most `a₁ + 5e/4`
    have hT : (1 - u1) * a1 + ((1 - u2) * a2 + a3) ≤ a1 + 5 / 4 * e := by
      have e1 : (1 - u1) * a1 = a1 - u1 * a1 := by ring
      rw [e1]
      rcases le_or_gt (u1 * a1) (e / 4) with h' | h'
      · nlinarith
      · linarith
    have hP := pair_real h0 h0e h1e hu0 alt0
    linarith

/-- **Four consecutive runs** cost at most `11/(4N)`. -/
theorem quad_le {N y : ℕ} (hy : y % 2 = 1) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (j : ℕ) : gterm y j + gterm y (j + 1) + gterm y (j + 2) + gterm y (j + 3) ≤
      11 / (4 * (N : ℝ)) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  have hs : ∀ i, (N : ℝ) ≤ start y i := fun i => by
    have := start_floor hu i
    exact_mod_cast (show N ≤ start y i by omega)
  have hs0 : ∀ i, (0 : ℝ) < start y i := fun i => lt_of_lt_of_le hNr (hs i)
  have hae : ∀ i, 1 / (start y i : ℝ) ≤ 1 / N := fun i => one_div_le_one_div_of_le hNr (hs i)
  have ha0 : ∀ i, 0 ≤ 1 / (start y i : ℝ) := fun i => (one_div_pos.mpr (hs0 i)).le
  have hg : ∀ i, gterm y i = (1 - (2 / 3 : ℝ) ^ klen y i) * (1 / start y i) := fun i => by
    unfold gterm
    ring
  have hu0 : ∀ i, (0 : ℝ) ≤ (2 / 3 : ℝ) ^ klen y i := fun i => by positivity
  have halt : ∀ i, 1 / (start y i : ℝ) ≤ 1 / N / 2 ∨
      1 / (start y (i + 1) : ℝ) ≤ 2 * (2 / 3 : ℝ) ^ klen y i * (1 / start y i) := fun i => by
    rcases run_alt hy hu i with h | h
    · left
      rw [div_div, one_div_le_one_div (hs0 i) (by positivity)]
      linarith
    · right
      rw [mul_one_div, div_le_div_iff₀ (hs0 (i + 1)) (hs0 i)]
      linarith
  have h3 := gterm_le_inv hy (j + 3)
  have q := quad_real (ha0 j) (ha0 (j + 1)) (ha0 (j + 2)) (hae j) (hae (j + 1)) (hae (j + 2))
    (hae (j + 3)) (hu0 j) (hu0 (j + 1)) (hu0 (j + 2)) (halt j)
    (halt (j + 1)) (halt (j + 2))
  rw [hg j, hg (j + 1), hg (j + 2)]
  have e1 : (11 : ℝ) / 4 * (1 / N) = 11 / (4 * N) := by field_simp
  linarith

/-- The charge for `R` runs, four at a time and a pair for the rest, in units of `1/(4N)`. -/
def quadCharge (R : ℕ) : ℕ := 11 * (R / 4) + 2 * pairCharge (R % 4)

lemma quadCharge_succ (R : ℕ) : quadCharge R ≤ quadCharge (R + 1) := by
  unfold quadCharge pairCharge
  have := Nat.mod_lt R (show 4 > 0 by norm_num)
  interval_cases h : R % 4 <;> omega

lemma quadCharge_mono {R R' : ℕ} (h : R ≤ R') : quadCharge R ≤ quadCharge R' :=
  monotone_nat_of_le_succ quadCharge_succ h

/-- **`R` consecutive runs** cost at most `quadCharge R / (4N)`. -/
theorem arc4_le {N y : ℕ} (hy : y % 2 = 1) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (a R : ℕ) : ∑ i ∈ range R, gterm y (a + i) ≤ (quadCharge R : ℝ) / (4 * N) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  have blocks : ∀ q, ∑ i ∈ range (4 * q), gterm y (a + i) ≤ (11 * q : ℝ) / (4 * N) := by
    intro q
    induction q with
    | zero => simp
    | succ q ih =>
      rw [show 4 * (q + 1) = 4 * q + 1 + 1 + 1 + 1 by ring, sum_range_succ, sum_range_succ,
        sum_range_succ, sum_range_succ]
      have hq := quad_le hy hN0 hu (a + 4 * q)
      rw [show a + 4 * q + 1 = a + (4 * q + 1) by ring, show a + 4 * q + 2 = a + (4 * q + 1 + 1)
        by ring, show a + 4 * q + 3 = a + (4 * q + 1 + 1 + 1) by ring] at hq
      have e : (11 * ((q + 1 : ℕ) : ℝ)) / (4 * N) = 11 * q / (4 * N) + 11 / (4 * N) := by
        push_cast
        ring
      push_cast at e ⊢
      linarith
  have hR : R = 4 * (R / 4) + R % 4 := (Nat.div_add_mod R 4).symm
  have hsplit : ∑ i ∈ range R, gterm y (a + i) = ∑ i ∈ range (4 * (R / 4)), gterm y (a + i) +
      ∑ i ∈ range (R % 4), gterm y (a + 4 * (R / 4) + i) := by
    conv_lhs => rw [hR]
    rw [sum_range_add]
    congr 1
    exact sum_congr rfl (fun i _ => by rw [add_assoc])
  rw [hsplit]
  have e1 := blocks (R / 4)
  have e2 := arc_le hy hN0 hu (a + 4 * (R / 4)) (R % 4)
  unfold quadCharge
  have e3 : ((11 * (R / 4) + 2 * pairCharge (R % 4) : ℕ) : ℝ) / (4 * N) =
      (11 * ((R / 4 : ℕ) : ℝ)) / (4 * N) + (pairCharge (R % 4) : ℝ) / (2 * N) := by
    push_cast
    field_simp
    ring
  rw [e3]
  linarith

/-! ### Theorem 21 with quads -/

/-- **Theorem 21 with quads**: `thm21_pairs` with `quadCharge (n − m₂) / (4N)` for the runs
outside the window (`arc4_le`). -/
theorem thm21_quads {y p n m2 a1 a2 P Q N : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (hn : runs p y ≤ n) (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n) (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2)
    (hQ : 0 < Q) (hQP : Q < P) (h32 : 3 ^ Q ≤ 2 ^ P)
    (c1 : a1 * n * (P ^ m2 - Q ^ m2) ≤ m2 * oddCount p y * Q ^ (m2 - 1) * (P - Q))
    (c2 : 2 * Q * a2 * n * (P ^ m2 - Q ^ m2) ≤
      m2 * oddCount p y * Q ^ (m2 - 1) * (P + Q) * (P - Q)) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤
      (quadCharge (n - m2) : ℝ) / (4 * N) + 1 / ((2 : ℝ) ^ a1 - 1) +
        ((m2 - 1 : ℕ) : ℝ) / ((2 : ℝ) ^ a2 - 1) := by
  set m := runs p y with hm
  set K := oddCount p y with hK
  -- at least one run
  have hpos := pos_runs hy hp hper hpred
  have hm0 : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · rw [← hm, h, pos_zero] at hpos
      omega
    · exact h
  -- ρ = P / Q
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hPQr : (Q : ℝ) < P := by exact_mod_cast hQP
  set ρ : ℝ := (P : ℝ) / Q with hρdef
  have hρ1 : 1 ≤ ρ := by
    rw [hρdef, le_div_iff₀ hQr]
    linarith
  have hρ0 : 0 ≤ ρ := by linarith
  have hρlog : log 3 ≤ ρ * log 2 := by
    have h := Real.log_le_log (by positivity)
      (show ((3 : ℝ) ^ Q) ≤ 2 ^ P by exact_mod_cast h32)
    rw [Real.log_pow, Real.log_pow] at h
    rw [hρdef, div_mul_eq_mul_div, le_div_iff₀ hQr]
    linarith
  have hl2 : 0 < log 2 := Real.log_pos (by norm_num)
  -- the sequence `x_j = log (s_j + 1)`
  set x : ℕ → ℝ := fun j => log ((start y j : ℝ) + 1) with hx
  have hsp : ∀ j, start y (j + m) = start y j := start_period hy hp hper hpred
  have hxper : ∀ j, x (j + m) = x j := fun j => by
    simp only [hx, hsp]
  have hxstep : ∀ j, x (j + 1) ≤ ρ * x j := fun j => start_log hy ρ hρlog j
  have hxsum : (K : ℝ) * log 2 ≤ ∑ j ∈ range m, x j := sum_log_start hy hp hper hpred
  have hx0 : ∀ j, 0 ≤ x j := fun j => Real.log_nonneg (by
    have : (0 : ℝ) ≤ start y j := Nat.cast_nonneg _
    linarith)
  -- the window
  set w := min m2 m with hw
  have hw1 : 1 ≤ w := by omega
  have hwm : w ≤ m := min_le_right _ _
  have hwm2 : w ≤ m2 := min_le_left _ _
  obtain ⟨s, havg, hfl⟩ := window_two_floors hm0 hw1 hxper hρ1 hxstep
  set Sw := ∑ j ∈ range w, x (s + j) with hSw
  have hSw0 : 0 ≤ Sw := sum_nonneg (fun j _ => hx0 _)
  -- the floor `v`
  set G : ℕ → ℝ := fun r => ∑ i ∈ range r, ρ ^ i with hG
  have hG1 : 1 ≤ G m2 := one_le_geom hρ0 hm2
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hnG : 0 < (n : ℝ) * G m2 := by positivity
  set V : ℝ := (m2 : ℝ) * K * log 2 / (n * G m2) with hVdef
  have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  have hV : V * G w ≤ Sw := by
    have hG0 : ∀ r, 0 ≤ G r := fun r => sum_nonneg (fun i _ => pow_nonneg hρ0 i)
    rw [hVdef, div_mul_eq_mul_div, div_le_iff₀ hnG]
    have hm2r : (m2 : ℝ) ≤ n := by exact_mod_cast hm2n
    by_cases hcase : m2 ≤ m
    · have hwe : w = m2 := min_eq_left hcase
      have hwr : (w : ℝ) = m2 := by rw [hwe]
      have hGw : G w = G m2 := by rw [hwe]
      rw [hwr] at havg
      rw [hGw]
      have hmn : (m : ℝ) ≤ n := by exact_mod_cast hn
      have h1 : (m2 : ℝ) * (K * log 2) ≤ m2 * ∑ j ∈ range m, x j :=
        mul_le_mul_of_nonneg_left hxsum (Nat.cast_nonneg _)
      have h2 : (m : ℝ) * Sw ≤ n * Sw := mul_le_mul_of_nonneg_right hmn hSw0
      have h5 : (m2 : ℝ) * (K * log 2) ≤ n * Sw := h1.trans (havg.trans h2)
      calc (m2 : ℝ) * K * log 2 * G m2 = (m2 * (K * log 2)) * G m2 := by ring
        _ ≤ (n * Sw) * G m2 := mul_le_mul_of_nonneg_right h5 (hG0 m2)
        _ = Sw * (n * G m2) := by ring
    · push Not at hcase
      have hwe : w = m := min_eq_right hcase.le
      have hwr : (w : ℝ) = m := by rw [hwe]
      have hGw : G w = G m := by rw [hwe]
      rw [hwr] at havg
      rw [hGw]
      have hmr : (0 : ℝ) < m := by exact_mod_cast hm0
      have hxs : ∑ j ∈ range m, x j ≤ Sw := le_of_mul_le_mul_left havg hmr
      have hGm : G m ≤ G m2 := geom_mono hρ0 hcase.le
      have hKl : 0 ≤ (K : ℝ) * log 2 := mul_nonneg hK0 hl2.le
      have e1 : (m2 : ℝ) * G m ≤ n * G m2 := mul_le_mul hm2r hGm (hG0 m) hn0.le
      calc (m2 : ℝ) * K * log 2 * G m = (K * log 2) * (m2 * G m) := by ring
        _ ≤ (K * log 2) * (n * G m2) := mul_le_mul_of_nonneg_left e1 hKl
        _ ≤ Sw * (n * G m2) := mul_le_mul_of_nonneg_right (hxsum.trans hxs) hnG.le
  obtain ⟨hlow, j0, hj0, hhigh⟩ := hfl V hV
  -- the integer floor conditions in ℝ
  have hD : 0 < ((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1) := by
    apply mul_pos (by linarith)
    positivity
  have hGPQ : G m2 * (((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1)) = (P : ℝ) ^ m2 - (Q : ℝ) ^ m2 :=
    geom_PQ hQr hm2
  have hpow : Q ^ m2 ≤ P ^ m2 := Nat.pow_le_pow_left hQP.le _
  have c1r : (a1 : ℝ) * n * ((P : ℝ) ^ m2 - (Q : ℝ) ^ m2) ≤
      m2 * K * (Q : ℝ) ^ (m2 - 1) * ((P : ℝ) - Q) := by
    have := c1
    rw [← Nat.cast_le (α := ℝ)] at this
    push_cast [Nat.cast_sub hpow, Nat.cast_sub hQP.le] at this
    exact this
  have c2r : 2 * (Q : ℝ) * a2 * n * ((P : ℝ) ^ m2 - (Q : ℝ) ^ m2) ≤
      m2 * K * (Q : ℝ) ^ (m2 - 1) * ((P : ℝ) + Q) * ((P : ℝ) - Q) := by
    have := c2
    rw [← Nat.cast_le (α := ℝ)] at this
    push_cast [Nat.cast_sub hpow, Nat.cast_sub hQP.le] at this
    exact this
  have ha1V : (a1 : ℝ) * log 2 ≤ V := by
    rw [hVdef, le_div_iff₀ hnG]
    rw [← hGPQ] at c1r
    have e : (a1 : ℝ) * n * G m2 * (((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1)) ≤
        (m2 * K) * (((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1)) := by linarith
    have e2 := le_of_mul_le_mul_right e hD
    nlinarith
  have ha2V : (a2 : ℝ) * log 2 ≤ (1 + ρ) / 2 * V := by
    have hc : (1 + ρ) / 2 * V = ((P : ℝ) + Q) * (m2 * K * log 2) / (2 * Q * (n * G m2)) := by
      rw [hVdef, hρdef]
      field_simp
      ring
    rw [hc, le_div_iff₀ (by positivity)]
    rw [← hGPQ] at c2r
    have e : (2 * (Q : ℝ) * a2 * n * G m2) * (((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1)) ≤
        (m2 * K * ((P : ℝ) + Q)) * (((P : ℝ) - Q) * (Q : ℝ) ^ (m2 - 1)) := by linarith
    have e2 := le_of_mul_le_mul_right e hD
    nlinarith
  -- `1/s` for the run starts
  set f : ℕ → ℝ := fun j => 1 / (start y j : ℝ) with hf
  have hstart0 : ∀ j, 0 < start y j := fun j => by
    have := start_odd hy j
    omega
  have hfper : ∀ j, f (j + m) = f j := fun j => by
    simp only [hf, hsp]
  have hA : f (s + j0) ≤ 1 / ((2 : ℝ) ^ a1 - 1) :=
    inv_le_of_log ha1 (hstart0 _) (ha1V.trans (hlow j0 hj0))
  have hB : ∀ j < w, j ≠ j0 → f (s + j) ≤ 1 / ((2 : ℝ) ^ a2 - 1) := fun j hj hne =>
    inv_le_of_log ha2 (hstart0 _) (ha2V.trans (hhigh j hj hne))
  have hwin := sum_le_one_plus_rest (g := fun j => f (s + j)) hj0 hA hB
  -- the exact charges `g_j ≤ 1/s_j`, four at a time outside the window
  set g : ℕ → ℝ := fun j => gterm y j with hg
  have hgper : ∀ j, g (j + m) = g j := fun j => by
    simp only [hg, gterm, klen, hsp]
  have hwin' : ∑ j ∈ range w, g (s + j) ≤ ∑ j ∈ range w, f (s + j) :=
    sum_le_sum (fun j _ => gterm_le_inv hy (s + j))
  have hout : ∑ j ∈ range (m - w), g (s + w + j) ≤ (quadCharge (m - w) : ℝ) / (4 * N) :=
    arc4_le hy hN0 hu (s + w) (m - w)
  have hsplit : ∑ j ∈ range m, g j =
      ∑ j ∈ range w, g (s + j) + ∑ j ∈ range (m - w), g (s + w + j) := by
    rw [← sum_shift_period hgper s]
    have h := sum_range_add (fun j => g (s + j)) w (m - w)
    rw [show w + (m - w) = m by omega] at h
    rw [h]
    congr 1
    exact sum_congr rfl (fun j _ => by rw [add_assoc])
  have hlam := lam_le_sum_g hy hp hper hpred
  -- assemble
  have hB0 : 0 ≤ 1 / ((2 : ℝ) ^ a2 - 1) := by
    have : (2 : ℝ) ≤ 2 ^ a2 := by
      calc (2 : ℝ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a2 := pow_le_pow_right₀ (by norm_num) ha2
    exact div_nonneg zero_le_one (by linarith)
  have e1 : ((w - 1 : ℕ) : ℝ) * (1 / ((2 : ℝ) ^ a2 - 1)) ≤
      ((m2 - 1 : ℕ) : ℝ) / ((2 : ℝ) ^ a2 - 1) := by
    rw [div_eq_mul_one_div ((m2 - 1 : ℕ) : ℝ)]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (show w - 1 ≤ m2 - 1 by omega)) hB0
  have e2 : (quadCharge (m - w) : ℝ) / (4 * N) ≤ (quadCharge (n - m2) : ℝ) / (4 * N) := by
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact_mod_cast quadCharge_mono (show m - w ≤ n - m2 by omega)
  have hsum : ∑ j ∈ range m, g j = ∑ j ∈ range (runs p y), gterm y j := rfl
  linarith

/-! ### The kill as a computation -/

/-- **A kill with quads**: `hkillP` with the charge `quadCharge (n − m₂) / (4N)`. -/
theorem hkillQ {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 a1 a2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n)
    (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2) (c0 : K0 * L3 < p0 * L2)
    (c1 : a1 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 179)
    (c2 : 612 * a2 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 791 * 179)
    (c3 : 10 ^ d * (quadCharge (n - m2) * (2 ^ a1 - 1) * (2 ^ a2 - 1) + 4 * N * (2 ^ a2 - 1) +
        (m2 - 1) * (4 * N) * (2 ^ a1 - 1)) <
      (p0 * L2 - K0 * L3) * (4 * N) * (2 ^ a1 - 1) * (2 ^ a2 - 1)) : False := by
  have h21 := thm21_quads (P := 485) (Q := 306) (N := N) hy hp hper hpred hN0 hu hn
    hm2 hm2n ha1 ha2 (by norm_num) (by norm_num) (by decide +kernel) (by rw [hK]; exact c1)
    (by rw [hK]; exact c2)
  rw [hK, hpp] at h21
  have hlo := lam_lower hl2 hl3 (hpp ▸ hp) c0
  have hfin := kill_arith (N := 4 * N) (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega)))
    (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega))) (by omega) (by positivity) c3
  rw [cast_two_pow_sub_one, cast_two_pow_sub_one] at hfin
  simp only [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_mul] at h21 hfin
  linarith

/-- `hok` with the quad charge outside the window (`hokQ_sound`). -/
def hokQ (N d L2 L3 n m2 K p : ℕ) : Bool :=
  decide (1 ≤ m2) && decide (m2 ≤ n) && decide (1 ≤ hA1 n m2 K) && decide (1 ≤ hA2 n m2 K) &&
    decide (K * L3 < p * L2) &&
    decide (10 ^ d * (quadCharge (n - m2) * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1) +
        4 * N * (2 ^ hA2 n m2 K - 1) + (m2 - 1) * (4 * N) * (2 ^ hA1 n m2 K - 1)) <
      (p * L2 - K * L3) * (4 * N) * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1))

/-- Try the window sizes `k, k − 1, …, 1`. -/
def hsearchQ (N d L2 L3 n K p : ℕ) : ℕ → Bool
  | 0 => false
  | k + 1 => hokQ N d L2 L3 n (k + 1) K p || hsearchQ N d L2 L3 n K p k

theorem hokQ_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (h : hokQ N d L2 L3 n m2 K0 p0 = true) : False := by
  simp only [hokQ, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩ := h
  have c1 : hA1 n m2 K0 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 179 := by
    have := Nat.div_mul_le_self (m2 * K0 * 306 ^ (m2 - 1) * 179) (n * (485 ^ m2 - 306 ^ m2))
    calc hA1 n m2 K0 * n * (485 ^ m2 - 306 ^ m2) =
        hA1 n m2 K0 * (n * (485 ^ m2 - 306 ^ m2)) := by ring
      _ ≤ m2 * K0 * 306 ^ (m2 - 1) * 179 / (n * (485 ^ m2 - 306 ^ m2)) *
          (n * (485 ^ m2 - 306 ^ m2)) := Nat.mul_le_mul_right _ (min_le_left _ _)
      _ ≤ _ := this
  have c2 : 612 * hA2 n m2 K0 * n * (485 ^ m2 - 306 ^ m2) ≤
      m2 * K0 * 306 ^ (m2 - 1) * 791 * 179 := by
    have := Nat.div_mul_le_self (m2 * K0 * 306 ^ (m2 - 1) * 791 * 179)
      (612 * n * (485 ^ m2 - 306 ^ m2))
    calc 612 * hA2 n m2 K0 * n * (485 ^ m2 - 306 ^ m2) =
        hA2 n m2 K0 * (612 * n * (485 ^ m2 - 306 ^ m2)) := by ring
      _ ≤ m2 * K0 * 306 ^ (m2 - 1) * 791 * 179 / (612 * n * (485 ^ m2 - 306 ^ m2)) *
          (612 * n * (485 ^ m2 - 306 ^ m2)) := Nat.mul_le_mul_right _ (min_le_left _ _)
      _ ≤ _ := this
  exact hkillQ hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp h1 h2 h3 h4 h5 c1 c2 h6

theorem hsearchQ_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0) :
    ∀ k, hsearchQ N d L2 L3 n K0 p0 k = true → False
  | 0, h => by simp [hsearchQ] at h
  | k + 1, h => by
    simp only [hsearchQ, Bool.or_eq_true] at h
    rcases h with h | h
    · exact hokQ_sound hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp h
    · exact hsearchQ_sound hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp k h

end Cycles
