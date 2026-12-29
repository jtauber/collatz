import Cycles.Quads

namespace Descent
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

/-- At each step inspect the least residue and double it R times.
The order runs from the largest block index down to zero. -/
def scan (M R T : ℕ) : ℕ → ℕ → Bool
  | 0, _ => true
  | n+1, x => decide (T < x) && scan M R T n ((x <<< R) % M)


/-- A candidate seed. Its relation to the block exponent is verified separately. -/
def mpow (M b : ℕ) : ℕ → ℕ
  | 0 => 1
  | n+1 =>
    let z := mpow M b ((n+1)/2)
    if (n+1)%2 = 0 then z*z%M else (z*z%M)*b%M
termination_by n => n
decreasing_by omega

def block (D R B W i : ℕ) : Bool :=
  let M := 3^D
  let e := (i*W+(W-1))*R
  let x := M - mpow M ((M+1)/2) e
  decide (x < M ∧ (mpow M 2 e*x+1)%M = 0) && scan M R (2^(B+R)) W x

def verify (D R B W n : ℕ) : Bool :=
  (List.range n).all fun i => block D R B W i

theorem peel {D R B W j : ℕ} (a : block D R B W j = true)
    (b : verify D R B W j = true) : verify D R B W (j+1) = true := by
  unfold verify at *
  rw [List.range_succ, List.all_append,b]
  simpa using a

end Descent
