import NineRise.Frontier
open NineRise
-- Must fail: a cycle that may pass through 1.
example (seven : test7) (nine : test53 ∨ test62) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) : 105 ≤ Cycles.runs p x :=
  runs_ge_105_of_tables seven nine hx hp hc (fun i => by simp)
