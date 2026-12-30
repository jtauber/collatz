import Pair35A
import Pair35B
import StrideTarget

namespace Trade
open Suffix Cycles Terras RunBridge
set_option Elab.async false

theorem stage26 : Plan 532742806 26 1944166983 :=
  first26 donePair35A donePair35B

theorem afterStride (test : strideTarget = true)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    94 ≤ runs p x ∧ (Five74 → 95 ≤ runs p x) ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) →
      137 ≤ runs p x ∧ (Five74 → 138 ≤ runs p x)) :=
  push stage26 test hx hp hc hnt

#print axioms stage26
#print axioms afterStride
end Trade
