import Incoming
import Row23
import Row24

/-!
For the unique possible pair through 69 runs, attach the incoming run
to a forward interval. This gives 65 high positions and at most four others.
-/
namespace Suffix
open Cycles Terras Real TripleCheck Finset
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem exclude_first {y p n : ℕ} {f : ℕ → ℕ} (hy : y%2=1)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hu : Unreachable (2^38-1) y) (hn : runs p y ≤ n)
    (env : Envelope y 48 f) (hn' : 12 ≤ n ∧ n ≤ 74)
    (test : 2644 + f (n-4-1) + (2644 + f (n/2-1)) < 6586818670)
    (ep : p = 10439860591) (ek : oddCount p y = 6586818670) : False := by
  have g := incoming_gap (d:=n-4) hy hp hc he (by omega : 16 ≤ 2^38) hu hn
    (by omega) ep.le (by decide) env (by rw [ek]; exact test)
  rw [ek,ep,show n-(n-4)=4 by omega,show arcCharge 4 = 874 by decide +kernel] at g
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  have hn4 : (↑(n-4:ℕ):ℝ) ≤ 70 := by exact_mod_cast (show n-4 ≤ 70 by omega)
  norm_num at g
  linarith only [g,hl,hh,hn4]

theorem runs_ge_70_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 70 ≤ runs p x := by
  by_contra! h
  obtain ⟨ep,ek⟩ := one_shape hx hp hc hnt (by omega)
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
  have hn : runs p y ≤ 69 := by
    unfold y
    rw [runs_rotate hc a]
    omega
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows rows38 (v:=[(1226406,8),(1827255,32),(2949080,32)])
    (joinRow more38_1 (joinRow next38 (joinRow last38 rfl)))
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  exact exclude_first hy hp hper he hu hn env (by decide) (by decide +kernel) ep
    ((oddCount_rotate hc a).trans ek)

#print axioms runs_ge_70_at_38
end Suffix
