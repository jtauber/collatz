import Cycles.Hercher

/-!
# Pairs of runs: a sharper charge outside the window

`thm21` charges each run outside its window `1/N`. Keeping the whole of Corollary 5 for a run,

  `Λ = Σ_j log (1 + (1 − (2/3)^(k_j)) / s_j) ≤ Σ_j g_j`,  `g_j = (1 − (2/3)^(k_j)) / s_j`

(`lam_le_sum_g`, from the exact block equation `2^(k+l) s' + 2^k = 3^k (s + 1)`), two consecutive
runs together cost at most `3/(2N)` when every `n ≤ N − 1` reaches 1 (`pair_le`):

* a fall of two or more halvings puts the run's start at `s ≥ 2N + 1` (F2, Hercher's Lemma 9);
* after a single halving, `s + 1 = (2/3)^k (2 s' + 1)`: for `k = 1` that is `3s = 4s' − 1 ≥ 2N`,
  and for `k ≥ 2` the next start is at least `s / (2 (2/3)^k)`, so the pair costs at most
  `(1 + (2/3)^k)/s ≤ (13/9)/N`.

So `R` consecutive runs cost at most `(3 ⌊R/2⌋ + 2 (R mod 2)) / (2N)` (`arc_le`), and
`thm21_pairs` is `thm21` with that charge for the `n − m₂` runs outside the window. `hkillP`,
`hokP`, `hsearchP` and `no_mcycles_of_pairs` follow `hkill`, `hok`, `hsearch` and
`no_mcycles_of`. Hercher's Theorem 14 charges `(97 R + 73)/(162 N)` for `R ≥ 2`: less for long
arcs, more for two runs.
-/

namespace Cycles

open Terras Real Finset

/-! ### The exact charge of a run -/

/-- One block exactly: `2^(blockLen y) y' + 2^k = 3^k (y + 1)`, `k` its odd steps. -/
lemma block_exact {y : ℕ} (hy : y % 2 = 1) :
    2 ^ blockLen y * T^[blockLen y] y + 2 ^ oddCount (blockLen y) y =
      3 ^ oddCount (blockLen y) y * (y + 1) := by
  obtain ⟨k, j, -, -, hodd, hev, -, hb⟩ := block_spec hy
  have hoc : oddCount (k + j) y = k := by rw [(even_run hev).2, oddCount_of_odd hodd]
  have hrun := odd_run hodd
  have hhalf := even_steps_eq hev
  rw [hb, hoc, pow_add, mul_assoc, hhalf, ← hrun]
  ring

/-- `(2/3)^k 3^k = 2^k`. -/
lemma two_thirds_pow (k : ℕ) : (3 : ℝ) ^ k * (2 / 3) ^ k = 2 ^ k := by
  rw [← mul_pow]
  norm_num

/-- The block equation in logs: `b log 2 + log y' = k log 3 + log (y + 1 − (2/3)^k)`. -/
lemma block_log_exact {y : ℕ} (hy : y % 2 = 1) :
    (blockLen y : ℝ) * log 2 + log (T^[blockLen y] y : ℝ) =
      (oddCount (blockLen y) y : ℝ) * log 3 +
        log ((y : ℝ) + 1 - (2 / 3 : ℝ) ^ oddCount (blockLen y) y) := by
  have he := block_exact hy
  set b := blockLen y
  set k := oddCount b y
  have hy'odd : T^[b] y % 2 = 1 := block_odd hy
  have hy'0 : (0 : ℝ) < (T^[b] y : ℝ) := by exact_mod_cast (show 0 < T^[b] y by omega)
  have hy1 : (1 : ℝ) ≤ y := by exact_mod_cast (show 1 ≤ y by omega)
  have hu1 : (2 / 3 : ℝ) ^ k ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have hpos : (0 : ℝ) < (y : ℝ) + 1 - (2 / 3) ^ k := by linarith
  have hr : (2 : ℝ) ^ b * (T^[b] y : ℝ) = 3 ^ k * ((y : ℝ) + 1 - (2 / 3) ^ k) := by
    have h1 : (2 : ℝ) ^ b * (T^[b] y : ℝ) + 2 ^ k = 3 ^ k * ((y : ℝ) + 1) := by
      exact_mod_cast he
    rw [mul_sub, two_thirds_pow]
    linarith
  have hl := congrArg log hr
  rw [Real.log_mul (by positivity) hy'0.ne', Real.log_mul (by positivity) hpos.ne',
    Real.log_pow, Real.log_pow] at hl
  linarith

/-- The exact charge of run `j`: `g_j = (1 − (2/3)^(k_j)) / s_j`. -/
noncomputable def gterm (y j : ℕ) : ℝ := (1 - (2 / 3 : ℝ) ^ klen y j) / start y j

lemma sum_log_pos {y : ℕ} (hy : y % 2 = 1) : ∀ j,
    (pos y j : ℝ) * log 2 + ∑ i ∈ range j, log (start y (i + 1) : ℝ) =
      (oddCount (pos y j) y : ℝ) * log 3 +
        ∑ i ∈ range j, log ((start y i : ℝ) + 1 - (2 / 3 : ℝ) ^ klen y i)
  | 0 => by simp
  | j + 1 => by
    have ih := sum_log_pos hy j
    have hb := block_log_exact (start_odd hy j)
    rw [← start_succ] at hb
    rw [pos_succ, oddCount_add, sum_range_succ, sum_range_succ]
    have hk : klen y j = oddCount (blockLen (start y j)) (start y j) := rfl
    have ho : oddCount (blockLen (start y j)) (T^[pos y j] y) = klen y j := rfl
    rw [ho]
    rw [← hk] at hb
    push_cast
    linarith

/-- **Corollary 5, exactly, one run at a time**: `Λ ≤ Σ_{j<m} g_j`. -/
theorem lam_le_sum_g {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤ ∑ j ∈ range (runs p y), gterm y j := by
  have h := sum_log_pos hy (runs p y)
  rw [pos_runs hy hp hper hpred] at h
  have hsh : ∑ i ∈ range (runs p y), log (start y (i + 1) : ℝ) =
      ∑ i ∈ range (runs p y), log (start y i : ℝ) := by
    have h0 : start y (runs p y) = start y 0 := by
      have := start_period hy hp hper hpred 0
      rwa [zero_add] at this
    rcases Nat.eq_zero_or_pos (runs p y) with hm | hm
    · simp [hm]
    · obtain ⟨m, hm'⟩ : ∃ m, runs p y = m + 1 := ⟨runs p y - 1, by omega⟩
      rw [hm'] at h0 ⊢
      rw [sum_range_succ, sum_range_succ', h0]
  rw [hsh] at h
  have hterm : ∀ j, log ((start y j : ℝ) + 1 - (2 / 3 : ℝ) ^ klen y j) - log (start y j : ℝ) ≤
      gterm y j := fun j => by
    have hs0 : (0 : ℝ) < start y j := by
      have := start_odd hy j
      exact_mod_cast (show 0 < start y j by omega)
    have hu1 : (2 / 3 : ℝ) ^ klen y j ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    have hpos : (0 : ℝ) < (start y j : ℝ) + 1 - (2 / 3) ^ klen y j := by linarith
    rw [← Real.log_div hpos.ne' hs0.ne']
    have h1 := Real.log_le_sub_one_of_pos (div_pos hpos hs0)
    have h2 : ((start y j : ℝ) + 1 - (2 / 3) ^ klen y j) / start y j - 1 = gterm y j := by
      unfold gterm
      field_simp
      ring
    linarith
  have hs := sum_le_sum (fun j (_ : j ∈ range (runs p y)) => hterm j)
  rw [sum_sub_distrib] at hs
  linarith

/-! ### Two runs at a time -/

/-- `g_j ≤ 1 / s_j`. -/
lemma gterm_le_inv {y : ℕ} (hy : y % 2 = 1) (j : ℕ) : gterm y j ≤ 1 / (start y j : ℝ) := by
  have hs0 : (0 : ℝ) < start y j := by
    have := start_odd hy j
    exact_mod_cast (show 0 < start y j by omega)
  unfold gterm
  apply div_le_div_of_nonneg_right _ hs0.le
  have : (0 : ℝ) ≤ (2 / 3) ^ klen y j := by positivity
  linarith

/-- `g_j ≤ 1/N` when every `n ≤ N − 1` reaches 1. -/
lemma gterm_le_floor {N y : ℕ} (hy : y % 2 = 1) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (j : ℕ) : gterm y j ≤ 1 / (N : ℝ) := by
  have hs : N ≤ start y j := by have := start_floor hu j; omega
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  exact (gterm_le_inv hy j).trans (one_div_le_one_div_of_le hNr (by exact_mod_cast hs))

/-- **Two consecutive runs** cost at most `3/(2N)`. -/
theorem pair_le {N y : ℕ} (hy : y % 2 = 1) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (j : ℕ) : gterm y j + gterm y (j + 1) ≤ 3 / (2 * (N : ℝ)) := by
  set s := start y j with hsdef
  have hs := start_odd hy j
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  have hsN : N ≤ s := by have := start_floor hu j; omega
  have hs'N : N ≤ start y (j + 1) := by have := start_floor hu (j + 1); omega
  have hsr : (N : ℝ) ≤ s := by exact_mod_cast hsN
  have hs'r : (N : ℝ) ≤ start y (j + 1) := by exact_mod_cast hs'N
  have hs0 : (0 : ℝ) < s := lt_of_lt_of_le hNr hsr
  have hs'0 : (0 : ℝ) < start y (j + 1) := lt_of_lt_of_le hNr hs'r
  have hg' : gterm y (j + 1) ≤ 1 / (start y (j + 1) : ℝ) := gterm_le_inv hy (j + 1)
  obtain ⟨k, l, hk1, hl1, hodd, hev, -, hb⟩ := block_spec hs
  have hkl : klen y j = k := by
    change oddCount (blockLen s) s = k
    rw [hb, (even_run hev).2, oddCount_of_odd hodd]
  rcases (show l = 1 ∨ 2 ≤ l by omega) with rfl | hl2
  · -- one halving: `2^(k+1) s' + 2^k = 3^k (s + 1)`
    have he := block_exact hs
    have hoc : oddCount (blockLen s) s = k := hkl
    rw [hoc, hb] at he
    have hs' : T^[k + 1] s = start y (j + 1) := by rw [start_succ, ← hsdef, hb]
    rw [hs'] at he
    set s' := start y (j + 1)
    set u : ℝ := (2 / 3) ^ k with hudef
    have hu0 : 0 < u := by positivity
    have heq : 2 * u * s' + u = s + 1 := by
      have h1 : (2 : ℝ) ^ (k + 1) * s' + 2 ^ k = 3 ^ k * ((s : ℝ) + 1) := by exact_mod_cast he
      have h3 : (3 : ℝ) ^ k * u = 2 ^ k := two_thirds_pow k
      have h3k : (0 : ℝ) < 3 ^ k := by positivity
      rw [pow_succ] at h1
      have : (3 : ℝ) ^ k * (2 * u * s' + u) = 3 ^ k * ((s : ℝ) + 1) := by
        rw [← h1, ← h3]
        ring
      exact mul_left_cancel₀ h3k.ne' this
    have hg : gterm y j = (1 - u) / s := by
      unfold gterm
      rw [hkl]
    rw [hg]
    rcases (show k = 1 ∨ 2 ≤ k by omega) with rfl | hk2
    · -- `3s = 4s' − 1`
      have hu23 : u = 2 / 3 := by rw [hudef]; norm_num
      rw [hu23] at heq ⊢
      have h3s : 2 * (N : ℝ) ≤ 3 * s := by
        have : (1 : ℝ) ≤ N := by exact_mod_cast hN0
        nlinarith
      have e1 : (1 - 2 / 3 : ℝ) / s ≤ 1 / (2 * N) := by
        rw [div_le_div_iff₀ hs0 (by positivity)]
        linarith
      have e2 : 1 / (s' : ℝ) ≤ 1 / N := one_div_le_one_div_of_le hNr hs'r
      have e3 : (3 : ℝ) / (2 * N) = 1 / (2 * N) + 1 / N := by field_simp; ring
      linarith
    · -- `(2/3)^k ≤ 4/9`, and `1/s' ≤ 2u/s`
      have hu49 : u ≤ 4 / 9 := by
        rw [hudef]
        calc (2 / 3 : ℝ) ^ k ≤ (2 / 3) ^ 2 :=
              pow_le_pow_of_le_one (by norm_num) (by norm_num) hk2
          _ = 4 / 9 := by norm_num
      have hinv : 1 / (s' : ℝ) ≤ 2 * u / s := by
        rw [div_le_div_iff₀ hs'0 hs0]
        nlinarith
      have e1 : (1 - u) / s + 2 * u / s ≤ 3 / (2 * N) := by
        rw [← add_div, div_le_div_iff₀ hs0 (by positivity)]
        nlinarith
      linarith
  · -- F2: two halvings put `s ≥ 2N + 1`
    have h0 : T^[k] s % 2 = 0 := by simpa using hev 0 (by omega)
    have h1 : T^[k + 1] s % 2 = 0 := hev 1 (by omega)
    have hf2 : 2 * (N - 1) + 3 ≤ s := (hu.shift (pos y j)).floor2 hk1 hodd h0 h1
    have h2s : 2 * (N : ℝ) ≤ s := by
      have : 2 * N ≤ s := by omega
      exact_mod_cast this
    have e1 : gterm y j ≤ 1 / (2 * N) :=
      (gterm_le_inv hy j).trans (one_div_le_one_div_of_le (by positivity) h2s)
    have e2 : 1 / (start y (j + 1) : ℝ) ≤ 1 / N := one_div_le_one_div_of_le hNr hs'r
    have e3 : (3 : ℝ) / (2 * N) = 1 / (2 * N) + 1 / N := by field_simp; ring
    linarith

/-- The charge for `R` runs in pairs: `3 ⌊R/2⌋ + 2 (R mod 2)`, in units of `1/(2N)`. -/
def pairCharge (R : ℕ) : ℕ := 3 * (R / 2) + 2 * (R % 2)

lemma pairCharge_mono {R R' : ℕ} (h : R ≤ R') : pairCharge R ≤ pairCharge R' := by
  unfold pairCharge
  omega

/-- **`R` consecutive runs** cost at most `pairCharge R / (2N)`. -/
theorem arc_le {N y : ℕ} (hy : y % 2 = 1) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (a R : ℕ) : ∑ i ∈ range R, gterm y (a + i) ≤ (pairCharge R : ℝ) / (2 * N) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  have even : ∀ q, ∑ i ∈ range (2 * q), gterm y (a + i) ≤ (3 * q : ℝ) / (2 * N) := by
    intro q
    induction q with
    | zero => simp
    | succ q ih =>
      rw [show 2 * (q + 1) = 2 * q + 1 + 1 by ring, sum_range_succ, sum_range_succ]
      have hp := pair_le hy hN0 hu (a + 2 * q)
      rw [show a + 2 * q + 1 = a + (2 * q + 1) by ring] at hp
      have e : (3 * ((q + 1 : ℕ) : ℝ)) / (2 * N) = 3 * q / (2 * N) + 3 / (2 * N) := by
        push_cast
        ring
      push_cast at e ⊢
      linarith
  have hR : R = 2 * (R / 2) + R % 2 := (Nat.div_add_mod R 2).symm
  rcases Nat.mod_two_eq_zero_or_one R with h | h
  · rw [hR, h, add_zero]
    have := even (R / 2)
    unfold pairCharge
    rw [show (2 * (R / 2)) / 2 = R / 2 by omega, show 2 * (R / 2) % 2 = 0 by omega]
    push_cast
    simpa using this
  · rw [hR, h, sum_range_succ]
    have e1 := even (R / 2)
    have e2 := gterm_le_floor hy hN0 hu (a + 2 * (R / 2))
    unfold pairCharge
    rw [show (2 * (R / 2) + 1) / 2 = R / 2 by omega, show (2 * (R / 2) + 1) % 2 = 1 by omega]
    have e3 : (1 : ℝ) / N = 2 / (2 * N) := by field_simp
    push_cast
    have e4 : (3 * ((R / 2 : ℕ) : ℝ) + 2) / (2 * N) = 3 * ((R / 2 : ℕ) : ℝ) / (2 * N) +
        2 / (2 * N) := by ring
    rw [e4]
    linarith

/-! ### Theorem 21 with pairs -/

/-- **Theorem 21 with pairs**: `thm21` with `pairCharge (n − m₂) / (2N)` for the runs outside
the window in place of `(n − m₂)/N`, when every `n ≤ N − 1` reaches 1. The window is the same;
its runs are charged `g_j ≤ 1/s_j`, and the arc outside it `arc_le`. -/
theorem thm21_pairs {y p n m2 a1 a2 P Q N : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N) (hu : Unreachable (N - 1) y)
    (hn : runs p y ≤ n) (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n) (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2)
    (hQ : 0 < Q) (hQP : Q < P) (h32 : 3 ^ Q ≤ 2 ^ P)
    (c1 : a1 * n * (P ^ m2 - Q ^ m2) ≤ m2 * oddCount p y * Q ^ (m2 - 1) * (P - Q))
    (c2 : 2 * Q * a2 * n * (P ^ m2 - Q ^ m2) ≤
      m2 * oddCount p y * Q ^ (m2 - 1) * (P + Q) * (P - Q)) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤
      (pairCharge (n - m2) : ℝ) / (2 * N) + 1 / ((2 : ℝ) ^ a1 - 1) +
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
  -- the exact charges `g_j ≤ 1/s_j`, in pairs outside the window
  set g : ℕ → ℝ := fun j => gterm y j with hg
  have hgper : ∀ j, g (j + m) = g j := fun j => by
    simp only [hg, gterm, klen, hsp]
  have hwin' : ∑ j ∈ range w, g (s + j) ≤ ∑ j ∈ range w, f (s + j) :=
    sum_le_sum (fun j _ => gterm_le_inv hy (s + j))
  have hout : ∑ j ∈ range (m - w), g (s + w + j) ≤ (pairCharge (m - w) : ℝ) / (2 * N) :=
    arc_le hy hN0 hu (s + w) (m - w)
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
  have e2 : (pairCharge (m - w) : ℝ) / (2 * N) ≤ (pairCharge (n - m2) : ℝ) / (2 * N) := by
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact_mod_cast pairCharge_mono (show m - w ≤ n - m2 by omega)
  have hsum : ∑ j ∈ range m, g j = ∑ j ∈ range (runs p y), gterm y j := rfl
  linarith

/-! ### The kill as a computation -/

/-- **A kill with pairs**: `hkill` with the charge `pairCharge (n − m₂) / (2N)` outside the
window. -/
theorem hkillP {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 a1 a2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n)
    (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2) (c0 : K0 * L3 < p0 * L2)
    (c1 : a1 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 179)
    (c2 : 612 * a2 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 791 * 179)
    (c3 : 10 ^ d * (pairCharge (n - m2) * (2 ^ a1 - 1) * (2 ^ a2 - 1) + 2 * N * (2 ^ a2 - 1) +
        (m2 - 1) * (2 * N) * (2 ^ a1 - 1)) <
      (p0 * L2 - K0 * L3) * (2 * N) * (2 ^ a1 - 1) * (2 ^ a2 - 1)) : False := by
  have h21 := thm21_pairs (P := 485) (Q := 306) (N := N) hy hp hper hpred hN0 hu hn
    hm2 hm2n ha1 ha2 (by norm_num) (by norm_num) (by decide +kernel) (by rw [hK]; exact c1)
    (by rw [hK]; exact c2)
  rw [hK, hpp] at h21
  have hlo := lam_lower hl2 hl3 (hpp ▸ hp) c0
  have hfin := kill_arith (N := 2 * N) (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega)))
    (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega))) (by omega) (by positivity) c3
  rw [cast_two_pow_sub_one, cast_two_pow_sub_one] at hfin
  simp only [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_mul] at h21 hfin
  linarith

/-- `hok` with the pair charge outside the window (`hokP_sound`). -/
def hokP (N d L2 L3 n m2 K p : ℕ) : Bool :=
  decide (1 ≤ m2) && decide (m2 ≤ n) && decide (1 ≤ hA1 n m2 K) && decide (1 ≤ hA2 n m2 K) &&
    decide (K * L3 < p * L2) &&
    decide (10 ^ d * (pairCharge (n - m2) * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1) +
        2 * N * (2 ^ hA2 n m2 K - 1) + (m2 - 1) * (2 * N) * (2 ^ hA1 n m2 K - 1)) <
      (p * L2 - K * L3) * (2 * N) * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1))

/-- Try the window sizes `k, k − 1, …, 1`. -/
def hsearchP (N d L2 L3 n K p : ℕ) : ℕ → Bool
  | 0 => false
  | k + 1 => hokP N d L2 L3 n (k + 1) K p || hsearchP N d L2 L3 n K p k

theorem hokP_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (h : hokP N d L2 L3 n m2 K0 p0 = true) : False := by
  simp only [hokP, Bool.and_eq_true, decide_eq_true_eq] at h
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
  exact hkillP hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp h1 h2 h3 h4 h5 c1 c2 h6

theorem hsearchP_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hu : Unreachable (N - 1) y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0) :
    ∀ k, hsearchP N d L2 L3 n K0 p0 k = true → False
  | 0, h => by simp [hsearchP] at h
  | k + 1, h => by
    simp only [hsearchP, Bool.or_eq_true] at h
    rcases h with h | h
    · exact hokP_sound hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp h
    · exact hsearchP_sound hl2 hl3 hy hp hper hpred hN0 hu hn hK hpp k h

/-! ### The frame -/

/-- **The frame with pairs**: `no_mcycles_of`, with the point check also given that every
`n ≤ N − 1` misses the orbit of the rotated member (`Unreachable`), as `hsearchP_sound` needs. -/
theorem no_mcycles_of_pairs {N n d a b K1 L2 L2' L3 L3' : ℕ} (hM : MeasureHyp)
    (hl2 : (L2 : ℝ) / 10 ^ d < log 2) (hl2' : log 2 < (L2' : ℝ) / 10 ^ d)
    (hl3 : (L3 : ℝ) / 10 ^ d < log 3) (hl3' : log 3 < (L3' : ℝ) / 10 ^ d)
    (hN0 : 0 < N) (h2n : 2 * n ≤ N) (ha : n ≤ 2 ^ a) (hb : K1 < 2 ^ b)
    (hcert : (65 ^ n - 41 ^ n) * (231 + a + 58 * b) ≤ 24 * K1 * 41 ^ (n - 1))
    (hpt : ∀ {y p : ℕ}, y % 2 = 1 → 0 < p → T^[p] y = y → T^[p - 1] y % 2 = 0 →
      Unreachable (N - 1) y → (∀ i, N ≤ T^[i] y) → runs p y ≤ n → 1 ≤ oddCount p y →
      oddCount p y < K1 → oddCount p y * L3 < p * L2' →
      p * L2 * N ≤ oddCount p y * L3' * N + n * 10 ^ d → False)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ N - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ i, T^[i] x ≠ 1) :
    n + 1 ≤ runs p x := by
  by_contra hlt
  push Not at hlt
  -- rotate to the least member `y`
  obtain ⟨r, hr⟩ := exists_least hp hcyc
  set y := T^[r] x with hy
  have hper : T^[p] y = y := by
    rw [hy, iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := fun i => by
    rw [hy, iter_add]
    exact hr (r + i)
  have hn : runs p y ≤ n := by
    rw [hy, runs_rotate hcyc r]
    omega
  -- every member is at least `N`
  have hu := unreachable_of_reaches_one hx hreach hnt
  have hN : ∀ i, N ≤ T^[i] y := fun i => by
    have := hu.floor (r + i)
    rw [← iter_add] at this
    rw [← hy] at this
    omega
  have hye : N ≤ y := by simpa using hN 0
  have hy0 : 0 < y := lt_of_lt_of_le hN0 hye
  have hm1 := one_le_runs hy0 hp hper hmin
  have hodd := least_odd hy0 hmin
  have hK1 := one_le_oddCount hp hodd
  -- the bound on K
  have h2 : oddCount p y < K1 := by
    refine oddCount_lt hM hy0 hp hper hmin rfl ?_ (le_trans hn ha) hb (cert_of_le hn hm1 hcert)
    omega
  -- the strip
  obtain ⟨h3, h4⟩ := strip_ineqs_gen (N := N) (D := 10 ^ d) hN0 (by positivity)
    (by exact_mod_cast hl2) (by exact_mod_cast hl2') (by exact_mod_cast hl3)
    (by exact_mod_cast hl3') (three_pow_lt hper hK1) (cor5 hy0 hper hN)
  have h4' := h4.trans (Nat.add_le_add_left (Nat.mul_le_mul_right (10 ^ d) hn) _)
  exact hpt hodd hp hper (least_pred_even hp hper hmin) (hu.shift r) hN hn hK1 h2 h3 h4'

end Cycles
