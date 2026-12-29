import TripleMax
import Adaptive

/-!
Group the first odd length into intervals. Synchronising the modulus
across a whole group costs a factor 3^(b-a) in the allowed residue.
The second length is still enumerated separately.
-/
namespace TripleCheck
open Cycles Terras
set_option maxHeartbeats 8000000
set_option maxRecDepth 10000

def groupMiddle (B H L a b m : ℕ) : Bool :=
  let D := H-b
  let P := D+L
  let M := 2^P
  let u := FullModulus.inverse (3^a) P (P.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) P (P.log2+1)*2^m)%M
  decide (m ≤ D ∧ u < M ∧ c < M ∧ 3^a*u%M = 1%M ∧ 3^(a+m)*c%M = 2^m%M ∧ 2^m ∣ c) &&
    testShifts (3^(b-a)*2^(B-b)) D L m u c

def groupTest (B H L G P i : ℕ) : Bool :=
  let a := i*B/G+1
  let b := (i+1)*B/G
  (List.range (P-a)).all fun j => groupMiddle B H L a b (j+1)

def groups (B H L G P : ℕ) : Bool :=
  (List.range G).all (groupTest B H L G P)

theorem peel {B H L G P i : ℕ} (a : groupTest B H L G P i = true)
    (b : (List.range i).all (groupTest B H L G P) = true) :
    (List.range (i+1)).all (groupTest B H L G P) = true := by
  rw [List.range_succ, List.all_append,b]
  simpa using a

end TripleCheck
