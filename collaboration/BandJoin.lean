import BandBounds
import BandFive

namespace Suffix
open Cycles Terras Bands RunBridge

theorem runs_ge_91_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 91 ≤ runs p x :=
  Bands.next38 five block2305 block3766 block6261 hx hp hc hnt

theorem runs_ge_134_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 134 ≤ runs p x :=
  Bands.next71 five block2305 block3766 block6261 hx hp hc hreach hnt

#print axioms runs_ge_91_of_five74
#print axioms runs_ge_134_of_five74
end Suffix
