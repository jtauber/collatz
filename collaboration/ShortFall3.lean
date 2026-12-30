import ShortFallCheck

namespace ShortFalls
set_option Elab.async false
set_option maxHeartbeats 600000000
set_option maxRecDepth 20000

theorem check3 : group 3 = true := by decide +kernel
theorem check7 : group 7 = true := by decide +kernel
theorem check11 : group 11 = true := by decide +kernel
end ShortFalls
