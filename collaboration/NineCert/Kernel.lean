import RiseSource.Lookup

/-!
# Zero-Mathlib Pure Kernel Evaluator for `NineRise.test7` & `NineRise.test53` (`NineCert.Kernel`)

Kernel-checked certificate engine discharging the two remaining finite table obligations
of `NineRise.Frontier`:
- `NineRise.test7`  (`B = 46, M = 63, k = 3, r = 3, d = 3`, unrestricted guard):
  - `Direct7` (`1.39M` 46-bit unboxed probes)
  - 3-stage `Left → presL7 (16 MB) → Right (50.55M 59-bit unboxed) → TableR7 (~49 MB) → Left → valid7`
- `NineRise.test53` (`B = 43, M = 72, k = 5, r = 3, d = 14`, `guard9`):
  - `Direct53` (`22.41M` 43-bit unboxed probes with early `Window` exits at rises 1–2)
  - 2-stage `Right (6.07M 57-bit unboxed) → presR53 (16 MB) + TableR53 (~43 MB) → Left (38.22M) → valid9`

Every binary table is strictly `< 50 MB` (well below stock Lean 4 `LEAN_NAT_MAX_SIZE = 128 MB`,
so zero environment variables are needed). Uses single-`match` optimal radix-8 `32K`-leaf
WHNF-cached bitsets (`bit2M`, `bit16M`) and overlapping radix-8 `slab256M`.

Imports `RiseSource.Lookup` / `Std` only — zero `Mathlib`.
-/

namespace NineCert

open Collatz.FourRise

-- ===== Fixed arithmetic constants =====

/-- `v = 2/3 mod 2^128` (exact match to `NineRise.Split.v`). -/
def v128 : Nat := 113427455640312821154458202477256070486

def two43   : Nat := Nat.shiftLeft 1 43
def mask43  : Nat := Nat.sub two43 1
def two46   : Nat := Nat.shiftLeft 1 46
def mask46  : Nat := Nat.sub two46 1
def mask48  : Nat := Nat.sub (Nat.shiftLeft 1 48) 1
def two57   : Nat := Nat.shiftLeft 1 57
def mask57  : Nat := Nat.sub two57 1
def two59   : Nat := Nat.shiftLeft 1 59
def mask59  : Nat := Nat.sub two59 1
def two63   : Nat := Nat.shiftLeft 1 63
def mask63  : Nat := Nat.sub two63 1
def two72   : Nat := Nat.shiftLeft 1 72
def mask72  : Nat := Nat.sub two72 1
def two105  : Nat := Nat.shiftLeft 1 105
def mask105 : Nat := Nat.sub two105 1
def two110  : Nat := Nat.shiftLeft 1 110
def mask110 : Nat := Nat.sub two110 1

def mask24  : Nat := 16777215
def mask27  : Nat := 134217727
def mask36  : Nat := Nat.sub (Nat.shiftLeft 1 36) 1
def mask39  : Nat := Nat.sub (Nat.shiftLeft 1 39) 1
def mask40  : Nat := Nat.sub (Nat.shiftLeft 1 40) 1

-- Radix-8 32K-leaf bitset masks
def m16K    : Nat := Nat.sub (Nat.shiftLeft 1 16384) 1
def m32K    : Nat := Nat.sub (Nat.shiftLeft 1 32768) 1
def m256K   : Nat := Nat.sub (Nat.shiftLeft 1 262144) 1
def m2M     : Nat := Nat.sub (Nat.shiftLeft 1 2097152) 1
def m16M    : Nat := Nat.sub (Nat.shiftLeft 1 16777216) 1

-- Overlapping radix-8 slab masks: W_k = 2^(13 + 3k) + 8192
def mOv8K   : Nat := Nat.sub (Nat.shiftLeft 1 73728) 1
def mOv64K  : Nat := Nat.sub (Nat.shiftLeft 1 532480) 1
def mOv512K : Nat := Nat.sub (Nat.shiftLeft 1 4202496) 1
def mOv4M   : Nat := Nat.sub (Nat.shiftLeft 1 33562624) 1
def mOv32M  : Nat := Nat.sub (Nat.shiftLeft 1 268443648) 1

-- ===== Range helper =====

/-- Check `f x = true` for every `x` in `[lo, hi)`. -/
def everyRange (lo hi : Nat) (f : Nat → Bool) : Bool :=
  every (fun d => f (Nat.add lo d)) (Nat.sub hi lo)

-- ===== Single-match optimal radix-8 32K-leaf WHNF-cached bitsets =====

-- 2 MB (`2^24` bits) — 3 levels: `page2M → page256K → page32K`
def p2M_root (z j : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft j 21)) m2M

def p2M_256K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (p2M_root z p) (Nat.shiftLeft (Nat.land j 7) 18)) m256K

def p2M_32K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (p2M_256K z p) (Nat.shiftLeft (Nat.land j 7) 15)) m32K

def bit2M (z i : Nat) : Bool :=
  match Nat.add 1 i with
  | 0 => false
  | idx + 1 =>
    match Nat.add 1 (Nat.shiftRight idx 15) with
    | 0 => false
    | j + 1 =>
      Nat.beq (Nat.land (Nat.shiftRight (p2M_32K z j) (Nat.land idx 32767)) 1) 1

-- 16 MB (`2^27` bits) — 4 levels: `page16M → page2M → page256K → page32K`
def p16M_root (z j : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft j 24)) m16M

def p16M_2M (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (p16M_root z p) (Nat.shiftLeft (Nat.land j 7) 21)) m2M

def p16M_256K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (p16M_2M z p) (Nat.shiftLeft (Nat.land j 7) 18)) m256K

def p16M_32K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (p16M_256K z p) (Nat.shiftLeft (Nat.land j 7) 15)) m32K

def bit16M (z i : Nat) : Bool :=
  match Nat.add 1 i with
  | 0 => false
  | idx + 1 =>
    match Nat.add 1 (Nat.shiftRight idx 15) with
    | 0 => false
    | j + 1 =>
      Nat.beq (Nat.land (Nat.shiftRight (p16M_32K z j) (Nat.land idx 32767)) 1) 1

-- ===== Single-match optimal radix-8 overlapping 16384-bit slab (`slab256M`) =====

def ov32M (z j : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft j 28)) mOv32M

def ov4M (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (ov32M z p) (Nat.shiftLeft (Nat.land j 7) 25)) mOv4M

def ov512K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (ov4M z p) (Nat.shiftLeft (Nat.land j 7) 22)) mOv512K

def ov64K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (ov512K z p) (Nat.shiftLeft (Nat.land j 7) 19)) mOv64K

def ov8K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (ov64K z p) (Nat.shiftLeft (Nat.land j 7) 16)) mOv8K

def ov1K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (ov8K z p) (Nat.shiftLeft (Nat.land j 7) 13)) m16K

def slab256M (z i : Nat) : Nat :=
  match Nat.add 1 i with
  | 0 => 0
  | idx + 1 =>
    match Nat.add 1 (Nat.shiftRight idx 13) with
    | 0 => 0
    | j + 1 =>
      Nat.shiftRight (ov1K z j) (Nat.land idx 8191)

-- ===== Generic bucketed right-value table (`SplitTable`) =====

/-- `2^23`-bucket table with 40-bit slots (`10`-bit count, `30`-bit bit offset) and
    `valBits`-bit packed values (59 bits for `test7`, 57 bits for `test53`). -/
structure SplitTable where
  offsets : Nat
  values  : Nat
  valBits : Nat
  valMask : Nat

def SplitTable.slot (t : SplitTable) (b : Nat) : Nat :=
  Nat.land (slab256M t.offsets (Nat.mul 40 b)) mask40

def SplitTable.runBuck (t : SplitTable) (b : Nat) (f : Nat → Bool) : Bool :=
  valB (t.slot b) fun s =>
    scan t.valBits t.valMask f (Nat.land s 1023)
      (slab256M t.values (Nat.shiftRight s 10))

def SplitTable.contains (t : SplitTable) (b rval : Nat) : Bool :=
  !(t.runBuck b fun a => !Nat.beq a rval)

theorem SplitTable.runBuck_sound {t : SplitTable} {b rval : Nat} {f : Nat → Bool}
    (ha : t.contains b rval = true)
    (hb : t.runBuck b f = true) : f rval = true := by
  simp only [SplitTable.contains, Bool.not_eq_true'] at ha
  unfold SplitTable.runBuck at ha hb
  simp only [valB_eq] at ha hb
  exact scan_sound ha hb

-- ===== Cached powers of `v = 2/3 mod 2^128` =====

def vpowRec (mask : Nat) : Nat → Nat
  | 0 => 1
  | s + 1 => Nat.land (Nat.mul (vpowRec mask s) v128) mask

def vpow43 (s : Nat) : Nat :=
  match Nat.add 1 s with | 0 => 0 | k + 1 => vpowRec mask43 k

def vpow46 (s : Nat) : Nat :=
  match Nat.add 1 s with | 0 => 0 | k + 1 => vpowRec mask46 k

def vpow105 (s : Nat) : Nat :=
  match Nat.add 1 s with | 0 => 0 | k + 1 => vpowRec mask105 k

def vpow110 (s : Nat) : Nat :=
  match Nat.add 1 s with | 0 => 0 | k + 1 => vpowRec mask110 k

/-- Shifted right powers for `test7` (`(v^s mod 2^63) >>> 4`, 59-bit unboxed). -/
def vpow7R (s : Nat) : Nat :=
  match Nat.add 1 s with
  | 0 => 0
  | k + 1 => Nat.shiftRight (vpowRec mask63 k) 4

/-- Shifted right powers for `test53` (`(v^s mod 2^72) >>> 15`, 57-bit unboxed). -/
def vpow53R (s : Nat) : Nat :=
  match Nat.add 1 s with
  | 0 => 0
  | k + 1 => Nat.shiftRight (vpowRec mask72 k) 15

-- Modular add/sub helpers (strictly masked, no underflow)
def addMod (twoP maskP a b : Nat) : Nat :=
  let _ := twoP
  Nat.land (Nat.add a b) maskP

def subMod (twoP maskP a b : Nat) : Nat :=
  Nat.land (Nat.add a (Nat.sub twoP (Nat.land b maskP))) maskP

def recoverB (twoB maskB q : Nat) : Nat :=
  Nat.land (Nat.add q (Nat.sub twoB 1)) maskB

-- ===== Whitelist checks for `valid7` and `valid9` =====

/-- Fetch entry `i` (`0 ≤ i < 3185`) from the 48-bit-packed sorted `sevenStarts` table (`19 KB`). -/
def getSeven (sevenSorted i : Nat) : Nat :=
  Nat.land (Nat.shiftRight sevenSorted (Nat.mul i 48)) mask48

/-- Binary search in `sevenSorted` (soundness needs no sortedness!). -/
def bsearchSeven (sevenSorted x : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | fuel + 1, lo, hi =>
    if Nat.ble hi lo then false
    else
      valB (Nat.shiftRight (Nat.add lo hi) 1) fun mid =>
      valB (getSeven sevenSorted mid) fun v =>
        if Nat.beq x v then true
        else if Nat.blt x v then bsearchSeven sevenSorted x fuel lo mid
        else bsearchSeven sevenSorted x fuel (Nat.add mid 1) hi

/-- Pure kernel check for `NineRise.valid7 x` (on odd `x`). -/
def checkValid7 (sevenSorted x : Nat) : Bool :=
  replay 6 59 x || bsearchSeven sevenSorted x 13 0 3185

/-- Exact unrolled 21-entry whitelist for `NineRise.xs` (zero Mathlib / `List`). -/
def inXs (x : Nat) : Bool :=
  Nat.beq x 2471608981503 || Nat.beq x 2696265334783 || Nat.beq x 2957716855807 ||
  Nat.beq x 3900957859839 || Nat.beq x 4044398002175 || Nat.beq x 4455065516191 ||
  Nat.beq x 4555718787071 || Nat.beq x 4636780947967 || Nat.beq x 5392530669567 ||
  Nat.beq x 5660814665727 || Nat.beq x 5851436789759 || Nat.beq x 5915433711615 ||
  Nat.beq x 6066597003263 || Nat.beq x 6682598274287 || Nat.beq x 6871113426943 ||
  Nat.beq x 6955171421951 || Nat.beq x 7363374252031 || Nat.beq x 8088796004351 ||
  Nat.beq x 8491221998591 || Nat.beq x 8538394984447 || Nat.beq x 8777155184639

/-- Inner loop for rises `2..7` of `checkValid9` (remaining rises `rem = 6, 5, ..., 1` before rise 8). -/
def replay9Mid (x0 : Nat) : Nat → Nat → Nat → Bool
  | 0, s7, y7 =>
    -- Rise 8 (`y7 -> y8`, require `y8 ≥ 2^46`) + Rise 9 divisibility check (`s8 + a9 ≤ 68`)
    splitChecked (Nat.add y7 1) fun a8 w8 =>
      valB (Nat.add s7 a8) fun s8 =>
      splitChecked (Nat.sub (Nat.mul (Nat.pow 3 a8) w8) 1) fun _ y8 =>
        Nat.blt y8 two46 ||
        (!Nat.ble 69 s8 &&
          !(Nat.beq (Nat.land (Nat.add y8 1) (Nat.sub (Nat.shiftLeft 1 (Nat.sub 69 s8)) 1)) 0)) ||
        inXs x0
  | rem + 1, s, y =>
    splitChecked (Nat.add y 1) fun a w =>
      valB (Nat.add s a) fun s' =>
        Nat.blt 59 s' ||
        splitChecked (Nat.sub (Nat.mul (Nat.pow 3 a) w) 1) fun _ y' =>
          Nat.blt y' two46 || replay9Mid x0 rem s' y'

/-- Pure kernel check for `NineRise.valid9 x` (on odd `x`).
    Fast-exits on `x < 1024`, `s1 > 59`, `y1 < 2^43` (>60% of direct probes!), or `y2 < 2^46`. -/
def checkValid9 (x : Nat) : Bool :=
  Nat.blt x 1024 ||
  splitChecked (Nat.add x 1) fun a1 w1 =>
    Nat.blt 59 a1 ||
    splitChecked (Nat.sub (Nat.mul (Nat.pow 3 a1) w1) 1) fun _ y1 =>
      Nat.blt y1 two43 || replay9Mid x 6 a1 y1

-- =============================================================================
-- PART A: `NineRise.test7` (`B = 46, M = 63, k = 3, r = 3, d = 3`, unrestricted)
-- =============================================================================

/-- Direct probes for `test7`: `Part 46 True 0 5 0 0` from a single `(s1, f1)` node (or root). -/
def direct7From1 (sevenSorted s1 f1 q1 : Nat) : Bool :=
  checkValid7 sevenSorted (recoverB two46 mask46 q1) &&
  everyRange (Nat.add s1 1) (Nat.sub 46 f1) fun s2 =>
    valB (vpow46 s2) fun t2 =>
    valB (Nat.land (Nat.add q1 (Nat.shiftLeft t2 f1)) mask46) fun open2 =>
      checkValid7 sevenSorted (recoverB two46 mask46 open2) &&
      everyRange (Nat.add f1 1) (Nat.sub 46 s2) fun f2 =>
        valB (subMod two46 mask46 open2 (Nat.shiftLeft t2 f2)) fun q2 =>
          checkValid7 sevenSorted (recoverB two46 mask46 q2) &&
          everyRange (Nat.add s2 1) (Nat.sub 46 f2) fun s3 =>
            valB (Nat.land (Nat.add q2 (Nat.shiftLeft (vpow46 s3) f2)) mask46) fun open3 =>
              checkValid7 sevenSorted (recoverB two46 mask46 open3)

/-- Direct probes for `test7` across one `(s1, f1)` flat index `idx ∈ [0, 46*46)`. -/
def direct7Idx (sevenSorted idx : Nat) : Bool :=
  valB (Nat.div idx 46) fun s1 =>
  valB (Nat.mod idx 46) fun f1 =>
  if Nat.beq s1 0 || Nat.beq f1 0 || Nat.ble 46 (Nat.add s1 f1) then true
  else
    valB (vpow46 s1) fun t1 =>
    valB (subMod two46 mask46 t1 (Nat.shiftLeft t1 f1)) fun q1 =>
      direct7From1 sevenSorted s1 f1 q1

/-- Root `q = 0` and all `i = 0` openings (`s1 ∈ [1, 46)`) for `test7` Direct. -/
def direct7Heads (sevenSorted : Nat) : Bool :=
  checkValid7 sevenSorted (recoverB two46 mask46 0) &&
  everyRange 1 46 fun s1 =>
    checkValid7 sevenSorted (recoverB two46 mask46 (vpow46 s1))

/-- `test7` Stage 1 leaf action: mark every `2^27`-bucket of `presL7` (`16 MB`, shift `36`)
    intersecting `[lo, lo + 2^(46-F)) mod 2^63`. -/
def markPresL7 (presL7 F L : Nat) : Bool :=
  valB (Nat.land (Nat.shiftRight L F) mask63) fun qhi =>
  valB (Nat.land (Nat.sub two63 qhi) mask63) fun lo =>
  valB (Nat.shiftLeft 1 (Nat.sub 46 F)) fun W =>
  valB (Nat.shiftRight lo 36) fun b0 =>
  valB (Nat.add (Nat.shiftRight (Nat.sub (Nat.add (Nat.land lo mask36) W) 1) 36) 1) fun cnt =>
    every (fun j => bit16M presL7 (Nat.land (Nat.add b0 j) mask27)) cnt

/-- `test7` Stage 3 leaf action: scan every `2^24`-bucket of `presR7` (`2 MB`, shift `39`)
    intersecting `[lo, lo + 2^(46-F)) mod 2^63`, and verify `valid7` on matching `TableR7` hits. -/
def join7Leaf (sevenSorted presR7 : Nat) (tr7 : SplitTable) (F L : Nat) : Bool :=
  valB (Nat.land (Nat.shiftRight L F) mask63) fun qhi =>
  valB (Nat.land (Nat.sub two63 qhi) mask63) fun lo =>
  valB (Nat.shiftLeft 1 (Nat.sub 46 F)) fun W =>
  valB (Nat.shiftRight lo 39) fun b0 =>
  valB (Nat.add (Nat.shiftRight (Nat.sub (Nat.add (Nat.land lo mask39) W) 1) 39) 1) fun cnt =>
    every (fun j =>
      valB (Nat.land (Nat.add b0 j) mask24) fun pb =>
        !bit2M presR7 pb ||
        tr7.runBuck (Nat.shiftRight pb 1) fun rval =>
          valB (Nat.shiftLeft rval 4) fun R =>
            !Nat.blt (Nat.land (Nat.add qhi R) mask63) W ||
            checkValid7 sevenSorted (recoverB two46 mask46 (Nat.add L (Nat.shiftLeft R F)))) cnt

/-- Generic `Full 46 True 0 3 0 0` enumerator (105-bit `L`), indexed by flat
    `(s1, f1, s2)` in `[0, 46*46*46) = [0, 97336)`. -/
def full7From2 (leaf : Nat → Nat → Bool) (s2 f2 q2 : Nat) : Bool :=
  everyRange (Nat.add s2 1) (Nat.sub 46 f2) fun s3 =>
    valB (vpow105 s3) fun t3 =>
    valB (Nat.land (Nat.add q2 (Nat.shiftLeft t3 f2)) mask105) fun open3 =>
      everyRange (Nat.add f2 1) (Nat.sub 46 s3) fun f3 =>
        valB (subMod two105 mask105 open3 (Nat.shiftLeft t3 f3)) fun L =>
          leaf f3 L

def full7Idx (leaf : Nat → Nat → Bool) (idx : Nat) : Bool :=
  valB (Nat.div idx 2116) fun s1 =>
  valB (Nat.mod idx 2116) fun rem =>
  valB (Nat.div rem 46) fun f1 =>
  valB (Nat.mod rem 46) fun s2 =>
  if Nat.beq s1 0 || Nat.beq f1 0 || Nat.ble s2 s1 || Nat.ble 46 (Nat.add s2 f1) then true
  else
    valB (vpow105 s1) fun t1 =>
    valB (subMod two105 mask105 t1 (Nat.shiftLeft t1 f1)) fun q1 =>
    valB (vpow105 s2) fun t2 =>
    valB (Nat.land (Nat.add q1 (Nat.shiftLeft t2 f1)) mask105) fun open2 =>
      everyRange (Nat.add f1 1) (Nat.sub 46 s2) fun f2 =>
        valB (subMod two105 mask105 open2 (Nat.shiftLeft t2 f2)) fun q2 =>
          full7From2 leaf s2 f2 q2

/-- `test7` Stage 2 check on one 59-bit shifted right entry `rval = (R % 2^63) >>> 4`. -/
def checkRight7 (presL7 presR7 : Nat) (tr7 : SplitTable) (rval : Nat) : Bool :=
  !bit16M presL7 (Nat.shiftRight rval 32) ||
  (bit2M presR7 (Nat.shiftRight rval 35) && tr7.contains (Nat.shiftRight rval 36) rval)

/-- Recursive enumerator for `Part 63 True` (`test7` Right, 59-bit unboxed `rval`). -/
def enumRight7 (chk : Nat → Bool) : Nat → Nat → Nat → Nat → Bool
  | 0, _, _, q => chk q
  | rem + 1, s, f, q =>
    chk q &&
    everyRange (Nat.add s 1) (Nat.sub 63 f) fun s' =>
      valB (vpow7R s') fun t =>
      valB (Nat.land (Nat.add q (Nat.shiftLeft t f)) mask59) fun op =>
        chk op &&
        everyRange (Nat.add f 1) (Nat.sub 63 s') fun g =>
          valB (subMod two59 mask59 op (Nat.shiftLeft t g)) fun q' =>
            enumRight7 chk rem s' g q'

/-- Sliced `test7` Right enumerator indexed by flat `(s4, f4, s5)` in `[0, 63*63*63) = [0, 250047)`. -/
def right7Idx (presL7 presR7 : Nat) (tr7 : SplitTable) (idx : Nat) : Bool :=
  valB (Nat.div idx 3969) fun s4 =>
  valB (Nat.mod idx 3969) fun rem =>
  valB (Nat.div rem 63) fun f4 =>
  valB (Nat.mod rem 63) fun s5 =>
  if Nat.blt s4 4 || Nat.beq f4 0 || Nat.ble s5 s4 || Nat.ble 63 (Nat.add s5 f4) then true
  else
    valB (vpow7R s4) fun t4 =>
    valB (subMod two59 mask59 t4 (Nat.shiftLeft t4 f4)) fun q4 =>
    valB (vpow7R s5) fun t5 =>
    valB (Nat.land (Nat.add q4 (Nat.shiftLeft t5 f4)) mask59) fun op5 =>
      checkRight7 presL7 presR7 tr7 op5 &&
      everyRange (Nat.add f4 1) (Nat.sub 63 s5) fun f5 =>
        valB (subMod two59 mask59 op5 (Nat.shiftLeft t5 f5)) fun q5 =>
          enumRight7 (checkRight7 presL7 presR7 tr7) 1 s5 f5 q5

/-- Root `q = 0`, all `i = 3` openings (`s4`), and all `i = 4` stops (`q4`) for `test7` Right. -/
def right7Heads (presL7 presR7 : Nat) (tr7 : SplitTable) : Bool :=
  checkRight7 presL7 presR7 tr7 0 &&
  everyRange 4 63 fun s4 =>
    valB (vpow7R s4) fun t4 =>
      checkRight7 presL7 presR7 tr7 t4 &&
      everyRange 1 (Nat.sub 63 s4) fun f4 =>
        checkRight7 presL7 presR7 tr7 (subMod two59 mask59 t4 (Nat.shiftLeft t4 f4))

-- =============================================================================
-- PART B: `NineRise.test53` (`B = 43, M = 72, k = 5, r = 3, d = 14`, `guard9`)
-- =============================================================================

/-- Maximum admissible fall count `g` under `offset guard9 off (i + 1) s' g`.
    Exact for all `g ≥ 1`: `f < g ∧ 305*(off + g) + bias ≤ 179*s' ↔ f < g ∧ g ≤ gmax9 i s' off`. -/
def gmax9 (i s' off : Nat) : Nat :=
  let rhs := Nat.mul 179 s'
  let bias := if Nat.beq i 0 then 0 else 918
  if Nat.blt rhs bias then 0
  else Nat.sub (Nat.div (Nat.sub rhs bias) 305) off

def minNat (a b : Nat) : Nat := if Nat.ble a b then a else b

/-- `test53` Direct enumerator for `Part 43 guard9 i (2*rem + 1) s f q` (43-bit unboxed `q`).
    At `rem = 0` (`i = 4`, budget `1`), only `stop` and admissible `opening` are allowed. -/
def enumDirect53 : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, i, s, f, q =>
    checkValid9 (recoverB two43 mask43 q) &&
    everyRange (Nat.add s 1) (Nat.sub 43 f) fun s' =>
      valB (gmax9 i s' 0) fun gm =>
        !Nat.blt f gm || !Nat.ble 43 (Nat.add s' gm) ||
        checkValid9 (recoverB two43 mask43
          (Nat.land (Nat.add q (Nat.shiftLeft (vpow43 s') f)) mask43))
  | rem + 1, i, s, f, q =>
    checkValid9 (recoverB two43 mask43 q) &&
    everyRange (Nat.add s 1) (Nat.sub 43 f) fun s' =>
      valB (gmax9 i s' 0) fun gm =>
        !Nat.blt f gm ||
        (valB (vpow43 s') fun t =>
         valB (Nat.land (Nat.add q (Nat.shiftLeft t f)) mask43) fun op =>
           (!Nat.ble 43 (Nat.add s' gm) || checkValid9 (recoverB two43 mask43 op)) &&
           everyRange (Nat.add f 1) (minNat (Nat.add gm 1) (Nat.sub 43 s')) fun g =>
             valB (subMod two43 mask43 op (Nat.shiftLeft t g)) fun q' =>
               enumDirect53 rem (Nat.add i 1) s' g q')

/-- Flat-indexed `(s1, f1, s2)` node of `test53` Direct over `[0, 43*16*43) = [0, 29584)`
    (using `305*f1 ≤ 179*s1 ∧ s1+f1 < 43 → f1 < 16`). -/
def direct53Idx (idx : Nat) : Bool :=
  valB (Nat.div idx 688) fun s1 =>
  valB (Nat.mod idx 688) fun rem =>
  valB (Nat.div rem 43) fun f1 =>
  valB (Nat.mod rem 43) fun s2 =>
  if Nat.beq s1 0 || Nat.beq f1 0 || Nat.blt (gmax9 0 s1 0) f1 ||
     Nat.ble s2 s1 || Nat.ble 43 (Nat.add s2 f1) then true
  else
    valB (gmax9 1 s2 0) fun gm2 =>
    if !Nat.blt f1 gm2 then true
    else
      valB (vpow43 s1) fun t1 =>
      valB (subMod two43 mask43 t1 (Nat.shiftLeft t1 f1)) fun q1 =>
      valB (vpow43 s2) fun t2 =>
      valB (Nat.land (Nat.add q1 (Nat.shiftLeft t2 f1)) mask43) fun op2 =>
        (!Nat.ble 43 (Nat.add s2 gm2) || checkValid9 (recoverB two43 mask43 op2)) &&
        everyRange (Nat.add f1 1) (minNat (Nat.add gm2 1) (Nat.sub 43 s2)) fun f2 =>
          valB (subMod two43 mask43 op2 (Nat.shiftLeft t2 f2)) fun q2 =>
            enumDirect53 2 2 s2 f2 q2

/-- Root `q = 0`, all `i = 0` openings, and all `i = 1` stops (`q1`) for `test53` Direct. -/
def direct53Heads : Bool :=
  checkValid9 (recoverB two43 mask43 0) &&
  everyRange 1 43 fun s1 =>
    valB (gmax9 0 s1 0) fun gm =>
      !Nat.blt 0 gm ||
      (valB (vpow43 s1) fun t1 =>
        (!Nat.ble 43 (Nat.add s1 gm) || checkValid9 (recoverB two43 mask43 t1)) &&
        everyRange 1 (minNat (Nat.add gm 1) (Nat.sub 43 s1)) fun f1 =>
          checkValid9 (recoverB two43 mask43 (subMod two43 mask43 t1 (Nat.shiftLeft t1 f1))))

/-- `test53` Right check on one 57-bit shifted right entry `rval = (R % 2^72) >>> 15`. -/
def checkRight53 (presR53 : Nat) (tr53 : SplitTable) (rval : Nat) : Bool :=
  bit16M presR53 (Nat.shiftRight rval 30) &&
  tr53.contains (Nat.shiftRight rval 34) rval

/-- `test53` Right enumerator for `Part 72 (offset guard9 5) i (2*rem) s f q` (57-bit unboxed).
    Note `i + 1 ≤ 7 → s' ≤ 59` applies at `i = 5, 6`, while `i = 7` allows `s' < 72 - f`. -/
def enumRight53 (chk : Nat → Bool) : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _, q => chk q
  | rem + 1, i, s, f, q =>
    chk q &&
    valB (if Nat.ble i 6 then minNat 60 (Nat.sub 72 f) else Nat.sub 72 f) fun sHi =>
    everyRange (Nat.add s 1) sHi fun s' =>
      valB (gmax9 i s' 5) fun gm =>
        !Nat.blt f gm ||
        (valB (vpow53R s') fun t =>
         valB (Nat.land (Nat.add q (Nat.shiftLeft t f)) mask57) fun op =>
           (!Nat.ble 72 (Nat.add s' gm) || chk op) &&
           everyRange (Nat.add f 1) (minNat (Nat.add gm 1) (Nat.sub 72 s')) fun g =>
             valB (subMod two57 mask57 op (Nat.shiftLeft t g)) fun q' =>
               enumRight53 chk rem (Nat.add i 1) s' g q')

/-- Flat-indexed `(s6, f6, s7)` node of `test53` Right over `[0, 45*27*45) = [0, 54675)`
    (`s6 = 15 + idx / 1215`, `f6 = (idx % 1215) / 45`, `s7 = 15 + (idx % 45)`;
    uses `305*(5+f6)+918 ≤ 179*s6 ∧ s6 ≤ 59 → f6 ≤ 26`). -/
def right53Idx (presR53 : Nat) (tr53 : SplitTable) (idx : Nat) : Bool :=
  valB (Nat.add 15 (Nat.div idx 1215)) fun s6 =>
  valB (Nat.mod idx 1215) fun rem =>
  valB (Nat.div rem 45) fun f6 =>
  valB (Nat.add 15 (Nat.mod rem 45)) fun s7 =>
  if Nat.beq f6 0 || Nat.blt (gmax9 5 s6 5) f6 ||
     Nat.ble s7 s6 || Nat.ble 72 (Nat.add s7 f6) then true
  else
    valB (gmax9 6 s7 5) fun gm7 =>
    if !Nat.blt f6 gm7 then true
    else
      valB (vpow53R s6) fun t6 =>
      valB (subMod two57 mask57 t6 (Nat.shiftLeft t6 f6)) fun q6 =>
      valB (vpow53R s7) fun t7 =>
      valB (Nat.land (Nat.add q6 (Nat.shiftLeft t7 f6)) mask57) fun op7 =>
        (!Nat.ble 72 (Nat.add s7 gm7) || checkRight53 presR53 tr53 op7) &&
        everyRange (Nat.add f6 1) (minNat (Nat.add gm7 1) (Nat.sub 72 s7)) fun f7 =>
          valB (subMod two57 mask57 op7 (Nat.shiftLeft t7 f7)) fun q7 =>
            enumRight53 (checkRight53 presR53 tr53) 1 7 s7 f7 q7

/-- Root `q = 0`, all `i = 5` openings (`s6`), and all `i = 6` stops (`q6`) for `test53` Right. -/
def right53Heads (presR53 : Nat) (tr53 : SplitTable) : Bool :=
  checkRight53 presR53 tr53 0 &&
  everyRange 15 60 fun s6 =>
    valB (gmax9 5 s6 5) fun gm =>
      !Nat.blt 0 gm ||
      (valB (vpow53R s6) fun t6 =>
        (!Nat.ble 72 (Nat.add s6 gm) || checkRight53 presR53 tr53 t6) &&
        everyRange 1 (minNat (Nat.add gm 1) (Nat.sub 72 s6)) fun f6 =>
          checkRight53 presR53 tr53 (subMod two57 mask57 t6 (Nat.shiftLeft t6 f6)))

/-- `test53` Left single-bucket join probe (`pb` is a `2^27` `presR53` bucket, `pb >>> 4` is `TableR53`). -/
def checkBuck53 (presR53 : Nat) (tr53 : SplitTable) (F L qhi W pb : Nat) : Bool :=
  !bit16M presR53 pb ||
  tr53.runBuck (Nat.shiftRight pb 4) fun rval =>
    valB (Nat.shiftLeft rval 15) fun R =>
      !Nat.blt (Nat.land (Nat.add qhi R) mask72) W ||
      checkValid9 (recoverB two43 mask43 (Nat.add L (Nat.shiftLeft R F)))

/-- `test53` Left leaf action (at most 2 buckets `b0, b1` since `W ≤ 2^38 < 2^45`). -/
def join53Leaf (presR53 : Nat) (tr53 : SplitTable) (F L : Nat) : Bool :=
  valB (Nat.land (Nat.shiftRight L F) mask72) fun qhi =>
  valB (Nat.land (Nat.sub two72 qhi) mask72) fun lo =>
  valB (Nat.shiftLeft 1 (Nat.sub 43 F)) fun W =>
  valB (Nat.shiftRight lo 45) fun b0 =>
  valB (Nat.shiftRight (Nat.land (Nat.add lo (Nat.sub W 1)) mask72) 45) fun b1 =>
    checkBuck53 presR53 tr53 F L qhi W b0 &&
    (Nat.beq b0 b1 || checkBuck53 presR53 tr53 F L qhi W b1)

/-- `test53` Left enumerator for `Full 43 guard9 i rem s f` (110-bit `L`). -/
def enumFull53 (leaf : Nat → Nat → Bool) : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, f, q => leaf f q
  | rem + 1, i, s, f, q =>
    everyRange (Nat.add s 1) (Nat.sub 43 f) fun s' =>
      valB (gmax9 i s' 0) fun gm =>
        !Nat.blt f gm ||
        (valB (vpow110 s') fun t =>
         valB (Nat.land (Nat.add q (Nat.shiftLeft t f)) mask110) fun op =>
           everyRange (Nat.add f 1) (minNat (Nat.add gm 1) (Nat.sub 43 s')) fun g =>
             valB (subMod two110 mask110 op (Nat.shiftLeft t g)) fun q' =>
               enumFull53 leaf rem (Nat.add i 1) s' g q')

/-- Flat-indexed `(s1, f1, s2, f2)` node of `test53` Left over `[0, 43*16*43*14) = [0, 414176)`
    (using `f1 < 16` and `f2 < 14` from `guard9` + `s + f < 43`). -/
def left53Idx (presR53 : Nat) (tr53 : SplitTable) (idx : Nat) : Bool :=
  valB (Nat.div idx 9632) fun s1 =>
  valB (Nat.mod idx 9632) fun r1 =>
  valB (Nat.div r1 602) fun f1 =>
  valB (Nat.mod r1 602) fun r2 =>
  valB (Nat.div r2 14) fun s2 =>
  valB (Nat.mod r2 14) fun f2 =>
  if Nat.beq s1 0 || Nat.beq f1 0 || Nat.blt (gmax9 0 s1 0) f1 ||
     Nat.ble s2 s1 || Nat.ble f2 f1 || Nat.blt (gmax9 1 s2 0) f2 ||
     Nat.ble 43 (Nat.add s2 f2) then true
  else
    valB (vpow110 s1) fun t1 =>
    valB (subMod two110 mask110 t1 (Nat.shiftLeft t1 f1)) fun q1 =>
    valB (vpow110 s2) fun t2 =>
    valB (subMod two110 mask110 (Nat.land (Nat.add q1 (Nat.shiftLeft t2 f1)) mask110)
      (Nat.shiftLeft t2 f2)) fun q2 =>
      enumFull53 (join53Leaf presR53 tr53) 3 2 s2 f2 q2

-- ===== Interval combinators =====

def pureInterval (f : Nat → Bool) (lo hi : Nat) : Bool :=
  every (fun j => valB (Nat.add lo j) f) (Nat.sub hi lo)

def PureDone (f : Nat → Bool) (lo hi : Nat) : Prop :=
  ∀ i, lo ≤ i → i < hi → f i = true

theorem pureOfInterval {f : Nat → Bool} {lo hi : Nat}
    (ok : pureInterval f lo hi = true) : PureDone f lo hi := by
  intro i hlo hhi
  unfold pureInterval at ok
  have h := every_at (f := fun j => valB (Nat.add lo j) f) ok (i := i - lo)
    (by change i - lo < hi - lo; omega)
  rw [valB_eq, show Nat.add lo (i - lo) = i by change lo + (i - lo) = i; omega] at h
  exact h

theorem PureDone.append {f : Nat → Bool} {lo mid hi : Nat}
    (h1 : PureDone f lo mid) (h2 : PureDone f mid hi) : PureDone f lo hi := by
  intro i hlo hhi
  by_cases hm : i < mid
  · exact h1 i hlo hm
  · exact h2 i (by omega) hhi

end NineCert
