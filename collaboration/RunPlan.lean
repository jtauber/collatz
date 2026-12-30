import BandCore

/- A plan records one bound on a block of runs. The input height is
in 1/306-bit units. Only the total odd count and total number of runs
affect the height handed to the next block. -/
namespace Trade
open Suffix Cycles Terras RunBridge Finset

set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

def Plan (e r P : ℕ) : Prop :=
  ∀ (y N : ℕ), y%2=1 → 1024 ≤ N → Unreachable (N-1) y →
    ∀ a, Height (start y a) e → ∑ i ∈ range r, klen y (a+i) ≤ P

variable {e t r s P K B G y N : ℕ}

theorem Plan.ofEscape
    (esc : ∀ x : ℕ, x%2=1 → x < 2^B → P < count r x → ∃ j, T^[j] x = 1) :
    Plan (306*B) r P := by
  intro y N hy hN hu a hs
  rw [← count_eq hy]
  by_contra! h
  obtain ⟨i,hi⟩ := esc _ (start_odd hy a) (height_pow hs le_rfl) h
  have low := (hu.shift (pos y a)).floor i
  change N-1 < T^[i] (start y a) at low
  omega

theorem Plan.ofCap (h : Cap r B P) : Plan (306*B) r P :=
  Plan.ofEscape fun x hx hs ht => (not_lt_of_ge (h x hx hs) ht).elim

theorem Plan.ofPair {H : ℕ} (h : row B H G = true) : Plan (306*B) 2 (H-1) := by
  have hp : 1 ≤ H := by
    have r := h
    simp only [row,Bool.and_eq_true,decide_eq_true_eq] at r
    omega
  have h' : row B (H-1+1) G = true := by rwa [Nat.sub_add_cancel hp]
  exact Plan.ofEscape (Bands.pairEscape h')

theorem Plan.lower (p : Plan t r P) (ht : e ≤ t) : Plan e r P := by
  intro y N hy hN hu a hs
  apply p y N hy hN hu a
  exact hs.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast ht)
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le)

/-- A sufficient inequality for using any continuation that accepts height t. -/
theorem Plan.land (p : Plan e r P) (fit : e+179*P ≤ t+305*r)
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (a : ℕ) (hs : Height (start y a) e) : Height (start y (a+r)) t := by
  have hp := p y N hy hN hu a hs
  have hn : (e:ℝ)+179*(↑(∑ i ∈ range r, klen y (a+i) : ℕ):ℝ)
      ≤ (t:ℝ)+305*r := by
    exact_mod_cast (show e+179*(∑ i ∈ range r, klen y (a+i)) ≤ t+305*r by omega)
  unfold Height at *
  linarith only [hs,grow hy hN hu a r,
    mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

/-- Compose two plans without rounding up to a whole bit at the join. -/
theorem Plan.join (p : Plan e r P) (q : Plan t s K) (fit : e+179*P ≤ t+305*r) :
    Plan e (r+s) (P+K) := by
  intro y N hy hN hu a hs
  rw [sum_range_add]
  simp only [← Nat.add_assoc]
  exact Nat.add_le_add (p y N hy hN hu a hs) (q y N hy hN hu (a+r) (p.land fit hy hN hu a hs))

/-- If the new block uses d additional runs, the same suffix remains
available whenever its extra odd steps cost at most 305*d plus the old slack. -/
theorem exchange {d extra slack : ℕ}
    (old : e+179*P+slack ≤ t+305*r)
    (price : 179*extra ≤ slack+305*d) :
    e+179*(P+extra) ≤ t+305*(r+d) := by omega

theorem Plan.splice {f : ℕ → ℕ} (p : Plan e r P) (fit : e+179*P ≤ t+305*r)
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (tail : Fine y t f) : Fine y e (fun j => P+f (j-r)) := by
  intro a j hs
  have hsum := p y N hy hN hu a hs
  by_cases hj : j ≤ r
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (hsum.trans (Nat.le_add_right _ _))
  have split := sum_range_add (fun i => klen y (a+i)) r (j-r)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add hsum (tail (a+r) (j-r) (p.land fit hy hN hu a hs))

#print axioms Plan.join
#print axioms Plan.splice
end Trade
