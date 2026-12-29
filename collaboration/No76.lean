import Row30
import TwoLandings

/-!
Two routes to a 77-run bound. The first explains exactly what the external
search needs to exclude. The second uses a stronger forward bound and is
independent of the external computation.
-/
namespace Suffix
open Cycles Terras Real TripleCheck Finset LandingFilter
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

def NoWord76 : Prop :=
  ∀ m i b : ℕ, 1 ≤ m → m < 51 → 1 ≤ i → i < 3675*1048576-20 →
    391 ≤ b → b ≤ 3674 → ¬ wordHit m i b

/-- This conditional statement connects the exact ranges of search96.c
to arbitrary starting points, including those inside a run. -/
theorem runs_ge_77_if_no_word (clear : NoWord76)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 77 ≤ runs p x := by
  by_contra! h
  have hn : runs p x = 76 := by
    have := runs_ge_76_at_38 hx hp hc hnt
    omega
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
  have hnt' : ∀ i, T^[i] y ≠ 1 := by
    intro i
    unfold y
    rw [iter_add]
    exact hnt (a+i)
  obtain ⟨m,i,b,h1,h2,h3,h4,h5,h6,match'⟩ :=
    match76 hy hp hper he hnt' ((runs_rotate hc a).trans hn)
  exact clear m i b h1 h2 h3 h4 h5 h6 match'

#print axioms runs_ge_77_if_no_word

/-- The extra pair row lowers the cost of 71 runs sufficiently to
force 72 consecutive high starts. This proof needs no search premise. -/
theorem runs_ge_77_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 77 ≤ runs p x := by
  by_contra! h
  obtain ⟨ep,ek⟩ := one_shape_76 hx hp hc hnt (by omega)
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
  have hn : runs p y ≤ 76 := by
    unfold y
    rw [runs_rotate hc a]
    omega
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have ey := (oddCount_rotate hc a).trans ek
  have g := incoming_gap (d:=72) hy hp hper he (by omega : 16 ≤ 2^38) hu hn
    (by decide) ep.le (by decide) env (by rw [ey]; decide +kernel)
  rw [ey,ep,show arcCharge (76-72) = 874 by decide +kernel] at g
  norm_num at g
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  linarith only [g,hl,hh]

#print axioms runs_ge_77_at_38

-- The extra row also improves the conditional bound at the higher floor.
set_option exponentiation.threshold 6000 in
theorem runs_ge_121_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 121 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  by_contra! h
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
  have hy0 : 0 < y := iterate_pos hx a
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hu : Unreachable (2^71-1) y := (unreachable_of_reaches_one hx hreach hnt).shift a
  have hn : runs p y ≤ 120 := by
    unfold y
    rw [runs_rotate hcyc a]
    omega
  have k0 := one_le_oddCount hp hy
  have hq := hp
  let q := p
  have more := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have r2 := restart (restart more)
  have r3 := restart r2
  have tail := pair_tail hy hN hu r3
  have second := prepend hy hN hu (B:=129) (P:=152)
    (fun hs => Upper.restrict (b:=129) upper131 (by decide) hy hs) (by decide +kernel) tail
  have env := prepend hy hN hu (B:=79) (P:=89)
    (fun hs => Upper.restrict (b:=79) max81.1 (by decide) hy hs) (by decide +kernel) second
  have k1 := sharpen hy hq hc he hN hu hn k0 env
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by decide +kernel) (by decide +kernel)
  have k2 := sharpen hy hq hc he hN hu hn k1 env
    109 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    (by decide +kernel) (by decide +kernel)
  have hm : 0 < runs q y := by
    have e := pos_runs hy hq hc he
    by_contra! h0
    rw [show runs q y = 0 by omega,pos_zero] at e
    omega
  have hgap := tier_gap (d:=120) (b:=100) hy hq hc he (by omega : 16 ≤ 2^71) hu
    (Nat.two_pow_pos 79) (Nat.two_pow_pos 134) hm hn k2
    (cap_of_table hy hN hu r2 (by decide +kernel)) (cap env (by decide +kernel))
  have hpow : (3:ℝ)^oddCount q y < 2^q := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow,Real.log_pow] at hg
  have k3 : 7941964418702608664581 ≤ oddCount q y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [show arcCharge (120-120) = 0 by decide +kernel] at hgap
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  have k4 := advance hy hq hc he hN hu hn k3 r2
    120 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
    (by decide +kernel) (by decide +kernel)
  -- A deliberately loose first pass suffices to bound the height of the least start.
  have h2m : 2 * runs p y ≤ y := by
    have := hu.floor 0
    simp only [Function.iterate_zero_apply] at this
    omega
  have htop : oddCount p y < 2^94 := by
    exact oddCount_lt (a:=7) (b:=95) measureHyp hy0 hp hc hmin rfl h2m
      (by omega) (by decide +kernel) (cert_of_le hn hm (by decide +kernel))
  have hs : start y 0 < 2^5847 := by
    rw [start_zero]
    have hleast := least_lt measureHyp hy0 hp hc hmin h2m
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left (2^173) hn)
      (Nat.pow_le_pow_left htop.le 58)
    exact (hleast.trans_le hh).trans (by decide +kernel)
  -- Restart at the eleventh row. The second pass has ample slack.
  have r10 := restart (restart (restart (restart (restart (restart (restart r3))))))
  have low : oddCount p y < 870121826425948596728844073 := by
    refine lt_of_le_of_lt ((CycleBudget.cycle_le hy hp hc he hn 0).trans
      (pair_tail hy hN hu r10 0 120 hs)) ?_
    decide +kernel
  exact (not_lt_of_ge k4) low

#print axioms runs_ge_121_at_71
end Suffix
