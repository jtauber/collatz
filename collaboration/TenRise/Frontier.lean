import TenRise.Cycle

/-! Conditional reduction to the finite split test. The first two landing
bounds use the exact same cutoff as the initial upper bound. Only after
those landings do we pay the rounding cost of the logarithm of three. -/
namespace TenRise
open Cycles Terras Real Suffix NineRise.Split Collatz.FourRise
set_option maxHeartbeats 6000000
set_option maxRecDepth 20000

def guard10 (i s f : ℕ) : Prop :=
  305*f + (if i ≤ 2 then 0 else 739) ≤ 179*s ∧ (i ≤ 7 → s ≤ 59)

def valid10 (x : ℕ) : Prop :=
  2^38 ≤ x → x < cutoff → Window x →
    RunBridge.count 7 x ≤ 59 → 69 < RunBridge.count 10 x → x ∈ xs

def test63 := Tests 44 73 6 3 15 guard10 valid10

private theorem top : 306*log (3*4398046511104:ℝ) ≤ 13337*log 2 := by
  have he := upperHeight (x:=cutoff-1) (by decide)
  unfold Height at he
  norm_num [cutoff] at he ⊢
  exact he

private theorem prefix_mono {i j : ℕ} (x : ℕ) (h : i ≤ j) :
    steps i x ≤ steps j x := by
  induction i generalizing j x with
  | zero => simp [steps]
  | succ i ih =>
    cases j with
    | zero => omega
    | succ j => simp only [steps]; exact Nat.add_le_add_left (ih _ (by omega)) _

theorem pruned {x : ℕ} (hx : x%2=1) (small : x < cutoff) (hw : Window x)
    (cap : RunBridge.count 7 x ≤ 59) : History guard10 9 0 0 0 x := by
  rw [Five202.count_eq_steps] at cap
  have build (r i s f : ℕ) (hi : i+r = 9) (hs : s = steps i x)
      (level : 306*log ((start x i:ℝ)+1) + (305*f:ℝ)*log 2 ≤
        306*log (3*4398046511104:ℝ) + (179*s:ℝ)*log 2) :
      History guard10 r i s f (start x i) := by
    induction r generalizing i s f with
    | zero => trivial
    | succ r ih =>
      have ho := start_odd hx i
      obtain ⟨l,b,_⟩ := block ho
      let a := rise (start x i)
      have nxt : Collatz.FourRise.next (start x i) = start x (i+1) :=
        (RunBridge.agree hx i).2
      have hh : (if i+1 ≤ 2 then cutoff else 2^46) ≤ start x (i+1) := by
        split
        · rcases (show i=0 ∨ i=1 by omega) with e | e
          · rw [e]; exact hw.1
          · rw [e]; exact hw.2.1
        · exact hw.2.2 _ (by omega) (by omega)
      have ht : 1024 ≤ start x (i+1) := by
        apply le_trans _ hh; split <;> decide
      have cost := NineRise.fallCost b (by rw [nxt]; exact ht)
      rw [nxt] at cost
      have nextLevel : 306*log ((start x (i+1):ℝ)+1) + (305*(↑(f+l:ℕ)):ℝ)*log 2 ≤
          306*log (3*4398046511104:ℝ) + (179*(↑(s+a:ℕ)):ℝ)*log 2 := by
        push_cast
        unfold a
        linarith only [level,cost]
      have eq : s+a = steps (i+1) x := by
        rw [hs, ← Five202.count_eq_steps, ← Five202.count_eq_steps,
          ← start_zero x, RunBridge.count_eq hx, RunBridge.count_eq hx]
        simp only [zero_add, Finset.sum_range_succ]
        exact congrArg _ (RunBridge.agree hx i).1
      have ok : guard10 (i+1) (s+a) (f+l) := by
        constructor
        · apply Nat.cast_le (α:=ℝ) |>.mp
          apply le_of_mul_le_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2))
          split_ifs at hh ⊢
          · have lo := Real.log_le_log (by norm_num)
              (show (3*4398046511104:ℝ) ≤ (start x (i+1):ℝ)+1 by
                norm_num [cutoff] at hh ⊢
                exact_mod_cast (hh.trans (Nat.le_succ _)))
            push_cast at nextLevel ⊢
            linarith only [nextLevel,lo]
          · have lo := Real.log_le_log (by positivity)
              (show (2:ℝ)^46 ≤ (start x (i+1):ℝ)+1 by
                exact_mod_cast (hh.trans (Nat.le_succ _)))
            rw [Real.log_pow] at lo
            push_cast at nextLevel lo ⊢
            linarith only [nextLevel,lo,top]
        · intro h
          rw [eq]
          exact (prefix_mono x h).trans cap
      rw [History]
      refine ⟨l,b,ok,?_⟩
      rw [nxt]
      exact ih (i+1) (s+a) (f+l) (by omega) eq nextLevel
  have h : (x:ℝ)+1 ≤ (3*4398046511104:ℝ) := by
    norm_num [cutoff] at small ⊢
    exact_mod_cast (show x+1 ≤ 13194139533312 from small)
  have e := Real.log_le_log (by positivity) h
  simpa only [start_zero] using build 9 0 0 0 rfl rfl (by
    rw [start_zero]; norm_num at e ⊢; linarith only [e])

private theorem lastGuard {B k i s f S F L : ℕ} (H : Full B guard10 i k s f S F L)
    (hk : 0 < k) : guard10 (i+k) S F := by
  induction H with
  | done => omega
  | @more i k s f a l S F L ha hl vis ok rest ih =>
    cases k with
    | zero => cases rest; exact ok
    | succ k =>
      rw [show i+(k+1+1)=i+1+(k+1) by omega]
      exact ih (by omega)

theorem tenChecked (test : test63) : Cover := by
  intro x hx lo small hw cap hit
  have hist := pruned hx small hw cap
  have mono : ∀ i s f g, f ≤ g → guard10 i s g → guard10 i s f := by
    unfold guard10
    intros
    omega
  have h10 := hit
  rw [Five202.count_eq_steps] at h10
  have base (S F L : ℕ) (H : Full 44 guard10 0 6 0 0 S F L) : 15 ≤ S := by
    have u := lastGuard H (by decide)
    have := lengths H
    norm_num [guard10] at u
    omega
  exact sound test mono base (by decide) (by decide) hx
    (small.trans (by decide : cutoff < 2^44)) hist
    (by change 73 ≤ steps 10 x + 3; omega) lo small hw cap hit

theorem runs_ge_107_of_table (test : test63) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 107 ≤ runs p x :=
  runs_ge_107_of_cover (tenChecked test) hx hp hc hnt

#print axioms pruned
#print axioms runs_ge_107_of_table
end TenRise
