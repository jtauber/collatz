import DirectBounds

/-! Pass 12 negative controls. EVERY declaration below is expected to FAIL to elaborate.
Each reuses the library proof term (or the library theorem) for a strictly stronger statement. -/

namespace Suffix
open Trade Cycles Terras RunBridge
set_option Elab.async false
set_option maxHeartbeats 1500000

-- N1: the exact proof term of runs_ge_96_at_38, conclusion raised to 97.
theorem neg_N1 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).1

-- N2: the same term with r := 32 (needs a 19-run plan; early18 gives 18).
theorem neg_N2 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  (shifted (r:=32) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).1

-- N3: the exact proof term of runs_ge_139_at_71, conclusion raised to 140.
theorem neg_N3 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 140 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).2 hreach

-- N4: the library theorem itself for 97.
theorem neg_N4 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  runs_ge_96_at_38 hx hp hc hnt

-- N5: the 139 theorem with the reachability hypothesis weakened to 2^70-1.
theorem neg_N5 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^70-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  runs_ge_139_at_71 hx hp hc hreach hnt

-- N6: 139 with no reachability hypothesis, using the 96 term's second component.
theorem neg_N6 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).2
end Suffix

namespace Trade
open RunBridge
-- N7: four125 at 143.
theorem neg_N7 : Cap 4 125 143 := toCap Collatz.FourRise.cap125
-- N8: four125 on a larger domain.
theorem neg_N8 : Cap 4 126 144 := toCap Collatz.FourRise.cap125
-- N9: the upstream proof term of cap125 at 143.
theorem neg_N9 : Collatz.FourRise.Cap 125 143 :=
  Collatz.FourRise.search_sound (t := Collatz.FourRise.Size125.table) (r := 126)
    ⟨by decide, by decide, by decide, Collatz.FourRise.Size125.inv, Collatz.FourRise.Size125.keys⟩
    Collatz.FourRise.Size125.square
-- N10: four203 at 222.
theorem neg_N10 : Cap 4 203 222 := toCap Collatz.FourRise.cap203
-- N11: four333 at 353.
theorem neg_N11 : Cap 4 333 353 := toCap Collatz.FourRise.Dyadic.Run333.complete
-- N12: a five-run cap from the four-run bridge.
theorem neg_N12 : Cap 5 125 144 := toCap Collatz.FourRise.cap125
-- N13: firstTwelve claiming 720 odd steps.
theorem neg_N13 : Plan (306*122) 12 720 := firstTwelve four125 four203 four333
end Trade

#print axioms Suffix.neg_N1
#print axioms Suffix.neg_N2
#print axioms Suffix.neg_N3
#print axioms Suffix.neg_N4
#print axioms Suffix.neg_N5
#print axioms Suffix.neg_N6
#print axioms Trade.neg_N7
#print axioms Trade.neg_N8
#print axioms Trade.neg_N9
#print axioms Trade.neg_N10
#print axioms Trade.neg_N11
#print axioms Trade.neg_N12
#print axioms Trade.neg_N13
