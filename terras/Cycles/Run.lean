import Cycles.Window

/-!
# The checker, run by the kernel

`decide +kernel` makes the kernel itself evaluate `check`; nothing is trusted beyond the kernel
(no `native_decide`, no `Lean.ofReduceBool`).

At Barina's bound `X0 = 2^71 - 1` and `c = 3/4` (Hercher's Theorem 27) the tree has three nodes,
and the kernel finishes in about a second. `window_three_quarters` is the resulting statement
about cycles.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters : check (2 ^ 71 - 1) 3 4 64 = true := by decide +kernel

/-- Every nontrivial cycle of `T`, assuming every `m ≤ 2^71 - 1` reaches 1, satisfies
`p log 2 ≤ K (log 3 + (3/4) / (3 X0))`, with `p` its length and `K = oddCount p x`. -/
theorem window_three_quarters {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    (p : ℝ) * log 2 ≤
      oddCount p x * (log 3 + ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 71 - 1 : ℕ) : ℝ))) :=
  window (by norm_num) (by norm_num) check_three_quarters hx hp hcyc hreach hnt

end Cycles
