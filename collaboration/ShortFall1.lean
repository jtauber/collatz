import ShortFallCheck

namespace ShortFalls
set_option Elab.async false
set_option maxHeartbeats 600000000
set_option maxRecDepth 20000

theorem check1 : group 1 = true := by decide +kernel
theorem check5 : group 5 = true := by decide +kernel
theorem check9 : group 9 = true := by decide +kernel
end ShortFalls
