import RiseSource.Arithmetic

/-!
The switch-sum identity at arbitrary cuts. Positive-length runs guarantee
that the right modulus can use one extra bit per intervening fall. The
instructions below describe sets, without specifying a hash or sort order.
The direct cases include an empty word and an unmatched last opening.
-/
namespace NineRise.Split
open Collatz.FourRise
set_option maxHeartbeats 4000000

-- v = 2/3 modulo 2^128. This suffices for both splits of both searches.
def v : ℕ := 113427455640312821154458202477256070486
def term (s f : ℕ) := 2^f * v^s
def pair (s f g : ℕ) := term s f + (2^128-1) * term s g

abbrev Guard := ℕ → ℕ → ℕ → Prop

def offset (G : Guard) (d : ℕ) : Guard := fun i s f => G i s (d+f)

def History (G : Guard) : ℕ → ℕ → ℕ → ℕ → ℕ → Prop
  | 0, _, _, _, _ => True
  | n+1, i, s, f, x => ∃ l, Block x (next x) (rise x) l ∧
      G (i+1) (s+rise x) (f+l) ∧ History G n (i+1) (s+rise x) (f+l) (next x)

/-- At most t visible switches, starting at cumulative odd count s
and fall count f. Include every possible truncation. -/
inductive Part (B : ℕ) (G : Guard) : ℕ → ℕ → ℕ → ℕ → ℕ → Prop where
  | stop {i t s f} : Part B G i t s f 0
  | opening {i t s f a} : 0 < a → s+a+f < B →
      (∃ g, f < g ∧ B ≤ s+a+g ∧ G (i+1) (s+a) g) →
      Part B G i (t+1) s f (term (s+a) f)
  | both {i t s f a l R} : 0 < a → 0 < l → s+a+(f+l) < B →
      G (i+1) (s+a) (f+l) → Part B G (i+1) t (s+a) (f+l) R →
      Part B G i (t+2) s f (pair (s+a) f (f+l) + R)

/-- Exactly k complete, visible pairs. Retain the terminal counts S,F. -/
inductive Full (B : ℕ) (G : Guard) : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → Prop where
  | done {i s f} : Full B G i 0 s f s f 0
  | more {i k s f a l S F L} : 0 < a → 0 < l → s+a+(f+l) < B →
      G (i+1) (s+a) (f+l) → Full B G (i+1) k (s+a) (f+l) S F L →
      Full B G i (k+1) s f S F (pair (s+a) f (f+l) + L)

variable {G : Guard} {i d : ℕ}
variable {x y a l B M s f k r : ℕ}

theorem evenTerm (h : B ≤ s+f) : term s f ≡ 0 [MOD 2^B] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  refine dvd_trans (Nat.pow_dvd_pow 2 (show B ≤ f+s by omega)) ?_
  rw [pow_add]
  exact Nat.mul_dvd_mul (dvd_refl _) (pow_dvd_pow_of_dvd (by decide : 2 ∣ v) _)

/-- The opening term plus the as-yet unexpanded tail. -/
theorem step (b : Block x y a l) (h : B ≤ 128) (s f : ℕ) :
    term s f * (x+1) ≡ term (s+a) f + term (s+a) (f+l) * y [MOD 2^B] := by
  have inv : 3*v ≡ 2 [MOD 2^B] :=
    Nat.ModEq.of_dvd (Nat.pow_dvd_pow 2 h) (by decide +kernel)
  have e := (inv.pow a).mul_right (1+2^l*y)
  rw [mul_pow,← b.link] at e
  have e' : v^a * (1+2^l*y) ≡ x+1 [MOD 2^B] := by
    apply Nat.ModEq.cancel_left_of_coprime ((by decide : Nat.Coprime 2 3).pow B a)
    rwa [← Nat.mul_assoc]
  refine (e'.symm.mul_left (term s f)).trans ?_
  unfold term
  rw [pow_add,pow_add]
  unfold Nat.ModEq
  congr 1
  ring

theorem telescope (b : Block x y a l) (h : B ≤ 128) (s f : ℕ) :
    term s f * (x+1) ≡ pair (s+a) f (f+l) + term (s+a) (f+l) * (y+1) [MOD 2^B] := by
  refine (step b h s f).trans ?_
  have eq : pair (s+a) f (f+l) + term (s+a) (f+l) * (y+1) =
      term (s+a) f + term (s+a) (f+l) * y + term (s+a) (f+l) * 2^128 := by
    unfold pair
    have e : (2:ℕ)^128 = (2^128-1)+1 := by decide
    conv => rhs; rhs; rhs; rw [e]
    ring
  rw [eq]
  exact Nat.ModEq.symm (Nat.add_modEq_left_iff.mpr
    (dvd_mul_of_dvd_right (Nat.pow_dvd_pow 2 h) _))

theorem vanish (b : Block x y a l) (h : B ≤ 128) (hl : B ≤ s+a+f) :
    term s f * (x+1) ≡ 0 [MOD 2^B] := by
  have t := (evenTerm (s:=s+a) (f:=f+l) (B:=B) (by omega)).mul_right y
  simpa only [zero_mul,add_zero] using (step b h s f).trans ((evenTerm hl).add t)

theorem rightPart (hx : x%2=1) (h : M ≤ 128)
    (hist : History G r i s (d+f) x)
    (hit : M ≤ s + steps (r+1) x + f + r) :
    ∃ R, Part M (offset G d) i (2*r) s f R ∧ term s f * (x+1) ≡ R [MOD 2^M] := by
  induction r generalizing x s f i with
  | zero =>
    obtain ⟨l,b,_⟩ := block hx
    simp only [steps] at hit
    exact ⟨0,.stop,vanish b h (by omega)⟩
  | succ r ih =>
    have ho := (block hx).choose_spec.2
    rw [History] at hist
    simp only [Nat.add_assoc d] at hist
    obtain ⟨l,b,hg,rem⟩ := hist
    let a := rise x
    by_cases op : s+a+f < M
    · by_cases cl : s+a+(f+l) < M
      · rw [steps] at hit
        have pl := b.down
        obtain ⟨R,H,e⟩ := ih (s:=s+a) (f:=f+l) ho rem (by unfold a; omega)
        rw [show 2*(r+1) = 2*r+2 by omega]
        exact ⟨_, .both b.up pl cl hg H, (telescope b h s f).trans (e.add_left _)⟩
      · have z := (evenTerm (le_of_not_gt cl)).mul_right (next x)
        rw [show 2*(r+1) = (2*r+1)+1 by omega]
        refine ⟨_, .opening b.up op ⟨f+l, Nat.lt_add_of_pos_right b.down, le_of_not_gt cl, hg⟩, (step b h s f).trans ?_⟩
        simpa only [zero_mul,add_zero] using z.add_left (term (s+a) f)
    · exact ⟨0,.stop,vanish b h (le_of_not_gt op)⟩


/-- Either a left transition is invisible at B bits (direct case), or the
left side ends in a complete pair. In the latter case the right side is
taken after factoring off the *actual* cumulative fall count F. -/
theorem splitAt (hx : x%2=1) (h : B+M ≤ 128) (vis : s+f < B)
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
        rcases ih ho cl rem (by omega) with ⟨hk,q,H,e⟩ | ⟨S,F,L,R,H,hF,G,e⟩
        · refine Or.inl ⟨by omega,_,?_,(telescope b (by omega : B ≤ 128) s f).trans (e.add_left _)⟩
          rw [show 2*(k+1)-1=2*k-1+2 by omega]
          exact .both b.up b.down cl hg H
        · rw [show i+(k+1)=i+1+k by omega]
          refine Or.inr ⟨S,F,_,R,.more b.up b.down cl hg H,hF,G,?_⟩
          rw [Nat.add_assoc]
          exact (telescope b (by omega : F+M ≤ 128) s f).trans (e.add_left _)
      · have z := (evenTerm (le_of_not_gt cl)).mul_right (next x)
        refine Or.inl ⟨by omega, term (s+rise x) f, ?_, (step b (by omega : B ≤ 128) s f).trans ?_⟩
        · rw [show 2*(k+1)-1=2*k+1 by omega]
          exact .opening b.up op ⟨f+l, Nat.lt_add_of_pos_right b.down, le_of_not_gt cl, hg⟩
        · simpa only [zero_mul,add_zero] using z.add_left (term (s+rise x) f)
    · exact Or.inl ⟨by omega,0,.stop,vanish b (by omega) (le_of_not_gt op)⟩

/-- Only the first new rise needs to change when relaxing the starting
odd count. All subsequent cumulative counts and coefficients stay fixed. -/
theorem relax {t R : ℕ} (H : Part B G i t s f R) (hd : d ≤ s) : Part B G i t d f R := by
  cases H with
  | stop => exact .stop
  | @opening i t s f a ha hb hg =>
    have e : s+a=d+(s+a-d) := by omega
    rw [e] at hg ⊢
    exact .opening (by omega) (by omega) hg
  | @both i t s f a l R ha hl hb hg rest =>
    have e : s+a=d+(s+a-d) := by omega
    rw [e] at hg rest ⊢
    exact .both (by omega) hl (by omega) hg rest

theorem lowerFall {t R F : ℕ} (H : Part B (offset G F) i t s f R)
    (mono : ∀ i s f g, f ≤ g → G i s g → G i s f) (h : k ≤ F) :
    Part B (offset G k) i t s f R := by
  induction H with
  | stop => exact .stop
  | opening ha hb hg =>
    obtain ⟨g,fg,vis,ok⟩ := hg
    exact .opening ha hb ⟨g,fg,vis,mono _ _ _ _ (Nat.add_le_add_right h g) ok⟩
  | both ha hl hb hg _ ih =>
    exact .both ha hl hb (mono _ _ _ _ (Nat.add_le_add_right h _) hg) ih

theorem lengths {S F L : ℕ} (H : Full B G i k s f S F L) : s+k ≤ S ∧ f+k ≤ F := by
  induction H <;> omega

def recover (B q : ℕ) := (q+(2^B-1)) % 2^B

theorem recover_eq {q : ℕ} (hx : x < 2^B) (e : x+1 ≡ q [MOD 2^B]) :
    recover B q = x := by
  unfold recover
  have z := e.symm.add_right (2^B-1)
  rw [Nat.add_assoc,Nat.add_sub_of_le (Nat.two_pow_pos B)] at z
  exact Eq.trans (z.trans (Nat.add_modulus_modEq_iff.mpr (Nat.ModEq.refl x)))
    (Nat.mod_eq_of_lt hx)

theorem interval {F L R : ℕ} (hf : F ≤ B) (hx : x+1 < 2^B)
    (e : x+1 ≡ L + 2^F*R [MOD 2^(F+M)]) :
    (L / 2^F + R) % 2^M < 2^(B-F) := by
  rw [pow_add] at e
  have d := congrArg (fun z => z / 2^F) (show (x+1) % (2^F*2^M) =
    (L+2^F*R) % (2^F*2^M) from e)
  simp only [Nat.mod_mul_right_div_self, Nat.add_mul_div_left _ _ (Nat.two_pow_pos _)] at d
  rw [← d]
  exact lt_of_le_of_lt (Nat.mod_le _ _) ((Nat.div_lt_iff_lt_mul (Nat.two_pow_pos F)).mpr
    (by rwa [Nat.pow_sub_mul_pow _ hf]))

/-- The two obligations of a split checker. The right table can be built
once starting at k, independently of the actual left odd count S. -/
def Tests (B M k r d : ℕ) (G : Guard) (valid : ℕ → Prop) : Prop :=
  (∀ q, Part B G 0 (2*k-1) 0 0 q → valid (recover B q)) ∧
  ∀ S F L R, Full B G 0 k 0 0 S F L → S+F < B →
    Part M (offset G k) k (2*r) d 0 R →
    (L / 2^F + R) % 2^M < 2^(B-F) → valid (recover B (L + 2^F * R))

theorem sound {valid : ℕ → Prop} (test : Tests B M k r d G valid)
    (mono : ∀ i s f g, f ≤ g → G i s g → G i s f)
    (base : ∀ S F L, Full B G 0 k 0 0 S F L → d ≤ S)
    (hBM : B ≤ M) (h : B+M ≤ 128) (hx : x%2=1) (small : x < 2^B)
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
  have hh := splitAt hx h pos hist (by simpa using hit)
  simp only [term,pow_zero,one_mul,zero_add] at hh
  rcases hh with ⟨_,q,H,e⟩ | ⟨S,F,L,R,H,hF,Q,e⟩
  · exact recover_eq small e ▸ test.1 q H
  have w := interval (B:=B) (by omega : F ≤ B) (by omega : x+1 < 2^B) e
  have eq := recover_eq small (e.of_dvd (Nat.pow_dvd_pow 2 (show B ≤ F+M by omega)))
  have relaxed := lowerFall Q mono (by have := lengths H; omega : k ≤ F)
  exact eq ▸ test.2 S F L R H hF (relax relaxed (base S F L H)) w

#print axioms sound
end NineRise.Split
