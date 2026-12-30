import RunBridge
import RiseSource.Cap125
import RiseSource.Cap203
import RiseSource.Size333.Complete

/- The source of all three numerical bounds is the MIT-licensed
FourRise project. See RiseSource/README.md for the exact revision. -/
namespace Trade
open RunBridge

/-- All lengths agree. This checks both the valuation and the return
to the next odd input before matching the recursion. -/
theorem count_steps (r x : ℕ) : RunBridge.count r x = Collatz.FourRise.steps r x := by
  induction r generalizing x with
  | zero => rfl
  | succ r ih =>
    rw [RunBridge.count, Collatz.FourRise.steps, ih]
    rfl

theorem toCap {B P : ℕ} (h : Collatz.FourRise.Cap B P) : Cap 4 B P := by
  intro x ho hs
  rw [count_steps]
  exact h x ho hs

theorem four125 : Cap 4 125 144 :=
  toCap Collatz.FourRise.cap125

theorem four203 : Cap 4 203 223 :=
  toCap Collatz.FourRise.cap203

theorem four333 : Cap 4 333 354 :=
  toCap Collatz.FourRise.Dyadic.Run333.complete

#print axioms count_steps
#print axioms four125
#print axioms four203
#print axioms four333
end Trade
