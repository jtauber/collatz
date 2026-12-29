import Cycles.Reach31
import Cycles.HCert34At31
import Cycles.Hercher
import Cycles.Bound

/-!
# Cycle bounds with no hypothesis, from a check to 2^31 (not in the default build)

`Cycles/Uncond.lean` again, with the kernel's own check below `2^31` (`reach_31`,
`Cycles/Reach31.lean`) in place of the one below `2^28`. That check takes about half an hour of
kernel time in 36 parallel files (two minutes on 18 cores), so it is not in the default build:
`lake build Cycles.Uncond31`.

* `cycle_bound_uncond_31`: every nontrivial cycle has at least 79,335 odd members and length
  at least 125,743. The window at `c = 3/4` holds at `2^31 - 1`, and
  `50508/31867 < log₂ 3 < 75235/47468` are the Farey neighbours.
* `mcycle_bound_uncond_31`: every nontrivial cycle has at least 35 runs. The strip for at most
  34 runs at `2^31` holds 565 points (`Cycles/HCert34At31.lean`).

Thirty-five runs is where `2^31` stops: at most 35 runs would need a check to about `2^33.6`.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters_31 : check (2 ^ 31 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound, with no hypothesis, at `2^31`.** Every nontrivial cycle of the shortcut map
`T` has at least 79,335 odd members and length at least 125,743. -/
theorem cycle_bound_uncond_31 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 79335 ≤ oddCount p x ∧ 125743 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_31 hx hp hcyc reach_31 hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 31 - 1 : ℕ) : ℝ)) = 1 / (4 * 2147483647) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 50508) (b := 31867) (c := 75235) (d := 47468) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

/-- **No m-cycles with m ≤ 34, with no hypothesis.** Every nontrivial cycle of the shortcut map
`T` has at least 35 runs (maximal blocks of odd steps). -/
theorem mcycle_bound_uncond_31 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 35 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  exact no_mcycles_of (N := 2 ^ 31) (n := 34) (d := 45) (a := 6) (b := 35) measureHyp
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert34At31.no_point hx hp hcyc reach_31 hnt

end Cycles
