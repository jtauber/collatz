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

example : rowF 22086544 23180522 = true := by decide +kernel
