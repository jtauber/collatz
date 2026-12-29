import Triple77

/-!
For a 77-bit start we only need exceptional triples with few even steps.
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

def danger (q : ℕ) := (306*42+305*(q+1))/179+1

def screen (k m q : ℕ) : Bool :=
  let D := danger q-k+q
  let M := 2^D
  let u := FullModulus.inverse (3^k) D (D.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) D (D.log2+1)*2^m)%M
  decide (u < M ∧ c < M ∧ 3^k*u%M = 1%M ∧ 3^(k+m)*c%M = 2^m%M) &&
    (List.range (q-1)).all fun i =>
      let r := (u+(M-c)*2^q+(c+M-u)*2^(i+1))%M
      decide (2^77 < 2^k*r ∨ walk 10 (2^k*r-1) ≤ 2)

def test (k : ℕ) : Bool :=
  (List.range (84-k)).all fun j => (List.range 6).all fun i => screen k (j+1) (i+2)

theorem pair : FullModulus.checkPair 77 85 = true := by decide +kernel

theorem clear : (List.range 77).all (fun i => test (i+1)) = true := by
  iterate 77
    refine WindowTriple.stitch (by decide +kernel) ?_
  rfl
#print axioms clear
end Suffix.Escape
