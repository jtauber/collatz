import Cycles.Sound

/-!
# From good segments to the cycle window

`D t y`, the log-defect of the `t` steps from `y`, is
`log (2^t T^[t] y / (3^o y)) - c o / (3 X0)` with `o = oddCount t y` and `c = cn / cd`.
It is additive along a trajectory (`D_add`), and it is `≤ 0` on a good segment (`D_nonpos`,
from `log x ≤ x - 1`).

`tiling`: chain good segments from an odd member of a cycle of length `p`. Two of the first
`p + 1` endpoints agree modulo `p`, so some run of whole segments covers the cycle exactly
`m ≥ 1` times, and `m D p ≤ 0`.

`window`: if the checker succeeds, then every nontrivial cycle of `T` whose members all lie
above Barina's bound `X0` has `p log 2 ≤ K (log 3 + c / (3 X0))`, where `p` is its length and
`K` the number of odd members.
-/

namespace Cycles

open Terras Real

section

variable {X0 cn cd : ℕ}

variable (X0 cn cd) in
noncomputable def D (t y : ℕ) : ℝ :=
  t * log 2 + log (T^[t] y) - log y - oddCount t y * log 3 -
    (cn / cd : ℝ) * oddCount t y / (3 * X0)

lemma D_zero (y : ℕ) : D X0 cn cd 0 y = 0 := by simp [D]

lemma D_add (t1 t2 y : ℕ) :
    D X0 cn cd (t1 + t2) y = D X0 cn cd t1 y + D X0 cn cd t2 (T^[t1] y) := by
  unfold D
  rw [oddCount_add, ← iter_add t1 t2 y]
  push_cast; ring

lemma iterate_period {y p : ℕ} (hper : T^[p] y = y) : ∀ m, T^[m * p] y = y
  | 0 => by simp
  | m + 1 => by rw [Nat.succ_mul, ← iter_add, iterate_period hper m, hper]

lemma D_mul_period {y p : ℕ} (hper : T^[p] y = y) (m : ℕ) :
    D X0 cn cd (m * p) y = m * D X0 cn cd p y := by
  induction m with
  | zero => simp [D_zero]
  | succ m ih =>
    rw [Nat.succ_mul, D_add, ih, iterate_period hper]
    push_cast; ring

lemma D_rotate {y p : ℕ} (hper : T^[p] y = y) (a : ℕ) :
    D X0 cn cd p (T^[a] y) = D X0 cn cd p y := by
  have h1 := D_add (X0 := X0) (cn := cn) (cd := cd) a p y
  have h2 := D_add (X0 := X0) (cn := cn) (cd := cd) p a y
  rw [add_comm p a, hper] at h2
  linarith

lemma D_nonpos {t y : ℕ} (hX : 0 < X0) (hcd : 0 < cd) (hy : 0 < y)
    (hg : good X0 cn cd (gOf t y) (oddCount t y) y = true) : D X0 cn cd t y ≤ 0 := by
  unfold D
  simp only [good, decide_eq_true_eq] at hg
  have ha := affine y t
  have hTR : (0 : ℝ) < T^[t] y := by exact_mod_cast iterate_pos hy t
  have hyR : (0 : ℝ) < y := by exact_mod_cast hy
  have hXR : (0 : ℝ) < X0 := by exact_mod_cast hX
  have hcdR : (0 : ℝ) < cd := by exact_mod_cast hcd
  set o := oddCount t y
  set g := gOf t y
  have hA : (0 : ℝ) < 3 ^ o * y := by positivity
  have haR : (2 : ℝ) ^ t * (T^[t] y : ℝ) = 3 ^ o * y + g := by exact_mod_cast ha
  have hgR : (3 * X0 * cd * g : ℝ) ≤ cn * o * 3 ^ o * y := by exact_mod_cast hg
  have hlog : log ((2 : ℝ) ^ t * T^[t] y) - log (3 ^ o * y) ≤ g / (3 ^ o * y) := by
    rw [← log_div (by positivity) hA.ne']
    refine (log_le_sub_one_of_pos (by positivity)).trans (le_of_eq ?_)
    rw [haR, add_div, div_self hA.ne']
    ring
  have hbound : (g : ℝ) / (3 ^ o * y) ≤ (cn / cd : ℝ) * o / (3 * X0) := by
    rw [show (cn / cd : ℝ) * o / (3 * X0) = cn * o / (3 * X0 * cd) by
      field_simp]
    rw [div_le_div_iff₀ hA (by positivity)]
    linarith
  rw [log_mul (by positivity) hTR.ne', log_mul (by positivity) hyR.ne', log_pow,
    log_pow] at hlog
  linarith

theorem tiling {y0 p : ℕ} (hp : 0 < p) (hper : T^[p] y0 = y0)
    (hseg : ∀ a, T^[a] y0 % 2 = 1 →
      ∃ t, 0 < t ∧ T^[a + t] y0 % 2 = 1 ∧ D X0 cn cd t (T^[a] y0) ≤ 0)
    (h0 : y0 % 2 = 1) : D X0 cn cd p y0 ≤ 0 := by
  classical
  let f : ℕ → ℕ := fun a => if h : T^[a] y0 % 2 = 1 then Classical.choose (hseg a h) else 1
  let L : ℕ → ℕ := fun j => (fun a => a + f a)^[j] 0
  have hLs : ∀ j, L (j + 1) = L j + f (L j) := fun j => Function.iterate_succ_apply' _ _ _
  have hodd : ∀ j, T^[L j] y0 % 2 = 1 := by
    intro j
    induction j with
    | zero => exact h0
    | succ j ih =>
      rw [hLs]
      have := Classical.choose_spec (hseg (L j) ih)
      simp only [f, ih, ↓reduceDIte]
      exact this.2.1
  have hf : ∀ j, 0 < f (L j) ∧ D X0 cn cd (f (L j)) (T^[L j] y0) ≤ 0 := by
    intro j
    have := Classical.choose_spec (hseg (L j) (hodd j))
    simp only [f, hodd j, ↓reduceDIte]
    exact ⟨this.1, this.2.2⟩
  have hmono : ∀ a n, L a + n ≤ L (a + n) := by
    intro a n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [show a + (n + 1) = a + n + 1 by omega, hLs]
      have := (hf (a + n)).1
      omega
  have hchain : ∀ a n, D X0 cn cd (L (a + n) - L a) (T^[L a] y0) ≤ 0 := by
    intro a n
    induction n with
    | zero => simp [D_zero]
    | succ n ih =>
      have hle : L a ≤ L (a + n) := by have := hmono a n; omega
      rw [show a + (n + 1) = a + n + 1 by omega, hLs,
        show L (a + n) + f (L (a + n)) - L a = (L (a + n) - L a) + f (L (a + n)) by omega,
        D_add, iter_add, Nat.add_sub_cancel' hle]
      linarith [(hf (a + n)).2]
  have key : ∀ a b, a < b → L a % p = L b % p → D X0 cn cd p y0 ≤ 0 := by
    intro a b hab hmod
    obtain ⟨n, rfl⟩ : ∃ n, b = a + n := ⟨b - a, by omega⟩
    have hlt : L a < L (a + n) := by have := hmono a n; omega
    obtain ⟨m, hm⟩ := (Nat.modEq_iff_dvd' hlt.le).mp hmod
    have hm1 : 1 ≤ m := by
      rcases m with _ | m
      · omega
      · omega
    have hper' : T^[p] (T^[L a] y0) = T^[L a] y0 := by
      rw [iter_add, add_comm, ← iter_add, hper]
    have h1 := hchain a n
    rw [hm, mul_comm, D_mul_period hper', D_rotate hper] at h1
    by_contra hpos
    have : (0 : ℝ) < m * D X0 cn cd p y0 :=
      mul_pos (by exact_mod_cast hm1) (lt_of_not_ge hpos)
    linarith
  obtain ⟨i, j, hij, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun j : Fin (p + 1) => (⟨L j % p, Nat.mod_lt _ hp⟩ : Fin p)) (by simp)
  have heq' : L i % p = L j % p := congrArg Fin.val heq
  rcases lt_or_gt_of_ne (fun h => hij (Fin.ext h)) with h | h
  · exact key i j h heq'
  · exact key j i h heq'.symm

/-- The window, from any proof that every odd `n0` above the floors starts a good segment. -/
theorem window_of_covered (hX : 0 < X0) (hcd : 0 < cd)
    (hcov : ∀ {n0}, Unreachable X0 n0 → n0 % 2 = 1 → Covered X0 cn cd n0)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ X0 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    (p : ℝ) * log 2 ≤ oddCount p x * (log 3 + (cn / cd : ℝ) / (3 * X0)) := by
  have hU := unreachable_of_reaches_one hx hreach hnt
  obtain ⟨a, ha⟩ := exists_odd x hx
  have hper : T^[p] (T^[a] x) = T^[a] x := by rw [iter_add, add_comm, ← iter_add, hcyc]
  have hseg : ∀ b, T^[b] (T^[a] x) % 2 = 1 → ∃ t, 0 < t ∧ T^[b + t] (T^[a] x) % 2 = 1 ∧
      D X0 cn cd t (T^[b] (T^[a] x)) ≤ 0 := by
    intro b hb
    have hUb := (hU.shift a).shift b
    obtain ⟨t, ht, hodd, hg⟩ := hcov hUb hb
    exact ⟨t, ht, by rwa [← iter_add], D_nonpos hX hcd hUb.1 hg⟩
  have h := tiling hp hper hseg ha
  rw [D_rotate hcyc a] at h
  unfold D at h
  rw [hcyc] at h
  have : (cn / cd : ℝ) * oddCount p x / (3 * X0) =
      oddCount p x * ((cn / cd : ℝ) / (3 * X0)) := by ring
  linarith

theorem window {depth : ℕ} (hX : 0 < X0) (hcd : 0 < cd)
    (hcheck : check X0 cn cd depth = true)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ X0 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    (p : ℝ) * log 2 ≤ oddCount p x * (log 3 + (cn / cd : ℝ) / (3 * X0)) :=
  window_of_covered hX hcd (fun hU hb => check_sound hcheck hU hb) hx hp hcyc hreach hnt

end

end Cycles
