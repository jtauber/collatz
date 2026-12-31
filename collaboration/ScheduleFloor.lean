import Transfer

/-! A barrier for the current way of pricing singles and pairs. This is
a statement about schedules and says nothing about a true orbit's cost. -/
namespace Trade

def cheapest (r p : ℕ) := p + (532742806 + 179*p - 305*r)/306

/-- Each new block adds at most two runs and pays at least the integer
part of its entry height in bits. Store the number of such blocks. -/
inductive Paid (r₀ p₀ : ℕ) : ℕ → ℕ → ℕ → Prop
  | start : Paid r₀ p₀ 0 r₀ p₀
  | step {n r p d q : ℕ} (prev : Paid r₀ p₀ n r p)
      (length : d ≤ 2) (price : cheapest r p ≤ q) :
      Paid r₀ p₀ (n+1) (r+d) q

def optimistic (r p : ℕ) : ℕ → ℕ
  | 0 => p
  | n+1 => cheapest (r+2*n) (optimistic r p n)

theorem Paid.lower {r₀ p₀ n r p : ℕ} (steps : Paid r₀ p₀ n r p) :
    r ≤ r₀+2*n ∧ optimistic r₀ p₀ n ≤ p := by
  induction steps with
  | start => simp [optimistic]
  | step prev len price ih =>
    rw [optimistic]
    unfold cheapest at *
    omega

theorem optimistic_mono {r p n m : ℕ} (le : n ≤ m) :
    optimistic r p n ≤ optimistic r p m := by
  induction le with
  | refl => exact le_rfl
  | step _ ih =>
    rw [optimistic]
    exact ih.trans (Nat.le_add_right _ _)

/-- The present budget cannot reach stage 31 from the exact 26-run plan
if every additional block is a single or pair priced this way. -/
theorem reopen {n r p : ℕ} (steps : Paid 26 1944166983 n r p) (hr : 31 ≤ r) :
    lastLimit < p := by
  obtain ⟨len,price⟩ := steps.lower
  have bound : lastLimit < optimistic 26 1944166983 3 := by decide +kernel
  exact bound.trans_le ((optimistic_mono (by omega : 3 ≤ n)).trans price)

/-- Even optimizing the entire suffix from the common entry cannot reach
stage 33 with such blocks. A longer block, cheaper cost or new entry is needed. -/
theorem ceiling {n r p : ℕ} (steps : Paid 0 0 n r p) (hr : 33 ≤ r) :
    lastLimit < p := by
  obtain ⟨len,price⟩ := steps.lower
  have bound : lastLimit < optimistic 0 0 17 := by decide +kernel
  exact bound.trans_le ((optimistic_mono (by omega : 17 ≤ n)).trans price)

#print axioms reopen
#print axioms ceiling
end Trade
