import ScalePair

namespace Suffix
set_option Elab.async false
set_option maxHeartbeats 96000000
set_option maxRecDepth 10000

private theorem certificate : ScalePair.fast 601374787 919094643 3 2 = true := by
  decide +kernel

theorem donePair35B : ok 601374787 919094643 3 2 = true :=
  ScalePair.sound certificate

#print axioms donePair35B
end Suffix
