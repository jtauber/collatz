import ShortFallCheck

namespace ShortFalls
set_option Elab.async false
set_option maxHeartbeats 600000000
set_option maxRecDepth 20000

theorem check2 : group 2 = true := by decide +kernel
theorem check6 : group 6 = true := by decide +kernel
theorem check10 : group 10 = true := by decide +kernel
end ShortFalls
