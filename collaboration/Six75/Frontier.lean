import Six75.Wide

/-! 75 + 93 exceeds the 128-bit inverse precision of NineRise.Split.
The needed modulus at a full prefix is only 2^(F+93), with F ≤ 29.
This specialization of Split.splitAt retains the actual fall count. -/
namespace Six75
open Cycles Terras Real Suffix NineRise.Split Collatz.FourRise
set_option maxHeartbeats 6000000
set_option maxRecDepth 20000

def guard6 (_ s f : ℕ) : Prop := 305*f ≤ 179*s+1224
def test32 := Tests 75 93 3 2 3 guard6 valid6

variable {G : Guard} {i x B M s f k r : ℕ}

private theorem lastGuard {S F L : ℕ} (H : Full B G i k s f S F L)
    (hk : 0 < k) : G (i+k) S F := by
  induction H with
  | done => omega
  | @more i k s f a l S F L ha hl vis ok rest ih =>
    cases k with
    | zero => cases rest; exact ok
    | succ k =>
      rw [show i+(k+1+1)=i+1+(k+1) by omega]
      exact ih (by omega)

private theorem guardedSplit (hx : x%2=1) (hB : B ≤ 128) (hM : M ≤ 128)
    (limit : ∀ i s f, s+f < B → G i s f → f+M ≤ 128) (vis : s+f < B)
    (hist : History G (k+r) i s f x)
    (hit : M ≤ s + steps (k+(r+1)) x + r) :
    (0 < k ∧ ∃ q, Part B G i (2*k-1) s f q ∧ term s f * (x+1) ≡ q [MOD 2^B]) ∨
    ∃ S F L R, Full B G i k s f S F L ∧ S+F < B ∧ Part M (offset G F) (i+k) (2*r) S 0 R ∧
      term s f * (x+1) ≡ L + 2^F * R [MOD 2^(F+M)] := by
  induction k generalizing s f x i with
  | zero =>
    rw [zero_add] at hit hist
    obtain ⟨R,H,e⟩ := rightPart (s:=s) (f:=0) (r:=r) (d:=f) (i:=i) (G:=G) hx (show M ≤ 128 by omega)
      hist (by omega)
    refine Or.inr ⟨s,f,0,R,.done,vis,H,?_⟩
    rw [zero_add, pow_add]
    simpa only [term,pow_zero,one_mul,mul_assoc] using e.mul_left' (2^f)
  | succ k ih =>
    have ho := (block hx).choose_spec.2
    rw [Nat.succ_add, History] at hist
    obtain ⟨l,b,hg,rem⟩ := hist
    by_cases op : s+rise x+f < B
    · by_cases cl : s+rise x+(f+l) < B
      · rw [Nat.succ_add,steps] at hit
        rcases ih ho cl rem (by omega) with ⟨hk,q,H,e⟩ | ⟨S,F,L,R,H,hF,Q,e⟩
        · refine Or.inl ⟨by omega,_,?_,(telescope b (by omega : B ≤ 128) s f).trans (e.add_left _)⟩
          rw [show 2*(k+1)-1=2*k-1+2 by omega]
          exact .both b.up b.down cl hg H
        · rw [show i+(k+1)=i+1+k by omega]
          have full := Full.more b.up b.down cl hg H
          have size := limit _ _ _ hF (lastGuard full (by omega))
          refine Or.inr ⟨S,F,_,R,full,hF,Q,?_⟩
          rw [Nat.add_assoc]
          exact (telescope b size s f).trans (e.add_left _)
      · have z := (evenTerm (le_of_not_gt cl)).mul_right (next x)
        refine Or.inl ⟨by omega, term (s+rise x) f, ?_, (step b (by omega : B ≤ 128) s f).trans ?_⟩
        · rw [show 2*(k+1)-1=2*k+1 by omega]
          exact .opening b.up op ⟨f+l, Nat.lt_add_of_pos_right b.down, le_of_not_gt cl, hg⟩
        · simpa only [zero_mul,add_zero] using z.add_left (term (s+rise x) f)
    · exact Or.inl ⟨by omega,0,.stop,vanish b (by omega) (le_of_not_gt op)⟩

private theorem guardedSound {valid : ℕ → Prop} (test : Tests B M k r d G valid)
    (mono : ∀ i s f g, f ≤ g → G i s g → G i s f)
    (base : ∀ S F L, Full B G 0 k 0 0 S F L → d ≤ S)
    (hBM : B ≤ M) (hM : M ≤ 128)
    (limit : ∀ i s f, s+f < B → G i s f → f+M ≤ 128) (hx : x%2=1) (small : x < 2^B)
    (hist : History G (k+r) 0 0 0 x) (hit : M ≤ steps (k+(r+1)) x + r) :
    valid x := by
  by_cases boundary : x+1 = 2^B
  · have eq := recover_eq (q:=0) small (boundary ▸ Nat.modulus_modEq_zero :
        x+1 ≡ 0 [MOD 2^B])
    exact eq ▸ test.1 0 .stop
  have pos : 0 < B := by
    by_contra! h0
    rw [show B=0 by omega,pow_zero] at small
    omega
  have hh := guardedSplit hx (hBM.trans hM) hM limit pos hist (by simpa using hit)
  simp only [term,pow_zero,one_mul,zero_add] at hh
  rcases hh with ⟨_,q,H,e⟩ | ⟨S,F,L,R,H,hF,Q,e⟩
  · exact recover_eq small e ▸ test.1 q H
  have w := interval (B:=B) (by omega : F ≤ B) (by omega : x+1 < 2^B) e
  have eq := recover_eq small (e.of_dvd (Nat.pow_dvd_pow 2 (show B ≤ F+M by omega)))
  have relaxed := lowerFall Q mono (by have := lengths H; omega : k ≤ F)
  exact eq ▸ test.2 S F L R H hF (relax relaxed (base S F L H)) w

theorem pruned {x : ℕ} (hx : x%2=1) (small : x < 2^75)
    (hw : ∀ i, i ≤ 5 → 2^71 ≤ start x i) : History guard6 5 0 0 0 x := by
  have build (r i s f : ℕ) (hi : i+r = 5)
      (level : 306*log ((start x i:ℝ)+1) + (305*f:ℝ)*log 2 ≤
        (306*75 + 179*s:ℝ)*log 2) :
      History guard6 r i s f (start x i) := by
    induction r generalizing i s f with
    | zero => trivial
    | succ r ih =>
      have ho := start_odd hx i
      obtain ⟨l,b,_⟩ := block ho
      let a := rise (start x i)
      have nxt : Collatz.FourRise.next (start x i) = start x (i+1) :=
        (RunBridge.agree hx i).2
      have hh := hw (i+1) (by omega)
      have ht : 1024 ≤ start x (i+1) := le_trans (by decide) hh
      have cost := NineRise.fallCost b (by rw [nxt]; exact ht)
      rw [nxt] at cost
      have nextLevel : 306*log ((start x (i+1):ℝ)+1) + (305*(↑(f+l:ℕ)):ℝ)*log 2 ≤
          (306*75 + 179*(↑(s+a:ℕ)):ℝ)*log 2 := by
        push_cast
        unfold a
        linarith only [level,cost]
      have ok : guard6 (i+1) (s+a) (f+l) := by
        have lo := Real.log_le_log (by positivity)
          (show (2:ℝ)^71 ≤ (start x (i+1):ℝ)+1 by
            exact_mod_cast (hh.trans (Nat.le_succ _)))
        rw [Real.log_pow] at lo
        unfold guard6
        apply Nat.cast_le (α:=ℝ) |>.mp
        apply le_of_mul_le_mul_right _ (Real.log_pos (by norm_num : (1:ℝ)<2))
        push_cast at nextLevel lo ⊢
        linarith only [nextLevel,lo]
      rw [History]
      refine ⟨l,b,ok,?_⟩
      rw [nxt]
      exact ih (i+1) (s+a) (f+l) (by omega) nextLevel
  have h : (x:ℝ)+1 ≤ 2^75 := by exact_mod_cast (show x+1 ≤ 2^75 by omega)
  have e := Real.log_le_log (by positivity) h
  rw [Real.log_pow] at e
  simpa only [start_zero] using build 5 0 0 0 rfl (by
    rw [start_zero]; norm_num at e ⊢; linarith only [e])

theorem sixChecked (test : test32) : SixCover := by
  intro x hx small hw hit
  have hist := pruned hx small hw
  have mono : ∀ i s f g, f ≤ g → guard6 i s g → guard6 i s f := by
    unfold guard6
    intros
    omega
  have limit : ∀ i s f, s+f < 75 → guard6 i s f → f+93 ≤ 128 := by
    unfold guard6
    intros
    omega
  have h6 := hit
  rw [Five202.count_eq_steps] at h6
  exact guardedSound test mono (fun _ _ _ H => by have := lengths H; omega)
    (by decide) (by decide) limit hx small hist
    (by change 93 ≤ steps 6 x + 2; omega) hw hit

theorem runs_ge_145_of_table (test : test32) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 145 ≤ runs p x :=
  runs_ge_145_of_cover (sixChecked test) hx hp hcyc hreach hnt

#print axioms sixChecked
#print axioms runs_ge_145_of_table
end Six75
