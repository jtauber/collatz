import GroupTable
import GroupSound

namespace TripleCheck
theorem upper131 : Upper 131 152 := by
  intro y j hy hs
  have hp := Nat.le_of_lt_succ (FullModulus.two_runs pair131 hy hs)
  exact Nat.le_of_lt_succ (grouped_sound hy hs (by decide) hp grouped131)
#print axioms upper131
end TripleCheck
