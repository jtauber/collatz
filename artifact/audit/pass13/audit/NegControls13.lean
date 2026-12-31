import FullBounds
import Four532

/-! Pass 13 negative controls. EVERY theorem below is expected to FAIL to elaborate.
Each one reuses the library theorem or its exact proof term for a strictly different statement.
Positive controls with the audited numbers are in Audit13.lean. -/

namespace Suffix
open Trade Cycles Terras RunBridge
set_option Elab.async false

-- N1: 99 in place of 98, library theorem.
theorem neg_N1 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 99 ≤ runs p x :=
  runs_ge_98_at_38 hx hp hc hnt

-- N2: 99 in place of 98, exact proof term of runs_ge_98_at_38.
theorem neg_N2 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 99 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).1

-- N3: 142 in place of 141, library theorem.
theorem neg_N3 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 142 ≤ runs p x :=
  runs_ge_141_at_71 hx hp hc hreach hnt

-- N4: 142 in place of 141, exact proof term.
theorem neg_N4 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 142 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).2 hreach

-- N5: 141 without hreach, library theorem.
theorem neg_N5 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_at_71 hx hp hc hnt

-- N6: 141 without hreach, second component of the exact proof term.
theorem neg_N6 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).2

-- N7: 2^72 in place of 2^71 in hreach, applied directly.
theorem neg_N7 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^72-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_at_71 hx hp hc hreach hnt

-- N8: the weaker premise 2^70 in place of 2^71, applied directly.
theorem neg_N8 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^70-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_at_71 hx hp hc hreach hnt

-- N9: 98 via the 97 route (relaxed532 / one_more_of_532).
theorem neg_N9 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  (one_more_of_532 relaxed532 hx hp hc hnt).1

-- N10: the 98 route fed the relaxed 632 cap instead of 554.
theorem neg_N10 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  (two_more_of_532_852 relaxed532 four852 hx hp hc hnt).1

-- N11: t98 with T replaced by the standard (non-shortcut) Collatz map.
def C3 (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else 3 * n + 1
theorem neg_N11 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : C3^[p] x = x) (hnt : ∀ i, C3^[i] x ≠ 1) : 98 ≤ runs p x :=
  runs_ge_98_at_38 hx hp hc hnt

-- N12: 97 / 140 raised by one through the library theorems.
theorem neg_N12 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  runs_ge_97_at_38 hx hp hc hnt
theorem neg_N13 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_140_at_71 hx hp hc hreach hnt
end Suffix

namespace Trade
open RunBridge
-- N14: Cap 4 532 553 instead of 554.
theorem neg_N14 : Cap 4 532 553 := toCap Collatz.FourRise.Dyadic.Run532.complete
theorem neg_N15 : Collatz.FourRise.Cap 532 553 := Collatz.FourRise.Dyadic.Run532.complete
theorem neg_N16 : Cap 4 532 553 := four532
-- N17: Cap 4 852 878 instead of 879.
theorem neg_N17 : Cap 4 852 878 := toCap (Collatz.FourRise.Dyadic.Run852.complete_of_pair pair858_steps)
theorem neg_N18 : Cap 4 852 878 := four852
-- N19: Cap 2 858 866 instead of 867.
theorem neg_N19 : Cap 2 858 866 := FiveTile.cap2_of_checkPair Pair858.check
theorem neg_N20 : Cap 2 858 866 := Pair858.upper
-- N21: the two-run premise at 866.
theorem neg_N21 : ∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 → Collatz.FourRise.steps 2 z ≤ 866 := pair858_steps
-- N22: the 852 cap with its pair premise left out.
theorem neg_N22 : Cap 4 852 879 := toCap Collatz.FourRise.Dyadic.Run852.complete_of_pair
-- N23: domain enlarged: Cap 4 533 554, Cap 4 853 879, Cap 2 859 867.
theorem neg_N23 : Cap 4 533 554 := four532
theorem neg_N24 : Cap 4 853 879 := four852
theorem neg_N25 : Cap 2 859 867 := Pair858.upper
-- N26: the pair check claimed for H = 867.
theorem neg_N26 : FullModulus.checkPair 858 867 = true := Pair858.check
-- N27: the upstream RiseCaps interface is absent from this environment (the premise exists only in native form).
theorem neg_N27 : True := by
  have := @Collatz.RiseCaps.RiseCap.Valid
  trivial
-- N28: feeding complete_of_pair a two-run bound on the smaller domain 2^857.
theorem neg_N28 (h : ∀ z : ℕ, z % 2 = 1 → z < 2 ^ 857 → Collatz.FourRise.steps 2 z ≤ 867) :
    Collatz.FourRise.Cap 852 879 := Collatz.FourRise.Dyadic.Run852.complete_of_pair h
end Trade

#print axioms Suffix.neg_N1
#print axioms Trade.neg_N14
