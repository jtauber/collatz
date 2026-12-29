import Cycles.Climbs
import Cycles.Block
import Cycles.Logs

/-!
# Hercher's Theorem 21, our form

Stage C of `HERCHER91_PLAN.md` (S5). Take a cycle of length `p` through a run start `y`, with
`K` odd members, `m = runs p y ≤ n` runs and every member at least `N`. Let `ρ = P/Q ≥ log₂ 3`
(`3^Q ≤ 2^P`), `G r = 1 + ρ + ⋯ + ρ^(r-1)`, and pick a window size `1 ≤ m₂ ≤ n`. Then

  `Λ = p log 2 − K log 3 ≤ (n − m₂)/N + 1/(2^(a₁) − 1) + (m₂ − 1)/(2^(a₂) − 1)`

for any whole numbers `a₁, a₂ ≥ 1` below the two floors `v = m₂ K / (n G m₂)` and `c v`,
`c = (1 + ρ)/2` (`thm21`). In integers, with `G m₂ (P − Q) Q^(m₂−1) = P^(m₂) − Q^(m₂)`, the
floor conditions read

  `a₁ n (P^(m₂) − Q^(m₂)) ≤ m₂ K Q^(m₂−1) (P − Q)`,
  `2Q a₂ n (P^(m₂) − Q^(m₂)) ≤ m₂ K Q^(m₂−1) (P + Q)(P − Q)`.

The proof: Corollary 5 one run at a time (`lam_le_sum_inv`) bounds `Λ` by `Σ 1/s_j` over the run
starts. Take `x_j = log (s_j + 1)`: a periodic chain `x_(j+1) ≤ ρ x_j` with `Σ x_j ≥ K log 2`
(`Cycles/Climbs.lean`). The window of `w = min m₂ m` runs with the largest sum carries `v log 2`
times `G w` (one window size serves every `m ≤ n`), so by the two floors (`Cycles/Block.lean`)
one run start in it has `s + 1 ≥ 2^(a₁)` and the rest `s + 1 ≥ 2^(a₂)`; outside the window,
`s ≥ N`.

`hkill` is the integer form: `ρ = 485/306`, any floor `N > 0` (`2^71`, `2^77`, or the floor of
a fractional power of 2), and decimal brackets for `log 2` and `log 3` bound `Λ` from below.
The certificates (`Cycles/HCert91.lean`, `Cycles/HCert101At77.lean`) run it as a computation:
`hok` computes the floors `a₁, a₂` by floor division (capped at 1024) and checks one window
size, `hsearch` tries `m₂ = n, n − 1, …, 1`, and `hsearch_sound` says that a point that passes
is not a cycle.
-/

namespace Cycles

open Terras Real Finset

/-- `log (s + 1) ≥ a log 2` with `a ≥ 1` gives `1/s ≤ 1/(2^a − 1)`. -/
lemma inv_le_of_log {s a : ℕ} (ha : 1 ≤ a) (hs : 0 < s)
    (h : (a : ℝ) * log 2 ≤ log ((s : ℝ) + 1)) : 1 / (s : ℝ) ≤ 1 / ((2 : ℝ) ^ a - 1) := by
  rw [← Real.log_pow] at h
  have h2 : (2 : ℝ) ^ a ≤ (s : ℝ) + 1 :=
    (Real.log_le_log_iff (by positivity) (by positivity)).mp h
  have h1 : (2 : ℝ) ≤ 2 ^ a := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ a := pow_le_pow_right₀ (by norm_num) ha
  exact one_div_le_one_div_of_le (by linarith) (by linarith)

/-- `G r (P − Q) Q^(r−1) = P^r − Q^r` for `ρ = P/Q`. -/
lemma geom_PQ {P Q : ℝ} (hQ : 0 < Q) {r : ℕ} (hr : 1 ≤ r) :
    (∑ i ∈ range r, (P / Q) ^ i) * ((P - Q) * Q ^ (r - 1)) = P ^ r - Q ^ r := by
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
  rw [Nat.add_sub_cancel]
  have h := geom_sum_mul (P / Q) (k + 1)
  have hQ' : Q ≠ 0 := hQ.ne'
  calc (∑ i ∈ range (k + 1), (P / Q) ^ i) * ((P - Q) * Q ^ k)
      = ((∑ i ∈ range (k + 1), (P / Q) ^ i) * (P / Q - 1)) * Q ^ (k + 1) := by
        field_simp
        ring
    _ = ((P / Q) ^ (k + 1) - 1) * Q ^ (k + 1) := by rw [h]
    _ = P ^ (k + 1) - Q ^ (k + 1) := by
        rw [div_pow]
        field_simp

lemma geom_mono {ρ : ℝ} (hρ : 0 ≤ ρ) {a b : ℕ} (hab : a ≤ b) :
    ∑ i ∈ range a, ρ ^ i ≤ ∑ i ∈ range b, ρ ^ i :=
  sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr hab)
    (fun i _ _ => pow_nonneg hρ i)

/-- **Theorem 21, our form.** See the module docstring. -/
theorem thm21 {y p n m2 a1 a2 P Q N : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N) (hN : ∀ i, N ≤ T^[i] y)
    (hn : runs p y ≤ n) (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n) (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2)
    (hQ : 0 < Q) (hQP : Q < P) (h32 : 3 ^ Q ≤ 2 ^ P)
    (c1 : a1 * n * (P ^ m2 - Q ^ m2) ≤ m2 * oddCount p y * Q ^ (m2 - 1) * (P - Q))
    (c2 : 2 * Q * a2 * n * (P ^ m2 - Q ^ m2) ≤
      m2 * oddCount p y * Q ^ (m2 - 1) * (P + Q) * (P - Q)) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤
      ((n - m2 : ℕ) : ℝ) / N + 1 / ((2 : ℝ) ^ a1 - 1) +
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
  have hfN : ∀ j, f j ≤ 1 / (N : ℝ) := fun j => by
    have : N ≤ start y j := hN (pos y j)
    exact one_div_le_one_div_of_le (by exact_mod_cast hN0) (by exact_mod_cast this)
  have hA : f (s + j0) ≤ 1 / ((2 : ℝ) ^ a1 - 1) :=
    inv_le_of_log ha1 (hstart0 _) (ha1V.trans (hlow j0 hj0))
  have hB : ∀ j < w, j ≠ j0 → f (s + j) ≤ 1 / ((2 : ℝ) ^ a2 - 1) := fun j hj hne =>
    inv_le_of_log ha2 (hstart0 _) (ha2V.trans (hhigh j hj hne))
  have hwin := sum_le_one_plus_rest (g := fun j => f (s + j)) hj0 hA hB
  have hout : ∑ j ∈ range (m - w), f (s + w + j) ≤ ((m - w : ℕ) : ℝ) * (1 / (N : ℝ)) := by
    have := sum_le_card_nsmul (range (m - w)) (fun j => f (s + w + j)) (1 / (N : ℝ))
      (fun j _ => hfN _)
    rwa [card_range, nsmul_eq_mul] at this
  have hsplit : ∑ j ∈ range m, f j =
      ∑ j ∈ range w, f (s + j) + ∑ j ∈ range (m - w), f (s + w + j) := by
    rw [← sum_shift_period hfper s]
    have h := sum_range_add (fun j => f (s + j)) w (m - w)
    rw [show w + (m - w) = m by omega] at h
    rw [h]
    congr 1
    exact sum_congr rfl (fun j _ => by rw [add_assoc])
  have hlam := lam_le_sum_inv hy hp hper hpred
  -- assemble
  have hB0 : 0 ≤ 1 / ((2 : ℝ) ^ a2 - 1) := by
    have : (2 : ℝ) ≤ 2 ^ a2 := by
      calc (2 : ℝ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a2 := pow_le_pow_right₀ (by norm_num) ha2
    exact div_nonneg zero_le_one (by linarith)
  have hNr : (0 : ℝ) ≤ 1 / (N : ℝ) := by positivity
  have e1 : ((w - 1 : ℕ) : ℝ) * (1 / ((2 : ℝ) ^ a2 - 1)) ≤
      ((m2 - 1 : ℕ) : ℝ) / ((2 : ℝ) ^ a2 - 1) := by
    rw [div_eq_mul_one_div ((m2 - 1 : ℕ) : ℝ)]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (show w - 1 ≤ m2 - 1 by omega)) hB0
  have e2 : ((m - w : ℕ) : ℝ) * (1 / (N : ℝ)) ≤ ((n - m2 : ℕ) : ℝ) / N := by
    rw [div_eq_mul_one_div ((n - m2 : ℕ) : ℝ)]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (show m - w ≤ n - m2 by omega)) hNr
  have hsum : ∑ j ∈ range m, f j = ∑ j ∈ range (runs p y), 1 / (start y j : ℝ) := rfl
  linarith

/-- The Λ lower bound from decimal brackets `L₂/10^d < log 2` and `log 3 < L₃/10^d`. -/
lemma lam_lower {d L2 L3 K0 p0 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) (hp0 : 0 < p0) (c0 : K0 * L3 < p0 * L2) :
    ((p0 * L2 - K0 * L3 : ℕ) : ℝ) / 10 ^ d < (p0 : ℝ) * log 2 - (K0 : ℝ) * log 3 := by
  rw [Nat.cast_sub c0.le]
  push_cast
  have hp : (0 : ℝ) < p0 := by exact_mod_cast hp0
  have e1 := mul_lt_mul_of_pos_left hl2 hp
  have e2 := mul_le_mul_of_nonneg_left hl3.le (Nat.cast_nonneg (α := ℝ) K0)
  have : ((p0 : ℝ) * L2 - K0 * L3) / 10 ^ d = p0 * (L2 / 10 ^ d) - K0 * (L3 / 10 ^ d) := by
    ring
  rw [this]
  linarith

/-- The arithmetic of a kill, over plain variables: `T (A E₁ E₂ + N E₂ + B N E₁) < D N E₁ E₂`
gives `A/N + 1/E₁ + B/E₂ < D/T`. -/
lemma kill_arith {A B D E1 E2 N T : ℕ} (hE1 : 0 < E1) (hE2 : 0 < E2) (hN : 0 < N) (hT : 0 < T)
    (h : T * (A * E1 * E2 + N * E2 + B * N * E1) < D * N * E1 * E2) :
    (A : ℝ) / N + 1 / (E1 : ℝ) + (B : ℝ) / E2 < (D : ℝ) / T := by
  have hE1r : (0 : ℝ) < E1 := by exact_mod_cast hE1
  have hE2r : (0 : ℝ) < E2 := by exact_mod_cast hE2
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hTr : (0 : ℝ) < T := by exact_mod_cast hT
  have hr : (T : ℝ) * (A * E1 * E2 + N * E2 + B * N * E1) < D * N * E1 * E2 := by
    exact_mod_cast h
  have key : ((A : ℝ) / N + 1 / (E1 : ℝ) + (B : ℝ) / E2) * (N * E1 * E2) =
      A * E1 * E2 + N * E2 + B * N * E1 := by
    field_simp
  have hpos : (0 : ℝ) < N * E1 * E2 := by positivity
  rw [lt_div_iff₀ hTr]
  refine lt_of_mul_lt_mul_right (a := (N : ℝ) * E1 * E2) ?_ hpos.le
  calc ((A : ℝ) / N + 1 / (E1 : ℝ) + (B : ℝ) / E2) * T * (N * E1 * E2)
      = T * (((A : ℝ) / N + 1 / (E1 : ℝ) + (B : ℝ) / E2) * (N * E1 * E2)) := by ring
    _ = T * (A * E1 * E2 + N * E2 + B * N * E1) := by rw [key]
    _ < D * N * E1 * E2 := hr
    _ = D * (N * E1 * E2) := by ring

lemma cast_two_pow_sub_one (a : ℕ) : ((2 ^ a - 1 : ℕ) : ℝ) = (2 : ℝ) ^ a - 1 := by
  rw [Nat.cast_sub Nat.one_le_two_pow]
  push_cast
  ring

/-- **A Hercher kill.** A cycle through a run start `y`, with every member at least `N > 0` and
at most `n` runs, does not have `K₀` odd members and length `p₀`, given a window size `m₂`
and floors `a₁, a₂` that pass the integer conditions (`ρ = 485/306`, and `log 2`, `log 3`
bracketed by `L₂/10^d` and `L₃/10^d`). -/
theorem hkill {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 a1 a2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hN : ∀ i, N ≤ T^[i] y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (hm2 : 1 ≤ m2) (hm2n : m2 ≤ n)
    (ha1 : 1 ≤ a1) (ha2 : 1 ≤ a2) (c0 : K0 * L3 < p0 * L2)
    (c1 : a1 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 179)
    (c2 : 612 * a2 * n * (485 ^ m2 - 306 ^ m2) ≤ m2 * K0 * 306 ^ (m2 - 1) * 791 * 179)
    (c3 : 10 ^ d * ((n - m2) * (2 ^ a1 - 1) * (2 ^ a2 - 1) + N * (2 ^ a2 - 1) +
        (m2 - 1) * N * (2 ^ a1 - 1)) <
      (p0 * L2 - K0 * L3) * N * (2 ^ a1 - 1) * (2 ^ a2 - 1)) : False := by
  have h21 := thm21 (P := 485) (Q := 306) (N := N) hy hp hper hpred hN0 hN hn
    hm2 hm2n ha1 ha2 (by norm_num) (by norm_num) (by decide +kernel) (by rw [hK]; exact c1)
    (by rw [hK]; exact c2)
  rw [hK, hpp] at h21
  have hlo := lam_lower hl2 hl3 (hpp ▸ hp) c0
  have hfin := kill_arith (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega)))
    (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (by omega))) hN0 (by positivity) c3
  rw [cast_two_pow_sub_one, cast_two_pow_sub_one] at hfin
  simp only [Nat.cast_pow, Nat.cast_ofNat] at h21 hfin
  linarith

/-! ### The kill as a computation -/

/-- The first floor of a kill: `⌊m₂ K Q^(m₂−1) (P − Q) / (n (P^(m₂) − Q^(m₂)))⌋`, `ρ = 485/306`,
capped at 1024 (any smaller floor is also a floor, and `2^1024` keeps the check small). -/
def hA1 (n m2 K : ℕ) : ℕ := min (m2 * K * 306 ^ (m2 - 1) * 179 / (n * (485 ^ m2 - 306 ^ m2))) 1024

/-- The second floor: `⌊m₂ K Q^(m₂−1) (P + Q)(P − Q) / (2Q n (P^(m₂) − Q^(m₂)))⌋`, capped. -/
def hA2 (n m2 K : ℕ) : ℕ :=
  min (m2 * K * 306 ^ (m2 - 1) * 791 * 179 / (612 * n * (485 ^ m2 - 306 ^ m2))) 1024

/-- Window size `m₂` kills `(K, p)` for every cycle with at most `n` runs and every member at
least `N > 0`, with `log 2 > L₂/10^d` and `log 3 < L₃/10^d` (`hok_sound`). -/
def hok (N d L2 L3 n m2 K p : ℕ) : Bool :=
  decide (1 ≤ m2) && decide (m2 ≤ n) && decide (1 ≤ hA1 n m2 K) && decide (1 ≤ hA2 n m2 K) &&
    decide (K * L3 < p * L2) &&
    decide (10 ^ d * ((n - m2) * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1) +
        N * (2 ^ hA2 n m2 K - 1) + (m2 - 1) * N * (2 ^ hA1 n m2 K - 1)) <
      (p * L2 - K * L3) * N * (2 ^ hA1 n m2 K - 1) * (2 ^ hA2 n m2 K - 1))

/-- Try the window sizes `k, k − 1, …, 1`. -/
def hsearch (N d L2 L3 n K p : ℕ) : ℕ → Bool
  | 0 => false
  | k + 1 => hok N d L2 L3 n (k + 1) K p || hsearch N d L2 L3 n K p k

theorem hok_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n m2 K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hN : ∀ i, N ≤ T^[i] y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0)
    (h : hok N d L2 L3 n m2 K0 p0 = true) : False := by
  simp only [hok, Bool.and_eq_true, decide_eq_true_eq] at h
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
  exact hkill hl2 hl3 hy hp hper hpred hN0 hN hn hK hpp h1 h2 h3 h4 h5 c1 c2 h6

theorem hsearch_sound {N d L2 L3 : ℕ} (hl2 : (L2 : ℝ) / 10 ^ d < log 2)
    (hl3 : log 3 < (L3 : ℝ) / 10 ^ d) {y p n K0 p0 : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hper : T^[p] y = y) (hpred : T^[p - 1] y % 2 = 0) (hN0 : 0 < N)
    (hN : ∀ i, N ≤ T^[i] y) (hn : runs p y ≤ n) (hK : oddCount p y = K0) (hpp : p = p0) :
    ∀ k, hsearch N d L2 L3 n K0 p0 k = true → False
  | 0, h => by simp [hsearch] at h
  | k + 1, h => by
    simp only [hsearch, Bool.or_eq_true] at h
    rcases h with h | h
    · exact hok_sound hl2 hl3 hy hp hper hpred hN0 hN hn hK hpp h
    · exact hsearch_sound hl2 hl3 hy hp hper hpred hN0 hN hn hK hpp k h

end Cycles
