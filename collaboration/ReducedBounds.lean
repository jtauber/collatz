import Local74
import EndpointBounds

/- Removing the locally proved 74-bit row from both routes. -/
namespace RunBridge
open Cycles Terras

/-- All the short-run inputs shared by both routes, starting at 203 bits. -/
def SharedEleven : Prop :=
  Cap 4 203 223 ∧
  Cap 4 333 354 ∧
  Cap 4 532 554 ∧
  Cap 4 852 879 ∧
  Cap 3 1371 1390 ∧
  Cap 3 2228 2246 ∧
  Cap 3 3499 3519 ∧
  Cap 3 5582 5604 ∧
  Cap 3 8903 8929 ∧
  Cap 3 14197 14227 ∧
  Cap 3 22633 22660

theorem common_iff : Common ↔ Cap 4 125 144 ∧ SharedEleven := Iff.rfl

theorem cut_iff : CutData ↔ FiveCut ∧ SharedEleven :=
  ⟨fun h => h.2, fun h => ⟨Local74.upper,h⟩⟩

theorem runs_ge_97_of_common (data : Common) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    97 ≤ runs p x :=
  runs_ge_97_of_caps data Local74.upper hx hp hc hnt

theorem runs_ge_140_of_common (data : Common) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 140 ≤ runs p x :=
  runs_ge_140_of_caps data Local74.upper hx hp hc hreach hnt

theorem runs_ge_98_of_eleven (data : SharedEleven) (five : FiveCut) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x :=
  runs_ge_98_of_cut (cut_iff.mpr ⟨five,data⟩) hx hp hc hnt

theorem runs_ge_141_of_eleven (data : SharedEleven) (five : FiveCut) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_of_cut (cut_iff.mpr ⟨five,data⟩) hx hp hc hreach hnt

#print axioms cut_iff
#print axioms runs_ge_97_of_common
#print axioms runs_ge_140_of_common
#print axioms runs_ge_98_of_eleven
#print axioms runs_ge_141_of_eleven
end RunBridge
