import BitLanding

/-!
For a landing at t after d even steps the incoming odd length k satisfies
3^k ∣ 2^d*t+1. At exponent 50 a 31-bit test leaves four positions. Store
their exact masks, including the two positions representing even t.
-/
namespace SharpLanding
open Descent BitLanding
set_option maxHeartbeats 80000000
set_option maxRecDepth 10000
set_option Elab.async false

def expected (i : ℕ) : ℕ :=
  if i = 2928 then 3 <<< 87485 else
  if i = 8056 then 3 <<< 785917 else 0

def ones31 (z : ℕ) : ℕ :=
  let v := ones z 4
  v &&& (v >>> 15)

def check50 (i : ℕ) : Bool :=
  let M := 3^50
  let e := (i+1)*1048576
  let x := mpow M ((M+1)/2) e
  decide ((mpow M 2 e*x)%M = 1) &&
    decide (ones31 ((x <<< (1048576+31))/M) = expected i)

private theorem more {j : ℕ}
    (a : (List.range 15).all (fun i => check50 (j*15+i)) = true)
    (b : (List.range (j*15)).all check50 = true) :
    (List.range ((j+1)*15)).all check50 = true := by
  simp only [List.all_eq_true, List.mem_range] at *
  intro i hi
  by_cases h : i < j*15
  · exact b i h
  · simpa only [Nat.add_sub_of_le (by omega : j*15 ≤ i)] using a (i-j*15) (by omega)

theorem masks : (List.range (664*15)).all check50 = true := by
  iterate 664
    refine more (by decide +kernel) ?_
  rfl

#print axioms masks
end SharpLanding
