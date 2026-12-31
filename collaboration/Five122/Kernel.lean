import RiseSource.Lookup

/-!
# Zero-Mathlib Pure Kernel Evaluator for `Cap 5 122 145`

Balanced 2-adic `2+3` meet-in-the-middle with `T = 3` (`G = 4`) shift normalization,
`s3 ≥ 8` resonance cutoff (discharged by `Cap 2 125 130`), and a Ping-Pong Bloom
filter certificate (`5 × 1 MB` `B_L` + compact `T_R` of `107,818` surviving 145-bit
residues). Imports `RiseSource.Lookup` / `Std` only — zero `Mathlib`.
-/

namespace Five122

open Collatz.FourRise

-- Fixed arithmetic constants for Cap 5 122 145 (T = 3, G = 4)
def twoN5   : Nat := Nat.shiftLeft 1 122
def twoNP5  : Nat := Nat.shiftLeft 1 124
def maskNP5 : Nat := Nat.sub twoNP5 1
def two125  : Nat := Nat.shiftLeft 1 125
def mask125 : Nat := Nat.sub two125 1
def twoK2   : Nat := Nat.shiftLeft 1 145
def maskK2  : Nat := Nat.sub twoK2 1
def bit143  : Nat := Nat.shiftLeft 1 143
def bit144  : Nat := Nat.shiftLeft 1 144
def twoP5   : Nat := Nat.shiftLeft 1 268
def maskP5  : Nat := Nat.sub twoP5 1
def twoW5   : Nat := Nat.shiftLeft 1 29
def maskW5  : Nat := Nat.sub twoW5 1
def maskR5  : Nat := Nat.sub (Nat.shiftLeft 1 116) 1
def twoW4   : Nat := Nat.shiftLeft 1 33
def maskW4  : Nat := Nat.sub twoW4 1
def m62     : Nat := Nat.sub (Nat.shiftLeft 1 62) 1
def m8192   : Nat := Nat.sub (Nat.shiftLeft 1 8192) 1
def bmask   : Nat := 8388607
def rmask   : Nat := 1048575
def buckM   : Nat := 262143

def min5 (a b : Nat) : Nat := if Nat.ble a b then a else b
def max5 (a b : Nat) : Nat := if Nat.ble a b then b else a

/-- Single-bit test on a large bitset using 8192-bit cached slabs. -/
def bit1M (z i : Nat) : Bool :=
  valB i fun idx =>
  match Nat.add 1 (Nat.shiftRight idx 13) with
  | 0 => false
  | j + 1 =>
    Nat.beq (Nat.land (Nat.shiftRight
      (Nat.land (Nat.shiftRight z (Nat.shiftLeft j 13)) m8192) (Nat.land idx 8191)) 1) 1

-- Five unboxed 62-bit multiplicative hashes on 29-bit keys into [0, 2^23)
def h1 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 2654435761) 9) bmask
def h2 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 2246822519) 10) bmask
def h3 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 3266489917) 11) bmask
def h4 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 668265263) 8) bmask
def h5 (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 374761393) 7) bmask

-- T_R prefilter hash into [0, 2^20) and bucket hash into [0, 2^18)
def hR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 2654435761) 12) rmask
def buckR (k : Nat) : Nat := Nat.land (Nat.shiftRight (Nat.mul k 2654435761) 14) buckM

structure Bloom5 where
  b1 : Nat
  b2 : Nat
  b3 : Nat
  b4 : Nat
  b5 : Nat

def Bloom5.active (bl : Bloom5) (k : Nat) : Bool :=
  bit1M bl.b1 (h1 k) &&
  bit1M bl.b2 (h2 k) &&
  bit1M bl.b3 (h3 k) &&
  bit1M bl.b4 (h4 k) &&
  bit1M bl.b5 (h5 k)

def active5Fast (b1 b2 b3 b4 b5 k : Nat) : Bool :=
  bit1M b1 (h1 k) &&
  bit1M b2 (h2 k) &&
  bit1M b3 (h3 k) &&
  bit1M b4 (h4 k) &&
  bit1M b5 (h5 k)

@[simp] theorem active5Fast_eq (bl : Bloom5) (k : Nat) :
    active5Fast bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 k = bl.active k := rfl

structure TableR where
  dat : Data
  presR : Nat

def TableR.contains (tr : TableR) (k rval : Nat) : Bool :=
  bit1M tr.presR (hR k) &&
    tr.dat.contains 145 (buckR k) rval

def TableR.run (tr : TableR) (k : Nat) (f : Nat → Bool) : Bool :=
  !bit1M tr.presR (hR k) ||
    (!tr.dat.active (buckR k) || tr.dat.run 145 (buckR k) f)

theorem TableR.run_sound {tr : TableR} {k rval : Nat} {f : Nat → Bool}
    (ha : tr.contains k rval = true)
    (hb : tr.run k f = true) : f rval = true := by
  have ha' := (Bool.and_eq_true _ _).mp ha
  unfold TableR.run at hb
  rw [ha'.1, Bool.not_true, Bool.false_or] at hb
  have hact : tr.dat.active (buckR k) = true :=
    ((Bool.and_eq_true _ _).mp ha'.2).1
  rw [hact, Bool.not_true, Bool.false_or] at hb
  exact Data.run_sound ha'.2 hb

/-- Fetch `u(i) = 2^i * 3^{-i} mod 2^268` from the packed inverse table. -/
def getU (inv i : Nat) : Nat :=
  Nat.land (Nat.shiftRight inv (Nat.mul 268 i)) maskP5

/-- Verify `3^i * u(i) ≡ 2^i (mod 2^268)` for all `0 ≤ i < 143`. -/
def checkInv5 (inv : Nat) : Bool :=
  every (fun i =>
    Nat.beq (Nat.land (Nat.mul (Nat.pow 3 i) (getU inv i)) maskP5) (Nat.shiftLeft 1 i)) 143

-- Backward restore for 5 rises with T = 3
def back5 (z : Nat) : Nat :=
  Nat.sub (Nat.mul 2 (Nat.div (Nat.add z 1) 3)) 1

def validStart5 (z : Nat) : Bool :=
  Nat.beq (Nat.land z 1) 0 || Nat.ble twoN5 z || replay 4 145 z

def restore5 : Nat → Nat → Bool
  | 0, z => validStart5 z
  | t + 1, z =>
    validStart5 z && (!Nat.beq (Nat.mod (Nat.add z 1) 3) 0 || restore5 t (back5 z))

-- ===== Cap 2 125 130 (proves s3 ≥ 8 with zero exceptions) =====

def validCap2 (y : Nat) : Bool :=
  Nat.beq (Nat.land y 1) 0 || replay 1 130 y

def checkCap2LoopL (oneA negU : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    validCap2 (Nat.land (Nat.add oneA sh) mask125) &&
      checkCap2LoopL oneA negU cnt (Nat.land (Nat.shiftLeft sh 1) mask125)

def checkCap2_125 (inv : Nat) : Bool :=
  validCap2 mask125 &&
  every (fun j =>
    valB (Nat.add j 1) fun a1 =>
    valB (Nat.land (getU inv a1) mask125) fun u1 =>
    valB (Nat.land (Nat.add u1 mask125) mask125) fun oneA =>
    valB (Nat.sub two125 u1) fun negU =>
    validCap2 oneA &&
      checkCap2LoopL oneA negU (Nat.sub 124 a1) (Nat.land (Nat.shiftLeft negU 1) mask125)) 124

-- ===== Boundary Cases 0, 1a, 1b, 2 =====

def checkBound1bLoop (oneA : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    restore5 3 (Nat.land (Nat.add oneA sh) maskNP5) &&
      checkBound1bLoop oneA cnt (Nat.land (Nat.shiftLeft sh 1) maskNP5)

def checkBoundary01 (inv : Nat) : Bool :=
  restore5 3 maskNP5 &&
  every (fun i =>
    valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
    valB (Nat.land (getU inv s1) maskNP5) fun u1 =>
    valB (Nat.land (Nat.add u1 maskNP5) maskNP5) fun oneA =>
    valB (Nat.sub twoNP5 u1) fun negU =>
    restore5 3 oneA &&
      checkBound1bLoop oneA (Nat.sub 123 s1) (Nat.land (Nat.shiftLeft negU 1) maskNP5)) 31

def checkBound2Loop (oneA : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    restore5 3 (Nat.land (Nat.add oneA sh) maskNP5) &&
      checkBound2Loop oneA cnt (Nat.land (Nat.shiftLeft sh 1) maskNP5)

def checkBoundary2Pair (inv : Nat) (idx : Nat) : Bool :=
  valB (Nat.div idx 123) fun i =>
  valB (Nat.mod idx 123) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.land (getU inv s1) maskNP5) fun u1 =>
    valB (Nat.land (getU inv s2) maskNP5) fun u2 =>
    valB (Nat.land (Nat.add u1 maskNP5) maskNP5) fun oneA =>
    valB (Nat.land (Nat.sub (Nat.add u2 twoNP5) u1) maskNP5) fun stepZ =>
    checkBound2Loop oneA (Nat.sub 123 s2) (Nat.land (Nat.shiftLeft stepZ 1) maskNP5)

-- ===== Stage 1: Verify B_L covers all L key intervals =====

def checkBloomSpan (b1 b2 b3 b4 b5 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, k =>
    active5Fast b1 b2 b3 b4 b5 k &&
      checkBloomSpan b1 b2 b3 b4 b5 cnt (Nat.land (Nat.add k 1) maskW5)

def checkStage1F2 (b1 b2 b3 b4 b5 u2R : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f2, bcur =>
    valB (Nat.land (Nat.sub (Nat.add u2R twoK2) (Nat.land bcur maskK2)) maskK2) fun neg_hi =>
    valB (Nat.shiftRight neg_hi 116) fun k_lo =>
    valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR5)
            (Nat.sub (Nat.shiftLeft 1 (Nat.sub 124 f2)) 1)) 116) fun span =>
    checkBloomSpan b1 b2 b3 b4 b5 (Nat.add span 1) k_lo &&
      checkStage1F2 b1 b2 b3 b4 b5 u2R cnt (Nat.add f2 1) (Nat.shiftRight bcur 1)

def checkStage1F1 (b1 b2 b3 b4 b5 u2R oneA max_f2 : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f1, shStep =>
    valB (Nat.land (Nat.add oneA shStep) maskP5) fun base =>
    checkStage1F2 b1 b2 b3 b4 b5 u2R (Nat.sub max_f2 f1) (Nat.add f1 1)
      (Nat.shiftRight base (Nat.add f1 1)) &&
      checkStage1F1 b1 b2 b3 b4 b5 u2R oneA max_f2 cnt (Nat.add f1 1)
        (Nat.land (Nat.shiftLeft shStep 1) maskP5)

def checkStage1Pair (inv : Nat) (bl : Bloom5) (idx : Nat) : Bool :=
  valB (Nat.div idx 122) fun i =>
  valB (Nat.mod idx 122) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 123 s2) fun max_f2 =>
    if Nat.ble max_f2 1 then true
    else
      valB (getU inv s1) fun u1 =>
      valB (getU inv s2) fun u2 =>
      valB (Nat.land u2 maskK2) fun u2R =>
      valB (Nat.land (Nat.add u1 maskP5) maskP5) fun oneA =>
      valB (Nat.land (Nat.sub (Nat.add u2 twoP5) u1) maskP5) fun stepZ =>
      checkStage1F1 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 u2R oneA max_f2
        (Nat.sub max_f2 1) 1 (Nat.land (Nat.shiftLeft stepZ 1) maskP5)

-- ===== Stage 2: Verify every B_L-surviving R residue is in T_R =====

def checkROne (bl : Bloom5) (tr : TableR) (rval : Nat) : Bool :=
  valB (Nat.shiftRight rval 116) fun k =>
  !bl.active k || tr.contains k rval

def checkRCaseBLoop (bl : Bloom5) (tr : TableR) (u3 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, sh =>
    valB (Nat.land (Nat.sub (Nat.add u3 twoK2) sh) maskK2) fun rv =>
    checkROne bl tr rv &&
    checkROne bl tr (Nat.land (Nat.add rv bit144) maskK2) &&
      checkRCaseBLoop bl tr u3 cnt (Nat.land (Nat.shiftLeft sh 1) maskK2)

def checkRCaseAB (inv : Nat) (bl : Bloom5) (tr : TableR) : Bool :=
  -- R-Case A: {0, 2^143, 2^144, 3*2^143}
  checkROne bl tr 0 &&
  checkROne bl tr bit143 &&
  checkROne bl tr bit144 &&
  checkROne bl tr (Nat.add bit143 bit144) &&
  -- R-Case B: 8 ≤ s3 < 143
  every (fun j =>
    valB (Nat.add j 8) fun s3 =>
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    checkROne bl tr u3 &&
    checkROne bl tr (Nat.land (Nat.add u3 bit144) maskK2) &&
      checkRCaseBLoop bl tr u3 (Nat.sub 144 s3) (Nat.land (Nat.shiftLeft u3 1) maskK2)) 135

def slowHitR (bl : Bloom5) (tr : TableR) (A u4 f : Nat) : Bool :=
  valB (Nat.land (Nat.sub (Nat.add A twoK2) (Nat.land (Nat.shiftLeft u4 f) maskK2)) maskK2) fun rval =>
  checkROne bl tr rval

def sweepWordR (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (A u4 Ahi4 : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n + 1, word, f =>
    valB (Nat.land (Nat.sub (Nat.add Ahi4 twoW4) (Nat.land word maskW4)) maskW4) fun d =>
    valB (Nat.shiftRight d 4) fun k =>
    (if Nat.beq (Nat.land d 15) 0 then
       if active5Fast b1 b2 b3 b4 b5 k ||
          active5Fast b1 b2 b3 b4 b5 (Nat.land (Nat.add k maskW5) maskW5) then
         slowHitR bl tr A u4 f
       else true
     else
       if active5Fast b1 b2 b3 b4 b5 k then
         slowHitR bl tr A u4 f
       else true) &&
      sweepWordR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 n (Nat.shiftRight word 1) (Nat.sub f 1)

def sweepChunksR (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (A u4 Ahi4 : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | k + 1, fTop, rem =>
    valB (min5 29 rem) fun cnt =>
    valB (Nat.land (Nat.shiftRight u4 (Nat.sub 112 fTop)) m62) fun word =>
    sweepWordR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 cnt word fTop &&
      sweepChunksR b1 b2 b3 b4 b5 bl tr A u4 Ahi4 k (Nat.sub fTop 29) (Nat.sub rem 29)

def tailLoopR (bl : Bloom5) (tr : TableR) (A u4 : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, f =>
    slowHitR bl tr A u4 f &&
      tailLoopR bl tr A u4 cnt (Nat.add f 1)

def checkStage2L3 (b1 b2 b3 b4 b5 : Nat) (bl : Bloom5) (tr : TableR) (u3 u4 f_hi : Nat) :
    Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, l3, shDiff =>
    valB (Nat.land (Nat.add u3 shDiff) maskK2) fun A =>
    checkROne bl tr A &&
    valB (Nat.add l3 1) fun f_lo =>
    (if Nat.ble f_hi f_lo then true
     else
       valB (min5 113 f_hi) fun f_mid =>
       valB (max5 f_lo f_mid) fun f_tail =>
       (if Nat.ble f_mid f_lo then true
        else
          valB (Nat.sub f_mid f_lo) fun nSw =>
          valB (Nat.shiftRight A 112) fun Ahi4 =>
          sweepChunksR b1 b2 b3 b4 b5 bl tr A u4 Ahi4
            (Nat.div (Nat.add nSw 28) 29) (Nat.sub f_mid 1) nSw) &&
       (if Nat.ble f_hi f_tail then true
        else tailLoopR bl tr A u4 (Nat.sub f_hi f_tail) f_tail)) &&
      checkStage2L3 b1 b2 b3 b4 b5 bl tr u3 u4 f_hi cnt (Nat.add l3 1)
        (Nat.land (Nat.shiftLeft shDiff 1) maskK2)

def checkStage2Pair (inv : Nat) (bl : Bloom5) (tr : TableR) (idx : Nat) : Bool :=
  valB (Nat.div idx 143) fun s3 =>
  valB (Nat.mod idx 143) fun s4 =>
  if Nat.blt s3 8 || Nat.ble s4 s3 then true
  else
    valB (Nat.land (getU inv s3) maskK2) fun u3 =>
    valB (Nat.land (getU inv s4) maskK2) fun u4 =>
    valB (Nat.land (Nat.sub (Nat.add u4 twoK2) u3) maskK2) fun diff =>
    checkStage2L3 bl.b1 bl.b2 bl.b3 bl.b4 bl.b5 bl tr u3 u4 (Nat.sub 145 s4)
      (Nat.sub 144 s3) 1 (Nat.land (Nat.shiftLeft diff 1) maskK2)

-- ===== Stage 3: Probe all L key intervals against T_R and verify restore5 =====

def checkStage3Span (tr : TableR) (base f2 boundQ neg_hi : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | cnt + 1, k =>
    tr.run k (fun rval =>
      valB (Nat.land (Nat.sub (Nat.add rval twoK2) neg_hi) maskK2) fun q =>
      Nat.ble boundQ q ||
        restore5 3 (Nat.add (Nat.shiftLeft q f2) (Nat.land base (Nat.sub (Nat.shiftLeft 1 f2) 1)))) &&
      checkStage3Span tr base f2 boundQ neg_hi cnt (Nat.land (Nat.add k 1) maskW5)

def checkStage3F2 (tr : TableR) (u2R base : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f2, bcur =>
    valB (Nat.land (Nat.sub (Nat.add u2R twoK2) (Nat.land bcur maskK2)) maskK2) fun neg_hi =>
    valB (Nat.shiftRight neg_hi 116) fun k_lo =>
    valB (Nat.shiftLeft 1 (Nat.sub 124 f2)) fun boundQ =>
    valB (Nat.shiftRight (Nat.add (Nat.land neg_hi maskR5) (Nat.sub boundQ 1)) 116) fun span =>
    checkStage3Span tr base f2 boundQ neg_hi (Nat.add span 1) k_lo &&
      checkStage3F2 tr u2R base cnt (Nat.add f2 1) (Nat.shiftRight bcur 1)

def checkStage3F1 (tr : TableR) (u2R oneA max_f2 : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | cnt + 1, f1, shStep =>
    valB (Nat.land (Nat.add oneA shStep) maskP5) fun base =>
    checkStage3F2 tr u2R base (Nat.sub max_f2 f1) (Nat.add f1 1)
      (Nat.shiftRight base (Nat.add f1 1)) &&
      checkStage3F1 tr u2R oneA max_f2 cnt (Nat.add f1 1)
        (Nat.land (Nat.shiftLeft shStep 1) maskP5)

def checkStage3Pair (inv : Nat) (tr : TableR) (idx : Nat) : Bool :=
  valB (Nat.div idx 122) fun i =>
  valB (Nat.mod idx 122) fun s2 =>
  valB (Nat.add 1 (Nat.mul 4 i)) fun s1 =>
  if Nat.ble s2 s1 then true
  else
    valB (Nat.sub 123 s2) fun max_f2 =>
    if Nat.ble max_f2 1 then true
    else
      valB (getU inv s1) fun u1 =>
      valB (getU inv s2) fun u2 =>
      valB (Nat.land u2 maskK2) fun u2R =>
      valB (Nat.land (Nat.add u1 maskP5) maskP5) fun oneA =>
      valB (Nat.land (Nat.sub (Nat.add u2 twoP5) u1) maskP5) fun stepZ =>
      checkStage3F1 tr u2R oneA max_f2 (Nat.sub max_f2 1) 1
        (Nat.land (Nat.shiftLeft stepZ 1) maskP5)

-- ===== Interval combinators (matching PureKernel) =====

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

end Five122
