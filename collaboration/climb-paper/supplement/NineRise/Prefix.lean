import Five202.Complete

/-!
# Seven and nine rises at the 38-bit floor

See ../astra-31/nine.md. The two finite coverage statements are explicit
arguments. The 21 exceptional walks are checked in the kernel here.
-/
namespace NineRise
open Cycles Terras RunBridge Suffix Finset Trade
set_option maxRecDepth 40000
set_option maxHeartbeats 6000000

def xs : List ℕ :=
  [2471608981503, 2696265334783, 2957716855807,
   3900957859839, 4044398002175, 4455065516191,
   4555718787071, 4636780947967, 5392530669567,
   5660814665727, 5851436789759, 5915433711615,
   6066597003263, 6682598274287, 6871113426943,
   6955171421951, 7363374252031, 8088796004351,
   8491221998591, 8538394984447, 8777155184639]

theorem escapes : xs.all (fun x => decide (Escape.walk 10 x ≤ 2)) = true := by
  decide +kernel

def Seven : Prop :=
  ∀ x : ℕ, x%2 = 1 → x < 2^46 → 59 < RunBridge.count 7 x → ∃ j, T^[j] x = 1

def Window (x : ℕ) : Prop :=
  2^43 ≤ start x 1 ∧ ∀ i : ℕ, 2 ≤ i → i ≤ 8 → 2^46 ≤ start x i

def Cover : Prop :=
  ∀ x : ℕ, x%2 = 1 → 1024 ≤ x → x < 2^43 → Window x →
    RunBridge.count 7 x ≤ 59 → 68 < RunBridge.count 9 x → x ∈ xs

theorem price (seven : Seven) (nine : Cover) {x : ℕ} (hx : x%2 = 1)
    (hu : Unreachable (2^38-1) x) (ht : x < 2^43) (hw : Window x) :
    RunBridge.count 9 x ≤ 68 := by
  have h7 : RunBridge.count 7 x ≤ 59 := by
    by_contra! h
    obtain ⟨j,hj⟩ := seven x hx (ht.trans (by decide)) h
    have := hu.floor j
    omega
  by_contra! h
  have lo : 2^38-1 < x := hu.floor 0
  have e := List.all_eq_true.mp escapes x (nine x hx (by omega) ht hw h7 h)
  rw [decide_eq_true_eq, Escape.walk_eq] at e
  have := hu.floor (2^10)
  omega

theorem prices (seven : Seven) (nine : Cover) {y : ℕ} {z : ℕ → ℕ}
    (hy : y%2 = 1) (hu : Unreachable (2^38-1) y) (Z : Envelope y 74 z) :
    Envelope y 46 (fun j => 59 + z (j-7)) ∧
    ∀ a j, start y a < 2^43 → Window (start y a) →
      ∑ i ∈ range j, klen y (a+i) ≤ 68 + z (j-9) := by
  have hn : 1024 ≤ 2^38 := by decide
  have ft : Fine y (306*74) z := fun a j hs => Z a j (height_pow hs le_rfl)
  have D := prunePrefix (e:=306*46) hy hn hu seven le_rfl (by decide) ft
  refine ⟨fun a j hs => D a j (height_of_lt hs), ?_⟩
  intro a j hs hw
  have q := price seven nine (start_odd hy a) (hu.shift (pos y a)) hs hw
  rw [count_eq hy] at q
  by_cases hj : j ≤ 9
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (q.trans (Nat.le_add_right _ _))
  have hs0 : Height (start y a) (306*43) := height_of_lt hs
  have hu9 : Height (start y (a+9)) (306*74) := by
    have hq : (↑(∑ i ∈ range 9, klen y (a+i) : ℕ):ℝ) ≤ 68 := by exact_mod_cast q
    unfold Height at hs0 ⊢
    have hp := Real.log_pos (by norm_num : (1:ℝ) < 2)
    have gr := grow hy hn hu a 9
    push_cast at hs0 gr hq ⊢
    linarith only [hs0, gr, mul_le_mul_of_nonneg_right hq hp.le, hp]
  have sp := sum_range_add (fun i => klen y (a+i)) 9 (j-9)
  rw [Nat.add_sub_of_le (by omega)] at sp
  simp only [← Nat.add_assoc] at sp
  rw [sp]
  exact Nat.add_le_add q (ft (a+9) (j-9) hu9)

/-- The last low start in the two places immediately before a high arc satisfies Window. -/
theorem lastTwo {y a : ℕ}
    (high : ∀ i : ℕ, 2 ≤ i → i ≤ 9 → 2^46 ≤ start y (a+i))
    (low : start y a < 2^43 ∨ start y (a+1) < 2^43) :
    ∃ b ∈ ({a,a+1} : Finset ℕ), start y b < 2^43 ∧ Window (start y b) ∧
      (start y (a+1) < 2^43 → b=a+1) := by
  have shift (b i : ℕ) : start (start y b) i = start y (b+i) := by
    induction i with
    | zero => rw [start_zero, Nat.add_zero]
    | succ i ih => rw [start_succ, ih, ← Nat.add_assoc, start_succ]
  by_cases h : start y (a+1) < 2^43
  · refine ⟨a+1, by simp, h, ⟨?_, ?_⟩, fun _ => rfl⟩
    · rw [shift, Nat.add_assoc]
      exact le_trans (by decide : (2:ℕ)^43 ≤ 2^46) (high 2 (by decide) (by decide))
    · intro i hi hj
      rw [shift, Nat.add_assoc]
      exact high (1+i) (by omega) (by omega)
  · refine ⟨a, by simp, low.resolve_right h, ⟨?_, ?_⟩, fun bad => (h bad).elim⟩
    · rw [shift]; omega
    · intro i hi hj
      rw [shift]
      exact high i hi (by omega)

theorem entries {y : ℕ} (hy : y%2 = 1) (hu : Unreachable (2^38-1) y) :
    Envelope y 74 (shift74 35) ∧ (NextRise.complete329 → Envelope y 74 (shift74 36)) := by
  have hn : 1024 ≤ 2^38 := by decide
  have c := Five202.complete202
  exact ⟨(Bands.prepend hy hn hu Five74Cert.five74 (NextRise.entry35 c hy hn hu)).1,
    fun d => (Bands.prepend hy hn hu Five74Cert.five74 (NextRise.entry36 c d hy hn hu)).1⟩

/-- The full-period cap handles the large branch. The two cuts in the single
multiple case give a cap exactly 51 short of the proposed odd count. -/
theorem lowEnd (seven : Seven) (nine : Cover) {y p s : ℕ} (hy : y%2 = 1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : runs p y ≤ s+69)
    (hs : 0 < s) (Z : Envelope y 74 (shift74 s)) (b : ℕ)
    (hb : start y b < 2^43) (hw : Window (start y b)) :
    oddCount p y ≤ 65853838900 ∧
    (p = 10439860591 → ∀ a h : ℕ, 4 ≤ h → h ≤ 5 → h ≤ runs p y →
      b = a+h+1 → start y (a+1) < 2^43 → oddCount p y ≤ 6586818619) := by
  let m := runs p y
  have rot (a : ℕ) : ∑ i ∈ range m, klen y (a+i) = oddCount p y := by
    have per (i : ℕ) : klen y (m+i) = klen y i := by
      rw [add_comm]
      simp only [klen, m, start_period hy hp hc he]
    have e := sum_range_add (klen y) a m
    rw [add_comm a m, sum_range_add] at e
    simp only [per] at e
    rw [← sum_klen hy hp hc he]
    exact Nat.add_left_cancel (e.symm.trans (Nat.add_comm _ _))
  have J := (prices seven nine hy hu Z).2 b
  have fixed (k : ℕ) : shift74 s (s+55+k) = shift74 35 (35+55+k) := by
    simp only [shift74, shiftCost, tail]
    rw [ite_eq_right (by omega), ite_eq_right (by omega),
        show s+55+k-5-50-s = 35+55+k-5-50-35 by omega]
  have cost : 68 + shift74 s (s+69-9) = 65853838900 := by
    rw [show s+69-9 = s+55+5 by omega, fixed 5]
    decide +kernel
  have cut : 2644 + shift74 s 4 + (2644 + (68 + shift74 s (s+64-9))) = 6586818619 := by
    rw [show s+64-9 = s+55+0 by omega, fixed 0,
        show shift74 s 4 = 2972509 by simp [shift74, shiftCost, tail]]
    decide +kernel
  have pad (a j t : ℕ) (h : j ≤ t) :
      ∑ i ∈ range j, klen y (a+i) ≤ ∑ i ∈ range t, klen y (a+i) :=
    sum_le_sum_of_subset_of_nonneg (range_mono h) (by intros; omega)
  constructor
  · rw [← rot b]
    exact (pad b m (s+69) hm).trans ((J (s+69) hb hw).trans cost.le)
  intro ep a h h4 h5 hle eb ha
  have inc (i t : ℕ) (hi : start y (i+1) < 2^43) :
      ∑ j ∈ range (1+t), klen y (i+j) ≤ 2644 + ∑ j ∈ range t, klen y (i+1+j) := by
    rw [sum_range_add, sum_range_one, Nat.add_zero]
    simp only [← Nat.add_assoc]
    exact Nat.add_le_add (Nat.le_of_lt_succ
      (Descent.short_landing hy hp hc ep.le (hi.trans (by decide)))) le_rfl
  have l := (pad a h (1+4) (by omega)).trans ((inc a 4 ha).trans
    (Nat.add_le_add_left (Z (a+1) 4 (ha.trans (by decide))) _))
  subst b
  have r := (pad (a+h) (m-h) (1+(s+64)) (by unfold m; omega)).trans
    ((inc (a+h) (s+64) hb).trans (Nat.add_le_add_left (J (s+64) hb hw) _))
  have sp := sum_range_add (fun j => klen y (a+j)) h (m-h)
  rw [Nat.add_sub_of_le hle] at sp
  simp only [← Nat.add_assoc] at sp
  rw [← rot a, sp]
  exact (Nat.add_le_add l r).trans cut.le

#print axioms escapes
#print axioms price
#print axioms prices
#print axioms lastTwo
#print axioms entries
#print axioms lowEnd
end NineRise
