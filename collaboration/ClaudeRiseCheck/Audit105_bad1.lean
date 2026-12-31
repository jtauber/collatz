import NineRise.Frontier
open NineRise
-- Must fail: 106 without NextRise.complete329.
example (seven : test7) (nine : test53 ∨ test62) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) (hnt : ∀ i, Terras.T^[i] x ≠ 1) : 106 ≤ Cycles.runs p x :=
  runs_ge_105_of_tables seven nine hx hp hc hnt
