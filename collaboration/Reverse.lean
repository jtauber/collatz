import LastRun
import DescentTable

/-!
The forward bound forces a long odd run immediately before a small
landing. The backward bound rules it out regardless of the starting height.
-/
namespace Descent
open Cycles Terras Suffix

theorem short_landing {p y j : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (hl : p ≤ 10439860591) (ht : start y (j+1) < 2^64) : klen y j < 2645 := by
  obtain ⟨l,hlt,hd⟩ := landing (j:=j) hy hp hc
  by_contra! h
  exact sound (by decide) (by decide) table ht (by omega : l < 623*4096*4096)
    (dvd_trans (pow_dvd_pow _ h) hd)

/-- No reachability hypothesis. The 67-run candidate is eliminated. -/
theorem runs_ge_68_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 68 ≤ runs p x := by
  have hm := runs_ge_67_at_38 hx hp hc hnt
  by_contra! h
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
  have hy := least_odd (iterate_pos hx a) hmin
  have he := least_pred_even hp hper hmin
  have hnt' : ∀ i, T^[i] y ≠ 1 := by
    intro i
    unfold y
    rw [iter_add]
    exact hnt _
  have hn : runs p y = 67 := by
    unfold y
    rw [runs_rotate hc a]
    omega
  obtain ⟨ep,j,hk,ht⟩ := forced hy hp hper he hnt' hn
  have bound := short_landing hy hp hper ep.le (lt_trans ht (by decide))
  omega

#print axioms short_landing
#print axioms runs_ge_68_at_38
end Descent
