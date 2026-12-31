import DirectBounds
set_option Elab.async false
/-! Pass 12 extra sanity checks (J): the predicates in the statements are not vacuous. -/

-- The trivial cycle 1 -> 2 -> 1 has period 2 and exactly one run; hnt is what excludes it.
example : Terras.T 1 = 2 ∧ Terras.T 2 = 1 := by decide
example : Nat.iterate Terras.T 2 1 = 1 := by decide
example : Cycles.runs 2 1 = 1 := by decide
example : ¬ (∀ i, Nat.iterate Terras.T i 1 ≠ 1) := fun h => h 0 rfl

-- The four-run cap predicate can fail: the FourRise prefix witness (steps 4 x = 348, x < 2^333)
-- refutes RunBridge.Cap 4 333 347, so Cap 4 333 354 is a nontrivial statement.
theorem Audit12.not_cap_333_347 : ¬ RunBridge.Cap 4 333 347 := by
  intro h
  obtain ⟨x, ho, hx, _, hs⟩ := Collatz.FourRise.Dyadic.Run333.sharpPrefix333.2
  have hb := h x ho hx
  rw [Trade.count_steps] at hb
  omega
#print axioms Audit12.not_cap_333_347
-- and the same witness is consistent with the proved cap (348 ≤ 354).
example : ∃ x, x % 2 = 1 ∧ x < 2^333 ∧ 348 ≤ RunBridge.count 4 x ∧ RunBridge.count 4 x ≤ 354 := by
  obtain ⟨x, ho, hx, _, hs⟩ := Collatz.FourRise.Dyadic.Run333.sharpPrefix333.2
  exact ⟨x, ho, hx, by rw [Trade.count_steps]; omega, Trade.four333 x ho hx⟩
