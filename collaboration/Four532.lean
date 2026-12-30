import DirectBounds
import RiseSource.Size532.Complete

/- The original 532-bit theorem is stronger than the price needed
for the 19-run route. Its precise value matters for the 20-run route. -/
namespace Trade
theorem four532 : RunBridge.Cap 4 532 554 :=
  toCap Collatz.FourRise.Dyadic.Run532.complete

theorem relaxed532 : RunBridge.Cap 4 532 632 :=
  fun x ho hs => (four532 x ho hs).trans (by decide)
end Trade

namespace Suffix
open Trade Cycles Terras

theorem runs_ge_97_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  (one_more_of_532 relaxed532 hx hp hc hnt).1

theorem runs_ge_140_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 140 ≤ runs p x :=
  (one_more_of_532 relaxed532 hx hp hc hnt).2 hreach

#print axioms Trade.four532
#print axioms runs_ge_97_at_38
#print axioms runs_ge_140_at_71
end Suffix
