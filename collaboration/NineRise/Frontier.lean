import NineRise.Results
import NineRise.Split

/-! Instantiate the finite search conditions. The guards in the nine-rise
search use the cumulative odd and even counts through each completed pair. -/
namespace NineRise
open Cycles Terras Real Suffix Split Collatz.FourRise
set_option maxHeartbeats 6000000
set_option maxRecDepth 20000

def guard9 (i s f : ℕ) : Prop :=
  305*f + (if i=1 then 0 else 918) ≤ 179*s ∧ (i ≤ 7 → s ≤ 59)

def valid7 (x : ℕ) : Prop := 59 < RunBridge.count 7 x → x ∈ sevenStarts

def valid9 (x : ℕ) : Prop :=
  1024 ≤ x → Window x → RunBridge.count 7 x ≤ 59 → 68 < RunBridge.count 9 x → x ∈ xs

def test7 := Tests 46 63 3 3 3 (fun _ _ _ => True) valid7
def test53 := Tests 43 72 5 3 14 guard9 valid9
def test62 := Tests 43 71 6 2 16 guard9 valid9

private theorem unrestricted {x : ℕ} (hx : x%2=1) (r i s f : ℕ) :
    History (fun _ _ _ => True) r i s f x := by
  induction r generalizing x i s f with
  | zero => trivial
  | succ r ih =>
    obtain ⟨l,b,h⟩ := block hx
    rw [History]
    exact ⟨l,b,trivial,ih h _ _ _⟩

theorem sevenChecked (test : test7) : SevenCover := by
  intro x hx small large
  have hit : 63 ≤ steps (3+(3+1)) x + 3 := by
    rw [Five202.count_eq_steps] at large
    change 63 ≤ steps 7 x + 3
    omega
  exact sound test (by intros; trivial)
    (fun S F L H => by have := lengths H; omega) (by decide) (by decide)
    hx small (unrestricted hx _ _ _ _) hit large

/-- Keep the full cost of all l even steps. One unit of slack covers the
entire correction from y to y+1 because the landing is at least 1024. -/
theorem fallCost {x y a l : ℕ} (b : Block x y a l) (ht : 1024 ≤ y) :
    306*log ((y:ℝ)+1) ≤ 306*log ((x:ℝ)+1) + (179*a-305*l)*log 2 := by
  have ht0 : (0:ℝ) < y := by exact_mod_cast (show 0 < y by omega)
  have link : (2:ℝ)^(a+l)*y ≤ 3^a*((x:ℝ)+1) := by
    have e : 2^(a+l)*y ≤ 3^a*(x+1) := by
      rw [b.link, pow_add, Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ (Nat.le_add_left _ _)
    exact_mod_cast e
  have h := Real.log_le_log (by positivity) link
  rw [Real.log_mul (by positivity) ht0.ne', Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow] at h
  push_cast at h
  have h32 := Real.log_le_log (by positivity)
    (show (3:ℝ)^306 ≤ 2^485 by exact_mod_cast (show 3^306 ≤ 2^485 by decide +kernel))
  rw [Real.log_pow, Real.log_pow] at h32
  norm_num at h32
  have small : 306 * log (((y:ℝ)+1)/y) ≤ log 2 := by
    have h01 : ((y:ℝ)+1)/y ≤ 1025/1024 := by
      rw [div_le_div_iff₀ ht0 (by norm_num)]
      linarith [(show (1024:ℝ) ≤ y by exact_mod_cast ht)]
    have t : (1025/1024:ℝ)^306 ≤ 2 := by
      rw [div_pow, div_le_iff₀ (by positivity)]
      exact_mod_cast (show 1025^306 ≤ 2*1024^306 by decide +kernel)
    have hh := Real.log_le_log (by positivity)
      ((pow_le_pow_left₀ (by positivity) h01 306).trans t)
    rw [Real.log_pow] at hh
    norm_num at hh
    exact hh
  rw [Real.log_div (by positivity) ht0.ne'] at small
  have hl : (1:ℝ) ≤ l := by exact_mod_cast b.down
  linarith only [h, small, mul_le_mul_of_nonneg_left h32 (Nat.cast_nonneg (α:=ℝ) a),
    mul_le_mul_of_nonneg_right hl (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

private theorem prefix_mono {i j : ℕ} (x : ℕ) (h : i ≤ j) :
    steps i x ≤ steps j x := by
  induction i generalizing j x with
  | zero => simp [steps]
  | succ i ih =>
    cases j with
    | zero => omega
    | succ j => simp only [steps]; exact Nat.add_le_add_left (ih _ (by omega)) _

theorem pruned {x : ℕ} (hx : x%2=1) (small : x < 2^43) (hw : Window x)
    (cap : RunBridge.count 7 x ≤ 59) : History guard9 8 0 0 0 x := by
  rw [Five202.count_eq_steps] at cap
  have build (r i s f : ℕ) (hi : i+r = 8) (hs : s = steps i x)
      (level : 306*log ((start x i:ℝ)+1) + (305*f:ℝ)*log 2 ≤
        (306*43 + 179*s:ℝ)*log 2) :
      History guard9 r i s f (start x i) := by
    induction r generalizing i s f with
    | zero => trivial
    | succ r ih =>
      have ho := start_odd hx i
      obtain ⟨l,b,_⟩ := block ho
      let a := rise (start x i)
      have nxt : Collatz.FourRise.next (start x i) = start x (i+1) :=
        (RunBridge.agree hx i).2
      have hh : 2^(if i+1=1 then 43 else 46) ≤ start x (i+1) := by
        split
        · rw [show i=0 by omega]; exact hw.1
        · exact hw.2 _ (by omega) (by omega)
      have ht : 1024 ≤ start x (i+1) := by
        apply le_trans _ hh; split <;> decide
      have cost := fallCost b (by rw [nxt]; exact ht)
      rw [nxt] at cost
      have nextLevel : 306*log ((start x (i+1):ℝ)+1) + (305*(↑(f+l:ℕ)):ℝ)*log 2 ≤
          (306*43 + 179*(↑(s+a:ℕ)):ℝ)*log 2 := by
        push_cast
        unfold a
        linarith only [level,cost]
      have eq : s+a = steps (i+1) x := by
        rw [hs, ← Five202.count_eq_steps, ← Five202.count_eq_steps,
          ← start_zero x, RunBridge.count_eq hx, RunBridge.count_eq hx]
        simp only [zero_add, Finset.sum_range_succ]
        exact congrArg _ (RunBridge.agree hx i).1
      have ok : guard9 (i+1) (s+a) (f+l) := by
        constructor
        · have lo := Real.log_le_log (by positivity)
            (show (2:ℝ)^(if i+1=1 then 43 else 46) ≤ (start x (i+1):ℝ)+1 by
              exact_mod_cast (hh.trans (Nat.le_succ _)))
          rw [Real.log_pow] at lo
          apply Nat.cast_le (α:=ℝ) |>.mp
          apply le_of_mul_le_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2))
          split_ifs at lo ⊢ <;> push_cast at nextLevel lo ⊢ <;> linarith only [nextLevel,lo]
        · intro h
          rw [eq]
          exact (prefix_mono x h).trans cap
      rw [History]
      refine ⟨l,b,ok,?_⟩
      rw [nxt]
      exact ih (i+1) (s+a) (f+l) (by omega) eq nextLevel
  have h : (x:ℝ)+1 ≤ 2^43 := by exact_mod_cast (show x+1 ≤ 2^43 by omega)
  have e := Real.log_le_log (by positivity) h
  rw [Real.log_pow] at e
  simpa only [start_zero] using build 8 0 0 0 rfl rfl (by
    rw [start_zero]; norm_num at e ⊢; linarith only [e])

private theorem lastGuard {B k i s f S F L : ℕ} (H : Full B guard9 i k s f S F L)
    (hk : 0 < k) : guard9 (i+k) S F := by
  induction H with
  | done => omega
  | @more i k s f a l S F L ha hl vis ok rest ih =>
    cases k with
    | zero => cases rest; exact ok
    | succ k =>
      rw [show i+(k+1+1)=i+1+(k+1) by omega]
      exact ih (by omega)

theorem nineChecked (test : test53 ∨ test62) : Cover := by
  intro x hx lo small hw cap hit
  have hist := pruned hx small hw cap
  have mono : ∀ i s f g, f ≤ g → guard9 i s g → guard9 i s f := by
    unfold guard9
    intros
    omega
  have h9 := hit
  rw [Five202.count_eq_steps] at h9
  rcases test with h | h
  · have base (S F L : ℕ) (H : Full 43 guard9 0 5 0 0 S F L) : 14 ≤ S := by
      have u := lastGuard H (by decide)
      have := lengths H
      norm_num [guard9] at u
      omega
    exact sound h mono base (by decide) (by decide) hx small hist
      (by change 72 ≤ steps 9 x + 3; omega) lo hw cap hit
  · have base (S F L : ℕ) (H : Full 43 guard9 0 6 0 0 S F L) : 16 ≤ S := by
      have u := lastGuard H (by decide)
      have := lengths H
      norm_num [guard9] at u
      omega
    exact sound h mono base (by decide) (by decide) hx small hist
      (by change 71 ≤ steps 9 x + 2; omega) lo hw cap hit

theorem runs_ge_105_of_tables (seven : test7) (nine : test53 ∨ test62)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 105 ≤ runs p x :=
  runs_ge_105_of_covers (sevenChecked seven) (nineChecked nine) hx hp hc hnt

theorem runs_ge_106_of_tables (seven : test7) (nine : test53 ∨ test62)
    (c : NextRise.complete329) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 106 ≤ runs p x :=
  runs_ge_106_of_covers (sevenChecked seven) (nineChecked nine) c hx hp hc hnt

#print axioms pruned
#print axioms sevenChecked
#print axioms nineChecked
#print axioms runs_ge_105_of_tables
#print axioms runs_ge_106_of_tables
end NineRise
