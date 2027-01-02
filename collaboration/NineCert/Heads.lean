import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

theorem direct7Heads_ok : direct7Heads sevenSorted = true := by decide +kernel
theorem right7Heads_ok  : right7Heads presL7 presR7 tr7 = true := by decide +kernel
theorem direct53Heads_ok : direct53Heads = true := by decide +kernel
theorem right53Heads_ok  : right53Heads presR53 tr53 = true := by decide +kernel

end NineCert
