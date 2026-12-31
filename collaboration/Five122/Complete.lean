import Five122.Bridge
import Five122.Slices

/-!
# Complete Lean 4 Kernel-Verified Proof of `RunBridge.Cap 5 122 145`

Every odd `x < 2^122` has total odd-step count over five consecutive shortcut
rises at most `145` (sharp, attained uniquely by
`x_122 = 0x2d3ab4a7ab7e4bf2556fc9dbfffffff` with rise vector `[30, 72, 28, 14, 1]`).
-/

namespace Five122

theorem cap5_122 : RunBridge.Cap 5 122 145 :=
  five122_sound inv_ok cap2_125_ok bound_case01_ok bound_case2_ok r_caseAB_ok
    stage1_all stage2_all stage3_all

#print axioms cap5_122

end Five122
