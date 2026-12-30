import LateBounds
import FiveTransfer

namespace Suffix
open Trade Cycles Terras RunBridge

theorem runs_ge_93_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 93 ≤ runs p x :=
  five38 stage12 le_rfl (by decide) (by decide +kernel) five hx hp hc hnt

theorem runs_ge_136_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 136 ≤ runs p x :=
  five71 stage12 le_rfl (by decide) (by decide +kernel) five hx hp hc hreach hnt

#print axioms runs_ge_93_of_five74
#print axioms runs_ge_136_of_five74
end Suffix
