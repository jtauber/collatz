import TripleRoute
import Tiered

/-! The same 131-bit table on the conditional route. -/
namespace Suffix
open Cycles Terras Real TripleCheck Finset
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem runs_ge_114_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 114 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  refine finish (N:=2^71) (n:=113) 7 90 870121826425948596728844073 hN (by decide +kernel)
    hx hp hcyc hreach hnt ?_
  intro y q hy hq hc he hu hn k0
  have tail := pair_tail hy hN hu (restart (restart rows71))
  have second := prepend hy hN hu (B:=129) (P:=152)
    (fun hs => Upper.restrict (b:=129) upper131 (by decide) hy hs) (by decide +kernel) tail
  have env := prepend hy hN hu (B:=79) (P:=89)
    (fun hs => Upper.restrict (b:=79) max81.1 (by decide) hy hs) (by decide +kernel) second
  have k1 := sharpen hy hq hc he hN hu hn k0 env
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by decide +kernel) (by decide +kernel)
  have k2 := sharpen hy hq hc he hN hu hn k1 env
    104 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    (by decide +kernel) (by decide +kernel)
  have hm : 0 < runs q y := by
    have e := pos_runs hy hq hc he
    by_contra! h0
    rw [show runs q y = 0 by omega,pos_zero] at e
    omega
  have hgap := tier_gap (d:=113) (b:=100) hy hq hc he (by omega : 16 ≤ 2^71) hu
    (Nat.two_pow_pos 79) (Nat.two_pow_pos 132) hm hn k2
    (cap_of_table hy hN hu (restart rows71) (by decide +kernel)) (cap env (by decide +kernel))
  have hpow : (3:ℝ)^oddCount q y < 2^q := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow,Real.log_pow] at hg
  have k3 : 7941964418702608664581 ≤ oddCount q y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [show arcCharge (113-113) = 0 by decide +kernel] at hgap
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  exact advance hy hq hc he hN hu hn k3 (restart rows71)
    113 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
    (by decide +kernel) (by decide +kernel)

#print axioms runs_ge_114_at_71
end Suffix
