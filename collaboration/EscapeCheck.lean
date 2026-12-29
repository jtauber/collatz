import EscapeCore

namespace Suffix.Escape
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem pair : FullModulus.checkPair 77 85 = true := by decide +kernel

theorem clear : (List.range 77).all (fun i => test 77 42 84 6 (i+1)) = true := by
  iterate 77
    refine WindowTriple.stitch (by decide +kernel) ?_
  rfl
#print axioms clear
end Suffix.Escape
