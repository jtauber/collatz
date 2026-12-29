import Cycles.MCycles
import Musson

/-!
# The measure, discharged

Stage E of `MCYCLES_PLAN.md`. `MeasureHyp` is mmusson/collatz's `gap_all59` word for word, and
`Musson/` (vendored from mmusson/collatz, Apache License 2.0) proves it: `measureHyp`.

`mcycle_bound`: assume only Barina's verification (every `n ≤ 2^71 - 1` reaches 1). Then every
nontrivial cycle of the shortcut map `T` has at least 83 runs.
-/

namespace Cycles

open Terras

/-- mmusson/collatz's measure: `2^L ≤ 2^172 k^58 (2^L - 3^k)` for `0 < k`, `3^k < 2^L`. -/
theorem measureHyp : MeasureHyp := fun _ _ hk h3 => Collatz.gap_all59 hk h3

/-- **No m-cycles with m ≤ 82.** Assume Barina's verification (every `n ≤ 2^71 - 1` reaches 1).
Then every nontrivial cycle of the shortcut map `T` has at least 83 runs (maximal blocks of odd
steps): Simons and de Weger's `m ≥ 83` at `2^71`. -/
theorem mcycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    83 ≤ runs p x :=
  no_small_mcycles measureHyp hx hp hcyc hreach hnt

end Cycles
