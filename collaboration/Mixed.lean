import LongRows
import TripleMax

/-!
Run-count certificates. Each proof starts with one or two triple bounds,
reuses the remaining adaptive pairs and treats the last runs singly.
Only the 71-bit statement has an external reachability assumption.
-/
namespace Suffix
open Cycles Terras TripleCheck
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

theorem runs_ge_53_at_28 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 53 ≤ runs p x := by
  have hN : 1024 ≤ 2^28 := by decide +kernel
  refine finish (N:=2^28) (n:=52) 6 50 914781359212850 hN (by decide +kernel)
    hx hp hcyc reach_28 hnt ?_
  intro y q hy hq hc he hu hn k0
  have table := extendRows rows28 (v:=[(922228,8)]) (joinRow more28_1 rfl)
  have env := prepend_to_height hy hN hu (B:=35) (P:=43) (fun hs => max35.1 hy hs)
    (C:=306*35+179*(43-1)-610) (by decide +kernel)
    (f:=fun j => arcBound j (306*35+179*(43-1)-610)
      [(74, 24), (112, 48), (174, 128), (278, 128), (442, 160), (703, 128), (1110, 256), (1762, 256), (2796, 256), (4471, 128), (7116, 128), (11329, 128), (18036, 128), (28716, 128), (45719, 128), (72794, 128), (117316, 64), (189152, 48), (308299, 32), (505400, 24), (922228, 8)])
    (fun a j hs => Suffix.arc_le hy hN hu j a _ _ (restart table) hs)
  have k1 := sharpen hy hq hc he hN hu hn k0 env
    0 125743 79335 176251 111202
    (by decide +kernel) (by decide +kernel)
  have k2 := sharpen hy hq hc he hN hu hn k1 env
    31 301994 190537 16785921 10590737
    (by decide +kernel) (by decide +kernel)
  have k3 := sharpen hy hq hc he hN hu hn k2 env
    48 17087915 10781274 85137581 53715833
    (by decide +kernel) (by decide +kernel)
  have k4 := sharpen hy hq hc he hN hu hn k3 env
    52 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have k5 := advance hy hq hc he hN hu hn k4 (restart table)
    52 683381996816440 431166034846567 766512153894657 483615324366283
    (by decide +kernel) (by decide +kernel)
  exact k5

#print axioms runs_ge_53_at_28

theorem runs_ge_67_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 67 ≤ runs p x := by
  have hN : 1024 ≤ 2^38 := by decide +kernel
  refine finish (N:=2^38) (n:=66) 7 59 397560349370386783 hN (by decide +kernel)
    hx hp hcyc reach_38 hnt ?_
  intro y q hy hq hc he hu hn k0
  have table := extendRows rows38 (v:=[(1226406,8)]) (joinRow more38_1 rfl)
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs) (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60) (fun hs => (Upper.restrict (b:=48) max49.1 (by decide)) hy hs)
    (by decide +kernel) second
  have k1 := sharpen hy hq hc he hN hu hn k0 env
    0 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have k2 := sharpen hy hq hc he hN hu hn k1 env
    55 630138897 397573379 9809721694 6189245291
    (by decide +kernel) (by decide +kernel)
  have k3 := sharpen hy hq hc he hN hu hn k2 env
    62 10439860591 6586818670 103768467013 65470613321
    (by decide +kernel) (by decide +kernel)
  have k4 := sharpen hy hq hc he hN hu hn k3 env
    66 217976794617 137528045312 1193652440098 753110839881
    (by decide +kernel) (by decide +kernel)
  have k5 := advance hy hq hc he hN hu hn k4 (restart table)
    66 206745572560704147 130441933147714940 423372672964960618 267118416222671843
    (by decide +kernel) (by decide +kernel)
  exact k5

#print axioms runs_ge_67_at_38

theorem runs_ge_113_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 113 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  refine finish (N:=2^71) (n:=112) 7 90 870121826425948596728844073 hN (by decide +kernel)
    hx hp hcyc hreach hnt ?_
  intro y q hy hq hc he hu hn k0
  have table := rows71
  have tail := pair_tail hy hN hu (restart table)
  have env := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have k1 := sharpen hy hq hc he hN hu hn k0 env
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by decide +kernel) (by decide +kernel)
  have k2 := sharpen hy hq hc he hN hu hn k1 env
    104 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    (by decide +kernel) (by decide +kernel)
  have k3 := sharpen hy hq hc he hN hu hn k2 env
    112 325919355854421968365 205632218873398596256 12261796429850908150604 7736332199829210068325
    (by decide +kernel) (by decide +kernel)
  have k4 := advance hy hq hc he hN hu hn k3 (restart table)
    112 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
    (by decide +kernel) (by decide +kernel)
  exact k4

#print axioms runs_ge_113_at_71

end Suffix
