import StrideReady
import Pair36

namespace Trade
open Suffix
set_option Elab.async false

theorem stage29 : Plan 532742806 29 6319156047 :=
  oneMore donePair35A donePair35B donePair36 stage12

#print axioms stage29
end Trade

namespace Suffix
open Trade Cycles Terras RunBridge
set_option Elab.async false

theorem runs_ge_93_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 93 ≤ runs p x :=
  (afterThree donePair35A donePair35B donePair36 stage12 hx hp hc hnt).1

theorem runs_ge_136_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 136 ≤ runs p x :=
  (afterThree donePair35A donePair35B donePair36 stage12 hx hp hc hnt).2 hreach

theorem runs_ge_94_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 94 ≤ runs p x :=
  (combined donePair35A donePair35B donePair36 five hx hp hc hnt).1

theorem runs_ge_137_of_five74 (five : Five74) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 137 ≤ runs p x :=
  (combined donePair35A donePair35B donePair36 five hx hp hc hnt).2 hreach

#print axioms runs_ge_93_at_38
#print axioms runs_ge_136_at_71
#print axioms runs_ge_94_of_five74
#print axioms runs_ge_137_of_five74
end Suffix
