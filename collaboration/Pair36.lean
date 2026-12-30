import ScalePair

namespace Suffix
set_option Elab.async false
set_option maxHeartbeats 96000000
set_option maxRecDepth 10000

private theorem certificate : ScalePair.fast 1139015114 2041666041 2 1 = true := by
  decide +kernel

theorem donePair36 : ok 1139015114 2041666041 2 1 = true :=
  ScalePair.sound certificate

#print axioms donePair36
end Suffix
