import Tradeoff

/- An odd input need not be the beginning of a rise. Restoring any
number of available earlier odd steps preserves the full continuation.
This extends both the trade-off and the escape region. -/
namespace Continuation
open RunBridge Cycles Terras
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

private theorem factorOdd {x k r : ℕ} (h : x+1=2^k*r) (hr : r%2=1) :
    rise x = k ∧ valley x = (3^k*r-1)/2^padicValNat 2 (3^k*r-1) := by
  have hn : r ≠ 0 := by omega
  have hd : ¬2 ∣ r := by rw [Nat.dvd_iff_mod_eq_zero]; omega
  have he : rise x = k := by
    rw [rise,h]
    exact congrArg Prod.fst (Nat.maxPowDvdDiv_of_pow_mul_eq
      (by positivity : 2^k*r ≠ 0) rfl hd)
  exact ⟨he,by simp only [valley,he,h,Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)]⟩

private theorem single {x y : ℕ} (hx : x%2=1) (h : 3*(y+1)=2*(x+1)) :
    rise y = rise x + 1 ∧ valley y = valley x := by
  obtain ⟨_,r,l,hl,hr,he⟩ := TripleRuns.data hx 0
  rw [start_zero] at hr
  have ho : r%2=1 := by
    have e := congrArg (fun x : ℕ => x%2) he
    have h2 : 2^l % 2 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self _ (by omega))
    rw [Nat.mul_mod, Nat.pow_mod 3, Nat.add_mod, Nat.mul_mod (2^l),h2] at e
    simpa using e
  have p3 : Nat.Prime 3 := by decide
  have hdiv : 3 ∣ 2^klen x 0*r := by rw [←hr]; omega
  have hd : 3 ∣ r := (p3.dvd_mul.mp hdiv).resolve_left (fun hpow =>
    (by decide : ¬(3:ℕ) ∣ 2) (p3.dvd_of_dvd_pow hpow))
  obtain ⟨s,rfl⟩ := hd
  have hs : y+1 = 2^(klen x 0+1)*s := by
    apply Nat.mul_left_cancel (by decide : 0 < 3)
    rw [h,hr,pow_succ]
    ring
  obtain ⟨a,b⟩ := factorOdd hr ho
  obtain ⟨c,d⟩ := factorOdd hs (by omega)
  rw [a,b,c,d,pow_succ,mul_assoc]
  exact ⟨rfl,rfl⟩

/-- Prepend d odd steps. The first count increases by d at every
positive horizon, and every later valley agrees exactly. -/
theorem restore {x d : ℕ} (hx : x%2=1) (hd : 3^d ∣ x+1) :
    ∃ y : ℕ, y%2=1 ∧ y ≤ x ∧ 3^d*(y+1) = 2^d*(x+1) ∧ T^[d] y = x ∧
      valley y = valley x ∧ ∀ n : ℕ, count (n+1) y = count (n+1) x + d := by
  induction d generalizing x with
  | zero => exact ⟨x,hx,le_rfl,by simp,rfl,rfl,fun _ => rfl⟩
  | succ d ih =>
    obtain ⟨q,hq⟩ := hd
    let s := 3^d*q
    have he : x+1 = 3*s := by rw [hq,pow_succ']; unfold s; ring
    let z := 2*s-1
    have hz : z%2=1 := by unfold z; omega
    have hb : z+1=2*s := by unfold z; omega
    have hv : 3^d ∣ z+1 := by rw [hb]; exact dvd_mul_of_dvd_right ⟨q,rfl⟩ _
    have ht : T z = x := by simp [T,hz]; omega
    have herr : 3*(z+1) = 2*(x+1) := by omega
    obtain ⟨h1,h2⟩ := single hx herr
    obtain ⟨y,hy,hyz,hyc,hyt,hyv,hyf⟩ := ih hz hv
    refine ⟨y,hy,by omega,?_,?_,hyv.trans h2,?_⟩
    · calc
        _ = 3*(3^d*(y+1)) := by rw [pow_succ']; ring
        _ = 2^d*(3*(z+1)) := by rw [hyc]; ring
        _ = _ := by rw [herr,pow_succ]; ring
    · rw [Function.iterate_succ_apply',hyt,ht]
    · intro n
      rw [hyf,count,count,h1,h2]
      omega

/-- This region includes inputs much larger than the original height
cutoff. A long stretch immediately before the input counts towards
the first triple. The next three runs do not change. -/
theorem extended {x d : ℕ} (hx : x%2=1) (hd : 3^d ∣ x+1)
    (box : 2^d*(x+1) ≤ 3^d*2^49) (high : 48 ≤ count 3 x+d) :
    frontier (count 3 x+d) (nextThree x) ∧ count 3 x+d+2*nextThree x ≤ 84 ∧
      ∃ j : ℕ, j+d ≤ 711 ∧ T^[j] x = 1 := by
  obtain ⟨y,hy,_,he,ht,_,hc⟩ := restore hx hd
  have hs : y < 2^49 := Nat.le_of_mul_le_mul_left (he.trans_le box) (by positivity)
  have h3 : count 3 y = count 3 x+d := hc 2
  have h6 : count 6 y = count 6 x+d := hc 5
  have high' : 48 ≤ count 3 y := high.trans_eq h3.symm
  have hnext : nextThree y = nextThree x := by unfold nextThree; omega
  obtain ⟨_,_,_,_,_,_,hb,_⟩ := after_large hy hs high'
  have hu := tradeoff hy hs high'
  change frontier (count 3 y) (nextThree y) at hb
  rw [h3,hnext] at hb hu
  refine ⟨hb,hu,?_⟩
  obtain ⟨i,hi,hit⟩ := reaches_one hy hs high'
  have hdi : d ≤ i := by
    by_contra! h
    have h1 := iterate_one (d-i)
    rw [←hit,iter_add,Nat.add_sub_of_le h.le,ht] at h1
    have h3d : 3 ∣ x+1 := dvd_trans (dvd_pow_self _ (by omega : d ≠ 0)) hd
    omega
  refine ⟨i-d,by omega,?_⟩
  rw [←ht,iter_add,Nat.add_sub_of_le hdi,hit]

theorem extended_cap {x d : ℕ} (hx : x%2=1) (hd : 3^d ∣ x+1)
    (box : 2^d*(x+1) ≤ 3^d*2^49) (avoid : ∀ i, T^[i] x ≠ 1) :
    count 3 x+d ≤ 47 := by
  by_contra! h
  obtain ⟨_,_,i,_,hit⟩ := extended hx hd box h
  exact avoid i hit

/-- The extension is sharp in its maximum input as well as in d.
Write x+1=2·3^d·u. The sole restriction on this parameter is
1 ≤ u ≤ 2^(48-d), with d ≤ 48. -/
theorem restored_range {x d : ℕ} (hx : x%2=1) (hd : 3^d ∣ x+1)
    (box : 2^d*(x+1) ≤ 3^d*2^49) :
    d ≤ 48 ∧ x ≤ 2*3^48-1 ∧ ∃ u : ℕ, 1 ≤ u ∧ u ≤ 2^(48-d) ∧ x+1=2*3^d*u := by
  obtain ⟨q,hq⟩ := hd
  have he : q%2=0 := by
    have e := congrArg (fun z : ℕ => z%2) hq
    rw [Nat.add_mod, hx, Nat.mul_mod, Nat.pow_mod 3] at e
    simpa using e.symm
  obtain ⟨u,rfl⟩ := Nat.dvd_iff_mod_eq_zero.mpr he
  have hu : 1 ≤ u := by
    by_contra! h
    rw [show u=0 by omega, mul_zero, mul_zero] at hq
    omega
  have hdiv : 2^d*u ≤ 2^48 := by
    apply Nat.le_of_mul_le_mul_left _ (by positivity : 0 < 3^d*2)
    rw [hq] at box
    calc
      _ = 2^d*(3^d*(2*u)) := by ring
      _ ≤ 3^d*2^49 := box
      _ = _ := by rw [mul_assoc (3^d) 2 (2^48)]; rfl
  have hd48 : d ≤ 48 := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (le_trans (Nat.le_mul_of_pos_right _ hu) hdiv)
  have hc : u ≤ 2^(48-d) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos d)
    rwa [← pow_add,Nat.add_sub_of_le hd48]
  have hx' : x+1=2*3^d*u := by rw [hq]; ring
  refine ⟨hd48,?_,u,hu,hc,hx'⟩
  have htop : x+1 ≤ 2*3^48 := by
    rw [hx']
    calc
      _ ≤ 2*3^d*3^(48-d) := Nat.mul_le_mul_left _ (hc.trans (Nat.pow_le_pow_left (by decide) _))
      _ = _ := by rw [mul_assoc, ← pow_add,Nat.add_sub_of_le hd48]
  omega

theorem beyond_49 : ∃ x : ℕ, 2^77 < x ∧ x%2=1 ∧ 3^48 ∣ x+1 ∧
    2^48*(x+1) ≤ 3^48*2^49 ∧ 48 ≤ count 3 x+48 := by
  exact ⟨2*3^48-1,by decide +kernel⟩

#print axioms restore
#print axioms extended
#print axioms extended_cap
#print axioms beyond_49
#print axioms restored_range
end Continuation
