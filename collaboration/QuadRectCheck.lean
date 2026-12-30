import Top2pCheck

/-!
# Fast 4-run kernel checker (`WindowQuadRect`)

Checks 4 consecutive odd runs via a 3-multiply 2D rectangle builder + 1-multiply
exact per-column `valid` mask (`triAuxSafe`) + hoisted 2D `smallQuadRect` +
MSB-first early-exit `liveTop` (with `<<< w` shift so lane `(0, 0)` never underflows).
Supports both whole-group checks (`groupQuadRect`) and `m1`-slice sharding
(`groupQuadHeader` + `groupQuadSlice`) for RSS control at `B ≥ 200`.
-/
namespace QuadRect
open Top2p PackedTriple WindowTriple Suffix
set_option maxHeartbeats 800000000
set_option maxRecDepth 20000

/-- O(log n) doubling builder for `PackedTriple.stripes w n` (structural recursion on fuel). -/
def stripesAux (w : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | _, 0 => 0
  | _, 1 => 1
  | fuel + 1, n =>
    let k := n / 2
    let a := stripesAux w fuel k
    let b := a + (a <<< (k * w))
    if n % 2 == 0 then b else 1 + (b <<< w)

/-- Unbounded O(log n) doubling stripe builder (`fastStripes w n = PackedTriple.stripes w n`). -/
def fastStripes (w n : ℕ) : ℕ :=
  stripesAux w (n.log2 + 1) n

/-- O(log n) upper-triangle unit-bit mask builder for `n` rows (`r2 < n`) of `D3` columns (`r3 < D3`),
spacing `s` per column, `W = D3 * s` per row: returns `(tri, colW)` where `colW = stripes W n`
and `tri` has bit `r2 * W + r3 * s` set iff `r2 < n ∧ r3 < D3 ∧ r2 < r3`. -/
def triAuxSafe (s W D3 row1 : ℕ) : ℕ → ℕ → (ℕ × ℕ)
  | 0, _ => (0, 0)
  | _, 0 => (0, 0)
  | _, 1 => ((row1 <<< s) &&& row1, 1)
  | fuel + 1, n =>
    let h := n / 2
    let (th, ch) := triAuxSafe s W D3 row1 fuel h
    let keepCols := row1 &&& ((1 <<< ((D3 - h) * s)) - 1)
    let tBot := (th &&& (ch * keepCols)) <<< (h * s)
    let t2 := th + (tBot <<< (h * W))
    let c2 := ch + (ch <<< (h * W))
    if n % 2 == 0 then (t2, c2)
    else
      let lastRow := (row1 <<< ((2 * h + 1) * s)) &&& row1
      (t2 + (lastRow <<< (2 * h * W)), c2 + (1 <<< (2 * h * W)))

/-- Exact fallback for small total shift `3 ≤ q3 < L` (checked modulo `2^(D + q3)`). -/
def smallQuadExact (D L T u0 u1 u2 : ℕ) : Bool :=
  let M := 1 <<< (D + L)
  let d1 := u1 + M - u0
  let d2 := u2 + M - u1
  (List.range (L - 3)).all fun j3 =>
    let q3 := j3 + 3
    let maskE := (1 <<< (D + q3)) - 1
    let base3 := (u0 + M - ((u2 <<< q3) &&& maskE)) &&& maskE
    (List.range (q3 - 2)).all fun j2 =>
      let q2 := j2 + 2
      let base2 := (base3 + ((d2 <<< q2) &&& maskE)) &&& maskE
      (List.range (q2 - 1)).all fun j1 =>
        let q1 := j1 + 1
        let val := (base2 + ((d1 <<< q1) &&& maskE)) &&& maskE
        decide (val == 0 || T < val)

/-- Hoisted 3-multiply 2D rectangle prefilter for `3 ≤ q3 < L` (modulus `2^(D + 3)`),
with exact fallback to `smallQuadExact`. Both `z` and `smValid` are left-shifted by `wSm`. -/
def smallQuadRect (D L T wSm aSm kSm aSmSh needA1Sm maskSm
    rowSsm rowS1sm colWsm colW1sm maskRectSm smValid u0 u1 u2 : ℕ) (useSm : Bool) : Bool :=
  if !useSm then smallQuadExact D L T u0 u1 u2
  else
    let eSm := D + 3
    let Msm := 1 <<< eSm
    let x0 := (u0 + Msm - (u1 &&& maskSm)) &&& maskSm
    let x1 := (u1 + Msm - (u2 &&& maskSm)) &&& maskSm
    let u2m := u2 &&& maskSm
    let raw := colWsm * (rowSsm * x0 + rowS1sm * (u2m <<< 1)) + colW1sm * (rowSsm * (x1 <<< 1))
    let z := (raw &&& maskRectSm) <<< wSm
    if checkBoth z smValid wSm aSm kSm aSmSh needA1Sm then true
    else smallQuadExact D L T u0 u1 u2

/-- Exact fallback for Subcase 2e (`s2 + q2 < p ≤ s2 + q3`). -/
def exact2e (p maskP T u0 u1 u2 s2 d2max g1max : ℕ) : Bool :=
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
      decide (val == 0 || T < val)

/-- Exact fallback for Subcase 2f (`s2 + q3 < p`). -/
def exact2f (p maskP T u0 u1 u2 s2 d2max d3max g1max : ℕ) : Bool :=
  let M := 1 <<< p
  let x0 := (u0 + M - u1) &&& maskP
  let x1 := (u1 + M - u2) &&& maskP
  (List.range (min (p - s2 - 3) d2max)).all fun i2 =>
    let d2 := i2 + 1
    let base := (x0 + ((x1 <<< d2) &&& maskP)) &&& maskP
    let d3hi := min (p - s2 - 2) d3max
    (List.range (d3hi - d2)).all fun i3 =>
      let d3 := d2 + 1 + i3
      let X := (base + ((u2 <<< d3) &&& maskP)) &&& maskP
      let l1hi := min (p - s2 - d3 - 1) g1max
      (List.range l1hi).all fun i1 =>
        let l1 := i1 + 1
        let val := (u0 + M - ((X <<< l1) &&& maskP)) &&& maskP
        decide (val == 0 || T < val)

/-- 1D packed window prefilter for Subcase 2e with exact per-lane `l1 ≤ p - s2 - d2 - 1`. -/
def check2eRect (p maskP s rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 s2 d2hi : ℕ) : Bool :=
  if d2hi == 0 then true
  else
    let rowS := rowSFull &&& ((1 <<< (d2hi * s)) - 1)
    let rowS1 := rowS1Full &&& ((1 <<< (d2hi * (s + 1))) - 1)
    let rowMask := rowS * maskP
    let z := ((rowS * x0 + rowS1 * (x1 <<< 1)) &&& rowMask) <<< w
    let l1hi0 := p - s2 - 2
    let vUnit := ((1 <<< l1hi0) - 1) <<< (p - l1hi0)
    let valid := ((rowS1 * vUnit) &&& rowMask) <<< w
    checkBoth z valid w aTop kDiff aShared needA1

/-- 3-multiply 2D rectangle prefilter for Subcase 2f with exact per-column `l1 ≤ p - s2 - d3 - 1`. -/
def check2fRect (p maskP s rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 u2 s2 d2hi d3hi : ℕ) : Bool :=
  if d2hi == 0 || d3hi ≤ 1 then true
  else
    let rowS := rowSFull &&& ((1 <<< (d3hi * s)) - 1)
    let rowS1 := rowS1Full &&& ((1 <<< (d3hi * (s + 1))) - 1)
    let W := d3hi * s
    let (tri, colW) := triAuxSafe s W d3hi rowS (d2hi.log2 + 1) d2hi
    let colW1 := fastStripes (W + 1) d2hi
    let raw := colW * (rowS * x0 + rowS1 * (u2 <<< 1)) + colW1 * (rowS * (x1 <<< 1))
    let z := (raw &&& (colW * (rowS * maskP))) <<< w
    let l1hi0 := p - s2 - 2
    let vUnit := ((1 <<< l1hi0) - 1) <<< (p - l1hi0)
    let valid := ((colW * (rowS1 * vUnit)) &&& (tri * maskP)) <<< w
    checkBoth z valid w aTop kDiff aShared needA1

/-- Inner loop over `m2` (stepping `u2` in O(p) via `stepC`). -/
def loopM2R (B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
    wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
    u0 u1 m1 g1max logC0_3m1 b : ℕ) (pEven useSm : Bool) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | rem + 1, m2, u2 =>
    let s2 := m1 + m2
    let g2max := logC0_3m1 + 1 - s2
    let logC0_3s2 := (B - b) + (485 * (b + s2) + 305) / 306
    let g3max := logC0_3s2 + 2 - D
    let ok :=
      if logC0_3m1 + 1 < s2 + 2 || logC0_3s2 + 2 < D + 3 then true
      else
        let smOk := smallQuadRect D L T wSm aSm kSm aSmSh needA1Sm maskSm
                      rowSsm rowS1sm colWsm colW1sm maskRectSm smValid u0 u1 u2 useSm
        let x0 := (u0 + M - u1) &&& maskP
        let x1 := (u1 + M - u2) &&& maskP
        let d2e := if p > s2 + 2 then min (p - s2 - 2) (g2max - 1) else 0
        let d3hi := if p > s2 + 2 then min (p - s2 - 2) (g3max - 1) else 0
        let d2f := if d3hi > 1 then min (d3hi - 1) (g2max - 1) else 0
        let eOk :=
          check2eRect p maskP s rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 s2 d2e ||
          exact2e p maskP T u0 u1 u2 s2 (g2max - 1) g1max
        let fOk :=
          check2fRect p maskP s rowSFull rowS1Full w aTop kDiff aShared needA1 x0 x1 u2 s2 d2f d3hi ||
          exact2f p maskP T u0 u1 u2 s2 (g2max - 1) (g3max - 1) g1max
        smOk && eOk && fOk
    ok && loopM2R B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
      wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
      u0 u1 m1 g1max logC0_3m1 b pEven useSm rem (m2 + 1) (stepC p maskP pEven u2)

/-- Outer loop over `m1` (checking Subcases 2c, 2d and calling `loopM2R`, stepping `u1` via `stepC`). -/
def loopM1R (B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
    wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
    u0 b maxS logC0 : ℕ) (pEven useSm : Bool) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | rem + 1, m1, u1 =>
    if logC0 < m1 + 1 then true
    else
      let g1max := logC0 - m1
      let x0 := (u0 + M - u1) &&& maskP
      let ok2c :=
        let l1hi := min (p - m1 - 1) g1max
        if l1hi == 0 then true
        else
          let v := (((1 <<< l1hi) - 1) <<< (p - l1hi)) <<< w
          checkBoth (x0 <<< w) v w aTop kDiff aShared needA1 ||
          (List.range l1hi).all (fun i =>
            let val := (u0 + M - ((x0 <<< (i + 1)) &&& maskP)) &&& maskP
            decide (val == 0 || T < val))
      let ok2d :=
        if p ≤ m1 + 2 then true
        else
          let n2d := p - m1 - 2
          let rowS := rowSFull &&& ((1 <<< (n2d * s)) - 1)
          let rowS1 := rowS1Full &&& ((1 <<< (n2d * (s + 1))) - 1)
          let rowMask := rowS * maskP
          let z := ((rowS * x0 + rowS1 * (u1 <<< 1)) &&& rowMask) <<< w
          let v := ((rowS1 * (((1 <<< n2d) - 1) <<< (p - n2d))) &&& rowMask) <<< w
          checkBoth z v w aTop kDiff aShared needA1 ||
          (List.range n2d).all (fun i2 =>
            let d2 := i2 + 1
            let X := (x0 + ((u1 <<< d2) &&& maskP)) &&& maskP
            let lh := min (p - m1 - d2 - 1) g1max
            (List.range lh).all fun i1 =>
              let val := (u0 + M - ((X <<< (i1 + 1)) &&& maskP)) &&& maskP
              decide (val == 0 || T < val))
      let logC0_3m1 := (B - b) + (485 * (b + m1) + 305) / 306
      let m2cnt := maxS - m1
      let okM2 :=
        loopM2R B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
          wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
          u0 u1 m1 g1max logC0_3m1 b pEven useSm m2cnt 1 (stepC p maskP pEven u1)
      ok2c && ok2d && okM2 &&
      loopM1R B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
        wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
        u0 b maxS logC0 pEven useSm rem (m1 + 1) (stepC p maskP pEven u1)

/-- Once-per-group invariant + Subcases 2a and 2b (shared by `groupQuadRect` and `groupQuadSlice`). -/
def groupQuadHeader (B H L G P3 i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let bT := T.log2 + 1
    let w := p - bT
    let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u0 >>> bT
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    decide (P3 - a ≤ p ∧ bT ≤ p ∧ 0 < w ∧ w ≤ p ∧ 1 < aTop ∧ kDiff ≤ w ∧
      T < (1 <<< D) ∧ T < (1 <<< bT) ∧ (aTop - 1) >>> kDiff = aShared ∧
      u0 < M ∧ 3 ^ a * u0 % M = 1 % M ∧ T < u0) &&
    -- Discharges Subcase 2b (`1 ≤ q1 < p` with `m1 + q1 ≥ p`) once per group.
    (List.range (p - 1)).all (fun j =>
      let val := (u0 + M - ((u0 <<< (j + 1)) &&& maskP)) &&& maskP
      decide (val == 0 || T < val))

/-- Decide whether the hoisted 2D `smallQuadRect` prefilter can be safely used for this group. -/
def quadUseSm (D L bT u0 : ℕ) : Bool :=
  let eSm := D + 3
  let wSm := eSm - bT
  let maskSm := (1 <<< eSm) - 1
  let aSm := (u0 &&& maskSm) >>> bT
  let kSm := if aSm > 1 then (aSm ^^^ (aSm - 1)).log2 + 1 else 1
  let aSmSh := aSm >>> kSm
  decide (3 < L ∧ L ≤ eSm + 2 ∧ bT ≤ eSm ∧ 8 ≤ wSm ∧ wSm ≤ eSm ∧
    1 < aSm ∧ kSm ≤ wSm ∧ (aSm - 1) >>> kSm = aSmSh)

/-- Check one contiguous `m1`-slice `[m1Start, m1Start + len)` inside group `i`. -/
def groupQuadSlice (B H L G P3 i m1Start len : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else if len == 0 then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let s := 2 * p + 2
    let rowSFull := fastStripes s p
    let rowS1Full := fastStripes (s + 1) p
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let bT := T.log2 + 1
    let w := p - bT
    let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u0 >>> bT
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    let needA1 := if T ≤ u0 % (1 <<< bT) then 0 else 1
    let eSm := D + 3
    let wSm := eSm - bT
    let maskSm := (1 <<< eSm) - 1
    let aSm := (u0 &&& maskSm) >>> bT
    let kSm := if aSm > 1 then (aSm ^^^ (aSm - 1)).log2 + 1 else 1
    let aSmSh := aSm >>> kSm
    let needA1Sm := needA1
    let useSm := quadUseSm D L bT u0
    let sSm := 2 * eSm + 2
    let d3sm := L - 2
    let d2sm := L - 3
    let Wsm := d3sm * sSm
    let rowSsm := if useSm then fastStripes sSm d3sm else 0
    let rowS1sm := if useSm then fastStripes (sSm + 1) d3sm else 0
    let (triSm, colWsm) := if useSm then triAuxSafe sSm Wsm d3sm rowSsm (d2sm.log2 + 1) d2sm else (0, 0)
    let colW1sm := if useSm then fastStripes (Wsm + 1) d2sm else 0
    let maskRectSm := colWsm * (rowSsm * maskSm)
    let l1sm := L - 3
    let smValid := (triSm * (((1 <<< l1sm) - 1) <<< (eSm - l1sm))) <<< wSm
    let pEven := (p % 2 == 0)
    let logC0 := (B - b) + (485 * b + 305) / 306
    let maxS := P3 - a
    let inv := FullModulus.inverse (3 ^ (a + m1Start)) p (p.log2 + 1)
    let u1_0 := (inv <<< m1Start) &&& maskP
    decide (m1Start + len ≤ maxS ∧ 3 ^ (a + m1Start) * u1_0 % M = (1 <<< m1Start) % M) &&
    loopM1R B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
      wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
      u0 b maxS logC0 pEven useSm len m1Start u1_0

/-- Check one full bucket `[a, b]` of first odd-run lengths for a 4-run cap `H - 1`. -/
def groupQuadRect (B H L G P3 i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let s := 2 * p + 2
    let rowSFull := fastStripes s p
    let rowS1Full := fastStripes (s + 1) p
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let bT := T.log2 + 1
    let w := p - bT
    let u0 := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u0 >>> bT
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    let needA1 := if T ≤ u0 % (1 <<< bT) then 0 else 1
    let eSm := D + 3
    let wSm := eSm - bT
    let maskSm := (1 <<< eSm) - 1
    let aSm := (u0 &&& maskSm) >>> bT
    let kSm := if aSm > 1 then (aSm ^^^ (aSm - 1)).log2 + 1 else 1
    let aSmSh := aSm >>> kSm
    let needA1Sm := needA1
    let useSm := quadUseSm D L bT u0
    let sSm := 2 * eSm + 2
    let d3sm := L - 2
    let d2sm := L - 3
    let Wsm := d3sm * sSm
    let rowSsm := if useSm then fastStripes sSm d3sm else 0
    let rowS1sm := if useSm then fastStripes (sSm + 1) d3sm else 0
    let (triSm, colWsm) := if useSm then triAuxSafe sSm Wsm d3sm rowSsm (d2sm.log2 + 1) d2sm else (0, 0)
    let colW1sm := if useSm then fastStripes (Wsm + 1) d2sm else 0
    let maskRectSm := colWsm * (rowSsm * maskSm)
    let l1sm := L - 3
    let smValid := (triSm * (((1 <<< l1sm) - 1) <<< (eSm - l1sm))) <<< wSm
    let pEven := (p % 2 == 0)
    let logC0 := (B - b) + (485 * b + 305) / 306
    let maxS := P3 - a
    groupQuadHeader B H L G P3 i &&
    loopM1R B D L p M maskP s rowSFull rowS1Full T w aTop kDiff aShared needA1
      wSm aSm kSm aSmSh needA1Sm maskSm rowSsm rowS1sm colWsm colW1sm maskRectSm smValid
      u0 b maxS logC0 pEven useSm (maxS - 1) 1 (stepC p maskP pEven u0)

end QuadRect
