import TripleCheck

/-!
Test all first even lengths for a fixed total even length in one natural
number. The (w+1)-spaced ones put one extra factor of two in each lane.
The bit at offset e flips on addition of 2^e-1-T precisely for residues
strictly greater than T. No assumption about the sign of a representative
or independence of the two shifts is needed.
-/
namespace PackedTriple
set_option maxRecDepth 10000

def stripes (w : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => 1 + (stripes w n <<< w)

def lanes (w p x v : ℕ) := stripes w p * x + stripes (w+1) p * v

def sweep (p x v T e n : ℕ) : Bool :=
  let w := 2*p+3
  let z := lanes w p x v
  let inc := stripes w p * (2^e-1-T)
  let marked := stripes w n <<< e
  ((z ^^^ (z+inc)) &&& marked) == marked

def shifts (T D L m u c : ℕ) : Bool :=
  let p := D+L
  let M := 2^p
  let v := 2*(c+M-u)
  decide (T < 2^D) &&
  sweep p u v T p p &&
  (List.range (p-m-2)).all fun j =>
    let q := j+2
    sweep p (u+(M-c)*2^q) v T (D+min q L) (q-1)

def middle (B H L a b m : ℕ) : Bool :=
  let D := H-b
  let P := D+L
  let M := 2^P
  let u := FullModulus.inverse (3^a) P (P.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) P (P.log2+1)*2^m)%M
  decide (m ≤ D ∧ u < M ∧ c < M ∧ 3^a*u%M = 1%M ∧ 3^(a+m)*c%M = 2^m%M ∧ 2^m ∣ c) &&
    shifts (3^(b-a)*2^(B-b)) D L m u c

def check (B H L G P i : ℕ) : Bool :=
  let a := i*B/G+1
  let b := (i+1)*B/G
  (List.range (P-a)).all fun j => middle B H L a b (j+1)

end PackedTriple
