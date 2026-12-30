import LongEntry
import ThreeCaps
import Five74

/- The two main results have no table hypotheses. The last three
implications isolate exactly what a further extension could use. -/
namespace Suffix
open Trade Cycles Terras RunBridge
set_option Elab.async false
set_option maxHeartbeats 1500000

theorem twelve_at_122 : Plan (306*122) 12 721 :=
  firstTwelve four125 four203 four333

theorem runs_ge_96_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 96 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).1

theorem runs_ge_139_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).2 hreach

/-- One additional numerical bound would suffice for the next pair. -/
theorem one_more_of_532 (four : Cap 4 532 632)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    97 ≤ runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 140 ≤ runs p x) :=
  shifted (r:=32) (early19 twelve_at_122 four) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt

/-- The budget may be divided between the next two four-run bounds. -/
theorem two_more_of_trade {A B C : ℕ} (four : Cap 4 532 A) (five : Cap 4 B C)
    (fit : 162731 + 179*A ≤ 306*B + 1220) (price : A+C ≤ 1567)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 141 ≤ runs p x) :=
  shifted (r:=33) (early20 twelve_at_122 four five fit) (by decide) (by decide)
    ((sharp20 A C).mpr price) Five74Cert.five74 hx hp hc hnt

/-- A direct specialization using only two of the twelve original Common bounds. -/
theorem two_more_of_532_852 (four : Cap 4 532 554) (five : Cap 4 852 879)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 141 ≤ runs p x) :=
  two_more_of_trade four five (by decide) (by decide) hx hp hc hnt

#check runs_ge_96_at_38
#check runs_ge_139_at_71
#print axioms runs_ge_96_at_38
#print axioms runs_ge_139_at_71
#print axioms one_more_of_532
#print axioms two_more_of_trade
#print axioms two_more_of_532_852
end Suffix
