import Five202.Kernel
import Five202.Loader

namespace Five202

def invNat    : Nat := binNat% "Five202/bin/inv.bin"
def bloomB1   : Nat := binNat% "Five202/bin/b1.bin"
def bloomB2   : Nat := binNat% "Five202/bin/b2.bin"
def bloomB3   : Nat := binNat% "Five202/bin/b3.bin"
def bloomB4   : Nat := binNat% "Five202/bin/b4.bin"
def bloomB5   : Nat := binNat% "Five202/bin/b5.bin"
def bloomL    : Bloom5 := ⟨bloomB1, bloomB2, bloomB3, bloomB4, bloomB5⟩
def presRNat  : Nat := binNat% "Five202/bin/presR.bin"
def trPresent : Nat := binNat% "Five202/bin/tr_present.bin"
def trOffsets : Nat := binNat% "Five202/bin/tr_offsets.bin"
def trValues  : Nat := binNat% "Five202/bin/tr_values.bin"
def trData    : Collatz.FourRise.Data := ⟨invNat, trPresent, trOffsets, trValues, 2⟩
def tableR    : TableR := ⟨trData, presRNat⟩

end Five202
