import Cycles.Reach36
import Cycles.HCert40At36
import Cycles.Hercher
import Cycles.Bound

/-!
# Cycle bounds with no hypothesis, from a check to 2^36 (not in the default build)

`Cycles/Uncond.lean` again, with the kernel's own check below `2^36` (`reach_36`,
`Cycles/Reach36.lean`) in place of the one below `2^28`. The check runs in 144 parallel files
and takes hours of kernel time, so it is not in the default build:
`lake build Cycles.Uncond36`.

* `cycle_bound_uncond_36`: every nontrivial cycle has at least 190,537 odd members and length
  at least 301,994, as from `2^33` (`Cycles/Uncond33.lean`).
* `mcycle_bound_uncond_36`: every nontrivial cycle has at least 41 runs. The strip for at most
  40 runs at `2^36` holds 365 points (`Cycles/HCert40At36.lean`).

Forty-one runs is where `2^36` stops: at most 41 runs would need a check to about `2^37.5`.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters_36 : check (2 ^ 36 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound, with no hypothesis, at `2^36`.** Every nontrivial cycle of the shortcut map
`T` has at least 190,537 odd members and length at least 301,994. -/
theorem cycle_bound_uncond_36 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 190537 ≤ oddCount p x ∧ 301994 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_36 hx hp hcyc reach_36 hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 36 - 1 : ℕ) : ℝ)) = 1 / (4 * 68719476735) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 176251) (b := 111202) (c := 125743) (d := 79335) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

/-- **No m-cycles with m ≤ 40, with no hypothesis.** Every nontrivial cycle of the shortcut map
`T` has at least 41 runs (maximal blocks of odd steps). -/
theorem mcycle_bound_uncond_36 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 41 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  exact no_mcycles_of (N := 2 ^ 36) (n := 40) (d := 45) (a := 6) (b := 39) measureHyp
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert40At36.no_point hx hp hcyc reach_36 hnt

end Cycles
