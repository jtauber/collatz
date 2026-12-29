import Huge

/-! A finer partition of the last pair rows. Each check is a separate
theorem so that the kernel can release its intermediate big integers. -/
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

private theorem part33_0 : Huge.fast 311100651 475462167 3 0 = true := by decide +kernel
private theorem part33_1 : Huge.fast 311100651 475462167 3 1 = true := by decide +kernel
private theorem part33_2 : Huge.fast 311100651 475462167 3 2 = true := by decide +kernel

theorem narrow33 : row 311100651 475462167 3 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  refine Huge.peel part33_2 ?_
  refine Huge.peel part33_1 ?_
  refine Huge.peel part33_0 ?_
  rfl
#print axioms narrow33
end Suffix
