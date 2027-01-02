import RiseSource.Lookup

/-!
# Zero-Mathlib Pure Kernel Evaluator for `NextRise.complete329` (`Five329.Kernel`)

Balanced 2-adic `2+3` Ping-Pong Bloom MITM with:
- `T = 3` (`G = 4`, exact `G = T + 1`) shift normalization (`N = 329 → N' = 331`, `K = 357 → K' = 354`, `K2' = 356`, `P = 686`)
- `s3 ≥ 12` unshifted (`s3' ≥ 9`) resonance cutoff via `Cap 2 333 345` (exact max `342`, zero exceptions)
- `s4 ≥ 20` unshifted (`s4' ≥ 17`) cutoff via pure arithmetic (`Cap 1` `four_blocks_rise_lt_337`)
- `w = 35` (`r = 321`), 4 guard bits (`w4 = 39`, `r4 = 317`, `span = 23`), 62-bit unboxed hashes
- `5 × 64 MB` `Bloom5` (`fill ~0.215`, `1.28` expected probes/step in Stage 2; shrinks `tr_values.bin`
  to `~32 MB`, strictly below Lean 4's default `128 MB` `LEAN_NAT_MAX_SIZE` — zero env vars needed)
- Independent `hR` (`4 MB` `presR`) and `buckR` (`2^23` buckets, `drop = 2`, 48-bit slot offsets),
  356-bit surviving residues (`8191 + max_slot_cnt * 356 ≤ 16384`)
- Single-`match` optimal radix-8 `32K`-leaf WHNF-cached `bit64M` (`page64M→8M→1M→128K→32K`, 5 levels,
  microbenchmarked at `47.6 µs/probe`, `1.87×` faster and `~6×` leaner than `Five202`'s 4-`match` radix-16)
  and 5-level radix-8 overlapping `slab256M` (`ov32M→4M→512K→64K→8K→1K`).
- Exact unrolled 6-entry whitelist `isExc329` for `NextRise.exceptions329` checked under `restore5 3`.

Imports `RiseSource.Lookup` / `Std` only — zero `Mathlib`.
-/

namespace Five329

open Collatz.FourRise

-- Fixed arithmetic constants for NextRise.complete329 (N = 329, B = 356, K = 357, T = 3, G = 4)
def twoN329 : Nat := Nat.shiftLeft 1 329
def twoNP   : Nat := Nat.shiftLeft 1 331
def maskNP  : Nat := Nat.sub twoNP 1
def two333  : Nat := Nat.shiftLeft 1 333
def mask333 : Nat := Nat.sub two333 1
def twoK2   : Nat := Nat.shiftLeft 1 356
def maskK2  : Nat := Nat.sub twoK2 1
def bit354  : Nat := Nat.shiftLeft 1 354
def bit355  : Nat := Nat.shiftLeft 1 355
def twoP    : Nat := Nat.shiftLeft 1 686
def maskP   : Nat := Nat.sub twoP 1
def twoW    : Nat := Nat.shiftLeft 1 35
def maskW   : Nat := Nat.sub twoW 1
def maskR   : Nat := Nat.sub (Nat.shiftLeft 1 321) 1
def twoW4   : Nat := Nat.shiftLeft 1 39
def maskW4  : Nat := Nat.sub twoW4 1
def m62     : Nat := Nat.sub (Nat.shiftLeft 1 62) 1
def bmask   : Nat := 536870911
def rmask   : Nat := 33554431
def buckM   : Nat := 8388607
def slotM   : Nat := 281474976710655

-- Radix-8 bitset masks (4 KB leaves up to 8 MB root pages for 64 MB Bloom4 filters)
def m16K    : Nat := Nat.sub (Nat.shiftLeft 1 16384) 1
def m32K    : Nat := Nat.sub (Nat.shiftLeft 1 32768) 1
def m128K   : Nat := Nat.sub (Nat.shiftLeft 1 131072) 1
def m1M     : Nat := Nat.sub (Nat.shiftLeft 1 1048576) 1
def m8M     : Nat := Nat.sub (Nat.shiftLeft 1 8388608) 1
def m64M    : Nat := Nat.sub (Nat.shiftLeft 1 67108864) 1

-- Overlapping radix-8 slab masks: W_k = 2^(13 + 3k) + 8192
def mOv8K   : Nat := Nat.sub (Nat.shiftLeft 1 73728) 1
def mOv64K  : Nat := Nat.sub (Nat.shiftLeft 1 532480) 1
def mOv512K : Nat := Nat.sub (Nat.shiftLeft 1 4202496) 1
def mOv4M   : Nat := Nat.sub (Nat.shiftLeft 1 33562624) 1
def mOv32M  : Nat := Nat.sub (Nat.shiftLeft 1 268443648) 1

def min329 (a b : Nat) : Nat := if Nat.ble a b then a else b
def max329 (a b : Nat) : Nat := if Nat.ble a b then b else a

-- ===== Single-match optimal radix-8 32K-leaf WHNF-cached bitset (`bit64M`) =====

def page64M (z j : Nat) : Nat :=
  Nat.land (Nat.shiftRight z (Nat.shiftLeft j 26)) m64M

def page8M (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (page64M z p) (Nat.shiftLeft (Nat.land j 7) 23)) m8M

def page1M (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (page8M z p) (Nat.shiftLeft (Nat.land j 7) 20)) m1M

def page128K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 3) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (page1M z p) (Nat.shiftLeft (Nat.land j 7) 17)) m128K

def page32K (z j : Nat) : Nat :=
  match Nat.add 1 (Nat.shiftRight j 2) with
  | 0 => 0
  | p + 1 => Nat.land (Nat.shiftRight (page128K z p) (Nat.shiftLeft (Nat.land j 3) 15)) m32K

/-- Single-bit test on large bitsets (`≤ 64 MB+`) with O(1) hot WHNF hit and optimal radix-8 32K-leaf tree. -/
def bit64M (z i : Nat) : Bool :=
  match Nat.add 1 i with
  | 0 => false
  | idx + 1 =>
    match Nat.add 1 (Nat.shiftRight idx 15) with
    | 0 => false
    | j + 1 =>
      Nat.beq (Nat.land (Nat.shiftRight (page32K z j) (Nat.land idx 32767)) 1) 1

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

/-- Overlapping 16384-bit slab cutter for multi-100 MB tables with O(1) hot WHNF hit and radix-8 tree. -/
def slab256M (z i : Nat) : Nat :=
  match Nat.add 1 i with
  | 0 => 0
  | idx + 1 =>
    match Nat.add 1 (Nat.shiftRight idx 13) with
    | 0 => 0
    | j + 1 =>
      Nat.shiftRight (ov1K z j) (Nat.land idx 8191)

-- Five unboxed 62-bit multiplicative hashes on 35-bit keys into [0, 2^29)
def h1 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 82951123) 12) bmask
def h2 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 101480753) 15) bmask
def h3 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 115852391) 18) bmask
def h4 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 91815599) 21) bmask
def h5 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 121942357) 24) bmask

-- Independent T_R prefilter hash into [0, 2^25) and bucket hash into [0, 2^23)
def hR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 110966063) 16) rmask
def buckR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 97591223) 19) buckM

structure Bloom5 where
  b1 : Nat
  b2 : Nat
  b3 : Nat
  b4 : Nat
  b5 : Nat

def Bloom5.active (bl : Bloom5) (k : Nat) : Bool :=
  bit64M bl.b1 (h1 k) &&
  bit64M bl.b2 (h2 k) &&
  bit64M bl.b3 (h3 k) &&
  bit64M bl.b4 (h4 k) &&
  bit64M bl.b5 (h5 k)

def active5Fast (b1 b2 b3 b4 b5 k : Nat) : Bool :=
  bit64M b1 (h1 k) &&
  bit64M b2 (h2 k) &&
  bit64M b3 (h3 k) &&
  bit64M b4 (h4 k) &&
  bit64M b5 (h5 k)

@[simp] theorem active5Fast_eq (bl : Bloom5) (k : Nat) :
    active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k = bl.active k := rfl

structure TableR where
  dat : Data
  presR : Nat

def TableR.slot (tr : TableR) (b : Nat) : Nat :=
  Nat.land (slab256M tr.dat.offsets (Nat.mul 48 (Nat.shiftRight b tr.dat.drop))) slotM

def TableR.activeBuck (tr : TableR) (b : Nat) : Bool :=
  bit64M tr.dat.present b

def TableR.runBuck (tr : TableR) (b : Nat) (f : Nat → Bool) : Bool :=
  valB (tr.slot b) fun slot =>
    scan 356 maskK2 f (Nat.land slot 1023)
      (slab256M tr.dat.values (Nat.shiftRight slot 10))

def TableR.contains (tr : TableR) (k rval : Nat) : Bool :=
  bit64M tr.presR (hR k) &&
    (tr.activeBuck (buckR k) && !(tr.runBuck (buckR k) fun a => !Nat.beq a rval))

def TableR.run (tr : TableR) (k : Nat) (f : Nat → Bool) : Bool :=
  !bit64M tr.presR (hR k) ||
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

/-- Fetch `u(i) = 2^i * 3^{-i} mod 2^686` from the packed inverse table. -/
def getU (inv i : Nat) : Nat :=
  Nat.land (Nat.shiftRight inv (Nat.mul 686 i)) maskP

/-- Verify `3^i * u(i) ≡ 2^i (mod 2^686)` for all `0 ≤ i < 354`. -/
def checkInv329 (inv : Nat) : Bool :=
  every (fun i =>
    Nat.beq (Nat.land (Nat.mul (Nat.pow 3 i) (getU inv i)) maskP) (Nat.shiftLeft 1 i)) 354

/-- Exact unrolled 6-entry whitelist for `NextRise.exceptions329` (zero Mathlib / `List`). -/
def isExc329 (z : Nat) : Bool :=
  Nat.beq z 0x1bfb94616a54ee28785d12769ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff ||
  Nat.beq z 0x12a7b840f18df41afae8b6f9bffffffffffffffffffffffffffffffffffffffffffffffffffffffffff ||
  Nat.beq z 0x16e574d5c541be82aa50142f3b9d89ffbb4fdd06e0edad401aae9ffffffffffffffffffffffffffffff ||
  Nat.beq z 0x18dfa0569767f023f936494cfffffffffffffffffffffffffffffffffffffffffffffffffffffffffff ||
  Nat.beq z 0x1f24aaf1afd0f820148a5b291454bc0867f41886d3098e8c4331e4ab9b29bffffffffffffffffffffff ||
  Nat.beq z 0xc6fd02b4bb3f811fc9b24a67ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff

-- Backward restore for 5 rises with T = 3
def back5 (z : Nat) : Nat :=
  Nat.sub (Nat.mul 2 (Nat.div (Nat.add z 1) 3)) 1

def validStart329 (z : Nat) : Bool :=
  Nat.beq (Nat.land z 1) 0 || Nat.ble twoN329 z || isExc329 z || replay 4 356 z

def restore5 : Nat → Nat → Bool
  | 0, z => validStart329 z
  | t + 1, z =>
    validStart329 z && (!Nat.beq (Nat.mod (Nat.add z 1) 3) 0 || restore5 t (back5 z))

-- ===== Cap 2 333 345 (proves s3 ≥ 12 unshifted => s3' ≥ 9 with zero exceptions) =====

def validCap2 (y : Nat) : Bool :=
  Nat.beq (Nat.land y 1) 0 || replay 1 345 y

def checkCap2LoopL (oneA : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    validCap2 (Nat.land (Nat.add oneA sh) mask333) &&
      checkCap2LoopL oneA cnt (Nat.land (Nat.shiftLeft sh 1) mask333)

def checkCap2_333 (inv : Nat) : Bool :=
  validCap2 mask333 &&
  every (fun j =>
    valB (Nat.add j 1) fun a1 =>
    valB (Nat.land (getU inv a1) mask333) fun u1 =>
    valB (Nat.land (Nat.add u1 mask333) mask333) fun oneA =>
    valB (Nat.sub two333 u1) fun negU =>
    validCap2 oneA &&
      checkCap2LoopL oneA (Nat.sub 332 a1) (Nat.land (Nat.shiftLeft negU 1) mask333)) 332

-- ===== Boundary Cases 0, 1a, 1b, 2 (T = 3, G = 4, N' = 331, N_I = 83) =====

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
      checkBoundLoop oneA (Nat.sub 330 s1) (Nat.land (Nat.shiftLeft negU 1) maskNP)) 83

def checkBoundary2Pair (inv : Nat) (idx : Nat) : Bool :=
  valB (Nat.div idx 330) fun i =>
  valB (Nat.mod idx 330) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.land (getU inv s1) maskNP) fun u1 =>
    valB (Nat.land (getU inv s2) maskNP) fun u2 =>
    valB (Nat.land (Nat.add u1 maskNP) maskNP) fun oneA =>
    valB (Nat.land (Nat.sub (Nat.add u2 twoNP) u1) maskNP) fun stepZ =>
    checkBoundLoop oneA (Nat.sub 330 s2) (Nat.land (Nat.shiftLeft stepZ 1) maskNP)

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
     valB (Nat.shiftRight neg_hi 321) fun k_lo =>
     valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR)
             (Nat.sub (Nat.shiftLeft 1 (Nat.sub 331 f2)) 1)) 321) fun span =>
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
  valB (Nat.div idx 329) fun i =>
  valB (Nat.mod idx 329) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 330 s2) fun max_f2 =>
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
  valB (Nat.shiftRight rval 321) fun k =>
  !bl.active k || tr.contains k rval

def checkRCaseBLoop (bl : Bloom5) (tr : TableR) (u3 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    valB (Nat.land (Nat.sub (Nat.add u3 twoK2) sh) maskK2) fun rv =>
    checkROne bl tr rv &&
    checkROne bl tr (Nat.land (Nat.add rv bit355) maskK2) &&
      checkRCaseBLoop bl tr u3 cnt (Nat.land (Nat.shiftLeft sh 1) maskK2)

def checkRCaseAB (inv : Nat) (bl : Bloom5) (tr : TableR) : Bool :=
  -- R-Case A: {0, 2^354, 2^355, 3*2^354}
  checkROne bl tr 0 &&
  checkROne bl tr bit354 &&
  checkROne bl tr bit355 &&
  checkROne bl tr (Nat.add bit354 bit355) &&
  -- R-Case B: 9 ≤ s3 < 354 (345 values)
  every (fun j =>
    valB (Nat.add j 9) fun s3 =>
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    checkROne bl tr u3 &&
    checkROne bl tr (Nat.land (Nat.add u3 bit355) maskK2) &&
      checkRCaseBLoop bl tr u3 (Nat.sub 355 s3) (Nat.land (Nat.shiftLeft u3 1) maskK2)) 345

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
    (valB (min329 23 rem) fun cnt =>
     valB (Nat.land (Nat.shiftRight u4 (Nat.sub 317 fTop)) m62) fun word =>
     sweepWordR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 cnt word fTop) &&
    (valB (Nat.sub fTop 23) fun fTop' =>
     valB (Nat.sub rem 23) fun rem' =>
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
       valB (min329 318 f_hi) fun f_mid =>
       valB (max329 f_lo f_mid) fun f_tail =>
       (if Nat.ble f_mid f_lo then true
        else
          valB (Nat.sub f_mid f_lo) fun nSw =>
          valB (Nat.shiftRight A 317) fun Ahi4 =>
          sweepChunksR b1 b2 b3 b4 b5 bl tr A u4 Ahi4
            (Nat.div (Nat.add nSw 22) 23) (Nat.sub f_mid 1) nSw) &&
       (if Nat.ble f_hi f_tail then true
        else tailLoopR bl tr A u4 (Nat.sub f_hi f_tail) f_tail)) &&
    (valB (Nat.add l3 1) fun l3' =>
     valB (Nat.land (Nat.shiftLeft shDiff 1) maskK2) fun shDiff' =>
     checkStage2L3 b1 b2 b3 b4 b5 bl tr u3 u4 f_hi cnt l3' shDiff')

def checkStage2Pair (inv : Nat) (bl : Bloom5) (tr : TableR) (idx : Nat) : Bool :=
  valB (Nat.div idx 354) fun s3 =>
  valB (Nat.mod idx 354) fun s4 =>
  if Nat.blt s3 9 || Nat.ble s4 s3 || Nat.blt s4 17 then true
  else
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    valB (Nat.land (getU inv s4) maskK2) fun u4 =>
    valB (Nat.land (Nat.sub (Nat.add u4 twoK2) u3) maskK2) fun diff =>
    checkStage2L3 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr u3 u4 (Nat.sub 356 s4)
      (Nat.sub 355 s3) 1 (Nat.land (Nat.shiftLeft diff 1) maskK2)

-- ===== Stage 3: Probe all L key intervals against T_R and verify restore5 3 =====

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
     valB (Nat.shiftRight neg_hi 321) fun k_lo =>
     valB (Nat.shiftLeft 1 (Nat.sub 331 f2)) fun boundQ =>
     valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR) (Nat.sub boundQ 1)) 321) fun span =>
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
  valB (Nat.div idx 329) fun i =>
  valB (Nat.mod idx 329) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 330 s2) fun max_f2 =>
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

end Five329
