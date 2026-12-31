import Std
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def inv3 (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv3 z D j
   let M := 2 ^ min D (2 ^ (j+1))
   u * (M+2-(z*u &&& (M-1))) &&& (M-1)
def live (D w u v : Nat) : Nat → Nat
 | 0 => 2^D-1
 | i+1 =>
   let c := (u <<< (w-i)) &&& (2^D-1)
   live D w u v i &&& (if v.testBit i then c else 2^D-1-c)

def ok (B H j : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let M := 2^D
 let T := 3^(b-a) <<< (B-b)
 let z := 3^a
 let u := inv3 z D (D.log2+1)
 let w := D-((3^(b-a)).log2+1+(B-b))
 let X := u >>> (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
def row (B H : Nat) : Bool :=
 decide (32 ≤ B ∧ B < H) && (List.range 32).all (ok B H)

-- Fixed variant: identical to `ok`/`row` except that `(3^(b-a)).log2` (which the kernel evaluates by
-- unfolding `Nat.log2`, quadratic in the bit length) is replaced by a shift-based binary search `lg`.
def lgAux : Nat → Nat → Nat → Nat
  | 0, m, acc => acc + (if 2 ≤ m then 1 else 0)
  | k+1, m, acc => if m >>> 2^k = 0 then lgAux k m acc else lgAux k (m >>> 2^k) (acc + 2^k)
def lg (n : Nat) : Nat := lgAux 41 n 0
def okF (B H j : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let M := 2^D
 let T := 3^(b-a) <<< (B-b)
 let z := 3^a
 let u := inv3 z D (D.log2+1)
 let w := D-(lg (3^(b-a))+1+(B-b))
 let X := u >>> (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
def rowF (B H : Nat) : Bool :=
 decide (32 ≤ B ∧ B < H) && (List.range 32).all (okF B H)

-- Chain prototype (timing only; soundness proof not written): one inverse per row, then
-- u_j = 3^-(a_j) mod 2^D_j obtained by multiplying by the small power 3^(a_{j+1}-a_j).
def inv3m (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv3m z D j
   let M := 2 ^ min D (2 ^ (j+1))
   u * (M+2-((z &&& (M-1))*u &&& (M-1))) &&& (M-1)
def okMask (B H j u : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let T := 3^(b-a) <<< (B-b)
 let w := D-(lg (3^(b-a))+1+(B-b))
 let X := u >>> (D-w)
 decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0
-- checks groups k-1, ..., 0 given V = 3^-(a_{k-1}) mod 2^D0
def chainGo (B H D0 : Nat) : Nat → Nat → Bool
 | 0, _ => true
 | k+1, V =>
   let b := (k+1)*B/32
   let D := H-b
   (decide (485*b ≤ 306*(H-1-B)) || okMask B H k (V &&& (2^D-1))) &&
   chainGo B H D0 k (V * 3^(k*B/32 - (k-1)*B/32) &&& (2^D0-1))
def rowC (B H : Nat) : Bool :=
 let D0 := H - B/32
 let am := 31*B/32+1
 let z := 3^am &&& (2^D0-1)
 let V := inv3m z D0 (D0.log2+1)
 decide (32 ≤ B ∧ B < H ∧ 256 < H - B) && decide (z*V &&& (2^D0-1) = 1) && chainGo B H D0 32 V

#eval (row 16803 17657, rowF 16803 17657, rowC 16803 17657, true)
#eval (row 16803 17656, rowF 16803 17656, rowC 16803 17656, false)
#eval (row 27129 28493, rowF 27129 28493, rowC 27129 28493, true)
#eval (row 27129 28480, rowF 27129 28480, rowC 27129 28480, false)
#eval (row 43794 45984, rowF 43794 45984, rowC 43794 45984, true)
#eval (row 43794 45983, rowF 43794 45983, rowC 43794 45983, false)
#eval (row 70690 74220, rowF 70690 74220, rowC 70690 74220, true)
#eval (row 70690 74219, rowF 70690 74219, rowC 70690 74219, false)
#eval (row 10406 10940, rowF 10406 10940, rowC 10406 10940, true)
#eval (row 10406 10939, rowF 10406 10939, rowC 10406 10939, false)
#eval (row 6443 6779, rowF 6443 6779, rowC 6443 6779, true)
#eval (row 6443 6770, rowF 6443 6770, rowC 6443 6770, false)
