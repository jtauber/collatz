import Huge

/-! A finer partition of the last pair rows. Each check is a separate
theorem so that the kernel can release its intermediate big integers. -/
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

private theorem part32_0 : Huge.fast 182907664 219145558 8 0 = true := by decide +kernel
private theorem part32_1 : Huge.fast 182907664 219145558 8 1 = true := by decide +kernel
private theorem part32_2 : Huge.fast 182907664 219145558 8 2 = true := by decide +kernel
private theorem part32_3 : Huge.fast 182907664 219145558 8 3 = true := by decide +kernel
private theorem part32_4 : Huge.fast 182907664 219145558 8 4 = true := by decide +kernel
private theorem part32_5 : Huge.fast 182907664 219145558 8 5 = true := by decide +kernel
private theorem part32_6 : Huge.fast 182907664 219145558 8 6 = true := by decide +kernel
private theorem part32_7 : Huge.fast 182907664 219145558 8 7 = true := by decide +kernel

theorem narrow32 : row 182907664 219145558 8 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  refine Huge.peel part32_7 ?_
  refine Huge.peel part32_6 ?_
  refine Huge.peel part32_5 ?_
  refine Huge.peel part32_4 ?_
  refine Huge.peel part32_3 ?_
  refine Huge.peel part32_2 ?_
  refine Huge.peel part32_1 ?_
  refine Huge.peel part32_0 ?_
  rfl
#print axioms narrow32
end Suffix
