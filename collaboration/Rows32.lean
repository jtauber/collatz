import No77
import Row31
import Row32

namespace Suffix
/-- The extra three pairs after the original 29. The resulting proof
term carries the actual list of all 32 rows in its inferred type. -/
def rows32 := extendRows deepRows (v:=[(64838980,15),(147591940,3),(327859001,2)])
  (joinRow row38_30 (joinRow row38_31 (joinRow row38_32 rfl)))

#print axioms rows32
end Suffix
