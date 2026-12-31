def bench (n : Nat) : IO Unit := do
  let k := n * 10000000000 / 15849625007
  let a := 3^k
  let b := a + 12345
  IO.println s!"// sizes {a.log2} {b % 7}"
  let mut reps := 1
  let mut res := 0.0
  repeat
    let t0 ← IO.monoNanosNow
    let mut acc := 0
    for i in [0:reps] do
      acc := acc + ((a + i) * b) % 1000
    let t1 ← IO.monoNanosNow
    let t := (t1 - t0).toFloat / 1e9
    if t > 0.5 || reps ≥ 4096 then
      res := t / reps.toFloat
      IO.println s!"// acc {acc}"
      break
    reps := reps * 4
  IO.println s!"\{\"impl\": \"lean_runtime\", \"nbits\": {a.log2 + 1}, \"mul_s\": {res}, \"reps\": {reps}}"
#eval bench 10000
#eval bench 100000
#eval bench 1000000
#eval bench 10000000
#eval bench 30000000
#eval bench 100000000
