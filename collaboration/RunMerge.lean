import RunBridge

/- A first fall of exactly two even steps after at least two odd steps
can be removed from a maximum search. Halving the input and rounding
down moves one odd step from the first run to the second. -/
namespace Continuation
open RunBridge Cycles Terras
set_option maxHeartbeats 3000000

private theorem v2 {k t : ℕ} (ht : t%2=1) : padicValNat 2 (2^k*t) = k := by
  have hn : t ≠ 0 := by omega
  have hd : ¬2 ∣ t := by rw [Nat.dvd_iff_mod_eq_zero]; omega
  have he := Nat.maxPowDvdDiv_of_pow_mul_eq (by positivity : 2^k*t ≠ 0) rfl hd
  exact congrArg Prod.fst he

private theorem factor {x k r : ℕ} (h : x+1=2^k*r) (hr : r%2=1) :
    rise x = k ∧ valley x = (3^k*r-1)/2^padicValNat 2 (3^k*r-1) := by
  have he : rise x = k := by rw [rise,h,v2 hr]
  exact ⟨he,by simp only [valley,he,h,Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)]⟩

private theorem shift {v t : ℕ} (hv : v%2=1) (ht : 3*(v+1)=2*(t+1)) :
    rise v = rise t + 1 ∧ valley v = valley t := by
  obtain ⟨hk,s,l,hl,hs,he⟩ := TripleRuns.data hv 0
  rw [start_zero] at hs
  have ho : s%2=1 := by
    have h := congrArg (fun x : ℕ => x%2) he
    have h2 : 2^l % 2 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self _ (by omega))
    rw [Nat.mul_mod, Nat.pow_mod 3, Nat.add_mod, Nat.mul_mod (2^l),h2] at h
    simpa using h
  obtain ⟨m,hm⟩ := Nat.exists_eq_succ_of_ne_zero (show klen v 0 ≠ 0 by omega)
  rw [hm] at hs
  have hs' : t+1=2^m*(3*s) := by
    apply Nat.mul_left_cancel (by decide : 0 < 2)
    rw [←ht,hs,pow_succ]
    ring
  obtain ⟨av,bv⟩ := factor hs ho
  obtain ⟨at',bt⟩ := factor hs' (by omega)
  have heq : 3^(m+1)*s = 3^m*(3*s) := by rw [pow_succ,mul_assoc]
  rw [av,at',bv,bt,heq]
  exact ⟨rfl,rfl⟩

def reducibleStart (x : ℕ) : Prop :=
  ∃ k r t : ℕ, r%2=1 ∧ t%2=1 ∧ x+1 = 2^(k+2)*r ∧ 3^(k+2)*r = 4*t+1

/-- The suffix agrees at all horizons from two runs onwards. -/
theorem merge {x : ℕ} (h : reducibleStart x) :
    (x/2)%2=1 ∧ rise x = rise (x/2)+1 ∧
    rise (valley (x/2)) = rise (valley x)+1 ∧
    valley (valley x) = valley (valley (x/2)) ∧
    ∀ n : ℕ, count (n+2) x = count (n+2) (x/2) := by
  obtain ⟨k,r,t,hr,ht,hx,he⟩ := h
  have hx' : x/2+1=2^(k+1)*r := by
    rw [pow_succ _ (k+1),mul_right_comm] at hx
    omega
  have odd : (x/2)%2=1 := by rw [pow_succ,mul_right_comm] at hx'; omega
  let v := (3^(k+1)*r-1)/2
  rw [pow_succ _ (k+1),mul_right_comm] at he
  have hv : v%2=1 := by unfold v; omega
  have eq : 3^(k+1)*r-1 = 2^1*v := by unfold v; omega
  have eq' : 3^(k+2)*r-1 = 2^2*t := by rw [pow_succ _ (k+1),mul_right_comm]; omega
  obtain ⟨a,b⟩ := factor hx hr
  obtain ⟨c,d⟩ := factor hx' hr
  rw [eq',v2 ht,Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)] at b
  rw [eq,v2 hv,Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)] at d
  obtain ⟨e,f⟩ := shift hv (t:=t) (by unfold v; omega)
  refine ⟨odd,by rw [a,c],by rw [b,d,e],by rw [b,d,f],?_⟩
  intro n
  simp only [count,a,c,b,d,e,f]
  omega

/-- To certify a bound on two or more runs, just check the remaining
inputs. Every removed input has a smaller odd representative. -/
theorem cap_reduced {n B K : ℕ} (test : ∀ x : ℕ, x%2=1 → x < 2^B →
    ¬ reducibleStart x → count (n+2) x ≤ K) : Cap (n+2) B K := by
  intro x
  induction x using Nat.strong_induction_on with
  | ind x ih =>
    intro hx hs
    by_cases hr : reducibleStart x
    · obtain ⟨ho,_,_,_,ha⟩ := merge hr
      rw [ha]
      exact ih (x/2) (by omega) ho (by omega)
    exact test x hx hs hr

theorem winners_merge :
    valley (valley 101003068178431) = 10894187986304368639 ∧
    valley (valley 202006136356863) = 10894187986304368639 ∧
    ∀ n : ℕ, count (n+2) 202006136356863 = count (n+2) 101003068178431 := by
  have hr : reducibleStart 202006136356863 :=
    ⟨25,1505063,2869251156886747295,by decide +kernel⟩
  exact ⟨by decide +kernel,by decide +kernel,(merge hr).2.2.2.2⟩

#print axioms merge
#print axioms cap_reduced
#print axioms winners_merge
end Continuation
