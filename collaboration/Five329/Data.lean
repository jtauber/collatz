import Five329.Kernel
import Five329.Loader

namespace Five329
open Collatz.FourRise

def invNat    : Nat := binNat% "Five329/bin/inv.bin"
def bloom1    : Nat := binNat% "Five329/bin/bloom1.bin"
def bloom2    : Nat := binNat% "Five329/bin/bloom2.bin"
def bloom3    : Nat := binNat% "Five329/bin/bloom3.bin"
def bloom4    : Nat := binNat% "Five329/bin/bloom4.bin"
def bloom5    : Nat := binNat% "Five329/bin/bloom5.bin"
def presRNat  : Nat := binNat% "Five329/bin/presR.bin"
def trPresent : Nat := binNat% "Five329/bin/tr_present.bin"
def trOffsets : Nat := binNat% "Five329/bin/tr_offsets.bin"
def trValues  : Nat := binNat% "Five329/bin/tr_values.bin"

def bloomL : Bloom5 := { b1 := bloom1, b2 := bloom2, b3 := bloom3, b4 := bloom4, b5 := bloom5 }
def tableR : TableR :=
  { dat := { inv := invNat, present := trPresent, offsets := trOffsets, values := trValues, drop := 2 },
    presR := presRNat }

end Five329
