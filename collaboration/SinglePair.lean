import ThreeShapes
import Row28
import Row29

/-!
Extending the single exceptional pair past the 74-run lower bound.
Use the mediant comparison, then change the entry point of the same
height table twice as the lower bound on K increases.
-/
namespace Suffix
open Cycles Terras Real Finset TripleCheck
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem deepRows : tableOK (306*49)
    (([(62,16),(93,80),(146,128),(233,96),(368,224),(589,112),
     (930,256),(1474,256),(2340,256),(3721,224),(5945,128),(9463,128),
     (15065,128),(23984,128),(38186,128),(60797,128),(96801,128),(156010,64),
     (251537,48),(409984,32),(672096,24)]
      ++ [(1226406,8),(1827255,32),(2949080,32),(4647329,64),(7433187,64),(11889038,64)]) ++ [(25909210,4),(42617943,6)]) = true := by
  exact extendRows sharedRows (v:=[(25909210,4),(42617943,6)])
    (joinRow row38_28 (joinRow row38_29 rfl))

theorem one_shape_76 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 76) :
    p = 10439860591 ∧ oddCount p x = 6586818670 := by
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  let y := T^[a] x
  have hc : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hu : Unreachable (2^38-1) y := (unreachable_of_reaches_one hx reach_38 hnt).shift a
  have hy0 : 0 < y := hu.1
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hr : runs p y ≤ 76 := by
    unfold y
    rwa [runs_rotate hcyc a]
  have hm := one_le_runs hy0 hp hc hmin
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := deepRows
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  rw [← oddCount_rotate hcyc a]
  change p = 10439860591 ∧ oddCount p y = 6586818670
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  rcases ShapeStep.at_start_three hy hp hc he hu (by omega) with hk | ⟨r,h1,h4,ep,ek⟩
  · -- The first mediant has scaled gap 1.51482. Two low positions cost 1.5.
    have hgap := tier_gap (d:=74) (b:=63) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) (Nat.two_pow_pos 134) hm hr hk
      (cap_of_table hy hN hu (restart (restart table)) (by decide +kernel)) (cap env (by decide +kernel))
    have hodd := one_le_oddCount hp hy
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
    have hg := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at hg
    have k1 : 137528045312 ≤ oddCount p y := by
      obtain ⟨_,u2,l3,_⟩ := log_brackets
      refine determinant_step (A:=114208327604) (B:=72057431991) (C:=103768467013)
        (D:=65470613321) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
        (sub_pos.mpr hg) ?_
      rw [show arcCharge (76-74) = 486 by decide +kernel] at hgap
      norm_num at hgap ⊢
      linarith only [hgap,hl,hh]
    have k2 := sharpen hy hp hc he hN hu hr k1 env
      76 217976794617 137528045312 1193652440098 753110839881
      (by decide +kernel) (by decide +kernel)
    have r2 := restart (restart table)
    have middle := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
      (by decide +kernel) (pair_tail hy hN hu r2)
    have k3 := sharpen hy hp hc he hN hu hr k2 middle
      76 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
      (by decide +kernel) (by decide +kernel)
    have k4 := advance hy hp hc he hN hu hr k3 r2
      76 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
      (by decide +kernel) (by decide +kernel)
    have hyN : 2^38 ≤ y := by
      have := hu.floor 0
      simp only [Function.iterate_zero_apply] at this
      omega
    have top := oddCount_lt (K1:=870121826425948596728844073) (a:=7) (b:=90)
      measureHyp hy0 hp hc hmin rfl (by omega) (by omega) (by decide +kernel)
      (cert_of_le hr hm (by decide +kernel))
    omega
  · by_cases h : r = 1
    · subst r
      exact ⟨by omega,by omega⟩
    exfalso
    have hk : 2*6586818670 ≤ oddCount p y := by omega
    have hg := sharp_gap (d:=68) hy hp hc he (by omega : 16 ≤ 2^38) hu (Nat.two_pow_pos 48)
      hm hr hk (cap env (by decide +kernel))
    rw [ek,ep,show arcCharge (76-68) = 1650 by decide +kernel] at hg
    have hr' : r = 2 ∨ r = 3 := by omega
    rcases hr' with rfl | rfl <;> norm_num at hg <;> linarith only [hl,hh,hg]

#print axioms one_shape_76

theorem one_shape_75 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 75) :
    p = 10439860591 ∧ oddCount p x = 6586818670 :=
  one_shape_76 hx hp hcyc hnt (by omega)

end Suffix
