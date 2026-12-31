import WalkCone

/-! Transfer from a one-walk upper bound to fixed-prefix ratios. -/
namespace OneBit.Cone
open Filter Topology

variable {b : ℝ} {F : ArrayFn} {A : ℕ → ArrayFn} {h : ℝ → ℝ} {C : ℝ}

structure Harmonic (b : ℝ) (h : ℝ → ℝ) : Prop where
  walk : Killed b (fun _ => h)
  pos : ∀ x, 0 ≤ x → 0 < h x
  norm : h b = 1

theorem children (hb : 0 < b) (hu : b ≤ 1) (hc : 0 ≤ C)
    (f : ∀ n, Killed b (A n)) (g : Harmonic b h)
    (env : ∀ᶠ n in atTop, Envelope (A n) (fun _ => h) (n/2) C)
    (r : ℕ) {x : ℝ} (hx : 0 ≤ x)
    (p : Tendsto (fun n => A n (n+r+1) x) atTop (𝓝 (h x))) :
    Tendsto (fun n => A n (n+r) (x+b)) atTop (𝓝 (h (x+b))) ∧
    Tendsto (fun n => A n (n+r+1) (x-1)) atTop (𝓝 (h (x-1))) := by
  have d := adjacent f g.walk env hb hu hc r hx
  have he := g.walk.step 0 x hx
  have h0 := (g.pos x hx).ne'
  have hu' : 0 < 1+b := by linarith
  constructor
  · have l := ((p.mul_const (h (x+b))).sub ((d.const_mul b).div_const (1+b))).div_const (h x)
    rw [mul_zero, zero_div, sub_zero, mul_comm (h x), mul_div_cancel_right₀ _ h0] at l
    apply l.congr
    intro n
    have e := (f n).step (n+r) x hx
    dsimp [det] at *
    field_simp
    linarith only [congrArg (fun z => z*h (x+b)) e,
      congrArg (fun z => z*A n (n+r) (x+b)) he]
  · have l := ((p.mul_const (h (x-1))).add (d.div_const (1+b))).div_const (h x)
    rw [zero_div, add_zero, mul_comm (h x), mul_div_cancel_right₀ _ h0] at l
    apply l.congr
    intro n
    have e := (f n).step (n+r) x hx
    dsimp [det] at *
    field_simp
    linarith only [congrArg (fun z => z*h (x-1)) e,
      congrArg (fun z => z*A n (n+r+1) (x-1)) he]

theorem growth_envelope {m : ℕ} {a d : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d)
    (u : ∀ i, m ≤ i → ∀ x, 0 ≤ x → |F i x| ≤ a*(x+1))
    (v : ∀ x, 0 ≤ x → |h x| ≤ d*(x+1)) :
    Envelope F (fun _ => h) m (2*a*d) := by
  intro i j hi hj x y hx hxy
  have hy := hx.trans hxy
  unfold det
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_mul]
  have z := mul_le_mul (u i hi x hx) (v y hy) (abs_nonneg _) (by positivity)
  have z' := mul_le_mul (v x hx) (u j hj y hy) (abs_nonneg _) (by positivity)
  linarith only [z,z']

/-- The next one has been read. After j further ones and l zeros the
height is b + j*b - l. Any order with the same counts gives that state.
Using all the ones first makes every intermediate height nonnegative. -/
theorem transfer (hb : 0 < b) (hu : b ≤ 1) (hc : 0 ≤ C)
    (f : ∀ n, Killed b (A n)) (g : Harmonic b h)
    (env : ∀ᶠ n in atTop, Envelope (A n) (fun _ => h) (n/2) C)
    (j l : ℕ) (valid : (l:ℝ) ≤ j*b)
    (start : Tendsto (fun n => A n (n+j+1) b) atTop (𝓝 1)) :
    Tendsto (fun n => A n (n+1) (b+j*b-l)) atTop (𝓝 (h (b+j*b-l))) := by
  have ups (s r : ℕ) (e : r+s=j) :
      Tendsto (fun n => A n (n+r+1) (b+s*b)) atTop (𝓝 (h (b+s*b))) := by
    induction s generalizing r with
    | zero =>
      have : r=j := by omega
      simpa [this,g.norm] using start
    | succ s ih =>
      have v := ih (r+1) (by omega)
      have u := (children hb hu hc f g env (r+1) (by positivity) v).1
      rw [show b + ((s+1 : ℕ):ℝ)*b = b+s*b+b by push_cast; ring]
      simpa [Nat.add_assoc] using u
  have downs (s : ℕ) (le : s ≤ l) :
      Tendsto (fun n => A n (n+1) (b+j*b-s)) atTop (𝓝 (h (b+j*b-s))) := by
    induction s with
    | zero => simpa using ups j 0 (by omega)
    | succ s ih =>
      have a : (s:ℝ) ≤ l := by exact_mod_cast (show s ≤ l by omega)
      have v := ih (by omega)
      have d := (children hb hu hc f g env 0 (x := b+j*b-s) (by linarith) v).2
      rw [show b+j*b-((s+1 : ℕ):ℝ) = b+j*b-s-1 by push_cast; ring]
      exact d
  exact downs l le_rfl

#print axioms transfer
end OneBit.Cone
