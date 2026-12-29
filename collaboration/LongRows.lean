import Envelopes

/-!
Large rows use eight groups. Setting the width from the exact bit length
of the widest group keeps the final mask close to 28 bits.
-/
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

def endHeight : ℕ → List (ℕ × ℕ) → ℕ
  | h, [] => h
  | h, (H,_)::hs => endHeight (h+179*(H-1)-610) hs

theorem extendRows {h : ℕ} {u v : List (ℕ × ℕ)} (hu : tableOK h u = true)
    (hv : tableOK (endHeight h u) v = true) : tableOK h (u ++ v) = true := by
  induction u generalizing h with
  | nil => exact hv
  | cons pair u ih =>
    obtain ⟨H,G⟩ := pair
    rw [tableOK, Bool.and_eq_true] at hu
    exact joinRow hu.1 (ih hu.2 hv)

theorem more38_1 : row 1023585 1226406 8 = true := by decide +kernel
#print axioms more38_1
theorem more28_1 : row 769706 922228 8 = true := by decide +kernel
#print axioms more28_1
end Suffix
