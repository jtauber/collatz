import Std

/-! Discrete near-zero argument for the counting theorem. The path consists
of integer votes. No continuity or distributional assumption is required. -/
namespace OneBit.Chain

def Strong (b x y : Int) : Prop :=
  (b ≤ x ∧ y ≤ -b) ∨ (b ≤ y ∧ x ≤ -b)

/-- No jump of size more than two can skip both -1 and +1 on a downward pass. -/
theorem crossing (S : Nat → Int) (n : Nat) (start : 0 ≤ S 0)
    (finish : S n ≤ 0) (jump : ∀ i, S i ≤ S (i+1) + 2) :
    ∃ i ≤ n, -1 ≤ S i ∧ S i ≤ 1 := by
  induction n with
  | zero => exact ⟨0, by omega, by omega, by omega⟩
  | succ n ih =>
    by_cases h : S n ≤ 0
    · obtain ⟨i,hi,lo,up⟩ := ih h
      exact ⟨i, by omega, lo, up⟩
    · have h' := jump n
      exact ⟨n+1, by omega, by omega, by omega⟩

theorem box {b x y : Int} (_hb : 1 ≤ b) (lo : -1 ≤ x+y) (hi : x+y ≤ 1)
    (no : ¬Strong b x y) : -b ≤ x ∧ x ≤ b ∧ -b ≤ y ∧ y ≤ b := by
  unfold Strong at no
  omega

/-- Keeping the same arc and moving its two coordinates by opposite signed
amounts of at least two per count forces a strong win for distant counts. -/
theorem force {b x y a c i j : Int} (hb : 1 ≤ b)
    (ha : 2 ≤ a) (hc : 2 ≤ c) (gap : i+b ≤ j)
    (lo : -1 ≤ (x+a*i)+(y-c*i)) (hi : (x+a*i)+(y-c*i) ≤ 1)
    (no : ¬Strong b (x+a*i) (y-c*i)) :
    Strong b (x+a*j) (y-c*j) := by
  have B := box hb lo hi no
  have A := Int.mul_le_mul_of_nonneg_right ha (show 0 ≤ j-i by omega)
  have C := Int.mul_le_mul_of_nonneg_right hc (show 0 ≤ j-i by omega)
  rw [Int.mul_sub a] at A
  rw [Int.mul_sub c] at C
  exact Or.inl ⟨by omega, by omega⟩

def Possible {α : Type} (x y : α → Int) (a c b i : Int) : Prop :=
  (∀ t, ¬Strong b (x t+a*i) (y t-c*i)) ∧
  ∃ t, -1 ≤ (x t+a*i)+(y t-c*i) ∧ (x t+a*i)+(y t-c*i) ≤ 1

/-- The possible counts occupy at most b consecutive integers. -/
theorem diameter {α : Type} {x y : α → Int} {a c b i j : Int}
    (hb : 1 ≤ b) (ha : 2 ≤ a) (hc : 2 ≤ c)
    (left : Possible x y a c b i) (right : Possible x y a c b j) :
    j < i+b := by
  obtain ⟨no,t,lo,hi⟩ := left
  apply Int.lt_of_not_ge
  intro h
  exact right.1 t (force hb ha hc (by omega) lo hi (no t))

theorem unique {α : Type} {x y : α → Int} {a c i j : Int}
    (ha : 2 ≤ a) (hc : 2 ≤ c)
    (left : Possible x y a c 1 i) (right : Possible x y a c 1 j) :
    i = j := by
  have := diameter (by decide) ha hc left right
  have := diameter (by decide) ha hc right left
  omega

#print axioms crossing
#print axioms force
#print axioms diameter
#print axioms unique
end OneBit.Chain
