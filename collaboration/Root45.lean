import Adaptive

/-! A short finite test for the q45 shape. The root cap, the non-root floors
and the finite search are separate arguments. The first 35 odd steps and
the conservative lower endpoint are proved here. -/
namespace Root45
open Cycles Terras Real
set_option maxHeartbeats 25000000
set_option maxRecDepth 10000

def P : ℕ := 49373105075258054570781
def K : ℕ := 31150961018190238869556
def cap : ℕ := 2505634374454258582968792
def lower : ℕ := 2505627000000000000000000

/-- A large first landing forces a long first climb. -/
theorem first35 {x : ℕ} (hx : x%2=1) (hu : x ≤ cap) (high : 2^100 ≤ start x 1) :
    ∀ i < 35, T^[i] x % 2 = 1 := by
  obtain ⟨k,j,_,hj,ho,hev,_,hb⟩ := block_spec hx
  have b := block_cor5 hx
  rw [start_succ, start_zero] at high
  have h : 2^(k+1)*2^100 ≤ 3^k*(cap+1) := by
    have hc : oddCount (blockLen x) x = k := by
      rw [hb,(even_run hev).2,oddCount_of_odd ho]
    rw [hc] at b
    exact (Nat.mul_le_mul (Nat.pow_le_pow_right (by decide : 0<2)
      (by omega : k+1 ≤ blockLen x)) high).trans (b.trans (Nat.mul_le_mul_left _ (by omega)))
  have big : 35 ≤ k := by
    by_contra! hsmall
    have bad : 3^k*(cap+1) < 2^(k+1)*2^100 := by interval_cases k <;> decide +kernel
    exact (not_lt_of_ge h) bad
  exact fun i hi => ho i (hi.trans_le big)

/-- For any initial segment the logarithm gap dominates its relative
affine increment. No power with exponent p or K needs evaluation. -/
theorem initial_gap {x p r : ℕ} (hx : 0 < x) (hc : T^[p] x = x) (hr : r ≤ p) :
    1 - (3:ℝ)^(oddCount r x)*x / (2^r * (T^[r] x:ℝ)) ≤
      (p:ℝ)*log 2 - (oddCount p x:ℝ)*log 3 := by
  have hy : 0 < T^[r] x := iterate_pos hx r
  have h := affine (T^[r] x) (p-r)
  rw [iter_add, Nat.add_sub_of_le hr, hc] at h
  have le : 3^oddCount (p-r) (T^[r] x) * T^[r] x ≤ 2^(p-r) * x := by omega
  have hl := log_le_log (by positivity)
    (show (3:ℝ)^oddCount (p-r) (T^[r] x) * T^[r] x ≤ 2^(p-r)*x by exact_mod_cast le)
  have div := log_le_sub_one_of_pos
    (by positivity : 0 < (3:ℝ)^(oddCount r x)*x / (2^r * (T^[r] x:ℝ)))
  rw [log_div (by positivity) (by positivity)] at div
  rw [log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
    log_pow,log_pow] at div hl
  have count := oddCount_add x r (p-r)
  rw [Nat.add_sub_of_le hr] at count
  rw [count, Nat.cast_add]
  rw [Nat.cast_sub hr] at hl
  linarith only [div,hl]

theorem low {x : ℕ} (hx : 0 < x) (hc : T^[P] x = x) (hk : oddCount P x = K)
    (ho : ∀ i < 35, T^[i] x % 2 = 1) : lower ≤ x := by
  have h := initial_gap hx hc (by decide : 35 ≤ P)
  rw [oddCount_of_odd ho,hk] at h
  have hz : (2:ℝ)^35 * (T^[35] x:ℝ) + 2^35 = 3^35*((x:ℝ)+1) := by
    have hr := odd_run ho
    rw [Nat.mul_add, Nat.mul_one] at hr
    exact_mod_cast hr
  have hy := iterate_pos hx 35
  have gap : (P:ℝ)*log 2 - (K:ℝ)*log 3 <
      39910133 / (10:ℝ)^32 := by
    obtain ⟨_,h₂,h₃,_⟩ := log_two_three_55
    unfold K P
    norm_num
    linarith only [h₂,h₃]
  have lt := h.trans_lt gap
  have hdiv := (lt_div_iff₀ (by positivity : 0 < (2:ℝ)^35 * (T^[35] x:ℝ))).mp
    (sub_lt_comm.mp lt)
  by_contra! hb
  unfold lower at hb
  have hb' : (x:ℝ) < 2505627000000000000000000 := by exact_mod_cast hb
  linarith only [hb',hz,hdiv]

/-- Every odd landing following an even step strictly before the period
is one of the non-root minima. -/
theorem interior {x p t : ℕ} (hx : x%2=1) (hp : 0<p)
    (hc : T^[p] x = x) (he : T^[p-1] x % 2 = 0)
    (ht : 0<t) (htp : t<p) (prev : T^[t-1] x % 2 = 0) (odd : T^[t] x % 2 = 1) :
    ∃ j, 1 ≤ j ∧ j < runs p x ∧ start x j = T^[t] x := by
  classical
  have hs : ∃ j, t ≤ pos x j := ⟨t,le_pos x t⟩
  let j := Nat.find hs
  have hj : t ≤ pos x j := Nat.find_spec hs
  have hjp : 0 < j := by
    by_contra! h
    rw [show j=0 by omega,pos_zero] at hj
    omega
  have eq : pos x j = t := by
    by_contra ne
    have pre : pos x (j-1) < t := by
      by_contra! h
      have hh : j ≤ j-1 := Nat.find_min' hs h
      omega
    have post := pos_succ x (j-1)
    rw [Nat.sub_add_cancel hjp] at post
    have o : T^[t-pos x (j-1)] (start x (j-1)) % 2 = 1 := by
      unfold start
      rw [iter_add,Nat.add_sub_of_le pre.le,odd]
    have h := block_inner (start_odd hx (j-1)) (by omega) (by omega) o
    unfold start at h
    rw [iter_add, show pos x (j-1)+(t-pos x (j-1)-1)=t-1 by omega] at h
    omega
  have hfin := pos_runs hx hp hc he
  have hle : j ≤ runs p x := Nat.find_min' hs (by omega : t ≤ pos x (runs p x))
  exact ⟨j,hjp,lt_of_le_of_ne hle (by intro e; rw [e,hfin] at eq; omega),by unfold start; rw [eq]⟩

/-- The enumeration in root45.cpp tests this proposition independently. -/
def Search : Prop :=
  ∀ i : ℕ, 72923343395815 ≤ i → i ≤ 72923558020680 →
    ∃ t : ℕ, 35 < t ∧ t ≤ 458 ∧
      T^[t-1] (2^35*i-1) % 2 = 0 ∧ T^[t] (2^35*i-1) % 2 = 1 ∧ T^[t] (2^35*i-1) < 2^100

theorem excluded {x : ℕ} (hx : x%2=1) (hc : T^[P] x = x) (he : T^[P-1] x % 2 = 0)
    (hm : runs P x = 169) (hk : oddCount P x = K) (hu : x ≤ cap)
    (floors : ∀ j, 1 ≤ j → j < 169 → 2^100 ≤ start x j) (search : Search) : False := by
  have ho := first35 hx hu (floors 1 le_rfl (by decide))
  have hl := low (by omega) hc hk ho
  obtain ⟨i,hi⟩ := two_pow_dvd_of_odd_run ho
  unfold cap at hu
  unfold lower at hl
  obtain ⟨t,h35,h458,ev,od,lt⟩ := search i (by omega) (by omega)
  rw [← hi, Nat.add_sub_cancel] at ev od lt
  have less : 458 < P := by decide
  obtain ⟨j,hj,hj',eq⟩ := interior hx (by decide : 0<P) hc he (by omega) (by omega) ev od
  rw [hm] at hj'
  exact (not_lt_of_ge (floors j hj hj')) (by rw [eq]; exact lt)

#print axioms first35
#print axioms low
#print axioms excluded
end Root45
