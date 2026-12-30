import QuadRectCheck

/-!
# Fast 4D bit-packed 5-run kernel checker (`FiveTile`) with fractional cutoff

Certifies `∀ x, x % 2 = 1 → x < C * 2 ^ B → count 5 x ≤ K` (in particular
`RunBridge.FiveCut` at `C = 9, c3 = 2, B = 119, K = 145`) using:
- Fractional-cutoff grouped congruence `FiveRuns.five_condition` (`T = C * 3^(b-a) * 2^(B-b)`).
- Precomputed per-group 8-bit-quantized slim-lane `8 × 8 × 8` tile geometry (`TileGeom`)
  with precomputed single-limb multipliers (`t0_4, t1_4, t2_4, tPos4, tNeg4`) and
  precomputed masked triangles (`triMaskFull, triMask23, triMask34, triMask234`).
- Pure `U3Tree`-based 4D `m3`-batched builders (`buildZ4`, zero-multiply `shiftPow2`
  `buildV4Tree`) with dynamic batch depth `effLog` (zero `Prod` / `GetElem?` / `Option`
  inside kernel loops).
- Zero-`log2` binary-search sparse-hit verifier (`verifyTree4D` / `verifyTree2D`) with
  unique-`z` recovery (`recoverOk` + `count5Ok`), supporting sharp equality caps (`K = M5`).
- `m1`-slice sharding (`groupFiveHeader` + `groupFiveSlice`) so multi-theorem shard files
  keep peak RSS `≤ 2.5–4 GB` via Lean 4.38's per-theorem `whnf` cache reset.
-/
namespace FiveTile
open Top2p PackedTriple WindowTriple QuadRect Suffix
set_option maxHeartbeats 800000000
set_option maxRecDepth 20000

/-! ### Fast 5-run direct Collatz check (`count5Ok`) and unique-`z` recovery (`recoverOk`) -/

/-- Structural-fuel 2-adic valuation helper. -/
def v2Fast : ℕ → ℕ → ℕ
  | 0, _ => 0
  | fuel + 1, n =>
    if n % 2 == 0 then 1 + v2Fast fuel (n / 2) else 0

/-- Verified single rise-valley step returning `(ok, k, x')`. -/
def step5Fast (fuel x : ℕ) : Bool × ℕ × ℕ :=
  let y := x + 1
  let k := v2Fast fuel y
  let r := y >>> k
  if r % 2 != 1 then (false, 0, 0)
  else
    let prod := 3 ^ k * r
    if prod ≤ 1 then (false, 0, 0)
    else
      let z := prod - 1
      let l := v2Fast fuel z
      let x' := z >>> l
      if x' % 2 != 1 then (false, 0, 0)
      else (true, k, x')

/-- Fast verified check that `count steps x ≤ K` for odd `x`. -/
def countFastOk (fuel : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, K, _ => decide (0 ≤ K)
  | 1, K, x =>
    let y := x + 1
    let k := v2Fast fuel y
    let r := y >>> k
    decide (r % 2 == 1 ∧ k ≤ K)
  | steps + 2, K, x =>
    let (ok, k, x') := step5Fast fuel x
    if !ok || K < k then false
    else countFastOk fuel (steps + 1) (K - k) x'

/-- Check that `count 5 x ≤ K` using fast shift-based `v2Fast`. -/
def count5Ok (fuel K x : ℕ) : Bool :=
  countFastOk fuel 5 K x

/-- Check that `count 5 x ≤ K` or `x ∈ wl` (supports exact whitelists like `RunBridge.Five74`). -/
@[inline] def okOrWhitelisted (wl : List ℕ) (fuel K x : ℕ) : Bool :=
  wl.any (· == x) || count5Ok fuel K x

/-- Given unique `val = z = 3^(k - a) * r` (`a ≤ k ≤ b`), verify that every `k ∈ [a, b]`
with `3^(k - a) ∣ val`, `r = val / 3^(k - a)` odd, and `2^k * r ≤ lim` satisfies
`okOrWhitelisted wl fuel K (2^k * r - 1) = true`. -/
def recoverAux (wl : List ℕ) (lim K fuel : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | rem + 1, k, cur =>
    let okHere :=
      if cur % 2 == 1 && (cur <<< k) ≤ lim then
        okOrWhitelisted wl fuel K ((cur <<< k) - 1)
      else true
    if !okHere then false
    else if rem == 0 then true
    else if cur % 3 != 0 then true
    else recoverAux wl lim K fuel rem (k + 1) (cur / 3)

def recoverOk (wl : List ℕ) (a b lim K fuel val : ℕ) : Bool :=
  recoverAux wl lim K fuel (b - a + 1) a val

/-- Direct check of the tail `k1 > B` (`x = t * 2^(B+1) - 1` for `1 ≤ t ≤ C / 2`). -/
def checkTail (wl : List ℕ) (C B K fuel : ℕ) : Bool :=
  (List.range (C / 2)).all fun j =>
    let t := j + 1
    let x := (t <<< (B + 1)) - 1
    okOrWhitelisted wl fuel K x

/-- Single-residue rejection or recovery check: `val == 0 || T < val || recoverOk ... val`. -/
@[inline] def rejectOrRecover (wl : List ℕ) (a b lim K fuel T val : ℕ) : Bool :=
  val == 0 || T < val || recoverOk wl a b lim K fuel val

/-! ### Shared-prefix `liveTop` returning the combined surviving bitmask -/

/-- Like `Top2p.checkBoth`, but returns the combined surviving bitmask `h1 ||| h2`
(sharing the top `w - kDiff` bits `aShared`).
Bit `pos` of `liveBoth (rawZ <<< w) (rawV <<< w) ...` is set iff `rawV.testBit pos` and
bits `[pos, pos + w)` of `rawZ <<< w` match `aTop` (or `aTop - 1` when `needA1 ≠ 0`). -/
def liveBoth (z valid w aTop kDiff aShared needA1 : ℕ) : ℕ :=
  let sh := liveTop z aShared (w - kDiff) valid
  if sh == 0 then 0
  else
    let h1 := liveTop z aTop kDiff sh
    let h2 := if needA1 == 0 then 0 else liveTop z (aTop - 1) kDiff sh
    h1 ||| h2

/-! ### Balanced binary batch tree of `(m3, u3)` pairs (zero `GetElem?` / `Option` overhead) -/

inductive U3Tree where
  | nil : U3Tree
  | leaf (m3 u3 : ℕ) : U3Tree
  | node (l r : U3Tree) : U3Tree

/-- Build a balanced binary `U3Tree` of depth `d` holding `rem ≤ 2^d` consecutive `(m3, u3)` pairs
stepped in O(p) via `stepC`, returning `(tree, uNext)`. -/
def mkU3Tree (p maskP : ℕ) (pEven : Bool) : ℕ → ℕ → ℕ → ℕ → U3Tree × ℕ
  | 0, rem, m3, u3 =>
    if rem == 0 then (.nil, u3) else (.leaf m3 u3, stepC p maskP pEven u3)
  | d + 1, rem, m3, u3 =>
    if rem == 0 then (.nil, u3)
    else
      let half := 1 <<< d
      let takeL := min half rem
      let (tL, uM) := mkU3Tree p maskP pEven d takeL m3 u3
      let (tR, uR) := mkU3Tree p maskP pEven d (rem - takeL) (m3 + takeL) uM
      (.node tL tR, uR)

/-- Mask every `u3` in a `U3Tree` by `maskB` (for `smallFive` bands with `pB < p`). -/
def maskU3Tree (maskB : ℕ) : U3Tree → U3Tree
  | .nil => .nil
  | .leaf m3 u3 => .leaf m3 (u3 &&& maskB)
  | .node l r => .node (maskU3Tree maskB l) (maskU3Tree maskB r)

/-- Apply a Boolean predicate to every `(m3, u3)` leaf of a `U3Tree`. -/
def allU3Tree (f : ℕ → ℕ → Bool) : U3Tree → Bool
  | .nil => true
  | .leaf m3 u3 => f m3 u3
  | .node l r => allU3Tree f l && allU3Tree f r

/-! ### Precomputed `8 × 8 × 8` and `8 × 8` tile geometry for fixed `(pEff, stride)` -/

/-- Build 2D strict mask `iLo < iHi` over `8 × 8`. When `shiftHi = true`, shifts each row by `+ iHi`. -/
def tri8Aux (s W : ℕ) (shiftHi : Bool) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | n + 1, iHi =>
    let row := fastStripes s iHi
    let pos := iHi * W + (if shiftHi then iHi else 0)
    (row <<< pos) + tri8Aux s W shiftHi n (iHi + 1)

/-- Build 3D strict-chain mask `i2 < i3 < i4` over `8 × 8 × 8`. -/
def tri234Aux (s W2 W3 : ℕ) (shift4 : Bool) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | n + 1, i4 =>
    let slice23 := tri8Aux s W2 false i4 0
    let pos := i4 * W3 + (if shift4 then i4 else 0)
    (slice23 <<< pos) + tri234Aux s W2 W3 shift4 n (i4 + 1)

/-- Precomputed single-limb multipliers and masked triangles for one quantized `(pEff, stride)` bucket. -/
structure TileGeom where
  shLow        : ℕ
  pEff         : ℕ
  maskEff      : ℕ
  stride       : ℕ
  W2           : ℕ   -- 8 * stride
  W3           : ℕ   -- 64 * stride (2D tile width)
  W4           : ℕ   -- 512 * stride (3D tile width)
  -- Precomputed 3D multipliers (so base012 = t0_4*t0 + t1_4*t1 + t2_4*t2 uses O(W) mpn_mul_1!):
  t0_4         : ℕ   -- s4 * (s3 * s2)
  t1_4         : ℕ   -- s4 * (s3 * s2_1)
  t2_4         : ℕ   -- s4 * (s3_1 * s2) = tNeg4
  tPos4        : ℕ   -- s4_1 * (s3 * s2)
  maskTile4    : ℕ   -- t0_4 * maskEff
  -- Precomputed 2D multipliers (for Subcase 3g):
  t0_3         : ℕ   -- s3 * s2
  t1_3         : ℕ   -- s3 * s2_1
  t2_3         : ℕ   -- s3_1 * s2 = tNeg3
  maskTile3    : ℕ   -- t0_3 * maskEff
  -- Four 3D pre-masked triangle masks `tri * maskEff` and four `+ i4`-shifted `tri4` masks:
  triMaskFull  : ℕ
  triMask23    : ℕ
  triMask34    : ℕ
  triMask234   : ℕ
  tri4Full     : ℕ
  tri4_23      : ℕ
  tri4_34      : ℕ
  tri4_234     : ℕ
  -- Two 2D pre-masked triangle masks and two `+ i3`-shifted `tri3` masks (for Subcase 3g):
  triMask2DFull : ℕ
  triMask2D_23  : ℕ
  tri3Full      : ℕ
  tri3_23       : ℕ

def mkTileGeom (p w shLow : ℕ) : TileGeom :=
  let pEff := p - shLow
  let maskEff := (1 <<< pEff) - 1
  let stride := if shLow == 0 then p + w + 10 else pEff + 10
  let W2 := 8 * stride
  let W3 := 8 * W2
  let W4 := 8 * W3
  let s2 := fastStripes stride 8
  let s2_1 := fastStripes (stride + 1) 8
  let s3 := fastStripes W2 8
  let s3_1 := fastStripes (W2 + 1) 8
  let s4 := fastStripes W3 8
  let s4_1 := fastStripes (W3 + 1) 8
  let t0_3 := s3 * s2
  let t1_3 := s3 * s2_1
  let t2_3 := s3_1 * s2
  let t0_4 := s4 * t0_3
  let t1_4 := s4 * t1_3
  let t2_4 := s4 * t2_3
  let tPos4 := s4_1 * t0_3
  let maskTile3 := t0_3 * maskEff
  let maskTile4 := s4 * maskTile3
  let t23_2d := tri8Aux stride W2 false 8 0
  let t34_2d := tri8Aux W2 W3 false 8 0
  let t34_1_2d := tri8Aux W2 W3 true 8 0
  let triMask2D_23 := t23_2d * maskEff
  let tri34 := t34_2d * s2
  let tri234 := tri234Aux stride W2 W3 false 8 0
  { shLow := shLow
    pEff := pEff
    maskEff := maskEff
    stride := stride
    W2 := W2
    W3 := W3
    W4 := W4
    t0_4 := t0_4
    t1_4 := t1_4
    t2_4 := t2_4
    tPos4 := tPos4
    maskTile4 := maskTile4
    t0_3 := t0_3
    t1_3 := t1_3
    t2_3 := t2_3
    maskTile3 := maskTile3
    triMaskFull := maskTile4
    triMask23 := s4 * triMask2D_23
    triMask34 := tri34 * maskEff
    triMask234 := tri234 * maskEff
    tri4Full := tPos4
    tri4_23 := s4_1 * t23_2d
    tri4_34 := t34_1_2d * s2
    tri4_234 := tri234Aux stride W2 W3 true 8 0
    triMask2DFull := maskTile3
    triMask2D_23 := triMask2D_23
    tri3Full := t2_3
    tri3_23 := tri8Aux stride W2 true 8 0 }

/-- Precompute the list of `TileGeom` buckets for quantized `shLow = 8 * q`, `q = 0, ..., nQ - 1`. -/
def buildGeomTable (p w nQ : ℕ) : List TileGeom :=
  (List.range nQ).map fun q => mkTileGeom p w (8 * q)

/-- Pure structural lookup (zero `GetElem?` / `Option`). -/
def getGeomAux (fallback : TileGeom) : List TileGeom → ℕ → TileGeom
  | [], _ => fallback
  | g :: _, 0 => g
  | _ :: rest, q + 1 => getGeomAux fallback rest q

def getGeom (tbl : List TileGeom) (q : ℕ) : TileGeom :=
  match tbl with
  | [] => mkTileGeom 0 0 0
  | g0 :: _ => getGeomAux g0 tbl q

/-! ### Zero-multiply intra-lane shift (`shiftPow2`) and pure-`ℕ` tree builders -/

/-- Shift `tv` left by `2^d` bits inside every lane of `mask`, masking at chunks of `≤ 8` bits
so shifted bits never cross the 10-bit inter-lane padding (`pEff + 8 < stride`). -/
def shiftPow2 (mask : ℕ) : ℕ → ℕ → ℕ
  | 0, tv => (tv <<< 1) &&& mask
  | 1, tv => (tv <<< 2) &&& mask
  | 2, tv => (tv <<< 4) &&& mask
  | 3, tv => (tv <<< 8) &&& mask
  | d + 4, tv => shiftPow2 mask (d + 3) (shiftPow2 mask (d + 3) tv)

/-- Pure-`ℕ` 4D `rawZ` tree builder (zero `Prod`, zero `TileGeom` projections, zero `GetElem?`). -/
def buildZ4 (p M maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 : ℕ) :
    ℕ → U3Tree → ℕ
  | _, .nil => 0
  | _, .leaf m3 u3 =>
    let s3 := s2 + m3
    let l1_j :=
      if q4Hi < p then
        if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1
      else
        if p ≤ s3 + d4_0 + 1 then 0 else p - s3 - d4_0 - 1
    if l1_j == 0 then 0
    else
      let negU3 := (M - u3) &&& maskP
      let t3 := ((negU3 <<< d3_0) &&& maskP) >>> shLow
      let t4 := ((u3 <<< d4_0) &&& maskP) >>> shLow
      (base012 + tPos4 * t4 + tNeg4 * t3) &&& maskTile4
  | d + 1, .node l r =>
    let zL := buildZ4 p M maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 d l
    let zR := buildZ4 p M maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 tNeg4 maskTile4 W4 d r
    zL + (zR <<< (W4 <<< d))
  | 0, .node _ _ => 0

/-- Pure-`ℕ` zero-multiply `rawV` tree builder for `Subcase 3h` / `Subcase 3g`, where
`tileV(j) = (tileV(0) <<< j)` masked per-lane with `triMaskEff`. -/
def buildVTree (triMaskEff W : ℕ) : ℕ → ℕ → ℕ → ℕ
  | _, 0, _ => 0
  | 0, _, tv => tv
  | d + 1, len, tv =>
    if tv == 0 then 0
    else
      let half := 1 <<< d
      if len ≤ half then buildVTree triMaskEff W d len tv
      else
        let vL := buildVTree triMaskEff W d half tv
        let tvR := shiftPow2 triMaskEff d tv
        let vR := buildVTree triMaskEff W d (len - half) tvR
        vL + (vR <<< (W <<< d))

/-- Pure-`ℕ` 2D `rawZ` tree builder for Subcase `3g`. -/
def buildZ2 (p M maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 : ℕ) :
    ℕ → U3Tree → ℕ
  | _, .nil => 0
  | _, .leaf m3 u3 =>
    let s3 := s2 + m3
    if p ≤ s3 + d3_0 + 1 then 0
    else
      let negU3 := (M - u3) &&& maskP
      let t3 := ((negU3 <<< d3_0) &&& maskP) >>> shLow
      (base012 + tNeg3 * t3) &&& maskTile3
  | d + 1, .node l r =>
    let zL := buildZ2 p M maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 d l
    let zR := buildZ2 p M maskP s2 d3_0 base012 shLow tNeg3 maskTile3 W3 d r
    zL + (zR <<< (W3 <<< d))
  | 0, .node _ _ => 0

/-! ### Exact single-lane verifiers + zero-`log2` binary-search hit extractors -/

/-- Verify all surviving `l1` bits inside one 3D lane `(m3, u3, d2, d3, d4)` of `laneHits`. -/
def verifyLane4D (wl : List ℕ) (a b lim K fuel p M maskP T pEff u0 x0 x1 u2 g1max g2max g3max g4max
    q4Lo q4Hi s2 d2 d3 d4 m3 u3 laneHits : ℕ) : Bool :=
  if laneHits == 0 then true
  else
    let s3 := s2 + m3
    if !(d2 < d3 && d3 < d4 && d2 < g2max && d3 < g3max && d4 < g4max) then true
    else
      let l1Max :=
        if q4Hi < p then
          if q4Hi ≤ d4 + 1 then 0 else min g1max (q4Hi - d4 - 1)
        else
          if p ≤ s3 + d4 + 1 then 0 else min g1max (p - s3 - d4 - 1)
      if l1Max == 0 then true
      else
        let x2 := (u2 + M - u3) &&& maskP
        let X := (x0 + ((x1 <<< d2) &&& maskP) + ((x2 <<< d3) &&& maskP) +
                  ((u3 <<< d4) &&& maskP)) &&& maskP
        (List.range l1Max).all fun i1 =>
          let l1 := i1 + 1
          if l1 + d4 < q4Lo then true
          else if !laneHits.testBit (pEff - l1) then true
          else
            let val := (u0 + M - ((X <<< l1) &&& maskP)) &&& maskP
            rejectOrRecover wl a b lim K fuel T val

/-- Binary-search descent through `2^depth` lanes of stride `stride`. -/
def searchAxis (stride : ℕ) (leaf : ℕ → ℕ → Bool) : ℕ → ℕ → ℕ → Bool
  | 0, idx, bits => if bits == 0 then true else leaf idx bits
  | d + 1, idx, bits =>
    if bits == 0 then true
    else
      let halfBits := stride <<< d
      let lo := bits &&& ((1 <<< halfBits) - 1)
      let hi := bits >>> halfBits
      searchAxis stride leaf d idx lo &&
      searchAxis stride leaf d (idx + (1 <<< d)) hi

/-- Binary-search descent through one `8 × 8 × 8` tile for fixed `(m3, u3)`. -/
def verifyTile4DHits (wl : List ℕ) (a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
    s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 m3 u3 tileHits : ℕ) : Bool :=
  if tileHits == 0 then true
  else
    searchAxis W3 (fun i4 bits4 =>
      searchAxis W2 (fun i3 bits3 =>
        searchAxis stride (fun i2 laneHits =>
          verifyLane4D wl a b lim K fuel p M maskP T pEff u0 x0 x1 u2
            g1max g2max g3max g4max q4Lo q4Hi s2
            (d2_0 + i2) (d3_0 + i3) (d4_0 + i4) m3 u3 laneHits)
        3 0 bits3)
      3 0 bits4)
    3 0 tileHits

/-- Binary-search descent directly over `U3Tree` for 3D tiles. -/
def verifyTree4D (wl : List ℕ) (a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
    s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 : ℕ) :
    ℕ → U3Tree → ℕ → Bool
  | _, .nil, _ => true
  | _, .leaf m3 u3, bits =>
    verifyTile4DHits wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
      s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 m3 u3 bits
  | d + 1, .node l r, bits =>
    if bits == 0 then true
    else
      let halfBits := W4 <<< d
      let lo := bits &&& ((1 <<< halfBits) - 1)
      let hi := bits >>> halfBits
      verifyTree4D wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
        s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 d l lo &&
      verifyTree4D wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
        s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 d r hi
  | 0, .node _ _, _ => true

/-- Verify one 2D lane `(m3, u3, d2, d3)` for Subcase `3g`. -/
def verifyLane2D (wl : List ℕ) (a b lim K fuel p M maskP T pEff u0 x0 x1 u2 g1max g2max g3max
    s2 d2 d3 m3 u3 laneHits : ℕ) : Bool :=
  if laneHits == 0 then true
  else
    let s3 := s2 + m3
    if !(d2 < d3 && d2 < g2max && d3 < g3max && s3 + d3 + 1 < p) then true
    else
      let l1Max := min g1max (p - s3 - d3 - 1)
      if l1Max == 0 then true
      else
        let x2 := (u2 + M - u3) &&& maskP
        let X := (x0 + ((x1 <<< d2) &&& maskP) + ((x2 <<< d3) &&& maskP)) &&& maskP
        (List.range l1Max).all fun i1 =>
          let l1 := i1 + 1
          if !laneHits.testBit (pEff - l1) then true
          else
            let val := (u0 + M - ((X <<< l1) &&& maskP)) &&& maskP
            rejectOrRecover wl a b lim K fuel T val

/-- Binary-search descent through one `8 × 8` 2D tile for Subcase `3g`. -/
def verifyTile2DHits (wl : List ℕ) (a b lim K fuel p M maskP T g1max g2max g3max
    s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 m3 u3 tileHits : ℕ) : Bool :=
  if tileHits == 0 then true
  else
    searchAxis W2 (fun i3 bits3 =>
      searchAxis stride (fun i2 laneHits =>
        verifyLane2D wl a b lim K fuel p M maskP T pEff u0 x0 x1 u2
          g1max g2max g3max s2 (d2_0 + i2) (d3_0 + i3) m3 u3 laneHits)
      3 0 bits3)
    3 0 tileHits

/-- Binary-search descent directly over `U3Tree` for 2D Subcase `3g` tiles. -/
def verifyTree2D (wl : List ℕ) (a b lim K fuel p M maskP T g1max g2max g3max
    s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 : ℕ) :
    ℕ → U3Tree → ℕ → Bool
  | _, .nil, _ => true
  | _, .leaf m3 u3, bits =>
    verifyTile2DHits wl a b lim K fuel p M maskP T g1max g2max g3max
      s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 m3 u3 bits
  | d + 1, .node l r, bits =>
    if bits == 0 then true
    else
      let halfBits := W3 <<< d
      let lo := bits &&& ((1 <<< halfBits) - 1)
      let hi := bits >>> halfBits
      verifyTree2D wl a b lim K fuel p M maskP T g1max g2max g3max
        s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 d l lo &&
      verifyTree2D wl a b lim K fuel p M maskP T g1max g2max g3max
        s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 d r hi
  | 0, .node _ _, _ => true

/-! ### Top-level 3D and 2D batched tile checkers (`checkTile4D` / `checkTile2D`) -/

/-- Check one `8 × 8 × 8` 3D tile `(b2, b3, b4)` across a `U3Tree` batch of `len ≤ 2^effLog`
consecutive `(m3, u3)` pairs starting at `m3_0`. -/
def checkTile4D (wl : List ℕ) (a b lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max g3max g4max q4Lo q4Hi s2 u0 x0 x1 u2 b2 b3 b4 effLog len m3_0 : ℕ)
    (tbl : List TileGeom) (tree : U3Tree) : Bool :=
  if len == 0 then true
  else
    let d2_0 := 1 + 8 * b2
    let d3_0 := 1 + 8 * b3
    let d4_0 := 1 + 8 * b4
    let s3_0 := s2 + m3_0
    let l1Batch :=
      if q4Hi < p then
        if q4Hi ≤ d4_0 + 1 then 0 else q4Hi - d4_0 - 1
      else
        if p ≤ s3_0 + d4_0 + 1 then 0 else p - s3_0 - d4_0 - 1
    if l1Batch == 0 then true
    else
      let sh := if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0
      let shLowRaw := if 7 ≤ sh then sh - 7 else 0
      let q := shLowRaw / 8
      match getGeom tbl q with
      | ⟨shLow, pEff, _, stride, W2, W3, W4, t0_4, t1_4, t2_4, tPos4, maskTile4,
         _, _, _, _, triMaskFull, triMask23, triMask34, triMask234,
         tri4Full, tri4_23, tri4_34, tri4_234, _, _, _, _⟩ =>
        let t0 := x0 >>> shLow
        let t1 := ((x1 <<< d2_0) &&& maskP) >>> shLow
        let t2 := ((u2 <<< d3_0) &&& maskP) >>> shLow
        let base012 := t0_4 * t0 + t1_4 * t1 + t2_4 * t2
        let triMaskEff :=
          if b2 == b3 then (if b3 == b4 then triMask234 else triMask23)
          else (if b3 == b4 then triMask34 else triMaskFull)
        let tri4 :=
          if b2 == b3 then (if b3 == b4 then tri4_234 else tri4_23)
          else (if b3 == b4 then tri4_34 else tri4Full)
        let rawZ :=
          buildZ4 p M maskP s2 d3_0 d4_0 q4Hi base012 shLow tPos4 t2_4 maskTile4 W4 effLog tree
        let vUnit0 := ((1 <<< l1Batch) - 1) <<< (pEff - l1Batch)
        let tv0 := (tri4 * vUnit0) &&& triMaskEff
        let rawV :=
          if q4Hi < p then fastStripes W4 len * tv0
          else buildVTree triMaskEff W4 effLog len tv0
        let hits := liveBoth (rawZ <<< w) (rawV <<< w) w aTop kDiff aShared needA1
        if hits == 0 then true
        else
          verifyTree4D wl a b lim K fuel p M maskP T g1max g2max g3max g4max q4Lo q4Hi
            s2 u0 x0 x1 u2 d2_0 d3_0 d4_0 pEff stride W2 W3 W4 effLog tree hits

/-- Check one `8 × 8` 2D tile `(b2, b3)` across a `U3Tree` batch for Subcase `3g`. -/
def checkTile2D (wl : List ℕ) (a b lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max g3max s2 u0 x0 x1 u2 b2 b3 effLog len m3_0 : ℕ)
    (tbl : List TileGeom) (tree : U3Tree) : Bool :=
  if len == 0 then true
  else
    let d2_0 := 1 + 8 * b2
    let d3_0 := 1 + 8 * b3
    let s3_0 := s2 + m3_0
    if p ≤ s3_0 + d3_0 + 1 then true
    else
      let l1Batch := p - s3_0 - d3_0 - 1
      let sh := if l1Batch + gGuard ≤ bT then bT - l1Batch - gGuard else 0
      let shLowRaw := if 7 ≤ sh then sh - 7 else 0
      let q := shLowRaw / 8
      match getGeom tbl q with
      | ⟨shLow, pEff, _, stride, W2, W3, _, _, _, _, _, _,
         t0_3, t1_3, t2_3, maskTile3, _, _, _, _, _, _, _, _,
         triMask2DFull, triMask2D_23, tri3Full, tri3_23⟩ =>
        let t0 := x0 >>> shLow
        let t1 := ((x1 <<< d2_0) &&& maskP) >>> shLow
        let t2 := ((u2 <<< d3_0) &&& maskP) >>> shLow
        let base012 := t0_3 * t0 + t1_3 * t1 + t2_3 * t2
        let triMaskEff := if b2 == b3 then triMask2D_23 else triMask2DFull
        let tri3 := if b2 == b3 then tri3_23 else tri3Full
        let rawZ :=
          buildZ2 p M maskP s2 d3_0 base012 shLow t2_3 maskTile3 W3 effLog tree
        let vUnit0 := ((1 <<< l1Batch) - 1) <<< (pEff - l1Batch)
        let tv0 := (tri3 * vUnit0) &&& triMaskEff
        let rawV := buildVTree triMaskEff W3 effLog len tv0
        let hits := liveBoth (rawZ <<< w) (rawV <<< w) w aTop kDiff aShared needA1
        if hits == 0 then true
        else
          verifyTree2D wl a b lim K fuel p M maskP T g1max g2max g3max
            s2 u0 x0 x1 u2 d2_0 d3_0 pEff stride W2 W3 effLog tree hits

/-! ### Exact fallbacks for `smallFive` and Subcases `3e`, `3f` -/

/-- Exact fallback for `smallFive` (`q4Lo ≤ q4 < q4Hi`, checked modulo `2^(D + q4)`). -/
def smallFiveExact (wl : List ℕ) (a b lim K fuel D q4Lo q4Hi T u0 u1 u2 u3 g1max g2max g3max g4max : ℕ) : Bool :=
  (List.range (q4Hi - q4Lo)).all fun j4 =>
    let q4 := q4Lo + j4
    if g4max < q4 then true
    else
      let E := D + q4
      let Me := 1 <<< E
      let maskE := Me - 1
      let u0e := u0 &&& maskE
      let x0 := (u0e + Me - (u1 &&& maskE)) &&& maskE
      let x1 := ((u1 &&& maskE) + Me - (u2 &&& maskE)) &&& maskE
      let x2 := ((u2 &&& maskE) + Me - (u3 &&& maskE)) &&& maskE
      let u3e := u3 &&& maskE
      let l1hi := min g1max (q4 - 3)
      (List.range l1hi).all fun i1 =>
        let l1 := i1 + 1
        let d4 := q4 - l1
        let d3hi := min (g3max - l1) (d4 - 1)
        (List.range (if d3hi < 2 then 0 else d3hi - 1)).all fun i3 =>
          let d3 := i3 + 2
          let d2hi := min (g2max - l1) (d3 - 1)
          (List.range d2hi).all fun i2 =>
            let d2 := i2 + 1
            let X := (x0 + ((x1 <<< d2) &&& maskE) + ((x2 <<< d3) &&& maskE) +
                      ((u3e <<< d4) &&& maskE)) &&& maskE
            let val := (u0e + Me - ((X <<< l1) &&& maskE)) &&& maskE
            rejectOrRecover wl a b lim K fuel T val

/-- Exact fallback for Subcase `3e` (`s2 + q2 < p ≤ s2 + q3`) with `recoverOk`. -/
def exact3e (wl : List ℕ) (a b lim K fuel p maskP T u0 u1 u2 s2 d2max g1max : ℕ) : Bool :=
  let M := 1 <<< p
  let x0 := (u0 + M - u1) &&& maskP
  let x1 := (u1 + M - u2) &&& maskP
  (List.range (min (p - s2 - 2) d2max)).all fun i2 =>
    let d2 := i2 + 1
    let X := (x0 + ((x1 <<< d2) &&& maskP)) &&& maskP
    let l1hi := min (p - s2 - d2 - 1) g1max
    (List.range l1hi).all fun i1 =>
      let l1 := i1 + 1
      let val := (u0 + M - ((X <<< l1) &&& maskP)) &&& maskP
      rejectOrRecover wl a b lim K fuel T val

/-- Exact fallback for Subcase `3f` (`s2 + q3 < p ≤ s3 + q3`) with `recoverOk`. -/
def exact3f (wl : List ℕ) (a b lim K fuel p maskP T u0 u1 u2 s2 d2max g1max : ℕ) : Bool :=
  let M := 1 <<< p
  let x0 := (u0 + M - u1) &&& maskP
  let x1 := (u1 + M - u2) &&& maskP
  let d3hi := p - s2 - 2
  (List.range (min (if d3hi == 0 then 0 else d3hi - 1) d2max)).all fun i2 =>
    let d2 := i2 + 1
    let base := (x0 + ((x1 <<< d2) &&& maskP)) &&& maskP
    (List.range (d3hi - d2)).all fun i3 =>
      let d3 := d2 + 1 + i3
      let X := (base + ((u2 <<< d3) &&& maskP)) &&& maskP
      let l1hi := min (p - s2 - d3 - 1) g1max
      (List.range l1hi).all fun i1 =>
        let l1 := i1 + 1
        let val := (u0 + M - ((X <<< l1) &&& maskP)) &&& maskP
        rejectOrRecover wl a b lim K fuel T val

/-! ### Batch loop over `m3`, middle loop over `m2`, and outer `m1`-slice loop -/

structure SmallBand where
  useFast : Bool
  q4Lo    : ℕ
  q4Hi    : ℕ
  pB      : ℕ
  MB      : ℕ
  maskB   : ℕ
  wB      : ℕ
  aTopB   : ℕ
  kDiffB  : ℕ
  aShB    : ℕ
  needA1B : ℕ
  tblB    : List TileGeom

def mkSmallBand (D T bT gGuard u0 q4Lo q4Hi : ℕ) : SmallBand :=
  let pB := D + q4Lo
  let MB := 1 <<< pB
  let maskB := MB - 1
  let wB := pB - bT
  let u0B := u0 &&& maskB
  let aTopB := u0B >>> bT
  let kDiffB := if aTopB > 1 then (aTopB ^^^ (aTopB - 1)).log2 + 1 else 1
  let aShB := aTopB >>> kDiffB
  let needA1B :=
    if gGuard ≤ bT then
      if 5 * (1 <<< (bT - gGuard)) + T ≤ u0B % (1 <<< bT) then 0 else 1
    else
      if T ≤ u0B % (1 <<< bT) then 0 else 1
  let ok := decide (q4Lo < q4Hi ∧ q4Hi ≤ q4Lo + 8 ∧ q4Hi < pB ∧ bT ≤ pB ∧ 6 ≤ wB ∧ wB ≤ pB ∧
                    1 < aTopB ∧ kDiffB ≤ wB ∧ (aTopB - 1) >>> kDiffB = aShB ∧ T < MB)
  let nQ := if ok then pB / 8 + 1 else 0
  { useFast := ok, q4Lo := q4Lo, q4Hi := q4Hi, pB := pB, MB := MB, maskB := maskB
    wB := wB, aTopB := aTopB, kDiffB := kDiffB, aShB := aShB, needA1B := needA1B
    tblB := if ok then buildGeomTable pB wB nQ else [] }

/-- Check one `smallFive` band (`sb.q4Lo ≤ q4 < sb.q4Hi`) across a `U3Tree` batch. -/
def checkSmallBandBatch (wl : List ℕ) (a b lim K fuel D T bT gGuard g1max g2max g3MaxBatch g4MaxBatch
    s2 u0 u1 u2 effLog len m3_0 : ℕ) (sb : SmallBand) (tree : U3Tree) : Bool :=
  if sb.q4Hi ≤ sb.q4Lo then true
  else if !sb.useFast then
    allU3Tree (fun _ u3 =>
      smallFiveExact wl a b lim K fuel D sb.q4Lo sb.q4Hi T u0 u1 u2 u3 g1max g2max g3MaxBatch g4MaxBatch)
      tree
  else
    let d4lim := min (g4MaxBatch - 1) (sb.q4Hi - 2)
    if d4lim < 3 then true
    else
      let d3lim := min (g3MaxBatch - 1) (d4lim - 1)
      let d2lim := min (g2max - 1) (d3lim - 1)
      if d2lim < 1 || d3lim < 2 then true
      else
        let u0B := u0 &&& sb.maskB
        let u1B := u1 &&& sb.maskB
        let u2B := u2 &&& sb.maskB
        let x0B := (u0B + sb.MB - u1B) &&& sb.maskB
        let x1B := (u1B + sb.MB - u2B) &&& sb.maskB
        let treeB := maskU3Tree sb.maskB tree
        let nb4 := (d4lim + 7) / 8
        let nb3 := (d3lim + 7) / 8
        let nb2 := (d2lim + 7) / 8
        (List.range nb4).all fun b4 =>
          (List.range (min nb3 (b4 + 1))).all fun b3 =>
            (List.range (min nb2 (b3 + 1))).all fun b2 =>
              checkTile4D wl a b lim K fuel sb.pB sb.MB sb.maskB T bT sb.wB sb.aTopB
                sb.kDiffB sb.aShB sb.needA1B gGuard g1max g2max g3MaxBatch g4MaxBatch
                sb.q4Lo sb.q4Hi s2 u0B x0B x1B u2B b2 b3 b4 effLog len m3_0 sb.tblB treeB

/-- Check one `U3Tree` batch of `len ≤ 2^effLog` consecutive `(m3, u3)` pairs for fixed `(m1, m2)`. -/
def checkM3Batch (wl : List ℕ) (a b c3 B D L lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 effLog len m3_0 : ℕ)
    (tbl : List TileGeom) (sb1 sb2 : SmallBand) (tree : U3Tree) : Bool :=
  if len == 0 || logC0_3s2 + 2 < s2 + m3_0 + 3 then true
  else
    let m3_last := m3_0 + len - 1
    let g3MaxBatch := logC0_3s2 + 2 - (s2 + m3_0)
    let logC0_3s3Last := (B - b) + (485 * (b + c3 + (s2 + m3_last)) + 305) / 306
    if logC0_3s3Last + 3 < D + 4 then true
    else
      let g4MaxBatch := logC0_3s3Last + 3 - D
      -- 1. smallFive: 4 <= q4 < L
      let sm1Ok := checkSmallBandBatch wl a b lim K fuel D T bT gGuard
                     g1max g2max g3MaxBatch g4MaxBatch s2 u0 u1 u2 effLog len m3_0 sb1 tree
      let sm2Ok := checkSmallBandBatch wl a b lim K fuel D T bT gGuard
                     g1max g2max g3MaxBatch g4MaxBatch s2 u0 u1 u2 effLog len m3_0 sb2 tree
      let smTailOk :=
        if L ≤ 12 then true
        else allU3Tree (fun m3 u3 =>
          if logC0_3s2 + 2 < s2 + m3 + 3 then true
          else
            let g3 := logC0_3s2 + 2 - (s2 + m3)
            smallFiveExact wl a b lim K fuel D 12 L T u0 u1 u2 u3 g1max g2max g3 g4MaxBatch) tree
      -- 2. Subcase 3g (2D tiles: s3 + l1 + d3 < p)
      let d3hi3g :=
        if p ≤ s2 + m3_0 + 2 then 0
        else min (min (g3MaxBatch - 1) (g4MaxBatch - 2)) (p - (s2 + m3_0) - 2)
      let d2hi3g := if d3hi3g ≤ 1 then 0 else min (g2max - 1) (d3hi3g - 1)
      let nb3g := (d3hi3g + 7) / 8
      let nb2g := (d2hi3g + 7) / 8
      let ok3g :=
        if d2hi3g == 0 || d3hi3g ≤ 1 then true
        else
          (List.range nb3g).all fun b3 =>
            (List.range (min nb2g (b3 + 1))).all fun b2 =>
              checkTile2D wl a b lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
                g1max g2max g3MaxBatch s2 u0 x0 x1 u2 b2 b3 effLog len m3_0 tbl tree
      -- 3. Subcase 3h (3D tiles: s3 + l1 + d4 < p)
      let d4hi3h :=
        if p ≤ s2 + m3_0 + 2 then 0
        else min (g4MaxBatch - 1) (p - (s2 + m3_0) - 2)
      let d3hi3h := if d4hi3h ≤ 2 then 0 else min (g3MaxBatch - 1) (d4hi3h - 1)
      let d2hi3h := if d3hi3h ≤ 1 then 0 else min (g2max - 1) (d3hi3h - 1)
      let nb4h := (d4hi3h + 7) / 8
      let nb3h := (d3hi3h + 7) / 8
      let nb2h := (d2hi3h + 7) / 8
      let ok3h :=
        if d2hi3h == 0 || d3hi3h ≤ 1 || d4hi3h ≤ 2 then true
        else
          (List.range nb4h).all fun b4 =>
            (List.range (min nb3h (b4 + 1))).all fun b3 =>
              (List.range (min nb2h (b3 + 1))).all fun b2 =>
                checkTile4D wl a b lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
                  g1max g2max g3MaxBatch g4MaxBatch 0 p s2 u0 x0 x1 u2 b2 b3 b4 effLog len m3_0
                  tbl tree
      sm1Ok && sm2Ok && smTailOk && ok3g && ok3h

/-- Loop over `m3` in batches of up to `bSize = 2^batchLog` (dynamic `effLog` on partial tail!). -/
def loopM3Batches (wl : List ℕ) (a b c3 B D L lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
    g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 batchLog : ℕ) (pEven : Bool)
    (tbl : List TileGeom) (sb1 sb2 : SmallBand) : ℕ → ℕ → ℕ → ℕ → Bool
  | 0, _, _, _ => true
  | nb + 1, rem, m3, u3 =>
    if rem == 0 || logC0_3s2 + 2 < s2 + m3 + 3 then true
    else
      let bSize := 1 <<< batchLog
      let take := min bSize rem
      let effLog := if take ≤ 1 then 0 else min batchLog ((take - 1).log2 + 1)
      let (tree, uNext) := mkU3Tree p maskP pEven effLog take m3 u3
      let ok := checkM3Batch wl a b c3 B D L lim K fuel p M maskP T bT w aTop kDiff aShared needA1
                  gGuard g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 effLog take m3 tbl sb1 sb2 tree
      ok && loopM3Batches wl a b c3 B D L lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
              g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 batchLog pEven tbl sb1 sb2
              nb (rem - take) (m3 + take) uNext

/-- Loop over `m2` (discharging Subcases `3e`, `3f` once per `(m1, m2)` and calling `loopM3Batches`). -/
def loopM2Five (wl : List ℕ) (a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
    T bT w aTop kDiff aShared needA1 gGuard
    u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog : ℕ) (pEven : Bool)
    (tbl : List TileGeom) (sb1 sb2 : SmallBand) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | rem + 1, m2, u2 =>
    let s2 := m1 + m2
    if logC0_3m1 + 1 < s2 + 2 then true
    else
      let g2max := logC0_3m1 + 1 - s2
      let x1 := (u1 + M - u2) &&& maskP
      let d2e := if p > s2 + 2 then min (p - s2 - 2) (g2max - 1) else 0
      let d3f := if p > s2 + 2 then p - s2 - 2 else 0
      let d2f := if d3f > 1 then min (d3f - 1) (g2max - 1) else 0
      let eOk :=
        check2eRect p maskP s2d rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 s2 d2e ||
        exact3e wl a b lim K fuel p maskP T u0 u1 u2 s2 (g2max - 1) g1max
      let fOk :=
        check2fRect p maskP s2d rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 u2 s2 d2f d3f ||
        exact3f wl a b lim K fuel p maskP T u0 u1 u2 s2 (g2max - 1) g1max
      let logC0_3s2 := (B - b) + (485 * (b + c3 + s2) + 305) / 306
      let m3cnt := maxS3 - s2
      let bSize := 1 <<< batchLog
      let nBatches := (m3cnt + bSize - 1) / bSize
      let m3Ok :=
        loopM3Batches wl a b c3 B D L lim K fuel p M maskP T bT w aTop kDiff aShared needA1 gGuard
          g1max g2max logC0_3s2 s2 u0 u1 u2 x0 x1 batchLog pEven tbl sb1 sb2
          nBatches m3cnt 1 (stepC p maskP pEven u2)
      eOk && fOk && m3Ok &&
      loopM2Five wl a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
        T bT w aTop kDiff aShared needA1 gGuard
        u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog pEven tbl sb1 sb2
        rem (m2 + 1) (stepC p maskP pEven u2)

/-- Outer loop over `m1` (discharging Subcases `3c`, `3d` once per `m1` and calling `loopM2Five`). -/
def loopM1Five (wl : List ℕ) (a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
    T bT w aTop kDiff aShared needA1 gGuard
    u0 maxS2 maxS3 logC0 batchLog : ℕ) (pEven : Bool)
    (tbl : List TileGeom) (sb1 sb2 : SmallBand) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | rem + 1, m1, u1 =>
    if logC0 < m1 + 1 then true
    else
      let g1max := logC0 - m1
      let x0 := (u0 + M - u1) &&& maskP
      let ok3c :=
        let l1hi := min (p - m1 - 1) g1max
        if l1hi == 0 then true
        else
          let v := (((1 <<< l1hi) - 1) <<< (p - l1hi)) <<< w
          checkBoth (x0 <<< w) v w aTop kDiff aShared needA1 ||
          (List.range l1hi).all fun i =>
            let val := (u0 + M - ((x0 <<< (i + 1)) &&& maskP)) &&& maskP
            rejectOrRecover wl a b lim K fuel T val
      let ok3d :=
        if p ≤ m1 + 2 then true
        else
          let n3d := p - m1 - 2
          let rowS := rowSFull &&& ((1 <<< (n3d * s2d)) - 1)
          let rowS1 := rowS1Full &&& ((1 <<< (n3d * (s2d + 1))) - 1)
          let rowMask := rowS * maskP
          let z := ((rowS * x0 + rowS1 * (u1 <<< 1)) &&& rowMask) <<< w
          let v := ((rowS1 * (((1 <<< n3d) - 1) <<< (p - n3d))) &&& rowMask) <<< w
          checkBoth z v w aTop kDiff aShared needA1 ||
          (List.range n3d).all fun i2 =>
            let d2 := i2 + 1
            let X := (x0 + ((u1 <<< d2) &&& maskP)) &&& maskP
            let lh := min (p - m1 - d2 - 1) g1max
            (List.range lh).all fun i1 =>
              let val := (u0 + M - ((X <<< (i1 + 1)) &&& maskP)) &&& maskP
              rejectOrRecover wl a b lim K fuel T val
      let logC0_3m1 := (B - b) + (485 * (b + c3 + m1) + 305) / 306
      let m2cnt := maxS2 - m1
      let okM2 :=
        loopM2Five wl a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
          T bT w aTop kDiff aShared needA1 gGuard
          u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog pEven tbl sb1 sb2
          m2cnt 1 (stepC p maskP pEven u1)
      ok3c && ok3d && okM2 &&
      loopM1Five wl a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
        T bT w aTop kDiff aShared needA1 gGuard
        u0 maxS2 maxS3 logC0 batchLog pEven tbl sb1 sb2
        rem (m1 + 1) (stepC p maskP pEven u1)

/-! ### Top-level group header, `m1`-slice sharding, and whole-group entry points -/

/-- Compute minimal `gGuard ≥ 3` such that `5 * 2^bT ≤ (2^bT - T) * 2^gGuard`. -/
def findGuardAux (bT T : ℕ) : ℕ → ℕ → ℕ
  | 0, g => g
  | fuel + 1, g =>
    if 5 * (1 <<< bT) ≤ ((1 <<< bT) - T) * (1 <<< g) then g
    else findGuardAux bT T fuel (g + 1)

def findGuard (bT T : ℕ) : ℕ :=
  findGuardAux bT T 16 3

/-- Once-per-group invariant + Subcases `3a` and `3b`. -/
def groupFiveHeader (wl : List ℕ) (C c3 B K L G P2 P3 P4 fuel i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let H := K + 1
    let lim := C <<< B
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let T := C * 3 ^ (b - a) * (1 <<< (B - b))
    let bT := T.log2 + 1
    let w := p - bT
    let gGuard := findGuard bT T
    let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u0 >>> bT
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    decide (4 ≤ L ∧ C ≤ 3 ^ c3 ∧ b ≤ B ∧ b ≤ H ∧ P2 ≤ P3 ∧ P3 ≤ P4 ∧ P4 - a ≤ p ∧
      bT ≤ p ∧ 0 < w ∧ w ≤ p ∧ 1 < aTop ∧ kDiff ≤ w ∧
      T < M ∧ T < (1 <<< (D + 4)) ∧ T < (1 <<< bT) ∧
      5 * (1 <<< bT) ≤ ((1 <<< bT) - T) * (1 <<< gGuard) ∧
      (aTop - 1) >>> kDiff = aShared ∧
      u0 < M ∧ 3 ^ a * u0 % M = 1 % M) &&
    -- Subcase 3a (`p ≤ q1`)
    rejectOrRecover wl a b lim K fuel T u0 &&
    -- Subcase 3b (`1 ≤ q1 < p`, `m1 + q1 ≥ p`)
    (List.range (p - 1)).all fun j =>
      let val := (u0 + M - ((u0 <<< (j + 1)) &&& maskP)) &&& maskP
      rejectOrRecover wl a b lim K fuel T val

/-- Check one contiguous `m1`-slice `[m1Start, m1Start + len)` inside group `i`. -/
def groupFiveSlice (wl : List ℕ) (C c3 B K L G P2 P3 P4 fuel batchLog i m1Start len : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else if len == 0 then true
  else
    let H := K + 1
    let lim := C <<< B
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let s2d := 2 * p + 2
    let rowSFull := fastStripes s2d p
    let rowS1Full := fastStripes (s2d + 1) p
    let T := C * 3 ^ (b - a) * (1 <<< (B - b))
    let bT := T.log2 + 1
    let w := p - bT
    let gGuard := findGuard bT T
    let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u0 >>> bT
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    let needA1 :=
      if gGuard ≤ bT then
        if 5 * (1 <<< (bT - gGuard)) + T ≤ u0 % (1 <<< bT) then 0 else 1
      else
        if T ≤ u0 % (1 <<< bT) then 0 else 1
    let tbl := buildGeomTable p w (p / 8 + 1)
    let sb1 := mkSmallBand D T bT gGuard u0 4 (min L 8)
    let sb2 := mkSmallBand D T bT gGuard u0 8 (min L 12)
    let pEven := (p % 2 == 0)
    let logC0 := (B - b) + (485 * (b + c3) + 305) / 306
    let maxS1 := P2 - a
    let maxS2 := P3 - a
    let maxS3 := P4 - a
    let inv := FullModulus.inverse (3 ^ (a + m1Start)) p (p.log2 + 1)
    let u1_0 := (inv <<< m1Start) &&& maskP
    decide (m1Start + len ≤ maxS1 + 1 ∧ 1 ≤ m1Start ∧
            3 ^ (a + m1Start) * u1_0 % M = (1 <<< m1Start) % M) &&
    loopM1Five wl a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
      T bT w aTop kDiff aShared needA1 gGuard
      u0 maxS2 maxS3 logC0 batchLog pEven tbl sb1 sb2 len m1Start u1_0

/-- Check one full group `i` (`0 ≤ i < G`). -/
def groupFive (wl : List ℕ) (C c3 B K L G P2 P3 P4 fuel batchLog i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    groupFiveHeader wl C c3 B K L G P2 P3 P4 fuel i &&
    groupFiveSlice wl C c3 B K L G P2 P3 P4 fuel batchLog i 1 (P2 - a)

/-- Per-`(i, m1)` header checking `u1` and Subcases `3c` and `3d` (for `m2`-slice sharding). -/
def groupFiveM1Header (wl : List ℕ) (C c3 B K L G P2 _P3 _P4 fuel i m1 : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let logC0 := (B - b) + (485 * (b + c3) + 305) / 306
    if logC0 < m1 + 1 then true
    else
      let H := K + 1
      let lim := C <<< B
      let D := H - b
      let p := D + L
      let M := 1 <<< p
      let maskP := M - 1
      let s2d := 2 * p + 2
      let rowSFull := fastStripes s2d p
      let rowS1Full := fastStripes (s2d + 1) p
      let T := C * 3 ^ (b - a) * (1 <<< (B - b))
      let bT := T.log2 + 1
      let w := p - bT
      let gGuard := findGuard bT T
      let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
      let aTop := u0 >>> bT
      let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
      let aShared := aTop >>> kDiff
      let needA1 :=
        if gGuard ≤ bT then
          if 5 * (1 <<< (bT - gGuard)) + T ≤ u0 % (1 <<< bT) then 0 else 1
        else
          if T ≤ u0 % (1 <<< bT) then 0 else 1
      let maxS1 := P2 - a
      let inv1 := FullModulus.inverse (3 ^ (a + m1)) p (p.log2 + 1)
      let u1 := (inv1 <<< m1) &&& maskP
      let g1max := logC0 - m1
      let x0 := (u0 + M - u1) &&& maskP
      let ok3c :=
        let l1hi := min (p - m1 - 1) g1max
        if l1hi == 0 then true
        else
          let v := (((1 <<< l1hi) - 1) <<< (p - l1hi)) <<< w
          checkBoth (x0 <<< w) v w aTop kDiff aShared needA1 ||
          (List.range l1hi).all fun idx =>
            let val := (u0 + M - ((x0 <<< (idx + 1)) &&& maskP)) &&& maskP
            rejectOrRecover wl a b lim K fuel T val
      let ok3d :=
        if p ≤ m1 + 2 then true
        else
          let n3d := p - m1 - 2
          let rowS := rowSFull &&& ((1 <<< (n3d * s2d)) - 1)
          let rowS1 := rowS1Full &&& ((1 <<< (n3d * (s2d + 1))) - 1)
          let rowMask := rowS * maskP
          let z := ((rowS * x0 + rowS1 * (u1 <<< 1)) &&& rowMask) <<< w
          let v := ((rowS1 * (((1 <<< n3d) - 1) <<< (p - n3d))) &&& rowMask) <<< w
          checkBoth z v w aTop kDiff aShared needA1 ||
          (List.range n3d).all fun i2 =>
            let d2 := i2 + 1
            let X := (x0 + ((u1 <<< d2) &&& maskP)) &&& maskP
            let lh := min (p - m1 - d2 - 1) g1max
            (List.range lh).all fun i1 =>
              let val := (u0 + M - ((X <<< (i1 + 1)) &&& maskP)) &&& maskP
              rejectOrRecover wl a b lim K fuel T val
      decide (1 ≤ m1 ∧ m1 ≤ maxS1 ∧ 3 ^ (a + m1) * u1 % M = (1 <<< m1) % M) &&
      ok3c && ok3d

/-- Check one contiguous `m2`-slice `[m2Start, m2Start + m2Len)` for fixed `(i, m1)`
so every single theorem can be capped at `≤ 0.8–1.0 Gb` (`≤ 8 GB` Peak RSS). -/
def groupFiveSliceM2 (wl : List ℕ) (C c3 B K L G P2 P3 P4 fuel batchLog i m1 m2Start m2Len : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else if m2Len == 0 then true
  else
    let logC0 := (B - b) + (485 * (b + c3) + 305) / 306
    if logC0 < m1 + 1 then true
    else
      let H := K + 1
      let lim := C <<< B
      let D := H - b
      let p := D + L
      let M := 1 <<< p
      let maskP := M - 1
      let s2d := 2 * p + 2
      let rowSFull := fastStripes s2d p
      let rowS1Full := fastStripes (s2d + 1) p
      let T := C * 3 ^ (b - a) * (1 <<< (B - b))
      let bT := T.log2 + 1
      let w := p - bT
      let gGuard := findGuard bT T
      let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
      let aTop := u0 >>> bT
      let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
      let aShared := aTop >>> kDiff
      let needA1 :=
        if gGuard ≤ bT then
          if 5 * (1 <<< (bT - gGuard)) + T ≤ u0 % (1 <<< bT) then 0 else 1
        else
          if T ≤ u0 % (1 <<< bT) then 0 else 1
      let tbl := buildGeomTable p w (p / 8 + 1)
      let sb1 := mkSmallBand D T bT gGuard u0 4 (min L 8)
      let sb2 := mkSmallBand D T bT gGuard u0 8 (min L 12)
      let pEven := (p % 2 == 0)
      let maxS1 := P2 - a
      let maxS2 := P3 - a
      let maxS3 := P4 - a
      let inv1 := FullModulus.inverse (3 ^ (a + m1)) p (p.log2 + 1)
      let u1 := (inv1 <<< m1) &&& maskP
      let s2_0 := m1 + m2Start
      let inv2 := FullModulus.inverse (3 ^ (a + s2_0)) p (p.log2 + 1)
      let u2_0 := (inv2 <<< s2_0) &&& maskP
      let g1max := logC0 - m1
      let x0 := (u0 + M - u1) &&& maskP
      let logC0_3m1 := (B - b) + (485 * (b + c3 + m1) + 305) / 306
      decide (1 ≤ m1 ∧ m1 ≤ maxS1 ∧ 1 ≤ m2Start ∧ m2Start + m2Len ≤ (maxS2 - m1) + 1 ∧
              3 ^ (a + m1) * u1 % M = (1 <<< m1) % M ∧
              3 ^ (a + s2_0) * u2_0 % M = (1 <<< s2_0) % M) &&
      loopM2Five wl a b c3 B D L lim K fuel p M maskP s2d rowSFull rowS1Full
        T bT w aTop kDiff aShared needA1 gGuard
        u0 u1 x0 m1 g1max logC0_3m1 maxS3 batchLog pEven tbl sb1 sb2
        m2Len m2Start u2_0

end FiveTile
