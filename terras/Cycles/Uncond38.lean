import Cycles.Reach38
import Cycles.QCert43At38
import Cycles.Bound

/-!
# Cycle bounds with no hypothesis, from a check to 2^38 (not in the default build)

`Cycles/Uncond.lean` again, with the kernel's own check below `2^38` (`reach_38`,
`Cycles/Reach38.lean`) in place of the one below `2^28`, and the runs outside the window charged
four at a time (`Cycles/Quads.lean`). The check runs in 576 parallel files and takes about
38 hours of kernel time, so it is not in the default build: `lake build Cycles.Uncond38`.

* `cycle_bound_uncond_38`: every nontrivial cycle has at least 190,537 odd members and length
  at least 301,994, as from `2^33` (`Cycles/Uncond33.lean`).
* `mcycle_bound_uncond_38`: every nontrivial cycle has at least 44 runs. The strip for at most
  43 runs at `2^38` holds 408 points (`Cycles/QCert43At38.lean`). With pairs the same check
  gives 43 runs, and with one run at a time 42.

The K bound does not move: it stays at 190,537 from `2^32.33` to `2^39.43`. Forty-four runs is
where `2^38` stops: at most 44 runs would need a check to `2^38.44`, where `K = 6,586,818,670`
is ruled out.
-/

namespace Cycles

open Terras Real

theorem check_three_quarters_38 : check (2 ^ 38 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound, with no hypothesis, at `2^38`.** Every nontrivial cycle of the shortcut map
`T` has at least 190,537 odd members and length at least 301,994. -/
theorem cycle_bound_uncond_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 190537 ≤ oddCount p x ∧ 301994 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_38 hx hp hcyc reach_38 hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 38 - 1 : ℕ) : ℝ)) = 1 / (4 * 274877906943) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 176251) (b := 111202) (c := 125743) (d := 79335) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

/-- **No m-cycles with m ≤ 43, with no hypothesis.** Every nontrivial cycle of the shortcut map
`T` has at least 44 runs (maximal blocks of odd steps). -/
theorem mcycle_bound_uncond_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 44 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  exact no_mcycles_of_pairs (N := 2 ^ 38) (n := 43) (d := 45) (a := 6) (b := 41) measureHyp
    (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    QCert43At38.no_point hx hp hcyc reach_38 hnt

end Cycles
