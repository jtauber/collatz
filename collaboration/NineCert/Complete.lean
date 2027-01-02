import NineCert.Bridge
import NineCert.Slices

/-!
# Unconditional `NineRise.test7`, `NineRise.test53`, and `105` Runs (`NineCert.Complete`)

Discharges the two finite table obligations of `NineRise.Frontier` completely inside the
Lean 4 kernel (zero `sorry`, zero `native_decide`, zero extra axioms), yielding an
unconditional proof that every nontrivial positive Collatz cycle has at least **105** runs.
-/

namespace NineCert

open Cycles Terras

set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

theorem sevenSorted_eq : unpackSeven sevenSorted 3185 0 = NineRise.sevenStarts := by
  decide +kernel

theorem test7_proved : NineRise.test7 :=
  test7_sound sevenSorted_eq direct7Heads_ok direct7_done
    stage1_7_done right7Heads_ok stage2_7_done stage3_7_done

theorem test53_proved : NineRise.test53 :=
  test53_sound direct53Heads_ok direct53_done
    right53Heads_ok right53_done left53_done

theorem runs_ge_105_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 105 ≤ runs p x :=
  NineRise.runs_ge_105_of_tables test7_proved (Or.inl test53_proved) hx hp hc hnt

#print axioms sevenSorted_eq
#print axioms test7_proved
#print axioms test53_proved
#print axioms runs_ge_105_at_38

end NineCert
