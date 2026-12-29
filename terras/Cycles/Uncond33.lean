import Cycles.Reach33
import Cycles.Bound

/-!
# The cycle bound with no hypothesis, from a check to 2^33 (not in the default build)

`cycle_bound_uncond` again, with the kernel's own check below `2^33` (`reach_33`,
`Cycles/Reach33.lean`) in place of the one below `2^28`. The check runs in 72 parallel files
and takes about an hour and a half of kernel time, so it is not in the default build:
`lake build Cycles.Uncond33`.

`cycle_bound_uncond_33`: every nontrivial cycle has at least 190,537 odd members and length at
least 301,994. The window at `c = 3/4` holds at `2^33 - 1`, and
`176251/111202 < log₂ 3 < 125743/79335` are the Farey neighbours. For runs `2^33` gives no more
than `2^31` (`mcycle_bound_uncond_31`, 35 runs): at most 35 runs needs a check to `2^33.62`.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters_33 : check (2 ^ 33 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound, with no hypothesis, at `2^33`.** Every nontrivial cycle of the shortcut map
`T` has at least 190,537 odd members and length at least 301,994. -/
theorem cycle_bound_uncond_33 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 190537 ≤ oddCount p x ∧ 301994 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_33 hx hp hcyc reach_33 hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 33 - 1 : ℕ) : ℝ)) = 1 / (4 * 8589934591) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 176251) (b := 111202) (c := 125743) (d := 79335) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

end Cycles
