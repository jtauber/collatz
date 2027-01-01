import Std

/-! A rank-one matrix calculation at a single placement. -/
namespace OneBit.Closure

/-- At distance r from the end u(r) counts ones in the last r edges. -/
def Binary (u : Nat → Nat) : Prop :=
  u 0 = 0 ∧ ∀ r, u r ≤ u (r+1) ∧ u (r+1) ≤ u r + 1

def Meets (L : Nat) (u v : Nat → Nat) : Prop :=
  ∃ r, 1 ≤ r ∧ r ≤ L ∧ u r = v r

/-- Every last-one row meets a column ending in 110, provided that
the barrier excludes the row ending in 111. -/
theorem row_hit {L : Nat} {u t : Nat → Nat} (hl : 3 ≤ L)
    (hu : Binary u) (one : u 1 = 1) (wall : u 3 ≤ 2)
    (t2 : t 2 = 1) (t3 : t 3 = 2) : Meets L u t := by
  have s : u 1 ≤ u 2 ∧ u 2 ≤ u 1 + 1 := hu.2 1
  have r : u 2 ≤ u 3 := (hu.2 2).1
  by_cases c : u 2 = 1
  · exact ⟨2, by omega, by omega, by omega⟩
  · exact ⟨3, by omega, hl, by omega⟩

theorem first_one {L : Nat} {v : Nat → Nat} (hv : Binary v) (yes : 0 < v L) :
    ∃ r, 1 ≤ r ∧ r ≤ L ∧ v r = 1 := by
  induction L with
  | zero => have := hv.1; omega
  | succ L ih =>
    by_cases h : 0 < v L
    · obtain ⟨r,h1,h2,e⟩ := ih h
      exact ⟨r,h1,by omega,e⟩
    · have := hv.2 L
      exact ⟨L+1,by omega,by omega,by omega⟩

/-- Every column other than the all-zero suffix meets the row 00...01. -/
theorem col_hit {L : Nat} {h v : Nat → Nat}
    (high : ∀ r, 1 ≤ r → r ≤ L → h r = 1)
    (hv : Binary v) (yes : 0 < v L) : Meets L h v := by
  obtain ⟨r,a,b,c⟩ := first_one hv yes
  exact ⟨r,a,b,(high r a b).trans c.symm⟩

theorem isolated {L : Nat} {u : Nat → Nat} (hu : Binary u) (one : u 1 = 1) :
    ¬ Meets L u (fun _ => 0) := by
  rintro ⟨r, hr, _, h⟩
  have mono : ∀ i, 1 ≤ i → u i ≥ 1 := by
    intro i
    induction i with
    | zero => omega
    | succ i ih =>
      have := hu.2 i
      by_cases z : i = 0
      · subst i; exact fun _ => Nat.le_of_eq one.symm
      · specialize ih (by omega)
        omega
  have := mono r hr
  exact Nat.ne_of_gt this h

/-- x is the sum on all rows, y is the sum on the nonisolated columns.
The three observed edge sums are x*t, h*y and h*t. -/
theorem recover (x y h t z : Int) (hp : h*t ≠ 0)
    (hz : z*(h*t) = (x*t)*(h*y)) : z = x*y := by
  have eq : z*(h*t) = (x*y)*(h*t) := by
    rw [hz]
    ac_rfl
  exact Int.eq_of_mul_eq_mul_right hp eq

/-- Upper bound for either orientation of the isolated column.
The parameter z is recovered without the sign of that column. -/
theorem sharp_bound (x y h t z r : Int) (hp : h*t ≠ 0)
    (hz : z*(h*t) = (x*t)*(h*y)) :
    max (x*(y+r)) (x*(y-r)) = z + (x*r).natAbs := by
  rw [recover x y h t z hp hz, Int.mul_add, Int.mul_sub]
  omega

theorem certificate (x y h t z r : Int) (hp : h*t ≠ 0)
    (hz : z*(h*t) = (x*t)*(h*y))
    (win : z + (x*r).natAbs < 0) : x*(y+r) < 0 := by
  have := sharp_bound x y h t z r hp hz
  omega

#print axioms row_hit
#print axioms col_hit
#print axioms isolated
#print axioms sharp_bound
#print axioms certificate

end OneBit.Closure
