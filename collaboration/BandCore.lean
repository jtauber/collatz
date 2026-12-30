import HeightRestart
import BandCheck

/- Cut off the smallest bucket of first runs by advancing the point
where the pair bound is applied. This avoids the tallest slice checks. -/
namespace Bands
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset Suffix
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

private theorem atStart {x B : ℕ} (hs : x < 2^B) : Height (start x 0) (306*B) := by
  apply height_of_lt
  rwa [start_zero,Nat.mul_div_cancel_left _ (by decide : 0 < 306)]

private theorem first {x B H G : ℕ} (hx : x%2=1) (hs : x < 2^B)
    (hu : Unreachable (2^38-1) x) (r : row B H G = true) :
    klen x 0 + klen x (0+1) < H := by
  apply pair_bound hx (by decide +kernel : 1024 ≤ 2^38) hu (atStart hs) (G:=G)
  rwa [show (306*B+305)/306 = B by omega]

theorem pairEscape {B K G : ℕ} (r : row B (K+1) G = true)
    (x : ℕ) (hx : x%2=1) (hs : x < 2^B) (ht : K < count 2 x) :
    ∃ j, T^[j] x = 1 := by
  by_contra! hnt
  have hu : Unreachable (2^38-1) x :=
    unreachable_of_reaches_one (by omega) reach_38 hnt
  have hp := first hx hs hu r
  have hc := count_eq hx 2 0
  simp only [start_zero,Finset.sum_range_succ,Finset.sum_range_zero,Nat.zero_add] at hc
  exact Nat.not_lt_of_ge (Nat.le_of_lt_succ hp) (ht.trans_eq hc)

theorem clear {B H G P i : ℕ} (hb : (i+1)*B/G ≤ B)
    (hh : groupTopHeader B H 2 G P i = true)
    (hs : Span B H G i 1 (P-i*B/G)) :
    GroupCleared B H G P i := by
  apply groupCleared_of_slices hb hh
  intro m hm hm'
  exact hs m hm (by omega)

theorem tripleEscape {B K G P R S : ℕ} (hg : 0 < G)
    (front : row B (P+1) R = true)
    (skip : row ((306*B+179*(B/G))/306) (K+1-B/G) S = true)
    (cover : ∀ i, 1 ≤ i → i < G → GroupCleared B (K+1) G P i)
    (x : ℕ) (hx : x%2=1) (hs : x < 2^B) (ht : K < count 3 x) :
    ∃ j, T^[j] x = 1 := by
  by_contra! hnt
  have hu : Unreachable (2^38-1) x :=
    unreachable_of_reaches_one (by omega) reach_38 hnt
  have hp := first hx hs hu front
  have h0 : start x 0 < 2^B := by rwa [start_zero]
  have hc := count_eq hx 3 0
  simp only [start_zero,Finset.sum_range_succ,Finset.sum_range_zero,Nat.zero_add] at hc
  obtain ⟨hk, hd, -⟩ := FullModulus.block_data hx 0
  have hkb : klen x 0 ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans h0)
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  obtain ⟨i,hi,ha,hb⟩ := bucket (B:=B) (g:=G) (G:=G) hk (hG.symm ▸ hkb)
  by_cases he : i = 0
  · subst i
    change klen x 0 ≤ 1*B/G at hb
    rw [one_mul] at hb
    let e := 306*B+179*(B/G)-305
    have hn : (↑(306*B):ℝ) + 179*(klen x 0:ℝ) ≤ (e:ℝ)+305 := by
      exact_mod_cast (show 306*B+179*klen x 0 ≤ e+305 by unfold e; omega)
    have hN : 1024 ≤ 2^38 := by decide +kernel
    have hprev := atStart hs
    have hh : Height (start x (0+1)) e := by
      unfold Height at *
      linarith only [hprev,growth hx hN hu 0,
        mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
    have heq : e+305 = 306*B+179*(B/G) := by unfold e; omega
    rw [← heq] at skip
    have hp2 := pair_bound hx hN hu hh skip
    have bound : klen x 1 + klen x 2 + B/G < K+1 := Nat.lt_sub_iff_add_lt.mp hp2
    omega
  · exact cover i (by omega) hi hx h0 ha hb (by omega) (ht.trans_eq hc)

#print axioms tripleEscape
end Bands
