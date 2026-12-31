import Std
set_option maxHeartbeats 0
def lgAux : Nat → Nat → Nat → Nat
  | 0, m, acc => acc + (if 2 ≤ m then 1 else 0)
  | k+1, m, acc => if m >>> 2^k = 0 then lgAux k m acc else lgAux k (m >>> 2^k) (acc + 2^k)
/-- `Nat.log2` via binary search with shifts (valid for n < 2^(2^41)). -/
def lg (n : Nat) : Nat := lgAux 41 n 0
example : lg (3^48390) = 76696 := by decide +kernel
example : lg (3^4839000) = 7669633 := by decide +kernel
example : lg 1 = 0 ∧ lg 2 = 1 ∧ lg 3 = 1 ∧ lg 4 = 2 ∧ lg 0 = 0 := by decide +kernel
