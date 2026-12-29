import Cycles.Reach28
import Cycles.Reach38
import Cycles.Quads
namespace Suffix
open Cycles Terras Finset Real
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem suffix_average {k : ℕ → ℝ} {m : ℕ} (hm : 0 < m)
    (per : ∀ i, k (i+m) = k i) :
    ∃ t ≥ m, ∀ j ≤ m, (j : ℝ) * (∑ i ∈ range m, k i) ≤
      (m : ℝ) * ∑ i ∈ range j, k (t-j+i) := by
  let f (s : ℕ) := (m : ℝ) * (∑ i ∈ range s, k i) -
    (s : ℝ) * ∑ i ∈ range m, k i
  have fp : Function.Periodic f m := fun s => by
    unfold f
    rw [sum_range_add, sum_shift_period per s, Nat.cast_add]
    ring
  obtain ⟨b, _, hb⟩ := (range m).exists_max_image f ⟨0, mem_range.mpr hm⟩
  refine ⟨b+m, by omega, fun j hj => ?_⟩
  have h : f (b+m-j) ≤ f (b+m) := by
    rw [fp b, ← fp.map_mod_nat (b+m-j)]
    exact hb _ (mem_range.mpr (Nat.mod_lt _ hm))
  have split := sum_range_add k (b+m-j) j
  rw [Nat.sub_add_cancel (by omega)] at split
  unfold f at h
  rw [split, Nat.cast_sub (by omega)] at h
  linarith
#print axioms suffix_average

theorem suffix_gap {y p N n d U K : ℕ} (hy : y % 2 = 1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 0 < N) (hu : Unreachable (N-1) y) (hU : 0 < U)
    (hm : 0 < runs p y) (hn : runs p y ≤ n) (hK : K ≤ oddCount p y)
    (cap : ∀ a j : ℕ, 0 < j → j ≤ d → start y a < U →
      n * (∑ i ∈ range j, klen y (a+i)) < j*K) :
    (p : ℝ)*log 2 - (oddCount p y : ℝ)*log 3 ≤
      (d : ℝ)/U + (quadCharge (n-d) : ℝ)/(4*N) := by
  let m := runs p y
  let w := min m d
  change m ≤ n at hn
  have hw : w ≤ m := min_le_left _ _
  have hd : w ≤ d := min_le_right _ _
  have sp := start_period hy hp hc he
  let k := fun i => (klen y i : ℝ)
  have kp : ∀ i, k (i+m) = k i := fun i => by simp only [k, klen, m, sp]
  obtain ⟨t, ht, av⟩ := suffix_average hm kp
  change m ≤ t at ht
  let a := t-w
  have high (i : ℕ) (hi : i < w) : U ≤ start y (a+i) := by
    by_contra! h
    have hh := cap (a+i) (w-i) (by omega) (by omega) h
    have hv := av (w-i) (by omega)
    rw [show t-(w-i) = a+i by unfold a; omega] at hv
    simp only [k, ← Nat.cast_sum, sum_klen hy hp hc he] at hv
    have hv' : (w-i) * oddCount p y ≤ m * ∑ l ∈ range (w-i), klen y (a+i+l) := by
      exact_mod_cast hv
    exact (not_lt_of_ge ((Nat.mul_le_mul_left _ hK).trans
      (hv'.trans (Nat.mul_le_mul_right _ hn)))) hh
  have gp : ∀ j, gterm y (j+m) = gterm y j := fun j => by
    simp only [gterm, klen, m, sp]
  have hwg : ∑ i ∈ range w, gterm y (a+i) ≤ (d : ℝ)/U := by
    calc
      _ ≤ ∑ _i ∈ range w, 1/(U : ℝ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast high i (mem_range.mp hi)))
      _ = (w : ℝ)/U := by rw [sum_const, card_range, nsmul_eq_mul, ← div_eq_mul_one_div]
      _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hd) (by positivity)
  have hout := arc4_le hy hN hu (a+w) (m-w)
  have hq := quadCharge_mono (show m-w ≤ n-d by unfold w; omega)
  apply (lam_le_sum_g hy hp hc he).trans
  change ∑ i ∈ range m, gterm y i ≤ _
  rw [← sum_shift_period gp a]
  have hs := sum_range_add (fun j => gterm y (a+j)) w (m-w)
  rw [Nat.add_sub_of_le hw] at hs
  rw [hs]
  simp only [← Nat.add_assoc]
  exact add_le_add hwg (hout.trans (div_le_div_of_nonneg_right
    (by exact_mod_cast hq) (by positivity)))
#print axioms suffix_gap

theorem loss_step {s t k l : ℕ} (ht : 1024 ≤ t) (hl : 1 ≤ l)
    (he : 2^(k+l)*t + 2^k = 3^k*(s+1)) :
    306*log ((t : ℝ)+1) ≤ 306*log ((s : ℝ)+1) + (179*k-305)*log 2 := by
  have ht0 : (0 : ℝ) < t := by exact_mod_cast (show 0<t by omega)
  have he' : (2 : ℝ)^(k+1)*t ≤ 3^k*((s : ℝ)+1) := by
    have ha := Nat.mul_le_mul_right t (Nat.pow_le_pow_right (by decide : 0<2)
      (show k+1 ≤ k+l by omega))
    exact_mod_cast (show 2^(k+1)*t ≤ 3^k*(s+1) from ha.trans ((Nat.le_add_right _ _).trans he.le))
  have h := Real.log_le_log (by positivity) he'
  rw [Real.log_mul (by positivity) ht0.ne', Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow] at h
  push_cast at h
  have h32 := Real.log_le_log (by positivity)
    (show (3:ℝ)^306 ≤ 2^485 by exact_mod_cast (show 3^306 ≤ 2^485 by decide +kernel))
  rw [Real.log_pow, Real.log_pow] at h32
  norm_num at h32
  have hsmall : 306 * log (((t:ℝ)+1)/t) ≤ log 2 := by
    have h01 : ((t:ℝ)+1)/t ≤ 1025/1024 := by
      rw [div_le_div_iff₀ ht0 (by norm_num)]
      linarith [(show (1024:ℝ) ≤ t by exact_mod_cast ht)]
    have hp : (1025/1024:ℝ)^306 ≤ 2 := by
      rw [div_pow, div_le_iff₀ (by positivity)]
      exact_mod_cast (show 1025^306 ≤ 2*1024^306 by decide +kernel)
    have hh := Real.log_le_log (by positivity)
      ((pow_le_pow_left₀ (by positivity) h01 306).trans hp)
    rw [Real.log_pow] at hh
    norm_num at hh
    exact hh
  rw [Real.log_div (by positivity) ht0.ne'] at hsmall
  linarith [mul_le_mul_of_nonneg_left h32 (Nat.cast_nonneg (α := ℝ) k)]
#print axioms loss_step

def inv3 (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv3 z D j
   let M := 2 ^ min D (2 ^ (j+1))
   u * (M+2-(z*u &&& (M-1))) &&& (M-1)
def live (D w u v : Nat) : Nat → Nat
 | 0 => 2^D-1
 | i+1 =>
   let c := (u <<< (w-i)) &&& (2^D-1)
   live D w u v i &&& (if v.testBit i then c else 2^D-1-c)
theorem match_live {D w u v l : Nat} (hl : 1 ≤ l) (hl' : l ≤ D)
    (hw : w ≤ D) (hv : v = ((u <<< l) % 2^D) >>> (D-w)) :
    live D w u v w ≠ 0 := by
  have check : ∀ i ≤ w, (live D w u v i).testBit (D-l) = true := by
    intro i
    induction i with
    | zero => intro; simp [live, show D-l < D by omega]
    | succ i ih =>
      intro hi
      let c := (u <<< (w-i)) &&& (2^D-1)
      have hd : D-l < D := by omega
      have hb : c.testBit (D-l) = v.testBit i := by
        have hdi : D-w+i < D := by omega
        have hg : (D-l ≥ w-i) ↔ (D-w+i ≥ l) := by omega
        have hidx : D-l-(w-i) = D-w+i-l := by omega
        simp only [c, hv, Nat.testBit_shiftRight, Nat.testBit_and, Nat.testBit_mod_two_pow,
          Nat.testBit_two_pow_sub_one, Nat.testBit_shiftLeft, hg, hidx, hd, hdi,
          decide_true, Bool.and_true, Bool.true_and]
      have hc : c < 2^D := by
        rw [show c = (u <<< (w-i)) % 2^D from Nat.and_two_pow_sub_one_eq_mod _ _]
        exact Nat.mod_lt _ (Nat.two_pow_pos D)
      rw [live, Nat.testBit_and, ih (by omega), Bool.true_and]
      change (if v.testBit i then c else 2^D-1-c).testBit (D-l) = true
      split
      · exact hb.trans (by assumption)
      · rw [show 2^D-1-c = 2^D-(c+1) by omega, Nat.testBit_two_pow_sub_succ hc, hb]
        rename_i hf
        simp [hd, hf]
  intro h
  have := check w (Nat.le_refl w)
  simp [h] at this
#print axioms match_live

def ok (B H j : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let M := 2^D
 let T := 3^(b-a) <<< (B-b)
 let z := 3^a
 let u := inv3 z D (D.log2+1)
 let w := D-((3^(b-a)).log2+1+(B-b))
 let X := u >>> (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
def row (B H : Nat) : Bool :=
 decide (32 ≤ B ∧ B < H) && (List.range 32).all (ok B H)

def tableOK (h : Nat) : List Nat → Bool
 | [] => true
 | H::hs => row ((h+305)/306) H &&
     tableOK (h+179*(H-1)-610) hs

end Suffix

/-! The two-run residue test. -/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem inv3_lt (z D j : ℕ) : inv3 z D (j+1) < 2^D := by
  rw [inv3]
  simp only [Nat.and_two_pow_sub_one_eq_mod]
  exact (Nat.mod_lt _ (Nat.two_pow_pos _)).trans_le
    (Nat.pow_le_pow_right (by decide) (min_le_left _ _))

theorem split_mod {M u z v : ℕ} (hu : u < M) (hz : z < M) (hv : v < M)
    (he : (z+v)%M = u) : z+v = u ∨ z+v = M+u := by
  by_cases h : z+v < M
  · rw [Nat.mod_eq_of_lt h] at he
    omega
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at he
    omega

theorem small_test {D u z l T : ℕ} (hu : u < 2^D) (hz : z ≤ T)
    (hl : 1 ≤ l) (hl' : l ≤ D) (he : (z+(u <<< l)%2^D)%2^D = u)
    (hc : ((List.range D).all fun i =>
      decide (T < ((2^D+u-((u <<< (i+1)) &&& (2^D-1))) &&& (2^D-1)))) = true) :
    False := by
  simp only [List.all_eq_true, List.mem_range, decide_eq_true_eq,
    Nat.and_two_pow_sub_one_eq_mod] at hc
  specialize hc (l-1) (by omega)
  rw [Nat.sub_add_cancel hl] at hc
  have hm := Nat.two_pow_pos D
  have hz' := hz.trans_lt (hc.trans (Nat.mod_lt _ hm))
  have hv := Nat.mod_lt (u <<< l) hm
  rcases split_mod hu hz' hv he with h|h
  · rw [show 2^D+u-(u <<< l)%2^D = 2^D+z by omega, Nat.add_mod_left,
        Nat.mod_eq_of_lt hz'] at hc
    omega
  · rw [show 2^D+u-(u <<< l)%2^D = z by omega, Nat.mod_eq_of_lt hz'] at hc
    omega

/-- If z fits below the retained bits then adding it changes those bits by at most one. -/
theorem large_test {D u z l T w : ℕ} (hu : u < 2^D) (hz : z ≤ T)
    (hl : 1 ≤ l) (hl' : l ≤ D) (he : (z+(u <<< l)%2^D)%2^D = u)
    (hw : w ≤ D) (ht : T < 2^(D-w)) (hx : 1 < u >>> (D-w))
    (h0 : live D w u (u >>> (D-w)) w = 0)
    (h1 : live D w u ((u >>> (D-w))-1) w = 0) : False := by
  let v := (u <<< l)%2^D
  let R : ℕ := 2^(D-w)
  have hr : 0 < R := Nat.two_pow_pos _
  have hv : v < 2^D := Nat.mod_lt _ (Nat.two_pow_pos _)
  have hz' : z < R := hz.trans_lt ht
  have hr' : R ≤ 2^D := Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _)
  rw [Nat.shiftRight_eq_div_pow] at hx
  have hru : R ≤ u := by
    by_contra! h
    have hh : u / R = 0 := Nat.div_eq_of_lt h
    change 1 < u / R at hx
    omega
  have e : z+v=u := by
    rcases split_mod hu (hz'.trans_le hr') hv he with h|h
    · exact h
    · omega
  have lo : v / R ≤ u / R := Nat.div_le_div_right (by omega)
  have hi : u / R ≤ v / R + 1 := by
    rw [← Nat.add_div_right v hr]
    exact Nat.div_le_div_right (by omega)
  have pair : u / R = v / R ∨ u / R - 1 = v / R := by
    rcases lo.eq_or_lt with h | h
    · exact Or.inl h.symm
    · exact Or.inr (by rw [Nat.le_antisymm hi h, Nat.add_sub_cancel])
  rcases pair with h|h
  · apply match_live hl hl' hw _ h0
    simp only [Nat.shiftRight_eq_div_pow]
    exact h
  · apply match_live hl hl' hw _ h1
    simp only [Nat.shiftRight_eq_div_pow]
    exact h

theorem clip_shift {l D u z : ℕ} (hu : u < 2^D)
    (h : z + u * 2^l ≡ u [MOD 2^D]) :
    (z + (u <<< min l D)%2^D)%2^D = u := by
  rw [Nat.add_mod_mod, Nat.shiftLeft_eq]
  change (z+u*2^l)%2^D = u%2^D at h
  rw [Nat.mod_eq_of_lt hu] at h
  rcases le_total l D with hl|hl
  · rwa [min_eq_left hl]
  rw [min_eq_right hl]
  have h1 : 2^D ∣ u*2^l := dvd_mul_of_dvd_right (pow_dvd_pow _ hl) _
  rw [← Nat.add_mod_mod, Nat.mod_eq_zero_of_dvd h1, add_zero] at h
  rw [← Nat.add_mod_mod, Nat.mod_eq_zero_of_dvd (dvd_mul_left _ _), add_zero, h]

theorem reduce_test {a D z u l t : ℕ} (hu : u < 2^D)
    (hi : 3^a*u &&& (2^D-1) = 1) (hd : 0 < D)
    (he : 3^a*z = 2^l*t+1) (ht : 2^D ∣ t+1) :
    (z + (u <<< min l D)%2^D)%2^D = u := by
  apply clip_shift hu
  have h0 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right ht (2^l))
  have h : 3^a*z+2^l ≡ 1 [MOD 2^D] := by
    rw [he, show 2^l*t+1+2^l = 1+2^l*(t+1) by ring]
    exact h0.add_left 1
  have hi' : 3^a*u ≡ 1 [MOD 2^D] := by
    change (3^a*u)%2^D = 1%2^D
    rw [Nat.mod_eq_of_lt (one_lt_pow₀ (by decide) hd.ne'),
      ← Nat.and_two_pow_sub_one_eq_mod]
    exact hi
  have h2 := h.mul_right u
  rw [show (3^a*z+2^l)*u = 3^a*u*z+u*2^l by ring, one_mul] at h2
  have h3 := (hi'.mul_right z).add_right (u*2^l)
  rw [one_mul] at h3
  exact h3.symm.trans h2

theorem bucket {B k : ℕ} (hk : 0 < k) {g : ℕ} (hg : k ≤ g*B/32) :
    ∃ j < g, j*B/32+1 ≤ k ∧ k ≤ (j+1)*B/32 := by
  induction g with
  | zero => simp at hg; omega
  | succ g ih =>
    by_cases h : k ≤ g*B/32
    · obtain ⟨j,hj,h1,h2⟩ := ih h
      exact ⟨j,by omega,h1,h2⟩
    exact ⟨g,by omega,by omega,hg⟩

theorem scaled {a k b B t : ℕ} (ha : a ≤ k) (hb : k ≤ b) (hB : b ≤ B)
    (ht : 2^k*t ≤ 2^B) : 3^(k-a)*t ≤ 3^(b-a) <<< (B-b) := by
  have ht' : t ≤ 2^(B-k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [← pow_add, Nat.add_sub_of_le (by omega : k ≤ B)]
    exact ht
  rw [Nat.shiftLeft_eq]
  calc
    _ ≤ 3^(k-a)*2^(B-k) := Nat.mul_le_mul_left _ ht'
    _ = 3^(k-a)*(2^(b-k)*2^(B-b)) := by rw [← pow_add, show b-k+(B-b)=B-k by omega]
    _ ≤ 3^(k-a)*(3^(b-k)*2^(B-b)) := by gcongr; norm_num
    _ = _ := by rw [← mul_assoc, ← pow_add, show k-a+(b-k)=b-a by omega]

/-- Every pair with total at least H would violate one of the checked tests. -/
theorem reject {B H j k k' s t l : ℕ}
    (hok : ok B H j = true) (hle : j*B/32+1 ≤ k)
    (hge : k ≤ (j+1)*B/32) (hb : (j+1)*B/32 ≤ B) (hH : B < H)
    (hs : s+1 ≤ 2^B) (hk : 2^k ∣ s+1) (hk' : 2^k' ∣ t+1)
    (hl : 1 ≤ l) (he : 2^(k+l)*t+2^k = 3^k*(s+1))
    (hg : 306*k'+305 ≤ 306*B+179*k) : k+k' < H := by
  let a := j*B/32+1
  let b := (j+1)*B/32
  let D := H-b
  let u := inv3 (3^a) D (D.log2+1)
  let W := D-((3^(b-a)).log2+1+(B-b))
  let Z := 3^(b-a) <<< (B-b)
  change a ≤ k at hle
  change k ≤ b at hge
  change b ≤ B at hb
  by_contra! hsum
  obtain ⟨r, hr⟩ := hk
  rw [hr] at he hs
  have hz : 3^a*(3^(k-a)*r) = 2^l*t+1 := by
    rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hle]
    apply Nat.mul_left_cancel (Nat.two_pow_pos k)
    rw [pow_add] at he
    calc
      _ = 3^k*(2^k*r) := by ring
      _ = _ := by rw [← he]; ring
  have hd : 0 < D := by unfold D; omega
  have hdv : 2^D ∣ t+1 := dvd_trans (pow_dvd_pow _ (by unfold D; omega : D ≤ k')) hk'
  have hu : u < 2^D := inv3_lt _ _ _
  have hZ : 3^(k-a)*r ≤ Z := scaled hle hge hb hs
  have hmin : 1 ≤ min l D := by omega
  have hmax := min_le_right l D
  unfold ok at hok
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hok
  rcases hok with easy | ⟨hi,hc⟩
  · change 485*b ≤ 306*(H-1-B) at easy
    omega
  have hres := reduce_test hu hi hd hz hdv
  by_cases h : D ≤ 256
  · rw [ite_eq_left h] at hc
    exact small_test hu hZ hmin hmax hres hc
  rw [ite_eq_right h] at hc
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
  exact large_test hu hZ hmin hmax hres (show W ≤ D from Nat.sub_le _ _)
    hc.1.1.2.1 hc.1.1.2.2 hc.1.2 hc.2

end Suffix
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

/-- An upper bound for log₂(s+1), measured in units of 1/306. -/
def Height (s h : ℕ) := 306*log ((s:ℝ)+1) ≤ (h:ℝ)*log 2

theorem height_of_lt {s h : ℕ} (hs : s < 2^(h/306)) : Height s h := by
  have hh : (s:ℝ)+1 ≤ 2^(h/306) := by
    exact_mod_cast (show s+1 ≤ 2^(h/306) from hs)
  have he := Real.log_le_log (by positivity) hh
  rw [Real.log_pow] at he
  have hn : (306:ℝ)*(↑(h/306 : ℕ):ℝ) ≤ h := by
    exact_mod_cast (show 306*(h/306) ≤ h by omega)
  unfold Height
  linarith [mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

theorem height_pow {s h B : ℕ} (hs : Height s h) (hb : h ≤ 306*B) :
    s+1 ≤ 2^B := by
  have hh : (s:ℝ)+1 ≤ 2^B := by
    apply (Real.log_le_log_iff (by positivity) (by positivity)).mp
    rw [Real.log_pow]
    have hn : (h:ℝ) ≤ 306*B := by exact_mod_cast hb
    unfold Height at hs
    linarith [mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  exact_mod_cast hh

theorem height_k {y j h : ℕ} (hy : y%2=1) (hs : Height (start y j) h) :
    306*klen y j ≤ h := by
  unfold Height at hs
  have hh : 306*(klen y j:ℝ) ≤ h := by
    apply le_of_mul_le_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2))
    linarith [klen_log hy j]
  exact_mod_cast hh

theorem block_info {y : ℕ} (hy : y%2=1) (j : ℕ) :
    1 ≤ klen y j ∧ 2^klen y j ∣ start y j+1 ∧
    ∃ l ≥ 1, 2^(klen y j+l)*start y (j+1)+2^klen y j =
      3^klen y j*(start y j+1) := by
  have hs := start_odd hy j
  obtain ⟨k,l,hk,hl,ho,hv,-,hb⟩ := block_spec hs
  have hkl : klen y j = k := by
    unfold klen
    rw [hb, (even_run hv).2, oddCount_of_odd ho]
  rw [hkl]
  refine ⟨hk, two_pow_dvd_of_odd_run ho, l, hl, ?_⟩
  have he := block_exact hs
  unfold klen at hkl
  rw [hkl,hb] at he
  rw [start_succ, hb]
  exact he

theorem growth {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (j : ℕ) :
    306*log ((start y (j+1):ℝ)+1) ≤
    306*log ((start y j:ℝ)+1) + (179*klen y j-305)*log 2 := by
  obtain ⟨-,-,l,hl,he⟩ := block_info hy j
  exact loss_step (by have := start_floor hu (j+1); omega) hl he

theorem pair_bound {y N j h H : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hs : Height (start y j) h)
    (hr : row ((h+305)/306) H = true) :
    klen y j + klen y (j+1) < H := by
  let B := (h+305)/306
  change row B H = true at hr
  simp only [row, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at hr
  have hb : h ≤ 306*B := by unfold B; omega
  have hk := height_k hy hs
  obtain ⟨hk0,hd,l,hl,he⟩ := block_info hy j
  obtain ⟨i,hi,ha,hb'⟩ := bucket hk0 (show klen y j ≤ 32*B/32 by omega)
  have hc : (i+1)*B/32 ≤ B := by
    have := Nat.mul_le_mul_right B (show i+1 ≤ 32 by omega)
    omega
  refine reject (hr.2 i hi) ha hb' hc hr.1.2 (height_pow hs hb) hd
    (block_info hy (j+1)).2.1 hl he ?_
  have hcomp : 306*(klen y (j+1):ℝ)+305 ≤ 306*B + 179*klen y j := by
    have h2 := Real.log_pos (by norm_num : (1:ℝ)<2)
    apply le_of_mul_le_mul_right _ h2
    have hbR : (h:ℝ) ≤ 306*B := by exact_mod_cast hb
    unfold Height at hs
    linarith [growth hy hN hu j, klen_log hy (j+1), mul_le_mul_of_nonneg_right hbR h2.le]
  exact_mod_cast hcomp

theorem advance_height {y N j h : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hs : Height (start y j) h) :
    Height (start y (j+1)) (h+179*(h/306)-305) := by
  have hk := height_k hy hs
  have hn : (h:ℝ)+179*klen y j ≤ (↑(h+179*(h/306)-305 : ℕ):ℝ)+305 := by
    exact_mod_cast (show h+179*klen y j ≤ h+179*(h/306)-305+305 by omega)
  unfold Height at *
  linarith [growth hy hN hu j, mul_le_mul_of_nonneg_right hn
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

theorem pair_height {y N j h H : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hs : Height (start y j) h)
    (hk : klen y j + klen y (j+1) < H) :
    Height (start y (j+2)) (h+179*(H-1)-610) := by
  have hn : (h:ℝ)+179*(klen y j + (klen y (j+1):ℝ)) ≤
      (↑(h+179*(H-1)-610 : ℕ):ℝ)+610 := by
    exact_mod_cast (show h+179*(klen y j + klen y (j+1)) ≤ h+179*(H-1)-610+610 by omega)
  unfold Height at *
  linarith [growth hy hN hu j, growth hy hN hu (j+1), mul_le_mul_of_nonneg_right hn
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

/-- Joint budget for full pairs, single-run estimate for any remaining runs. -/
def arcBound : ℕ → ℕ → List ℕ → ℕ
  | 0, _, _ => 0
  | j+1, h, [] => h/306 + arcBound j (h+179*(h/306)-305) []
  | 1, h, _::_ => h/306
  | j+2, h, H::hs => H-1 + arcBound j (h+179*(H-1)-610) hs

theorem arc_le {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (j a h : ℕ) (hs : List ℕ) (ht : tableOK h hs = true) (hs0 : Height (start y a) h) :
    ∑ i ∈ range j, klen y (a+i) ≤ arcBound j h hs := by
  induction j using Nat.strong_induction_on generalizing a h hs with
  | ind j ih =>
    cases j with
    | zero => simp [arcBound]
    | succ j =>
      have hk := height_k hy hs0
      cases hs with
      | nil =>
        have hi := ih j (by omega) (a+1) _ [] rfl (advance_height hy hN hu hs0)
        rw [arcBound, show j+1 = 1+j by omega, sum_range_add, sum_range_one, Nat.add_zero]
        simp only [← Nat.add_assoc]
        omega
      | cons H hs =>
        cases j with
        | zero =>
          rw [arcBound, sum_range_succ, sum_range_zero, zero_add, Nat.add_zero]
          omega
        | succ j =>
          simp only [tableOK, Bool.and_eq_true] at ht
          have hp := pair_bound hy hN hu hs0 ht.1
          have hi := ih j (by omega) (a+2) _ hs ht.2 (pair_height hy hN hu hs0 hp)
          rw [arcBound, show j+1+1 = 2+j by omega, sum_range_add, sum_range_succ,
            sum_range_one, Nat.add_zero]
          simp only [← Nat.add_assoc]
          omega

def capOK (n d K h : ℕ) (hs : List ℕ) : Bool :=
  (List.range d).all fun i => decide (n*arcBound (i+1) h hs < (i+1)*K)

theorem cap_of_table {y N n d K h : ℕ} {hs : List ℕ} (hy : y%2=1)
    (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (ht : tableOK h hs = true) (hc : capOK n d K h hs = true)
    (a j : ℕ) (hj : 0 < j) (hd : j ≤ d) (hs0 : start y a < 2^(h/306)) :
    n * (∑ i ∈ range j, klen y (a+i)) < j*K := by
  simp only [capOK, List.all_eq_true, List.mem_range, decide_eq_true_eq] at hc
  specialize hc (j-1) (by omega)
  rw [Nat.sub_add_cancel hj] at hc
  exact lt_of_le_of_lt (Nat.mul_le_mul_left n (arc_le hy hN hu j a h hs ht
    (height_of_lt hs0))) hc

end Suffix

/-! A determinant-one step for the odd count, with two exact integer checks. -/

namespace Suffix
open Cycles Terras Real Finset

/-- Write (p,K) in the basis (A,B), (C,D). Its gap is positive and
smaller than the first basis gap, while the second basis gap is negative.
Both integral coordinates are therefore positive. -/
theorem determinant_step {A B C D p K : ℕ} (hdet : A*D = B*C+1)
    (hK : 0 < K) (hl : (C:ℝ)*log 2 < D*log 3)
    (hg : 0 < (p:ℝ)*log 2-K*log 3)
    (hu : (p:ℝ)*log 2-K*log 3 < A*log 2-B*log 3) : B+D ≤ K := by
  have hd : (A:ℝ)*D = B*C+1 := by exact_mod_cast hdet
  have hx : (K:ℝ)*C < p*D := by
    apply lt_of_mul_lt_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2)).le
    linarith only [mul_pos (show (0:ℝ) < K by exact_mod_cast hK) (sub_pos.mpr hl),
      mul_nonneg (Nat.cast_nonneg (α:=ℝ) D) hg.le]
  have hxN : K*C+1 ≤ p*D := Nat.succ_le_of_lt (by exact_mod_cast hx)
  have hx1 : (K:ℝ)*C+1 ≤ p*D := by exact_mod_cast hxN
  have hy : (p:ℝ)*B < K*A := by
    by_contra! h
    have e : (p*D-K*C : ℝ)*(A*log 2-B*log 3) +
        (p*B-K*A : ℝ)*(D*log 3-C*log 2) = p*log 2-K*log 3 := by
      linear_combination ((p:ℝ)*log 2-K*log 3)*hd
    have h1 := mul_nonneg (sub_nonneg.mpr hx1) (hg.trans hu).le
    have h2 := mul_nonneg (sub_nonneg.mpr h) (sub_pos.mpr hl).le
    linarith only [hu, e, h1, h2]
  have hyN : p*B+1 ≤ K*A := Nat.succ_le_of_lt (by exact_mod_cast hy)
  have e : K*(A*D) = K*(B*C+1) := congrArg (fun t => K*t) hdet
  nlinarith only [Nat.mul_le_mul_right B hxN, Nat.mul_le_mul_right D hyN, e]

/-- Use the upper log 2 bound and lower log 3 bound to check the second vector. -/
theorem compare_lower {C D L2 L3 : ℕ} (h2 : log 2 < (L2:ℝ)/10^55)
    (h3 : (L3:ℝ)/10^55 < log 3) (hc : C*L2 < D*L3) :
    (C:ℝ)*log 2 < D*log 3 := by
  calc
    _ ≤ (C:ℝ)*((L2:ℝ)/10^55) := mul_le_mul_of_nonneg_left h2.le (by positivity)
    _ < (D:ℝ)*((L3:ℝ)/10^55) := by
      rw [← mul_div_assoc, ← mul_div_assoc]
      exact div_lt_div_of_pos_right (by exact_mod_cast hc) (by positivity)
    _ ≤ _ := mul_le_mul_of_nonneg_left h3.le (by positivity)

/-- Compare the two arc contributions with a rational lower bound on the gap. -/
theorem compare_gap {N U d Q G : ℕ} (hN : 0 < N) (hU : 0 < U)
    (hc : (d*(4*N)+U*Q)*10^55 < G*(U*(4*N))) :
    (d:ℝ)/U + (Q:ℝ)/(4*N) < (G:ℝ)/10^55 := by
  rw [div_add_div _ _ (by positivity) (by positivity),
    div_lt_div_iff₀ (by positivity) (by positivity)]
  exact_mod_cast hc

end Suffix
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

def low2 : ℕ := 6931471805599453094172321214581765680755001343602552541
def low3 : ℕ := 10986122886681096913952452369225257046474905578227494517

theorem log_brackets :
    (low2:ℝ)/10^55 < log 2 ∧ log 2 < (↑(low2+1:ℕ):ℝ)/10^55 ∧
    (low3:ℝ)/10^55 < log 3 ∧ log 3 < (↑(low3+1:ℕ):ℝ)/10^55 := by
  obtain ⟨hl2,hu2,hl3,hu3⟩ := log_two_three_55
  unfold low2 low3
  exact ⟨by exact_mod_cast hl2, by norm_num at hu2 ⊢; exact hu2,
    by exact_mod_cast hl3, by norm_num at hu3 ⊢; exact hu3⟩

/-- One step replaces the known lower bound K by B+D. -/
theorem advance {y p N n K h : ℕ} {hs : List ℕ}
    (hy : y % 2 = 1) (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) (hn : runs p y ≤ n)
    (hK : K ≤ oddCount p y) (ht : tableOK h hs = true) (d A B C D : ℕ)
    (hcap : capOK n d K h hs = true)
    (hcert : A*D = B*C+1 ∧ C*(low2+1) < D*low3 ∧ 0 < A ∧ B*(low3+1) < A*low2 ∧
      (d*(4*N)+2^(h/306)*quadCharge (n-d))*10^55 <
        (A*low2-B*(low3+1))*(2^(h/306)*(4*N))) :
    B+D ≤ oddCount p y := by
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega, pos_zero] at e
    omega
  have hK0 := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hK0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨h2,h2',h3,h3'⟩ := log_brackets
  obtain ⟨hdet,hl,hA,hAB,htest⟩ := hcert
  have hn0 : 0 < N := by omega
  have hU := Nat.two_pow_pos (h/306)
  refine determinant_step hdet hK0 (compare_lower h2' h3 hl) (sub_pos.mpr hg) ?_
  have hgap := suffix_gap hy hp hc he hn0 hu hU hm hn hK (cap_of_table hy hN hu ht hcap)
  exact lt_trans (hgap.trans_lt (compare_gap hn0 hU htest)) (lam_lower h2 h3' hA hAB)

/-- The repository's strict upper bound contradicts the last lower bound. -/
theorem finish {x p N n : ℕ} (a b top : ℕ) (hN : 1024 ≤ N)
    (hnum : 2*n ≤ N ∧ n ≤ 2^a ∧ top < 2^b ∧
      (65^n-41^n)*(231+a+58*b) ≤ 24*top*41^(n-1))
    (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ N-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1)
    (chain : ∀ {y q : ℕ}, y%2 = 1 → 0 < q → T^[q] y = y → T^[q-1] y % 2 = 0 →
      Unreachable (N-1) y → runs q y ≤ n → 1 ≤ oddCount q y → top ≤ oddCount q y) :
    n+1 ≤ runs p x := by
  obtain ⟨hl2,hu2,hl3,hu3⟩ := log_brackets
  obtain ⟨h2n,ha,hb,hc⟩ := hnum
  refine no_mcycles_of_pairs (N:=N) (n:=n) (d:=55) (a:=a) (b:=b) (K1:=top)
    (L2:=low2) (L2':=low2+1) (L3:=low3) (L3':=low3+1) measureHyp
    hl2 hu2 hl3 hu3 (by omega) h2n ha hb hc ?_ hx hp hcyc hreach hnt
  intro y q hy hq he hpred hu _ hn hk hlt _ _
  exact (not_lt_of_ge (chain hy hq he hpred hu hn hk)) hlt

/-- A new initial height and the remaining rows give a new universal cap. -/
theorem restart {h H : ℕ} {hs : List ℕ}
    (ht : tableOK h (H::hs) = true) : tableOK (h+179*(H-1)-610) hs = true := by
  rw [tableOK, Bool.and_eq_true] at ht
  exact ht.2

end Suffix
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem rows28 : tableOK (306*35)
    [44,74,115,184,296,476,765,1237,1992,3209,5182,8357,13487,21764,35125,56687,91487,147656,238308,384614] = true := by decide +kernel

theorem runs_ge_49_at_28 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 49 ≤ runs p x := by
  have hN : 1024 ≤ 2^28 := by decide +kernel
  refine finish (N:=2^28) (n:=48) 6 50 914781359212850 hN (by decide +kernel)
    hx hp hcyc reach_28 hnt ?_
  intro y q hy hq hc he hu hn k0
  have k1 := advance hy hq hc he hN hu hn k0 rows28
    0 125743 79335 176251 111202
    (by decide +kernel) (by decide +kernel)
  have k2 := advance hy hq hc he hN hu hn k1 rows28
    28 301994 190537 16785921 10590737
    (by decide +kernel) (by decide +kernel)
  have k3 := advance hy hq hc he hN hu hn k2 rows28
    44 17087915 10781274 85137581 53715833
    (by decide +kernel) (by decide +kernel)
  have k4 := advance hy hq hc he hN hu hn k3 rows28
    48 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have k5 := advance hy hq hc he hN hu hn k4 (restart rows28)
    48 683381996816440 431166034846567 766512153894657 483615324366283
    (by decide +kernel) (by decide +kernel)
  exact k5

#print axioms runs_ge_49_at_28

theorem rows38 : tableOK (306*49)
    [62,95,152,247,396,635,1023,1651,2662,4296,6931,11183,18048,29124,47005,75862,122436,197603,318920] = true := by decide +kernel

theorem runs_ge_62_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 62 ≤ runs p x := by
  have hN : 1024 ≤ 2^38 := by decide +kernel
  refine finish (N:=2^38) (n:=61) 6 54 11985484530117643 hN (by decide +kernel)
    hx hp hcyc reach_38 hnt ?_
  intro y q hy hq hc he hu hn k0
  have k1 := advance hy hq hc he hN hu hn k0 rows38
    0 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have k2 := advance hy hq hc he hN hu hn k1 rows38
    50 630138897 397573379 9809721694 6189245291
    (by decide +kernel) (by decide +kernel)
  have k3 := advance hy hq hc he hN hu hn k2 rows38
    57 10439860591 6586818670 103768467013 65470613321
    (by decide +kernel) (by decide +kernel)
  have k4 := advance hy hq hc he hN hu hn k3 rows38
    61 217976794617 137528045312 1193652440098 753110839881
    (by decide +kernel) (by decide +kernel)
  have k5 := advance hy hq hc he hN hu hn k4 (restart rows38)
    61 9115015689657667 5750934602875680 9881527843552324 6234549927241963
    (by decide +kernel) (by decide +kernel)
  exact k5

#print axioms runs_ge_62_at_38

theorem rows71 : tableOK (306*81)
    [93,149,241,387,622,1001,1615,2603,4203,6779,10940,17657,28493,45984,74220,119778,193316] = true := by decide +kernel

theorem runs_ge_108_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 108 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  refine finish (N:=2^71) (n:=107) 7 89 347354084702895683704606156 hN (by decide +kernel)
    hx hp hcyc hreach hnt ?_
  intro y q hy hq hc he hu hn k0
  have k1 := advance hy hq hc he hN hu hn k0 rows71
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by decide +kernel) (by decide +kernel)
  have k2 := advance hy hq hc he hN hu hn k1 rows71
    98 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    (by decide +kernel) (by decide +kernel)
  have k3 := advance hy hq hc he hN hu hn k2 rows71
    107 325919355854421968365 205632218873398596256 12261796429850908150604 7736332199829210068325
    (by decide +kernel) (by decide +kernel)
  have k4 := advance hy hq hc he hN hu hn k3 (restart rows71)
    107 272519130235098249773351391 171940427682738454384974395 278024068491311595647009290 175413657020157229319631761
    (by decide +kernel) (by decide +kernel)
  exact k4

#print axioms runs_ge_108_at_71

end Suffix
