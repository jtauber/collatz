import SinglePair
import Row28

/-!
Only the first exceptional pair can occur at 74 runs. A final coarse
row shrinks the 69-run forward budget below the required odd count.
-/
namespace Suffix
open Cycles Terras TripleCheck
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem runs_ge_75_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 75 ≤ runs p x := by
  by_contra! h
  obtain ⟨ep,ek⟩ := one_shape_75 hx hp hc hnt (by omega)
  obtain ⟨a, ha⟩ := exists_least hp hc
  let y := T^[a] x
  have hper : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hy : y%2=1 := least_odd (iterate_pos hx a) hmin
  have he := least_pred_even hp hper hmin
  have hu : Unreachable (2^38-1) y := (unreachable_of_reaches_one hx reach_38 hnt).shift a
  have hn : runs p y ≤ 74 := by
    unfold y
    rw [runs_rotate hc a]
    omega
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows sharedRows (v:=[(25909210,4)]) (joinRow row38_28 rfl)
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  exact exclude_first hy hp hper he hu hn env (by decide) (by decide +kernel) ep
    ((oddCount_rotate hc a).trans ek)

#print axioms runs_ge_75_at_38
end Suffix
