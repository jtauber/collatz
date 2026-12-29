import LongRows

/-!
Large-height rows with a separate kernel reduction per interval.
This bounds the live working set independently of the group count.
-/
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem peelGroup {B H G j : ℕ} (a : ok B H G j = true)
    (b : (List.range j).all (ok B H G) = true) :
    (List.range (j+1)).all (ok B H G) = true := by
  rw [List.range_succ, List.all_append,b]
  simpa using a

end Suffix
