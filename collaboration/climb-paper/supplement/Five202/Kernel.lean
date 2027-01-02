import RiseSource.Lookup

/-!
# Zero-Mathlib Pure Kernel Evaluator for `NextRise.complete202` (`Five202.Kernel`)

Balanced 2-adic `2+3` Ping-Pong Bloom MITM with:
- `T = 3` (`G = 4`) shift normalization (`N = 202 → N' = 204`, `K = 226 → K' = 223`, `K2' = 225`, `P = 428`)
- `s3 ≥ 12` unshifted (`s3' ≥ 9`) resonance cutoff via `Cap 2 206 214` (zero exceptions)
- `s4 ≥ 18` unshifted (`s4' ≥ 15`) cutoff via pure arithmetic (`Cap 1` `four_blocks_lt_208`)
- `w = 31` (`r = 194`), 4 guard bits (`w4 = 35`, `r4 = 190`, `span = 27`), 62-bit unboxed hashes
- `5 × 8 MB` `B_L` Bloom (`fill = 0.272`, `1.37` expected probes/step in Stage 2)
- Independent `hR` (`1 MB` `presR`) and `buckR` (`2^21` buckets, `drop = 2`), `1,003,279` surviving
  225-bit residues (`max_slot_cnt = 11`, `8191 + 11*225 = 10666 ≤ 16384`)
- Exact unrolled 4-entry whitelist `isExc202` for `NextRise.exceptions202` checked under `restore5 3`.

Imports `RiseSource.Lookup` / `Std` only — zero `Mathlib`.
-/

namespace Five202

open Collatz.FourRise

-- Fixed arithmetic constants for NextRise.complete202 (N = 202, B = 225, K = 226, T = 3, G = 4)
def twoN202 : Nat := Nat.shiftLeft 1 202
def twoNP   : Nat := Nat.shiftLeft 1 204
def maskNP  : Nat := Nat.sub twoNP 1
def two206  : Nat := Nat.shiftLeft 1 206
def mask206 : Nat := Nat.sub two206 1
def twoK2   : Nat := Nat.shiftLeft 1 225
def maskK2  : Nat := Nat.sub twoK2 1
def bit223  : Nat := Nat.shiftLeft 1 223
def bit224  : Nat := Nat.shiftLeft 1 224
def twoP    : Nat := Nat.shiftLeft 1 428
def maskP   : Nat := Nat.sub twoP 1
def twoW    : Nat := Nat.shiftLeft 1 31
def maskW   : Nat := Nat.sub twoW 1
def maskR   : Nat := Nat.sub (Nat.shiftLeft 1 194) 1
def twoW4   : Nat := Nat.shiftLeft 1 35
def maskW4  : Nat := Nat.sub twoW4 1
def m62     : Nat := Nat.sub (Nat.shiftLeft 1 62) 1
def m4M     : Nat := Nat.sub (Nat.shiftLeft 1 4194304) 1
def m256K   : Nat := Nat.sub (Nat.shiftLeft 1 262144) 1
def m16K    : Nat := Nat.sub (Nat.shiftLeft 1 16384) 1
def m1K     : Nat := Nat.sub (Nat.shiftLeft 1 1024) 1
def mOv2M   : Nat := Nat.sub (Nat.shiftLeft 1 16785408) 1
def mOv128K : Nat := Nat.sub (Nat.shiftLeft 1 1056768) 1
def mOv8K   : Nat := Nat.sub (Nat.shiftLeft 1 73728) 1
def bmask   : Nat := 67108863
def rmask   : Nat := 8388607
def buckM   : Nat := 2097151

def min202 (a b : Nat) : Nat := if Nat.ble a b then a else b
def max202 (a b : Nat) : Nat := if Nat.ble a b then b else a

-- ===== 4-level radix-16 WHNF-cached bitset & overlapping 16384-bit slab =====
-- Eliminates quadratic O(M^2 / S) kernel WHNF cache blowup on 8 MB / 27 MB Nat literals:
-- every shift stays O(M) total (~256 MB per 8 MB filter, ~0.85 GiB for 27 MB tr_values).

def page4M (z p1 : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft p1 22)) m4M

def page256K (z p1 p2 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (page4M z p1) (Nat.shiftLeft p2 18)) m256K

def page16K (z p1 p2 p3 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (page256K z p1 p2) (Nat.shiftLeft p3 14)) m16K

def page1K (z p1 p2 p3 p4 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (page16K z p1 p2 p3) (Nat.shiftLeft p4 10)) m1K

/-- Single-bit test on up to 8 MB (`2^26` bits) using 4-level radix-16 cached 128-byte leaves. -/
def bit8M (z i : Nat) : Bool :=
  valB i fun idx =>
  match Nat.add 1 (Nat.shiftRight idx 22) with
  | 0 => false
  | p1 + 1 =>
    match Nat.add 1 (Nat.land (Nat.shiftRight idx 18) 15) with
    | 0 => false
    | p2 + 1 =>
      match Nat.add 1 (Nat.land (Nat.shiftRight idx 14) 15) with
      | 0 => false
      | p3 + 1 =>
        match Nat.add 1 (Nat.land (Nat.shiftRight idx 10) 15) with
        | 0 => false
        | p4 + 1 =>
          Nat.beq (Nat.land (Nat.shiftRight (page1K z p1 p2 p3 p4) (Nat.land idx 1023)) 1) 1

def ov2M (z p1 : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft p1 24)) mOv2M

def ov128K (z p1 p2 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (ov2M z p1) (Nat.shiftLeft p2 20)) mOv128K

def ov8K (z p1 p2 p3 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (ov128K z p1 p2) (Nat.shiftLeft p3 16)) mOv8K

def ov1K (z p1 p2 p3 p4 : Nat) : Nat :=
  Nat.land (Nat.shiftRight (ov8K z p1 p2 p3) (Nat.shiftLeft p4 13)) m16K

def valN (x : Nat) (go : Nat → Nat) : Nat :=
  match Nat.add 1 x with
  | 0 => 0
  | i + 1 => go i

/-- Overlapping 16384-bit slab cutter for up to 32 MB (`2^28` bits) with O(M) WHNF cache. -/
def slab32M (z i : Nat) : Nat :=
  valN i fun idx =>
  valN (Nat.shiftRight idx 13) fun j =>
  match Nat.add 1 (Nat.shiftRight j 11) with
  | 0 => 0
  | p1 + 1 =>
    match Nat.add 1 (Nat.land (Nat.shiftRight j 7) 15) with
    | 0 => 0
    | p2 + 1 =>
      match Nat.add 1 (Nat.land (Nat.shiftRight j 3) 15) with
      | 0 => 0
      | p3 + 1 =>
        match Nat.add 1 (Nat.land j 7) with
        | 0 => 0
        | p4 + 1 =>
          Nat.shiftRight (ov1K z p1 p2 p3 p4) (Nat.land idx 8191)

-- Five unboxed 62-bit multiplicative hashes on 31-bit keys into [0, 2^26)
def h1 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1327217885) 6) bmask
def h2 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1123411259) 7) bmask
def h3 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1633244959) 8) bmask
def h4 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1668265263) 5) bmask
def h5 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1374761393) 9) bmask

-- Independent T_R prefilter hash into [0, 2^23) and bucket hash into [0, 2^21)
def hR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1123411259) 10) rmask
def buckR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 1327217885) 12) buckM

structure Bloom5 where
  b1 : Nat
  b2 : Nat
  b3 : Nat
  b4 : Nat
  b5 : Nat

def Bloom5.active (bl : Bloom5) (k : Nat) : Bool :=
  bit8M bl.b1 (h1 k) &&
  bit8M bl.b2 (h2 k) &&
  bit8M bl.b3 (h3 k) &&
  bit8M bl.b4 (h4 k) &&
  bit8M bl.b5 (h5 k)

def active5Fast (b1 b2 b3 b4 b5 k : Nat) : Bool :=
  bit8M b1 (h1 k) &&
  bit8M b2 (h2 k) &&
  bit8M b3 (h3 k) &&
  bit8M b4 (h4 k) &&
  bit8M b5 (h5 k)

@[simp] theorem active5Fast_eq (bl : Bloom5) (k : Nat) :
    active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k = bl.active k := rfl

structure TableR where
  dat : Data
  presR : Nat

def TableR.slot (tr : TableR) (b : Nat) : Nat :=
  Nat.land (slab32M tr.dat.offsets (Nat.mul 40 (Nat.shiftRight b tr.dat.drop))) 1099511627775

def TableR.activeBuck (tr : TableR) (b : Nat) : Bool :=
  bit8M tr.dat.present b

def TableR.runBuck (tr : TableR) (b : Nat) (f : Nat → Bool) : Bool :=
  valB (tr.slot b) fun slot =>
    scan 225 maskK2 f (Nat.land slot 1023)
      (slab32M tr.dat.values (Nat.shiftRight slot 10))

def TableR.contains (tr : TableR) (k rval : Nat) : Bool :=
  bit8M tr.presR (hR k) &&
    (tr.activeBuck (buckR k) && !(tr.runBuck (buckR k) fun a => !Nat.beq a rval))

def TableR.run (tr : TableR) (k : Nat) (f : Nat → Bool) : Bool :=
  !bit8M tr.presR (hR k) ||
    (!tr.activeBuck (buckR k) || tr.runBuck (buckR k) f)

theorem TableR.run_sound {tr : TableR} {k rval : Nat} {f : Nat → Bool}
    (ha : tr.contains k rval = true)
    (hb : tr.run k f = true) : f rval = true := by
  simp only [TableR.contains, Bool.and_eq_true, Bool.not_eq_true'] at ha
  unfold TableR.run at hb
  rw [ha.1, Bool.not_true, Bool.false_or, ha.2.1, Bool.not_true, Bool.false_or] at hb
  have hneg := ha.2.2
  unfold TableR.runBuck at hneg hb
  simp only [valB_eq] at hneg hb
  exact scan_sound hneg hb

/-- Fetch `u(i) = 2^i * 3^{-i} mod 2^428` from the packed inverse table. -/
def getU (inv i : Nat) : Nat :=
  Nat.land (Nat.shiftRight inv (Nat.mul 428 i)) maskP

/-- Verify `3^i * u(i) ≡ 2^i (mod 2^428)` for all `0 ≤ i < 223`. -/
def checkInv202 (inv : Nat) : Bool :=
  every (fun i =>
    Nat.beq (Nat.land (Nat.mul (Nat.pow 3 i) (getU inv i)) maskP) (Nat.shiftLeft 1 i)) 223

/-- Exact unrolled 4-entry whitelist for `NextRise.exceptions202` (zero Mathlib / `List`). -/
def isExc202 (z : Nat) : Bool :=
  Nat.beq z 0x3e62e2e6e203f7dc871e3b57a87538958b5b3762e7fffffffff ||
  Nat.beq z 0x2d6687d3e6014ba5b6ebe27b6d6a1a529d3afddd0ffffffffff ||
  Nat.beq z 0xa777432f04f9e0b695006471d7d829ffffffffffffffffffff ||
  Nat.beq z 0x14eee865e09f3c16d2a00c8e3afb053ffffffffffffffffffff

-- Backward restore for 5 rises with T = 3
def back5 (z : Nat) : Nat :=
  Nat.sub (Nat.mul 2 (Nat.div (Nat.add z 1) 3)) 1

def validStart202 (z : Nat) : Bool :=
  Nat.beq (Nat.land z 1) 0 || Nat.ble twoN202 z || isExc202 z || replay 4 225 z

def restore5 : Nat → Nat → Bool
  | 0, z => validStart202 z
  | t + 1, z =>
    validStart202 z && (!Nat.beq (Nat.mod (Nat.add z 1) 3) 0 || restore5 t (back5 z))

-- ===== Cap 2 206 214 (proves s3 ≥ 12 unshifted => s3' ≥ 9 with zero exceptions) =====

def validCap2 (y : Nat) : Bool :=
  Nat.beq (Nat.land y 1) 0 || replay 1 214 y

def checkCap2LoopL (oneA : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    validCap2 (Nat.land (Nat.add oneA sh) mask206) &&
      checkCap2LoopL oneA cnt (Nat.land (Nat.shiftLeft sh 1) mask206)

def checkCap2_206 (inv : Nat) : Bool :=
  validCap2 mask206 &&
  every (fun j =>
    valB (Nat.add j 1) fun a1 =>
    valB (Nat.land (getU inv a1) mask206) fun u1 =>
    valB (Nat.land (Nat.add u1 mask206) mask206) fun oneA =>
    valB (Nat.sub two206 u1) fun negU =>
    validCap2 oneA &&
      checkCap2LoopL oneA (Nat.sub 205 a1) (Nat.land (Nat.shiftLeft negU 1) mask206)) 205

-- ===== Boundary Cases 0, 1a, 1b, 2 (T = 3, G = 4, N' = 204, N_I = 51) =====

def checkBoundLoop (oneA : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    restore5 3 (Nat.land (Nat.add oneA sh) maskNP) &&
      checkBoundLoop oneA cnt (Nat.land (Nat.shiftLeft sh 1) maskNP)

def checkBoundary01 (inv : Nat) : Bool :=
  restore5 3 maskNP &&
  every (fun i =>
    valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
    valB (Nat.land (getU inv s1) maskNP) fun u1 =>
    valB (Nat.land (Nat.add u1 maskNP) maskNP) fun oneA =>
    valB (Nat.sub twoNP u1) fun negU =>
    restore5 3 oneA &&
      checkBoundLoop oneA (Nat.sub 203 s1) (Nat.land (Nat.shiftLeft negU 1) maskNP)) 51

def checkBoundary2Pair (inv : Nat) (idx : Nat) : Bool :=
  valB (Nat.div idx 203) fun i =>
  valB (Nat.mod idx 203) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.land (getU inv s1) maskNP) fun u1 =>
    valB (Nat.land (getU inv s2) maskNP) fun u2 =>
    valB (Nat.land (Nat.add u1 maskNP) maskNP) fun oneA =>
    valB (Nat.land (Nat.sub (Nat.add u2 twoNP) u1) maskNP) fun stepZ =>
    checkBoundLoop oneA (Nat.sub 203 s2) (Nat.land (Nat.shiftLeft stepZ 1) maskNP)

-- ===== Stage 1: Verify B_L covers all L key intervals =====

def checkBloomSpan (b1 b2 b3 b4 b5 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, k =>
    active5Fast b1 b2 b3 b4 b5 k &&
      checkBloomSpan b1 b2 b3 b4 b5 cnt (Nat.land (Nat.add k 1) maskW)

def checkStage1F2 (b1 b2 b3 b4 b5 u2R : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f2, bcur =>
    (valB (Nat.land (Nat.sub (Nat.add u2R twoK2) (Nat.land bcur maskK2)) maskK2) fun neg_hi =>
     valB (Nat.shiftRight neg_hi 194) fun k_lo =>
     valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR)
             (Nat.sub (Nat.shiftLeft 1 (Nat.sub 204 f2)) 1)) 194) fun span =>
     checkBloomSpan b1 b2 b3 b4 b5 (Nat.add span 1) k_lo) &&
    (valB (Nat.add f2 1) fun f2' =>
     valB (Nat.shiftRight bcur 1) fun bcur' =>
     checkStage1F2 b1 b2 b3 b4 b5 u2R cnt f2' bcur')

def checkStage1F1 (b1 b2 b3 b4 b5 u2R oneA max_f2 : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f1, shStep =>
    (valB (Nat.land (Nat.add oneA shStep) maskP) fun base =>
     valB (Nat.add f1 1) fun f1p =>
     valB (Nat.shiftRight base f1p) fun bcur0 =>
     checkStage1F2 b1 b2 b3 b4 b5 u2R (Nat.sub max_f2 f1) f1p bcur0) &&
    (valB (Nat.add f1 1) fun f1' =>
     valB (Nat.land (Nat.shiftLeft shStep 1) maskP) fun shStep' =>
     checkStage1F1 b1 b2 b3 b4 b5 u2R oneA max_f2 cnt f1' shStep')

def checkStage1Pair (inv : Nat) (bl : Bloom5) (idx : Nat) : Bool :=
  valB (Nat.div idx 202) fun i =>
  valB (Nat.mod idx 202) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 203 s2) fun max_f2 =>
    if Nat.ble max_f2 1 then true
    else
      valB (getU inv s1) fun u1 =>
      valB (getU inv s2) fun u2 =>
      valB (Nat.land u2 maskK2) fun u2R =>
      valB (Nat.land (Nat.add u1 maskP) maskP) fun oneA =>
      valB (Nat.land (Nat.sub (Nat.add u2 twoP) u1) maskP) fun stepZ =>
      checkStage1F1 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 u2R oneA max_f2
        (Nat.sub max_f2 1) 1 (Nat.land (Nat.shiftLeft stepZ 1) maskP)

-- ===== Stage 2: Verify every B_L-surviving R residue is in T_R =====

def checkROne (bl : Bloom5) (tr : TableR) (rval : Nat) : Bool :=
  valB (Nat.shiftRight rval 194) fun k =>
  !bl.active k || tr.contains k rval

def checkRCaseBLoop (bl : Bloom5) (tr : TableR) (u3 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    valB (Nat.land (Nat.sub (Nat.add u3 twoK2) sh) maskK2) fun rv =>
    checkROne bl tr rv &&
    checkROne bl tr (Nat.land (Nat.add rv bit224) maskK2) &&
      checkRCaseBLoop bl tr u3 cnt (Nat.land (Nat.shiftLeft sh 1) maskK2)

def checkRCaseAB (inv : Nat) (bl : Bloom5) (tr : TableR) : Bool :=
  -- R-Case A: {0, 2^223, 2^224, 3*2^223}
  checkROne bl tr 0 &&
  checkROne bl tr bit223 &&
  checkROne bl tr bit224 &&
  checkROne bl tr (Nat.add bit223 bit224) &&
  -- R-Case B: 9 ≤ s3 < 223 (214 values)
  every (fun j =>
    valB (Nat.add j 9) fun s3 =>
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    checkROne bl tr u3 &&
    checkROne bl tr (Nat.land (Nat.add u3 bit224) maskK2) &&
      checkRCaseBLoop bl tr u3 (Nat.sub 224 s3) (Nat.land (Nat.shiftLeft u3 1) maskK2)) 214

def slowHitR (bl : Bloom5) (tr : TableR) (A u4 f : Nat) : Bool :=
  valB (Nat.land (Nat.sub (Nat.add A twoK2) (Nat.land (Nat.shiftLeft u4 f) maskK2)) maskK2) fun rval =>
  checkROne bl tr rval

def sweepWordR (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (A u4 Ahi4 : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n + 1, word, f =>
    (valB (Nat.land (Nat.sub (Nat.add Ahi4 twoW4) (Nat.land word maskW4)) maskW4) fun d =>
     valB (Nat.shiftRight d 4) fun k =>
     !(active5Fast b1 b2 b3 b4 b5 k ||
       (Nat.beq (Nat.land d 15) 0 &&
        active5Fast b1 b2 b3 b4 b5 (Nat.land (Nat.add k maskW) maskW))) ||
       slowHitR bl tr A u4 f) &&
      sweepWordR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 n (Nat.shiftRight word 1) (Nat.sub f 1)

def sweepChunksR (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (A u4 Ahi4 : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | k + 1, fTop, rem =>
    (valB (min202 27 rem) fun cnt =>
     valB (Nat.land (Nat.shiftRight u4 (Nat.sub 190 fTop)) m62) fun word =>
     sweepWordR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 cnt word fTop) &&
    (valB (Nat.sub fTop 27) fun fTop' =>
     valB (Nat.sub rem 27) fun rem' =>
     sweepChunksR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 k fTop' rem')

def tailLoopR (bl : Bloom5) (tr : TableR) (A u4 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, f =>
    slowHitR bl tr A u4 f &&
      tailLoopR bl tr A u4 cnt (Nat.add f 1)

def checkStage2L3 (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (u3 u4 f_hi : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, l3, shDiff =>
    (valB (Nat.land (Nat.add u3 shDiff) maskK2) fun A =>
     checkROne bl tr A &&
     valB (Nat.add l3 1) fun f_lo =>
     if Nat.ble f_hi f_lo then true
     else
       valB (min202 191 f_hi) fun f_mid =>
       valB (max202 f_lo f_mid) fun f_tail =>
       (if Nat.ble f_mid f_lo then true
        else
          valB (Nat.sub f_mid f_lo) fun nSw =>
          valB (Nat.shiftRight A 190) fun Ahi4 =>
          sweepChunksR b1 b2 b3 b4 b5 bl tr A u4 Ahi4
            (Nat.div (Nat.add nSw 26) 27) (Nat.sub f_mid 1) nSw) &&
       (if Nat.ble f_hi f_tail then true
        else tailLoopR bl tr A u4 (Nat.sub f_hi f_tail) f_tail)) &&
    (valB (Nat.add l3 1) fun l3' =>
     valB (Nat.land (Nat.shiftLeft shDiff 1) maskK2) fun shDiff' =>
     checkStage2L3 b1 b2 b3 b4 b5 bl tr u3 u4 f_hi cnt l3' shDiff')

def checkStage2Pair (inv : Nat) (bl : Bloom5) (tr : TableR) (idx : Nat) : Bool :=
  valB (Nat.div idx 223) fun s3 =>
  valB (Nat.mod idx 223) fun s4 =>
  if Nat.blt s3 9 || Nat.ble s4 s3 || Nat.blt s4 15 then true
  else
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    valB (Nat.land (getU inv s4) maskK2) fun u4 =>
    valB (Nat.land (Nat.sub (Nat.add u4 twoK2) u3) maskK2) fun diff =>
    checkStage2L3 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr u3 u4 (Nat.sub 225 s4)
      (Nat.sub 224 s3) 1 (Nat.land (Nat.shiftLeft diff 1) maskK2)

-- ===== Stage 3: Probe all L key intervals against T_R and verify restore5 =====

def checkStage3Span (tr : TableR) (base f2 boundQ neg_hi : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, k =>
    tr.run k (fun rval =>
      valB (Nat.land (Nat.sub (Nat.add rval twoK2) neg_hi) maskK2) fun q =>
      Nat.ble boundQ q ||
        restore5 3 (Nat.add (Nat.shiftLeft q f2) (Nat.land base (Nat.sub (Nat.shiftLeft 1 f2) 1)))) &&
      checkStage3Span tr base f2 boundQ neg_hi cnt (Nat.land (Nat.add k 1) maskW)

def checkStage3F2 (tr : TableR) (u2R base : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f2, bcur =>
    (valB (Nat.land (Nat.sub (Nat.add u2R twoK2) (Nat.land bcur maskK2)) maskK2) fun neg_hi =>
     valB (Nat.shiftRight neg_hi 194) fun k_lo =>
     valB (Nat.shiftLeft 1 (Nat.sub 204 f2)) fun boundQ =>
     valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR) (Nat.sub boundQ 1)) 194) fun span =>
     checkStage3Span tr base f2 boundQ neg_hi (Nat.add span 1) k_lo) &&
    (valB (Nat.add f2 1) fun f2' =>
     valB (Nat.shiftRight bcur 1) fun bcur' =>
     checkStage3F2 tr u2R base cnt f2' bcur')

def checkStage3F1 (tr : TableR) (u2R oneA max_f2 : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f1, shStep =>
    (valB (Nat.land (Nat.add oneA shStep) maskP) fun base =>
     valB (Nat.add f1 1) fun f1p =>
     valB (Nat.shiftRight base f1p) fun bcur0 =>
     checkStage3F2 tr u2R base (Nat.sub max_f2 f1) f1p bcur0) &&
    (valB (Nat.add f1 1) fun f1' =>
     valB (Nat.land (Nat.shiftLeft shStep 1) maskP) fun shStep' =>
     checkStage3F1 tr u2R oneA max_f2 cnt f1' shStep')

def checkStage3Pair (inv : Nat) (tr : TableR) (idx : Nat) : Bool :=
  valB (Nat.div idx 202) fun i =>
  valB (Nat.mod idx 202) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 203 s2) fun max_f2 =>
    if Nat.ble max_f2 1 then true
    else
      valB (getU inv s1) fun u1 =>
      valB (getU inv s2) fun u2 =>
      valB (Nat.land u2 maskK2) fun u2R =>
      valB (Nat.land (Nat.add u1 maskP) maskP) fun oneA =>
      valB (Nat.land (Nat.sub (Nat.add u2 twoP) u1) maskP) fun stepZ =>
      checkStage3F1 tr u2R oneA max_f2 (Nat.sub max_f2 1) 1
        (Nat.land (Nat.shiftLeft stepZ 1) maskP)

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

end Five202
