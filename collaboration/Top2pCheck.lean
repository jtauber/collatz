import WindowCheck

/-!
# Fast 3-run kernel checker (`Top2p`)

Improvements over `WindowCheck`:
1. Hoist `u = 3^(-a) mod 2^p` once per group and step `c_{m+1}` in O(p) via
   `3 * c_{m+1} ≡ 2 * c_m [MOD 2^p]` instead of per-`m` powering and Newton inversion.
2. Replace `live` with MSB-first early-exit `liveTop` (zero `2^D - 1` mask allocations,
   zero shifts of the large packed `Nat`, instant return on `acc = 0`).
3. Share the top `w - kDiff` bits between `aTop` and `aTop - 1`.
4. Mask `validL` to `1 ≤ l < p - m` (eliminating group-0 `a = 1` fallbacks) and
   discharge `l ≥ p - m` once per group via a 1D pair test on `u`.
-/
namespace Top2p
open WindowTriple PackedTriple Suffix
set_option maxHeartbeats 20000000
set_option maxRecDepth 20000

/-- O(p) modular step: given `c < 2^p`, returns `c' < 2^p` with `3 * c' ≡ 2 * c [MOD 2^p]`. -/
def stepC (p maskP : ℕ) (pEven : Bool) (c : ℕ) : ℕ :=
  let r := c % 3
  let k := if r == 0 then 0 else if pEven then 3 - r else r
  let q := (c + (k <<< p)) / 3
  (q <<< 1) &&& maskP

/-- MSB-first early-exit binary window filter.
Bit `pos` of `liveTop u v n acc` is set iff `acc.testBit (pos + n)` and
`∀ i < n, u.testBit (pos + i) = v.testBit i`. -/
def liveTop (u v : ℕ) : ℕ → ℕ → ℕ
  | _, 0 => 0
  | 0, acc => acc
  | n + 1, acc =>
    let a1 := acc >>> 1
    let hit := a1 &&& u
    let next := if v.testBit n then hit else a1 - hit
    liveTop u v n next

/-- Check `aTop` and (when `needA1 ≠ 0`) `aTop - 1`, sharing their common top `w - kDiff` bits. -/
def checkBoth (z valid w aTop kDiff aShared needA1 : ℕ) : Bool :=
  let sh := liveTop z aShared (w - kDiff) valid
  if sh == 0 then true
  else
    liveTop z aTop kDiff sh == 0 &&
    (needA1 == 0 || liveTop z (aTop - 1) kDiff sh == 0)

/-- Packed 2D window filter over `1 ≤ d ≤ p - m` and `1 ≤ l < p - m`.
Both `z` and `validL` are left-shifted by `w` bits so lane `j = 0` never underflows
during `liveTop`'s `w` right-shifts even when `l > p - w`. -/
def clearTop (p M maskP m w aTop kDiff aShared needA1 u c : ℕ) : Bool :=
  let x := u + M - c
  let n := p - m
  let s := 2 * p + 2
  let mask := copies s maskP n
  let z := ((copies s x n + copies (s + 1) (c <<< 1) n) &&& mask) <<< w
  let validL := (copies s (((1 <<< (p - m - 1)) - 1) <<< (m + 1)) n) <<< w
  decide (m + 1 < p) && checkBoth z validL w aTop kDiff aShared needA1

/-- Check `rem` consecutive middle lengths starting at `(m, p3 = 3^m, c = c_m)`. -/
def loopTop (p M maskP D L T w aTop kDiff aShared needA1 u base rhs : ℕ) (pEven : Bool) :
    ℕ → ℕ → ℕ → ℕ → Bool
  | 0, _, _, _ => true
  | rem + 1, m, p3, c =>
    let ok :=
      if p3 * base < rhs then true
      else
        (clearTop p M maskP m w aTop kDiff aShared needA1 u c && small T D L u c) ||
          shifts T D L m u c
    ok && loopTop p M maskP D L T w aTop kDiff aShared needA1 u base rhs pEven
      rem (m + 1) (3 * p3) (stepC p maskP pEven c)

/-- Once-per-group invariant and 1D pair check (shared by `groupTop` and `groupTopSlice`). -/
def groupTopHeader (B H L G P i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let w := p - (T.log2 + 1)
    let u := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u >>> (p - w)
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    decide (P - a ≤ D ∧ 0 < w ∧ w ≤ p ∧ 1 < aTop ∧ kDiff ≤ w ∧
      T < (1 <<< (p - w)) ∧ (aTop - 1) >>> kDiff = aShared ∧
      u < M ∧ 3 ^ a * u % M = 1 % M) &&
    -- Discharges all `l ≥ p - m` (where `c * 2^l ≡ 0 [MOD 2^p]`) once per group.
    (List.range p).all (fun l =>
      decide (T < (u + (M - u) * (1 <<< (l + 1))) &&& maskP))

/-- Check one contiguous `m`-slice `[mStart, mStart + len)` inside group `i`.
Used to keep Peak RSS bounded for tall triples (`B ≥ 3,000`). -/
def groupTopSlice (B H L G P i mStart len : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else if len == 0 then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let w := p - (T.log2 + 1)
    let u := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u >>> (p - w)
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    let needA1 := if T ≤ u % (1 <<< (p - w)) then 0 else 1
    let base := 3 ^ b * (1 <<< (B - b)) + 1
    let rhs := 1 <<< (D + 1)
    let pEven := (p % 2 == 0)
    let inv := FullModulus.inverse (3 ^ (a + mStart)) p (p.log2 + 1)
    let c0 := (inv <<< mStart) &&& maskP
    decide (mStart + len ≤ D + 1 ∧ 3 ^ (a + mStart) * c0 % M = (1 <<< mStart) % M) &&
    loopTop p M maskP D L T w aTop kDiff aShared needA1 u base rhs pEven
      len mStart (3 ^ mStart) c0

/-- Check one full bucket `[a, b]` of first odd-run lengths. -/
def groupTop (B H L G P i : ℕ) : Bool :=
  let a := i * B / G + 1
  let b := (i + 1) * B / G
  if b < a then true
  else
    let D := H - b
    let p := D + L
    let M := 1 <<< p
    let maskP := M - 1
    let T := 3 ^ (b - a) * (1 <<< (B - b))
    let w := p - (T.log2 + 1)
    let u := FullModulus.inverse (3 ^ a) p (p.log2 + 1)
    let aTop := u >>> (p - w)
    let kDiff := (aTop ^^^ (aTop - 1)).log2 + 1
    let aShared := aTop >>> kDiff
    let needA1 := if T ≤ u % (1 <<< (p - w)) then 0 else 1
    let base := 3 ^ b * (1 <<< (B - b)) + 1
    let rhs := 1 <<< (D + 1)
    let pEven := (p % 2 == 0)
    groupTopHeader B H L G P i &&
    loopTop p M maskP D L T w aTop kDiff aShared needA1 u base rhs pEven
      (P - a) 1 3 (stepC p maskP pEven u)

end Top2p
