import Rows32
import Narrow32
import Narrow33

namespace Suffix
/- Preserve the first 31 pair rows, tighten the 32nd, then add a 33rd.
Use the inferred type to retain the literal table for kernel reduction. -/
set_option linter.defProp false in
def rows33 := extendRows deepRows (v:=[(64838980,15),(147591940,3),(219145558,8),(475462167,3)])
  (joinRow row38_30 (joinRow row38_31 (joinRow narrow32 (joinRow narrow33 rfl))))

set_option linter.defProp false in
def afterTen :=
  restart (restart (restart (restart (restart (restart (restart (restart (restart (restart rows33)))))))))

set_option linter.defProp false in
def afterFourteen := restart (restart (restart (restart afterTen)))

#print axioms rows33
end Suffix
