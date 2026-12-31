import FurtherBounds
import Five74

namespace Suffix
open Cycles Terras

theorem runs_ge_94_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 94 ≤ runs p x :=
  runs_ge_94_of_five74 Five74Cert.five74 hx hp hc hnt

theorem runs_ge_137_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 137 ≤ runs p x :=
  runs_ge_137_of_five74 Five74Cert.five74 hx hp hc hreach hnt

#print axioms runs_ge_94_at_38
#print axioms runs_ge_137_at_71
end Suffix
