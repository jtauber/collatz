import ShortFallCheck

namespace ShortFalls
set_option Elab.async false
set_option maxHeartbeats 600000000
set_option maxRecDepth 20000

theorem check0 : group 0 = true := by decide +kernel
theorem check4 : group 4 = true := by decide +kernel
theorem check8 : group 8 = true := by decide +kernel
theorem check12 : group 12 = true := by decide +kernel
end ShortFalls
