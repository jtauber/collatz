import Finish38

/- Two different heights for the same cycle. The first removes a long
arc. The second forbids a pair of low endpoints on what remains. -/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 14000000
set_option maxRecDepth 10000

/-- Two low starts at distance r would split a period into arcs of
lengths r and m-r. Their bounds cannot both hold if the total is larger.
No monotonicity of f is required. -/
theorem incompatible_endpoints {m r d U : ℕ} {s k f : ℕ → ℕ}
    (per : ∀ i, k (i+m) = k i)
    (bound : ∀ a j, s a < U → ∑ i ∈ range j, k (a+i) ≤ f j)
    (big : f r + f d < ∑ i ∈ range m, k i)
    (hr : r ≤ m) (hd : m-r ≤ d) (a : ℕ) :
    U ≤ s a ∨ U ≤ s (a+r) := by
  by_contra! h
  have shift : ∑ i ∈ range m, k (a+i) = ∑ i ∈ range m, k i := by
    have e := sum_range_add k a m
    rw [add_comm a m, sum_range_add] at e
    simp only [show ∀ i, k (m+i) = k i from fun i => by rw [add_comm,per]] at e
    omega
  have split := sum_range_add (fun i => k (a+i)) r (m-r)
  rw [Nat.add_sub_of_le hr] at split
  simp only [← Nat.add_assoc] at split
  rw [← shift,split] at big
  have short : ∑ i ∈ range (m-r), k (a+r+i) ≤ f d :=
    (sum_le_sum_of_subset_of_nonneg (range_mono hd) (by intros; omega)).trans
      (bound (a+r) d h.2)
  exact (not_lt_of_ge (Nat.add_le_add (bound a r h.1) short)) big

private theorem incoming_envelope {y p B : ℕ} {f : ℕ → ℕ}
    (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y) (hp' : p ≤ 10439860591)
    (hb : B ≤ 64) (env : Envelope y B f) (a j : ℕ) (hs : start y (a+1) < 2^B) :
    ∑ i ∈ range j, klen y (a+i) ≤ 2644 + f (j-1) := by
  cases j with
  | zero => simp
  | succ j =>
    have first := Descent.short_landing hy hp hc hp'
      (hs.trans_le (Nat.pow_le_pow_right (by decide : 0<2) hb))
    have tail := env (a+1) j hs
    rw [Nat.add_comm j 1,sum_range_add,sum_range_one,Nat.add_zero, Nat.add_sub_cancel_left]
    simp only [← Nat.add_assoc]
    exact Nat.add_le_add (by omega) tail

/-- Only one endpoint is charged at the intermediate height. The
remaining r terms still form a contiguous arc, whichever end is high. -/
theorem endpoint_gap {y p N n d r B C : ℕ} {f g : ℕ → ℕ}
    (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y)
    (hn : runs p y ≤ n) (hdn : 2*n ≤ 3*d) (hlen : n ≤ d+r+1)
    (hp' : p ≤ 10439860591) (hb : B ≤ 64) (hc' : C ≤ 64)
    (env : Envelope y B f) (low : Envelope y C g)
    (hk : 2644 + f (d-1) + (2644 + f (n/2-1)) < oddCount p y)
    (hs : 2644 + g (r-1) + (2644 + g (n-r-1)) < oddCount p y) :
    (p : ℝ)*log 2 - (oddCount p y : ℝ)*log 3 ≤
      (d : ℝ)/↑(2^B:ℕ) + (1/↑(2^C:ℕ) + (arcCharge r : ℝ)/(324*N)) := by
  have hN0 : 0 < N := by omega
  let m := runs p y
  let w := min m d
  change m ≤ n at hn
  have hw : w ≤ m := min_le_left _ _
  have hd : w ≤ d := min_le_right _ _
  have sp := start_period hy hp hc he
  have kp : ∀ i, klen y (i+m) = klen y i := fun i => by simp only [klen, m, sp]
  rw [← sum_klen hy hp hc he] at hk hs
  obtain ⟨b,hb'⟩ := high_arc (s:=fun a => start y (a+1)) (f:=fun j => 2644+f (j-1))
    hn hdn kp (incoming_envelope hy hp hc hp' hb env) hk
  let a := b+1
  have high (i : ℕ) (hi : i < w) : 2^B ≤ start y (a+i) := by
    rw [show a+i=b+i+1 by unfold a; omega]
    exact hb' i hi
  have gp : ∀ j, gterm y (j+m) = gterm y j := fun j => by simp only [gterm, klen, m, sp]
  have hwg : ∑ i ∈ range w, gterm y (a+i) ≤ (d : ℝ)/↑(2^B:ℕ) := by
    calc
      _ ≤ ∑ _i ∈ range w, 1/↑(2^B:ℕ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast high i (mem_range.mp hi)))
      _ = (w : ℝ)/↑(2^B:ℕ) := by rw [sum_const,card_range,nsmul_eq_mul,← div_eq_mul_one_div]
      _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hd) (by positivity)
  apply (lam_le_sum_g hy hp hc he).trans
  change ∑ i ∈ range m, gterm y i ≤ _
  rw [← sum_shift_period gp a]
  have split := sum_range_add (fun j => gterm y (a+j)) w (m-w)
  rw [Nat.add_sub_of_le hw] at split
  rw [split]
  simp only [← Nat.add_assoc]
  refine add_le_add hwg ?_
  by_cases small : m-w ≤ r
  · have hq := arcCharge_mono small
    exact (arcCharge_le hy hN hu (a+w) (m-w)).trans
      ((div_le_div_of_nonneg_right (by exact_mod_cast hq : (arcCharge (m-w):ℝ) ≤ arcCharge r)
        (by positivity : 0 ≤ 324*(N:ℝ))).trans (le_add_of_nonneg_left (by positivity)))
  have eq : m-w = r+1 := by unfold w at *; omega
  have pair := incompatible_endpoints (s:=fun i => start y (i+1))
    (f:=fun j => 2644+g (j-1)) (r:=r) (d:=n-r) kp
    (incoming_envelope hy hp hc hp' hc' low) hs (by omega) (by omega) (b+w)
  have one (i : ℕ) (high : 2^C ≤ start y i) : gterm y i ≤ 1/↑(2^C:ℕ) :=
    (gterm_le_inv hy i).trans (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast high))
  rw [eq]
  rcases pair with left|right
  · rw [sum_range_succ',Nat.add_zero,add_comm]
    have shift : ∑ i ∈ range r, gterm y (a+w+(i+1)) =
        ∑ i ∈ range r, gterm y (a+w+1+i) :=
      sum_congr rfl fun i _ => by rw [show a+w+(i+1)=a+w+1+i by omega]
    rw [shift]
    apply add_le_add _ (arcCharge_le hy hN hu (a+w+1) r)
    exact one _ (by rw [show a+w=b+w+1 by unfold a; omega]; exact left)
  · rw [sum_range_succ,add_comm]
    apply add_le_add _ (arcCharge_le hy hN hu (a+w) r)
    exact one _ (by rw [show a+w+r=b+w+r+1 by unfold a; omega]; exact right)

#print axioms incompatible_endpoints
#print axioms endpoint_gap
end Suffix
