import Cycles.Quads

/-! Charges for consecutive Collatz runs using two alternating potentials.
In units of 1/(162N), an arc of positive length R costs at most
97R + 49 + 16*(R%2). A whole cycle costs at most 97 per run.
-/

namespace Suffix
open Cycles Terras Real Finset

/-- Here e = 1/N and a is a reciprocal run start. The next potential uses
16e − z. Use z = 8e around a cycle, or alternate 0 and 16e on an open arc. -/
noncomputable def reserve (e a z : ℝ) : ℝ :=
  if 2*a ≤ e then max (-z) (162*a-32*e-z) else max (48*e-z) (81*a-32*e+z)

theorem reserve_upper {e a z : ℝ} (ha : a ≤ e) (h0 : 0 ≤ e)
    (hz : 0 ≤ z) : reserve e a z ≤ 49*e+z := by
  unfold reserve
  split <;> apply max_le <;> linarith

theorem reserve_zero {e a : ℝ} (h0 : 0 ≤ e) : 0 ≤ reserve e a 0 := by
  unfold reserve
  split <;> apply le_trans _ (le_max_left _ _) <;> linarith

/-- The extra alternatives isolate k ≥ 4, k ≤ 2 and k = 3 respectively. -/
theorem reserve_step {e a b z g : ℝ} (ha : a ≤ e) (hb : b ≤ e) (h0 : 0 ≤ e)
    (hz : 0 ≤ z) (hz' : z ≤ 16*e) (hg : g ≤ a)
    (halt : 2*a ≤ e ∨
      (2*g+b ≤ 2*a ∧ (81*b ≤ 32*e ∨ 9*g ≤ 5*a ∨
        (27*g ≤ 19*a ∧ (10*a ≤ 9*e ∨ e < 2*b))))) :
    162*g + reserve e b (16*e-z) ≤ 97*e + reserve e a z := by
  by_cases hlow : 2*a ≤ e
  · have hh := reserve_upper hb h0 (sub_nonneg.mpr hz')
    conv_rhs => rw [reserve, ite_eq_left hlow]
    linarith [le_max_right (-z) (162*a-32*e-z)]
  obtain ⟨hg',h⟩ := halt.resolve_left hlow
  conv_rhs => rw [reserve, ite_eq_right hlow]
  have hl := le_max_right (48*e-z) (81*a-32*e+z)
  rw [reserve]
  split
  · rw [add_max]
    apply max_le
    · linarith
    rcases h with hk | hk | ⟨hk, h' | h'⟩ <;> linarith
  · rw [add_max]
    apply max_le
    · rcases h with hk | hk | ⟨hk, -⟩ <;> linarith
    linarith

/-- Three odd steps cannot take a start below 10N/9 all the way to 2N. -/
theorem three_short {y N : ℕ} (hy : y%2=1) (hN : 16 ≤ N)
    (j : ℕ) (hk : klen y j = 3) (hs : 9*start y j < 10*N) :
    start y (j+1) < 2*N := by
  have ho := start_odd hy j
  obtain ⟨k,l,_,hl,hodd,hev,_,hb⟩ := block_spec ho
  have hc : klen y j = k := by
    unfold klen
    rw [hb, (even_run hev).2, oddCount_of_odd hodd]
  have he := block_exact ho
  unfold klen at hk
  rw [hk] at he
  rw [start_succ]
  have hm := Nat.mul_le_mul_right (T^[blockLen (start y j)] (start y j))
    (Nat.pow_le_pow_right (by decide : 0<2)
      (show 4 ≤ blockLen (start y j) by rw [hb]; rw [← hc]; change klen y j = 3 at hk; omega))
  norm_num at he hm
  omega

theorem inv_start_bound {N y : ℕ} (hN : 16 ≤ N)
    (hu : Unreachable (N-1) y) (i : ℕ) :
    0 < (start y i:ℝ) ∧ 1/(start y i:ℝ) ≤ 1/N := by
  have hn : (0:ℝ) < N := by exact_mod_cast (show 0<N by omega)
  have hs : (N:ℝ) ≤ start y i := by
    have := start_floor hu i
    exact_mod_cast (show N ≤ start y i by omega)
  exact ⟨hn.trans_le hs, one_div_le_one_div_of_le hn hs⟩

theorem reserve_run {N y : ℕ} (hy : y%2=1) (hN : 16 ≤ N)
    (hu : Unreachable (N-1) y) (j : ℕ) {z : ℝ} (hz : 0 ≤ z)
    (hz' : z ≤ 16*(1/(N:ℝ))) :
    162*gterm y j + reserve (1/N) (1/start y (j+1)) (16*(1/N)-z) ≤
    97*(1/N) + reserve (1/N) (1/start y j) z := by
  have hn : (0:ℝ) < N := by exact_mod_cast (show 0<N by omega)
  obtain ⟨hs,ha⟩ := inv_start_bound hN hu j
  obtain ⟨ht,hb⟩ := inv_start_bound hN hu (j+1)
  apply reserve_step ha hb (by positivity) hz hz' (gterm_le_inv hy j)
  rcases run_alt hy hu j with h | h
  · left
    rw [mul_one_div, div_le_div_iff₀ hs hn]
    linarith
  right
  have hc : 1 / (start y (j+1):ℝ) ≤
      2 * (2/3:ℝ)^klen y j * (1/start y j) := by
    rw [mul_one_div, div_le_div_iff₀ ht hs]
    linarith
  have hv : gterm y j = 1/(start y j:ℝ) - (2/3:ℝ)^klen y j * (1/start y j) := by
    unfold gterm
    ring
  refine ⟨by linarith, ?_⟩
  rcases lt_trichotomy (klen y j) 3 with hk|hk|hk
  · right; left
    have hw : (2/3:ℝ)^2 ≤ (2/3:ℝ)^klen y j :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
    linarith [mul_le_mul_of_nonneg_right hw (by positivity : 0 ≤ 1/(start y j:ℝ))]
  · right; right
    rw [hk] at hv
    refine ⟨by linarith, ?_⟩
    by_cases hlt : 9*start y j < 10*N
    · right
      rw [mul_one_div, div_lt_div_iff₀ hn ht, one_mul]
      exact_mod_cast three_short hy hN j hk hlt
    left
    rw [mul_one_div, mul_one_div, div_le_div_iff₀ hs hn]
    exact_mod_cast (le_of_not_gt hlt)
  · left
    have hw : (2/3:ℝ)^klen y j ≤ (2/3:ℝ)^4 :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
    linarith [mul_le_mul_of_nonneg_right hw (by positivity : 0 ≤ 1/(start y j:ℝ))]

/-- The alternating choice makes the terminal reserve nonnegative. -/
theorem arc_with_reserve {N y : ℕ} (hy : y%2=1) (hN : 16 ≤ N)
    (hu : Unreachable (N-1) y) (a R : ℕ) :
    162 * (∑ i ∈ range R, gterm y (a+i)) ≤
      97*R*(1/(N:ℝ)) + reserve (1/N) (1/start y a) (16*(↑(R%2:ℕ):ℝ)*(1/N)) := by
  induction R generalizing a with
  | zero =>
    simp only [sum_range_zero, Nat.cast_zero, mul_zero, zero_mul, Nat.zero_mod, zero_add]
    exact reserve_zero (by positivity)
  | succ R ih =>
    let e : ℝ := 1/N
    have he : 0 ≤ e := by unfold e; positivity
    have hz : (↑((R+1)%2 : ℕ):ℝ) ≤ 1 := by exact_mod_cast (show (R+1)%2 ≤ 1 by omega)
    have hstep := reserve_run hy hN hu a
      (show 0 ≤ 16*(↑((R+1)%2:ℕ):ℝ)*e by positivity)
      (by exact mul_le_mul_of_nonneg_right (by linarith) he)
    have heq : 16*(1/(N:ℝ))-16*(↑((R+1)%2:ℕ):ℝ)*e = 16*(↑(R%2:ℕ):ℝ)*(1/N) := by
      have hh : (↑((R+1)%2:ℕ):ℝ) + (↑(R%2:ℕ):ℝ) = 1 := by
        exact_mod_cast (show (R+1)%2 + R%2 = 1 by omega)
      unfold e
      linear_combination (-16*(1/(N:ℝ)))*hh
    rw [heq] at hstep
    unfold e at hstep
    rw [sum_range_succ', Nat.add_zero, Nat.cast_succ]
    have hsum : ∑ i ∈ range R, gterm y (a+(i+1)) = ∑ i ∈ range R, gterm y (a+1+i) :=
      sum_congr rfl fun i _ => by rw [show a+(i+1)=a+1+i by omega]
    rw [hsum]
    linarith only [hstep, ih (a+1)]

/-- Arc cost in units of 1/(324N). The minimum gives zero for the empty arc. -/
def arcCharge (R : ℕ) : ℕ :=
  min (81 * quadCharge R) (2 * (97*R + 49 + 16*(R%2)))

theorem arcCharge_mono {R R' : ℕ} (h : R ≤ R') : arcCharge R ≤ arcCharge R' := by
  unfold arcCharge
  exact min_le_min (Nat.mul_le_mul_left _ (quadCharge_mono h)) (by omega)

theorem arcCharge_le {N y : ℕ} (hy : y%2=1) (hN : 16 ≤ N)
    (hu : Unreachable (N-1) y) (a R : ℕ) :
    ∑ i ∈ range R, gterm y (a+i) ≤ (arcCharge R:ℝ)/(324*N) := by
  have hn : (0:ℝ) < N := by exact_mod_cast (show 0<N by omega)
  have he : (0:ℝ) ≤ 1/N := by positivity
  unfold arcCharge
  rw [Nat.cast_min, le_div_iff₀ (by positivity)]
  apply le_min <;> rw [← le_div_iff₀ (by positivity : 0 < 324*(N:ℝ))]
  · have hh := arc4_le hy (by omega : 0<N) hu a R
    refine hh.trans_eq ?_
    push_cast
    ring
  · have hs := arc_with_reserve hy hN hu a R
    have hr := reserve_upper (inv_start_bound hN hu a).2 he
      (show 0 ≤ 16*(↑(R%2:ℕ):ℝ)*(1/N) by positivity)
    have hc : (↑(2*(97*R+49+16*(R%2)):ℕ):ℝ)/(324*N) =
        (97*R+49+16*(↑(R%2:ℕ):ℝ))*(1/N)/162 := by push_cast; ring
    rw [hc]
    linarith only [hs,hr]

/-- The constant choice z = 8e cancels completely on a cycle. -/
theorem cycleCharge_le {N y p : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y) :
    (p:ℝ)*log 2 - (oddCount p y:ℝ)*log 3 ≤ 97*(runs p y:ℝ)/(162*N) := by
  let e : ℝ := 1/N
  let P (j : ℕ) := reserve e (1/start y j) (8*e)
  have he0 : 0 ≤ e := by unfold e; positivity
  have ha (r : ℕ) : 162 * (∑ i ∈ range r, gterm y i) + P r ≤ 97*r*e + P 0 := by
    induction r with
    | zero => simp
    | succ r ih =>
      have hh := reserve_run hy hN hu r (show 0 ≤ 8*e by positivity)
        (show 8*e ≤ 16*e by linarith)
      rw [show 16*(1/(N:ℝ))-8*e = 8*e by unfold e; ring] at hh
      change 162*gterm y r + P (r+1) ≤ 97*e + P r at hh
      rw [sum_range_succ, Nat.cast_succ]
      linarith only [ih, hh]
  have hper : P (runs p y) = P 0 := by
    have h := start_period hy hp hc he 0
    rw [zero_add] at h
    unfold P
    rw [h]
  have ht := ha (runs p y)
  rw [hper] at ht
  apply (lam_le_sum_g hy hp hc he).trans
  rw [show 97*(runs p y:ℝ)/(162*N) = 97*(runs p y:ℝ)*e/162 by unfold e; ring]
  linarith only [ht]

theorem arcCharge_zero : arcCharge 0 = 0 := by decide

/-- For nonempty arcs the parity bound always dominates the grouped charge. -/
theorem arcCharge_pos {R : ℕ} (hR : 0 < R) :
    arcCharge R = 2 * (97*R + 49 + 16*(R%2)) := by
  unfold arcCharge quadCharge pairCharge
  apply min_eq_right
  have := Nat.mod_lt R (by decide : 0 < 4)
  interval_cases h : R % 4 <;> norm_num <;> omega

end Suffix
