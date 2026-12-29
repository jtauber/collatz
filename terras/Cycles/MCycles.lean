import Cycles.MCert82

/-!
# No cycle with at most 82 runs

Stage D of `MCYCLES_PLAN.md`. `no_small_mcycles`: assume every `n ≤ 2^71 - 1` reaches 1
(Barina's verification) and mmusson/collatz's measure (`MeasureHyp`, a hypothesis until stage E).
Then every nontrivial cycle of the shortcut map `T` has at least 83 runs: Simons and de Weger's
`m ≥ 83`.

Rotate the cycle to its least member `x` (`exists_least`). Every member is at least `2^71`
(`Unreachable.floor`). If the cycle has `m ≤ 82` runs:
* `K < K₁(82)`, by `oddCount_lt` with the certificate at 82, which covers every `m ≤ 82`
  (`cert_of_le`);
* `(K, p)` lies in the strip (`strip_ineqs`, Corollary 5 with `N = 2^71`), widened to `m = 82`;
* `MCert82.no_point` says that no such point is left.
-/

namespace Cycles

open Terras

/-- A K-bound certificate at `n` holds at every `m ≤ n` (`A_mono`). -/
lemma cert_of_le {m n c R : ℕ} (hmn : m ≤ n) (hm : 1 ≤ m)
    (h : (65 ^ n - 41 ^ n) * c ≤ R * 41 ^ (n - 1)) :
    (65 ^ m - 41 ^ m) * c ≤ R * 41 ^ (m - 1) := by
  have h41 : 41 ^ (m - 1) * 41 ^ (n - m) = 41 ^ (n - 1) := by
    rw [← pow_add]
    congr 1
    omega
  have hA := A_mono hmn
  refine Nat.le_of_mul_le_mul_right (c := 41 ^ (n - m)) ?_ (by positivity)
  calc (65 ^ m - 41 ^ m) * c * 41 ^ (n - m) = (65 ^ m - 41 ^ m) * 41 ^ (n - m) * c := by ring
    _ ≤ (65 ^ n - 41 ^ n) * c := Nat.mul_le_mul_right _ hA
    _ ≤ R * 41 ^ (n - 1) := h
    _ = R * 41 ^ (m - 1) * 41 ^ (n - m) := by rw [← h41]; ring

/-- **No m-cycles with m ≤ 82.** Assume Barina's verification (every `n ≤ 2^71 - 1` reaches 1)
and the measure `MeasureHyp`. Then every nontrivial cycle of `T` has at least 83 runs. -/
theorem no_small_mcycles (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    83 ≤ runs p x := by
  by_contra hlt
  push Not at hlt
  -- rotate to the least member `y`
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  set y := T^[a] x with hy
  have hper : T^[p] y = y := by
    rw [hy, iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := fun i => by
    rw [hy, iter_add]
    exact ha (a + i)
  have hn : runs p y ≤ 82 := by
    rw [hy, runs_rotate hcyc a]
    omega
  have hKy : oddCount p y = oddCount p x := oddCount_rotate hcyc a
  -- every member is at least `2^71`
  have hu := unreachable_of_reaches_one hx hreach hnt
  have hN : ∀ i, 2 ^ 71 ≤ T^[i] y := fun i => by
    have := hu.floor (a + i)
    rw [← iter_add] at this
    rw [← hy] at this
    have h71 : (2 : ℕ) ^ 71 - 1 + 1 = 2 ^ 71 := by norm_num
    omega
  have hy71 : 2 ^ 71 ≤ y := by simpa using hN 0
  have hy0 : 0 < y := lt_of_lt_of_le (by positivity) hy71
  have hm1 := one_le_runs hy0 hp hper hmin
  have hK1 := one_le_oddCount hp (least_odd hy0 hmin)
  -- the bound on K
  have h2 : oddCount p y < 183897420366515572281 := by
    refine oddCount_lt hM hy0 hp hper hmin rfl ?_ (a := 7) (b := 68)
      (le_trans hn (by norm_num)) (by norm_num) (cert_of_le hn hm1 (by decide))
    have : 164 ≤ y := le_trans (by norm_num) hy71
    omega
  -- the strip
  obtain ⟨h3, h4⟩ := strip_ineqs (three_pow_lt hper hK1) (cor5 hy0 hper hN)
  have h4' := h4.trans (Nat.add_le_add_left (Nat.mul_le_mul_right (10 ^ 45) hn) _)
  exact MCert82.no_point hy0 hp hper hmin hn hK1 h2 h3 h4'

end Cycles
