import FullModulus

namespace Triple905
set_option maxHeartbeats 320000000
set_option maxRecDepth 25000

theorem pair : FullModulus.checkPair 905 921 = true := by decide +kernel

#print axioms pair
end Triple905
