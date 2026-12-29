import Adaptive
import PackedCheck

/-! One bit per pair of even lengths. Group by the *second* length d.
The first length is then a binary substring position inside the d-th lane. -/
namespace WindowTriple
open PackedTriple Suffix
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

/-- Concatenate n copies of x at spacing s by doubling. -/
def copies (s x : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 =>
    let k := (n+1)/2
    let a := copies s x k
    let b := a + (a <<< (k*s))
    if (n+1)%2 = 0 then b else x + (b <<< s)
termination_by n => n
decreasing_by omega

def keep (p n w x c v : ℕ) : ℕ :=
  let s := 2*p+2
  let mask := copies s (2^p-1) n
  let z := (copies s x n + copies (s+1) (2*c) n) &&& mask
  mask &&& live (s*n) w z v w

def clear (p m T u c : ℕ) : Bool :=
  let w := p-(T.log2+1)
  let a := u >>> (p-w)
  let x := u+2^p-c
  let n := p-m
  decide (m < p ∧ 0 < w ∧ w ≤ p ∧ 1 < a ∧ T < 2^(p-w)) &&
    keep p n w x c a == 0 &&
    (decide (T ≤ u % 2^(p-w)) || keep p n w x c (a-1) == 0)

def small (T D L u c : ℕ) : Bool :=
  let M := 2^(D+L)
  (List.range (L-2)).all fun j =>
    let q := j+2
    let x := u+((M-c) <<< q)
    let diff := c+M-u
    let R := 2^(D+q)
    (List.range (q-1)).all fun i =>
      decide (T < (x+(diff <<< (i+1)))%R)

def test (T D L m u c : ℕ) : Bool :=
  (clear (D+L) m T u c && small T D L u c) ||
    shifts T D L m u c

def middle (B H L a b m : ℕ) : Bool :=
  let D := H-b
  let p := D+L
  let M := 2^p
  let u := FullModulus.inverse (3^a) p (p.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) p (p.log2+1)*2^m)%M
  decide (m ≤ D ∧ u < M ∧ c < M ∧ 3^a*u%M = 1%M ∧ 3^(a+m)*c%M = 2^m%M ∧ 2^m ∣ c) &&
    test (3^(b-a)*2^(B-b)) D L m u c

def group (B H L G P i : ℕ) : Bool :=
  let a := i*B/G+1
  let b := (i+1)*B/G
  (List.range (P-a)).all fun j => middle B H L a b (j+1)

end WindowTriple
