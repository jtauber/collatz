import Lean

/-!
# Untrusted Binary-to-`Nat` Literal Elaborator (`NineCert.Loader`)

Reads a raw little-endian binary file at elaboration time and returns an ordinary kernel
`Nat` literal (`Expr.lit (.natVal n)`). Completely untrusted: emits only raw `Nat` literals
in `NineCert.Data`, and every mathematical property is subsequently checked by Lean's kernel.
-/

namespace NineCert

open Lean Elab Term

private partial def packWords64 (bs : ByteArray) (lo hi : Nat) : Nat :=
  let len := hi - lo
  if len == 0 then 0
  else if len == 1 then
    let off := lo * 8
    let b0 := bs.get! off |>.toNat
    let b1 := bs.get! (off + 1) |>.toNat
    let b2 := bs.get! (off + 2) |>.toNat
    let b3 := bs.get! (off + 3) |>.toNat
    let b4 := bs.get! (off + 4) |>.toNat
    let b5 := bs.get! (off + 5) |>.toNat
    let b6 := bs.get! (off + 6) |>.toNat
    let b7 := bs.get! (off + 7) |>.toNat
    b0 ||| (b1 <<< 8) ||| (b2 <<< 16) ||| (b3 <<< 24) |||
    (b4 <<< 32) ||| (b5 <<< 40) ||| (b6 <<< 48) ||| (b7 <<< 56)
  else
    let mid := lo + len / 2
    let lowVal := packWords64 bs lo mid
    let highVal := packWords64 bs mid hi
    lowVal ||| (highVal <<< ((mid - lo) * 64))

private def bytesToNatLE (bs : ByteArray) : Nat :=
  let n := bs.size
  let fullWords := n / 8
  let rem := n % 8
  let base := packWords64 bs 0 fullWords
  let tail := Id.run do
    let mut acc : Nat := 0
    for k in [0:rem] do
      acc := acc ||| ((bs.get! (fullWords * 8 + k)).toNat <<< (k * 8))
    return acc
  base ||| (tail <<< (fullWords * 64))

elab "binNat% " path:str : term => do
  let bs ← IO.FS.readBinFile path.getString
  let n := bytesToNatLE bs
  return mkRawNatLit n

end NineCert
