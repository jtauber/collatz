import Five202.Bridge
import Five202.Slices

/-!
# Complete Lean 4 Kernel-Verified Proof of `NextRise.complete202`

Every odd `x < 2^202` with `225 < RunBridge.count 5 x` belongs to the four-element
list `NextRise.exceptions202`. Zero `sorry`, zero `native_decide`, standard axioms only.
-/

namespace Five202

theorem complete202 : NextRise.complete202 :=
  five202_sound inv_ok cap2_206_ok bound_case01_ok bound_case2_ok r_caseAB_ok
    stage1_all stage2_all stage3_all

#print axioms complete202

end Five202
