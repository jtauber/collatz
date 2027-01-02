import NineCert.Complete
import Five329.Complete

/-!
# Unconditional `106` Runs at the 38-Bit Floor (`NineCert.Cycle106`)

Combines `NineCert.test7_proved`, `NineCert.test53_proved`, and `Five329.complete329` via
`NineRise.runs_ge_106_of_tables` to prove unconditionally that every nontrivial positive
Collatz cycle has at least **106** runs (standard axioms only).
-/

namespace NineCert

open Cycles Terras

theorem runs_ge_106_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 106 ≤ runs p x :=
  NineRise.runs_ge_106_of_tables test7_proved (Or.inl test53_proved) Five329.complete329
    hx hp hc hnt

#print axioms runs_ge_106_at_38

end NineCert
