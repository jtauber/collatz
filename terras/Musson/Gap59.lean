/-
Copyright (c) 2026 Michael Musson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Michael Musson
-/
/-
Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit f4f7e3d:
module names prefixed with `Musson.`; results about Collatz cycles and their imports removed
(kept: `gap_all59`).
See terras/Musson/README.md.
-/
import Musson.FareyBig
import Musson.PadeCheb

/-!
# The gap `2^L - 3^k` for every `k`

`gap_all59`: if `0 < k` and `3^k < 2^L`, then `2^L ≤ 2^172 k^58 (2^L - 3^k)`: `gapBelow_K1big`
for `k < 2^167` and `linFormHyp_58` from there on.
-/

namespace Collatz

/-- Effective gap for all `k`: if `0 < k` and `3^k < 2^L`, then
`2^L ≤ 2^172 k^58 (2^L − 3^k)`. -/
theorem gap_all59 {k L : ℕ} (hk : 0 < k) (h3 : 3^k < 2^L) :
    2^L ≤ 2^172 * k^58 * (2^L - 3^k) := by
  have hk1 : 1 ≤ k^58 := Nat.one_le_pow _ _ hk
  rcases lt_or_ge k (2^167) with hlt | hge
  · have hK : k < K1big := lt_of_lt_of_le hlt (by norm_num [K1big])
    have := gapBelow_K1big k L hk hK h3
    calc 2^L ≤ 2^170 * (2^L - 3^k) := this
      _ ≤ 2^172 * k^58 * (2^L - 3^k) := by
        apply Nat.mul_le_mul_right
        calc 2^170 = 2^170 * 1 := by ring
          _ ≤ 2^172 * k^58 := Nat.mul_le_mul (by norm_num) hk1
  · have := linFormHyp_58 k L hge h3
    calc 2^L ≤ 2^2 * k^58 * (2^L - 3^k) := this
      _ ≤ 2^172 * k^58 * (2^L - 3^k) := by
        apply Nat.mul_le_mul_right; apply Nat.mul_le_mul_right; norm_num

end Collatz
