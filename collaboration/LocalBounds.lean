import WindowBounds
import Tier77

/-! No external caps. The same six local triples feed two more pair rows. -/
namespace Suffix
open Cycles Terras WindowTriple PackedTriple TripleCheck
set_option maxHeartbeats 30000000
set_option maxRecDepth 10000

/-- Six local triples suffice for any continuation at 905 bits. -/
theorem liftLocal {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (tail : Envelope y 905 t) :
    Envelope y 48 (fun j => 1491 + t (j-18)) ∧
    Envelope y 81 (fun j => 1431 + t (j-15)) := by
  have sixth := prepend hy hN hu (B:=563) (P:=589) (fun hs => upper563 hy hs)
    (by decide +kernel) tail
  have fifth := prepend hy hN hu (B:=348) (P:=372) (fun hs => upper348 hy hs)
    (by decide +kernel) sixth
  have fourth := prepend hy hN hu (B:=214) (P:=234)
    (fun hs => Upper.restrict (b:=214) upper217 (by decide) hy hs) (by decide +kernel) fifth
  have third := prepend hy hN hu (B:=131) (P:=147) (fun hs => tight131 hy hs)
    (by decide +kernel) fourth
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have first := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  constructor
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using first
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using second

private theorem localChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) :
    ∃ f g v, Envelope y 48 f ∧ Envelope y 81 g ∧ Envelope y 134 v ∧
      Pass38 80 f g ∧ Pass77 124 g v := by
  have table := rows32
  have r2 := restart (restart table)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart r2))))
  obtain ⟨first,second⟩ := liftLocal hy hN hu tail
  refine ⟨_,_,_,first,second,pair_tail hy hN hu r2,?_,?_⟩
  · unfold Pass38
    decide +kernel
  · unfold Pass77
    decide +kernel

theorem runs_ge_81_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 81 ≤ runs p x := by
  refine finish38 (n:=80) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨f,g,_,F,G,_,test,_⟩ := localChecks hy hN hu
  exact ⟨f,g,F,G,test⟩

theorem runs_ge_125_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 125 ≤ runs p x := by
  refine finish77 (n:=124) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨_,g,v,_,G,V,_,test⟩ := localChecks hy hN hu
  exact ⟨g,v,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^77 < 2^81)),V,test⟩

#print axioms runs_ge_81_at_38
#print axioms runs_ge_125_at_71
end Suffix
