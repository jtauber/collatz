import LocalMore
import Caps905
import Fine

/- The tail begins at 1447 bits. Rounding each intermediate exponent
would miss that restart. Six successive triples beginning at 81 bits
leave a margin of 151/306 bit. The 48-bit route prefixes one more. -/
namespace Suffix
open Cycles Terras WindowTriple PackedTriple TripleCheck RunBridge Top2p
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

theorem sevenTriples {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (rest : Envelope y 1447 t) :
    Envelope y 48 (fun j => 2425 + t (j-21)) ∧
    Envelope y 81 (fun j => 2365 + t (j-18)) := by
  have tail : Fine y (306*1447) _ := fun a j hs => rest a j (height_pow hs le_rfl)
  have e905 := addFine (e:=276360) hy hN hu Triple905.upper (by decide)
    (by decide +kernel) tail
  have e563 := addFine (e:=171844) hy hN hu (cap3_of_upper upper563)
    (by decide) (by decide +kernel) e905
  have e348 := addFine (e:=106171) hy hN hu (cap3_of_upper upper348)
    (by decide) (by decide +kernel) e563
  have e214 := addFine (e:=65200) hy hN hu (cap3_of_upper upper217)
    (by decide) (by decide +kernel) e348
  have e131 := addFine (e:=39802) hy hN hu (cap3_of_upper tight131)
    (by decide) (by decide +kernel) e214
  have e81 := addFine (e:=24786) hy hN hu (cap3_of_upper max81.1)
    (by decide) (by decide +kernel) e131
  have e48 := addFine (e:=14688) hy hN hu (cap3_of_upper max49.1)
    (by decide) (by decide +kernel) e81
  have first : Envelope y 48 _ := fun a j hs => e48 a j (height_of_lt hs)
  have second : Envelope y 81 _ := fun a j hs => e81 a j (height_of_lt hs)
  constructor
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using first
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using second

private theorem sevenChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) :
    ∃ f g v, Envelope y 48 f ∧ Envelope y 81 g ∧ Envelope y 134 v ∧
      Pass38 82 f g ∧ Pass77 126 g v := by
  have table := rows33
  have r2 := restart (restart table)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart (restart r2)))))
  obtain ⟨first,second⟩ := sevenTriples hy hN hu tail
  refine ⟨_,_,_,first,second,pair_tail hy hN hu r2,?_,?_⟩
  · unfold Pass38
    decide +kernel
  · unfold Pass77
    decide +kernel

theorem runs_ge_83_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 83 ≤ runs p x := by
  refine finish38 (n:=82) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨f,g,_,F,G,_,test,_⟩ := sevenChecks hy hN hu
  exact ⟨f,g,F,G,test⟩

theorem runs_ge_127_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 127 ≤ runs p x := by
  refine finish77 (n:=126) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨_,g,v,_,G,V,_,test⟩ := sevenChecks hy hN hu
  exact ⟨g,v,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^77 < 2^81)),V,test⟩

#print axioms runs_ge_83_at_38
#print axioms runs_ge_127_at_71
end Suffix
