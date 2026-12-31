import NineRise.Frontier

/-! Claude's restatement of Astra's conditional bound of 105 climbs (collaboration/NineRise).

The statements below are written out with the library's own definitions:
`Terras.T` is the shortcut map, `Cycles.runs p x` counts the climbs in the first `p` steps
from `x`, and `RunBridge.count r x` is the number of odd steps in the first `r` climbs from
an odd `x`. Each `example` is closed by Astra's theorems, so Lean checks that they say this. -/

open NineRise

/-- The form in Frontier.lean: two finite search conditions as hypotheses. -/
example (seven : test7) (nine : test53 ∨ test62) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) (hnt : ∀ i, Terras.T^[i] x ≠ 1) : 105 ≤ Cycles.runs p x :=
  runs_ge_105_of_tables seven nine hx hp hc hnt

/-- The same bound from the two search results themselves, with the 21 nine-climb starts
written out. The 3,185 seven-climb starts are `NineRise.sevenStarts`; check.sh compares that
list with the output of `rise7.c`. -/
example
    (seven : ∀ x : ℕ, x % 2 = 1 → x < 2^46 → 59 < RunBridge.count 7 x → x ∈ sevenStarts)
    (nine : ∀ x : ℕ, x % 2 = 1 → 1024 ≤ x → x < 2^43 →
      (2^43 ≤ Cycles.start x 1 ∧ ∀ i : ℕ, 2 ≤ i → i ≤ 8 → 2^46 ≤ Cycles.start x i) →
      RunBridge.count 7 x ≤ 59 → 68 < RunBridge.count 9 x →
      x ∈ [2471608981503, 2696265334783, 2957716855807, 3900957859839, 4044398002175,
           4455065516191, 4555718787071, 4636780947967, 5392530669567, 5660814665727,
           5851436789759, 5915433711615, 6066597003263, 6682598274287, 6871113426943,
           6955171421951, 7363374252031, 8088796004351, 8491221998591, 8538394984447,
           8777155184639])
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) (hnt : ∀ i, Terras.T^[i] x ≠ 1) : 105 ≤ Cycles.runs p x :=
  runs_ge_105_of_covers seven nine hx hp hc hnt

/-- The seven-climb condition in its natural form: every such start reaches 1. -/
example
    (seven : ∀ x : ℕ, x % 2 = 1 → x < 2^46 → 59 < RunBridge.count 7 x → ∃ j, Terras.T^[j] x = 1)
    (nine : Cover) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) (hnt : ∀ i, Terras.T^[i] x ≠ 1) : 105 ≤ Cycles.runs p x :=
  runs_ge_105_of_searches seven nine hx hp hc hnt

-- The lists have 3,185 and 21 starts. Their escapes are checked in Lean (`below`, `escapes`), not assumed.
set_option maxRecDepth 40000 in
example : sevenStarts.length = 3185 ∧ xs.length = 21 := by decide +kernel

#print axioms runs_ge_105_of_tables
#print axioms runs_ge_105_of_covers
#print axioms seven_of_cover
#print axioms NineRise.escapes
