import NineCert.Kernel
import NineCert.Loader

namespace NineCert

def sevenSorted : Nat := binNat% "NineCert/bin/seven_sorted.bin"
def presL7      : Nat := binNat% "NineCert/bin/presL7.bin"
def presR7      : Nat := binNat% "NineCert/bin/presR7.bin"
def tr7Offsets  : Nat := binNat% "NineCert/bin/tr7_offsets.bin"
def tr7Values   : Nat := binNat% "NineCert/bin/tr7_values.bin"
def presR53     : Nat := binNat% "NineCert/bin/presR53.bin"
def tr53Offsets : Nat := binNat% "NineCert/bin/tr53_offsets.bin"
def tr53Values  : Nat := binNat% "NineCert/bin/tr53_values.bin"

def tr7 : SplitTable := ⟨tr7Offsets, tr7Values, 59, mask59⟩
def tr53 : SplitTable := ⟨tr53Offsets, tr53Values, 57, mask57⟩

end NineCert
