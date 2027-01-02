import Five329.Bridge
import Five329.Slices

/-!
# Complete Lean 4 Kernel-Verified Proof of `NextRise.complete329`

Every odd `x < 2^329` with `356 < RunBridge.count 5 x` belongs to the six-element
list `NextRise.exceptions329`. Zero `sorry`, zero `native_decide`, standard axioms only.
-/

namespace Five329

theorem complete329 : NextRise.complete329 :=
  five329_sound inv_ok cap2_333_ok bound_case01_ok bound_case2_ok r_caseAB_ok
    stage1_all stage2_all stage3_all

#print axioms complete329

end Five329
