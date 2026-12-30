import EndpointBounds

/- A previously certified pair table can replace a separate pair search
at the same or a larger input height. Its proof needs avoidance of the
floor. Treat all other inputs as escaping prefixes. -/
namespace Suffix
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

/-- All odd inputs exceeding the triple cap visit 1. The pair estimate
need only hold at this input, under the hypothesis that it avoids 1. -/
theorem pruneFromPairs {B K G L P : ℕ} (hg : 0 < G)
    (pair : ∀ x : ℕ, x%2=1 → x < 2^B → (∀ i, T^[i] x ≠ 1) →
      klen x 0 + klen x (0+1) ≤ P)
    (rows : (List.range G).all (groupTop B (K+1) L G P) = true)
    (x : ℕ) (hx : x%2=1) (hs : x < 2^B) (ht : K < count 3 x) :
    ∃ j, T^[j] x = 1 := by
  by_contra! hnt
  have hp := pair x hx hs hnt
  have h0 : start x 0 < 2^B := by rwa [start_zero]
  have hc := count_eq hx 3 0
  simp only [start_zero,Finset.sum_range_succ,Finset.sum_range_zero,Nat.zero_add] at hc
  obtain ⟨hk, hd, -⟩ := FullModulus.block_data hx 0
  have hkb : klen x 0 ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans h0)
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  obtain ⟨i,hi,ha,hb⟩ := bucket (B:=B) (g:=G) (G:=G) hk (hG.symm ▸ hkb)
  simp only [List.all_eq_true,List.mem_range] at rows
  have clear : GroupCleared B (K+1) G P i := groupCleared_of_groupTop
    ((Nat.div_le_div_right (Nat.mul_le_mul_right B hi)).trans hG.le) (rows i hi)
  exact clear hx h0 ha hb hp (ht.trans_eq hc)

def LongCheck := (List.range 145).all (groupTop 1444 1482 21 145 1473) = true

private theorem firstRow {h H R : ℕ} {rest : List (ℕ × ℕ)}
    (ht : tableOK h ((H,R)::rest) = true) : row ((h+305)/306) H R = true := by
  rw [tableOK,Bool.and_eq_true] at ht
  exact ht.1

theorem cachedPair1444 (x : ℕ) (hx : x%2=1) (hs : x < 2^1444)
    (hnt : ∀ i, T^[i] x ≠ 1) : klen x 0 + klen x (0+1) ≤ 1473 := by
  have hu : Unreachable (2^38-1) x :=
    unreachable_of_reaches_one (by omega) reach_38 hnt
  have hh : Height (start x 0) 442830 := by
    apply height_of_lt
    rw [start_zero]
    exact hs.trans (by decide +kernel)
  have row8 : row ((442830+305)/306) 1474 256 = true := firstRow afterSeven
  exact Nat.le_of_lt_succ (pair_bound hx (by decide +kernel : 1024 ≤ 2^38) hu hh row8)

theorem longRoutes {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (check : LongCheck) (rest : Fine y 705887 t) :
    Envelope y 74 (fun j => 3854+t (j-22)) ∧
    Envelope y 119 (fun j => 3757+t (j-18)) := by
  have e1444 := prunePrefix (e:=441616) hy hN hu
    (pruneFromPairs (K:=1481) (L:=21) (by decide : 0 < 145) cachedPair1444 check)
    (by decide) (by decide) rest
  have e905 := addFine (e:=275345) hy hN hu Triple905.upper (by decide)
    (by decide +kernel) e1444
  have e563 := addFine (e:=170829) hy hN hu (cap3_of_upper upper563)
    (by decide) (by decide +kernel) e905
  have e348 := addFine (e:=105156) hy hN hu (cap3_of_upper upper348)
    (by decide) (by decide +kernel) e563
  have e214 := addFine (e:=64185) hy hN hu (cap3_of_upper upper217)
    (by decide) (by decide +kernel) e348
  have e131 := addFine (e:=38787) hy hN hu (cap3_of_upper tight131)
    (by decide) (by decide +kernel) e214
  have e74 := addFine (e:=306*74) hy hN hu Quad77.upper (by decide) (by decide) e131
  have z : Envelope y 74 _ := fun a j hs => e74 a j (height_of_lt hs)
  have v : Envelope y 119 _ := fun a j hs => e131 a j (height_of_lt
    (hs.trans (by decide : (2:ℕ)^119 < 2^(38787/306))))
  exact ⟨by simpa only [← Nat.add_assoc, Nat.sub_sub] using z,
    by simpa only [← Nat.add_assoc, Nat.sub_sub] using v⟩

private theorem longChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (check : LongCheck) :
    ∃ z g w b c, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
      Envelope y 9322 b ∧ Envelope y 5847 c ∧
      TwoTests 85 z g ∧ ProfileTest 128 z g w b c := by
  have r8 := restart afterSeven
  have next := fun a j => arc_le hy hN hu j a _ _ r8
  obtain ⟨Z,W⟩ := longRoutes hy hN hu check next
  have prev := pair_tail hy hN hu afterSeven
  obtain ⟨G,_⟩ := quadRoutes hy hN hu prev
  refine ⟨_,_,_,_,_,Z,G,W,pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,?_,?_⟩
  · unfold TwoTests
    decide +kernel
  · unfold ProfileTest
    decide +kernel

theorem long38 (check : LongCheck) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 86 ≤ runs p x := by
  refine finishEndpoints (n:=85) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  obtain ⟨z,g,_,_,_,Z,G,_,_,_,test,_⟩ := longChecks hy (by decide +kernel : 1024 ≤ 2^38) hu check
  exact ⟨z,g,Z,G,test⟩

theorem long71 (check : LongCheck) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 129 ≤ runs p x := by
  refine finishProfile (n:=128) hx hp hc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨z,g,w,b,c,Z,G,W,B,C,_,test⟩ := longChecks hy hN hu check
  exact ⟨z,g,w,b,c,Z,G,W,B,C,test⟩

#print axioms long38
#print axioms long71
end Suffix
