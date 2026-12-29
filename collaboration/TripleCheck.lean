import Triples
import FullModulus

/-!
# A finite three-run checker

Use P = H-k+L bits. At total even length q = l+d retain min(q,L)
extra bits. Once q+m ≥ P the term c*2^q vanishes, and one last test
over l covers every remaining q. A separate two-run bound ensures m ≤ H-k.
-/
namespace TripleCheck
open Cycles Terras
set_option maxHeartbeats 20000000
set_option maxRecDepth 10000

def testShifts (T D L m u c : ℕ) : Bool :=
  let P := D+L
  let M := 2^P
  let diff := c+M-u
  ((List.range P).all fun i => decide (T < (u+diff*2^(i+1))%M)) &&
  (List.range (P-m-2)).all fun j =>
    let q := j+2
    let x := u+(M-c)*2^q
    let R := 2^(D+min q L)
    (List.range (q-1)).all fun i => decide (T < (x+diff*2^(i+1))%R)

def testMiddle (B H L k m : ℕ) : Bool :=
  let D := H-k
  let P := D+L
  let M := 2^P
  let u := FullModulus.inverse (3^k) P (P.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) P (P.log2+1)*2^m)%M
  decide (u < M ∧ c < M ∧ 3^k*u%M = 1%M ∧ 3^(k+m)*c%M = 2^m%M ∧ 2^m ∣ c) &&
    testShifts (2^(B-k)) D L m u c

def testFirst (B H L bound k : ℕ) : Bool :=
  (List.range (bound-k)).all fun i => testMiddle B H L k (i+1)

def check (B H L bound : ℕ) : Bool :=
  (List.range B).all fun i => testFirst B H L bound (i+1)

theorem addFirst {B H L bound k : ℕ}
    (hk : testFirst B H L bound (k+1) = true)
    (ht : (List.range k).all (fun i => testFirst B H L bound (i+1)) = true) :
    (List.range (k+1)).all (fun i => testFirst B H L bound (i+1)) = true := by
  rw [List.range_succ, List.all_append, ht]
  simpa using hk

end TripleCheck
