import Triple77

/-!
Only exceptional triples with short falls need individual inspection.
For each k,m,l,d there is at most one start of a dangerous triple.
Certify its descent instead of paying for it in the height estimate.
-/
namespace Suffix.Escape
open Cycles Terras
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

def walk : ℕ → ℕ → ℕ
  | 0, x => T x
  | i+1, x => walk i (walk i x)

theorem walk_eq (i x : ℕ) : walk i x = T^[2^i] x := by
  induction i generalizing x with
  | zero => rfl
  | succ i ih => rw [walk,ih,ih,pow_succ,mul_two,iter_add]

def danger (A q : ℕ) := (306*A+305*(q+1))/179+1

def screen (B A k m q : ℕ) : Bool :=
  let D := danger A q-k+q
  let M := 2^D
  let u := FullModulus.inverse (3^k) D (D.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) D (D.log2+1)*2^m)%M
  decide (u < M ∧ c < M ∧ 3^k*u%M = 1%M ∧ 3^(k+m)*c%M = 2^m%M) &&
    (List.range (q-1)).all fun i =>
      let r := (u+(M-c)*2^q+(c+M-u)*2^(i+1))%M
      decide (2^B < 2^k*r ∨ walk 10 (2^k*r-1) ≤ 2)

def test (B A P L k : ℕ) : Bool :=
  (List.range (P-k)).all fun j => (List.range L).all fun i => screen B A k (j+1) (i+2)

end Suffix.Escape
