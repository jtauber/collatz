import EscapeCore

namespace Suffix.Escape
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem pair49 : FullModulus.checkPair 49 57 = true := by decide +kernel

theorem clear49 : (List.range 49).all (fun i => test 49 25 56 8 (i+1)) = true := by
  iterate 49
    refine WindowTriple.stitch (by decide +kernel) ?_
  rfl
#print axioms clear49
end Suffix.Escape
