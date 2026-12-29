/-
Copyright (c) 2026 Michael Musson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Michael Musson
-/
/-
Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit f4f7e3d:
module names prefixed with `Musson.`; results about Collatz cycles and their imports removed
(kept: the definition `LinFormHyp`).
See terras/Musson/README.md.
-/
import Mathlib.Tactic

/-!
# The linear-form hypothesis

`LinFormHyp K0 c μ`, from upstream `LinForm.lean`.
-/

namespace Collatz

/-- A polynomial irrationality measure of `log 3 / log 2` in integer form: for `k ≥ K0` and
`3^k < 2^L`, `2^L ≤ 2^c k^μ (2^L − 3^k)`. It is not proved here. -/
def LinFormHyp (K0 c μ : ℕ) : Prop :=
  ∀ k L : ℕ, K0 ≤ k → 3^k < 2^L → 2^L ≤ 2^c * k^μ * (2^L - 3^k)

end Collatz
