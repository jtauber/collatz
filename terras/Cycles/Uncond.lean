import Cycles.Reach28
import Cycles.PCert30At28
import Cycles.Hercher
import Cycles.Bound

/-!
# Cycle bounds with no hypothesis

Every other bound in `Cycles` assumes a verification that Lean does not check: every
`n ≤ 2^71 - 1` reaches 1 (Barina), or for the `_at_77` theorems every `n ≤ 2^77 - 1`.
`Cycles/Reach28.lean` has the kernel check every `n < 2^28` itself (`reach_28`, with the
residue tree of `Cycles/Reach.lean`). With that in place of Barina's verification, the proofs
of `Cycles/Bound.lean` and `Cycles/Hercher.lean` give bounds that assume nothing:

* `cycle_bound_uncond`: every nontrivial cycle has at least 47,468 odd members and length at
  least 75,235. The window at `c = 3/4` holds at `2^28 - 1` (`check_three_quarters_28`), and
  `50508/31867 < log₂ 3 < 24727/15601` are the Farey neighbours. mmusson/collatz proves the
  same bound another way (`Crandall.lean`, from its own check to 293,601,280).
* `mcycle_bound_uncond`: every nontrivial cycle has at least 31 runs. The strip for at most
  30 runs at `2^28` holds 583 points (`Cycles/PCert30At28.lean`), checked with the runs
  outside Hercher's window charged in pairs (`Cycles/Pairs.lean`), and the measure is
  `measureHyp`.

Thirty-one runs is where `2^28` stops: at most 31 runs would need a check to about `2^28.31`.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters_28 : check (2 ^ 28 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound, with no hypothesis.** Every nontrivial cycle of the shortcut map `T` has at
least 47,468 odd members and length at least 75,235. -/
theorem cycle_bound_uncond {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 47468 ≤ oddCount p x ∧ 75235 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_28 hx hp hcyc reach_28 hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 28 - 1 : ℕ) : ℝ)) = 1 / (4 * 268435455) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 50508) (b := 31867) (c := 24727) (d := 15601) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

/-- **No m-cycles with m ≤ 30, with no hypothesis.** Every nontrivial cycle of the shortcut map
`T` has at least 31 runs (maximal blocks of odd steps). -/
theorem mcycle_bound_uncond {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 31 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  exact no_mcycles_of_pairs (N := 2 ^ 28) (n := 30) (d := 45) (a := 5) (b := 32) measureHyp
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    PCert30At28.no_point hx hp hcyc reach_28 hnt

end Cycles
