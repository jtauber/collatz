import Lean

/-!
# Fast Binary `Nat` Literal Loader

Reads a little-endian raw byte file at elaboration time and constructs a single
kernel `Nat` literal (`Expr.lit (.natVal n)`) via balanced divide-and-conquer
packing (`O(n log n)` instead of Lean's `O(n^2)` decimal/hex literal parser).
Completely untrusted: only produces an ordinary `Nat` literal constant whose
properties are subsequently checked by the Lean 4 kernel (`decide +kernel`).
-/

namespace Five122
open Lean Elab Term

private def packWords64 (values : Array Nat) : Nat := Id.run do
  let mut vals := values
  let mut width := 64
  for _ in [0 : values.size] do
    if vals.size ≤ 1 then break
    let mut dst := Array.mkEmpty ((vals.size + 1) / 2)
    for j in [0 : vals.size : 2] do
      let lo := vals[j]!
      let hi := vals[j + 1]?.getD 0
      dst := dst.push (lo + (hi <<< width))
    vals := dst
    width := 2 * width
  return vals[0]?.getD 0

elab "binNat% " path:str : term => do
  let bytes ← IO.FS.readBinFile path.getString
  let n := bytes.size
  let nWords := (n + 7) / 8
  let mut words : Array Nat := Array.mkEmpty nWords
  for w in [0 : nWords] do
    let base := w * 8
    let mut v : Nat := 0
    for k in [0 : 8] do
      let idx := base + k
      if idx < n then
        v := v ||| ((bytes.get! idx).toNat <<< (k * 8))
    words := words.push v
  return mkRawNatLit (packWords64 words)

end Five122
