import TripleCheck

namespace TripleCheck
set_option maxHeartbeats 20000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem pair49 : FullModulus.checkPair 49 57 = true := by decide +kernel
theorem pair35 : FullModulus.checkPair 35 39 = true := by decide +kernel

/-- Each kernel reduction covers a single first-run length, limiting memory. -/
theorem checked49 : check 49 61 16 56 = true := by
  unfold check
  iterate 49
    refine addFirst (by decide +kernel) ?_
  rfl
#print axioms checked49
/-- Each kernel reduction covers a single first-run length, limiting memory. -/
theorem checked35 : check 35 44 16 38 = true := by
  unfold check
  iterate 35
    refine addFirst (by decide +kernel) ?_
  rfl
#print axioms checked35
end TripleCheck
