import NineRise.Frontier
open NineRise
-- Must fail: the nine-climb list with one extra start, a weaker hypothesis than Cover.
example (seven : SevenCover)
    (nine : ∀ x : ℕ, x % 2 = 1 → 1024 ≤ x → x < 2^43 →
      (2^43 ≤ Cycles.start x 1 ∧ ∀ i : ℕ, 2 ≤ i → i ≤ 8 → 2^46 ≤ Cycles.start x i) →
      RunBridge.count 7 x ≤ 59 → 68 < RunBridge.count 9 x →
      x ∈ [2471608981503, 2696265334783, 2957716855807, 3900957859839, 4044398002175,
           4455065516191, 4555718787071, 4636780947967, 5392530669567, 5660814665727,
           5851436789759, 5915433711615, 6066597003263, 6682598274287, 6871113426943,
           6955171421951, 7363374252031, 8088796004351, 8491221998591, 8538394984447,
           8777155184639, 3])
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Terras.T^[p] x = x) (hnt : ∀ i, Terras.T^[i] x ≠ 1) : 105 ≤ Cycles.runs p x :=
  runs_ge_105_of_covers seven nine hx hp hc hnt
