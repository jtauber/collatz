import Five122.Kernel
import Five122.Loader

namespace Five122

def invNat    : Nat := binNat% "Five122/bin/inv.bin"
def bloomB1   : Nat := binNat% "Five122/bin/b1.bin"
def bloomB2   : Nat := binNat% "Five122/bin/b2.bin"
def bloomB3   : Nat := binNat% "Five122/bin/b3.bin"
def bloomB4   : Nat := binNat% "Five122/bin/b4.bin"
def bloomB5   : Nat := binNat% "Five122/bin/b5.bin"
def bloomL    : Bloom5 := ⟨bloomB1, bloomB2, bloomB3, bloomB4, bloomB5⟩
def presRNat  : Nat := binNat% "Five122/bin/presR.bin"
def trPresent : Nat := binNat% "Five122/bin/tr_present.bin"
def trOffsets : Nat := binNat% "Five122/bin/tr_offsets.bin"
def trValues  : Nat := binNat% "Five122/bin/tr_values.bin"
def trData    : Collatz.FourRise.Data := ⟨invNat, trPresent, trOffsets, trValues, 2⟩
def tableR    : TableR := ⟨trData, presRNat⟩

end Five122
