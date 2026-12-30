import Four532
import Pair858
import RiseSource.Size852.Complete

/- All certificates are supplied in the same Lean environment. The
852-bit proof uses our two-run checker for the small first two rises. -/
namespace Trade

theorem pair858_steps : ∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 →
    Collatz.FourRise.steps 2 z ≤ 867 := by
  intro z ho hs
  rw [← count_steps]
  exact Pair858.upper z ho hs

theorem four852 : RunBridge.Cap 4 852 879 :=
  toCap (Collatz.FourRise.Dyadic.Run852.complete_of_pair pair858_steps)

end Trade

namespace Suffix
open Trade Cycles Terras

/-- Every positive period of a positive orbit avoiding one contains
at least 98 runs. No assumption of minimal period is made. -/
theorem runs_ge_98_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).1

/-- The extra premise is reachability for the positive integers below
2^71. All the upper bounds on odd-step counts are discharged here. -/
theorem runs_ge_141_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).2 hreach

#check runs_ge_98_at_38
#check runs_ge_141_at_71
#print axioms Trade.four852
#print axioms runs_ge_98_at_38
#print axioms runs_ge_141_at_71
end Suffix
