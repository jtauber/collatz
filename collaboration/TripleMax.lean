import TripleSound
import TripleTables
import Triple81
import Witnesses

/-!
Sharp three-run sums for all odd starting values below four cutoffs.
The universal part also works at later positions on an odd-start orbit.
-/
namespace TripleCheck
open Cycles Terras

def Upper (B P : ℕ) : Prop :=
  ∀ {y j : ℕ}, y%2 = 1 → start y j < 2^B →
    klen y j + klen y (j+1) + klen y (j+2) ≤ P

def Exact (B P : ℕ) : Prop :=
  Upper B P ∧ ∃ s : ℕ, s%2 = 1 ∧ s < 2^B ∧ klen s 0 + klen s 1 + klen s 2 = P

theorem Upper.restrict {B b P : ℕ} (h : Upper B P) (hb : b ≤ B) : Upper b P :=
  fun hy hs => h hy (hs.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) hb))

theorem max35 : Exact 35 43 :=
  ⟨fun hy hs => Nat.le_of_lt_succ (sound hy hs (by decide) pair35 checked35),
   Witnesses.witness35.exists_sum⟩

theorem max49 : Exact 49 60 :=
  ⟨fun hy hs => Nat.le_of_lt_succ (sound hy hs (by decide) pair49 checked49),
   Witnesses.witness49.exists_sum⟩

theorem max47 : Exact 47 60 :=
  ⟨Upper.restrict max49.1 (by decide), Witnesses.witness47.exists_sum⟩

theorem max81 : Exact 81 89 :=
  ⟨fun hy hs => Nat.le_of_lt_succ (sound hy hs (by decide) FullModulus.tight81 checked81),
   Witnesses.witness81.exists_sum⟩

#print axioms max35
#print axioms max47
#print axioms max49
#print axioms max81
end TripleCheck
