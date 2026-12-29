import Cycles.Quads

/-!
# Three successive odd runs as a search over two ordered shifts

No floor and no periodicity are required. The final theorem gives a
necessary condition for a large total. The search in triples.py is separate.
-/
namespace TripleRuns
open Cycles Terras
set_option maxHeartbeats 2000000

theorem data {y : ℕ} (hy : y%2=1) (j : ℕ) :
    1 ≤ klen y j ∧ ∃ r l : ℕ, 1 ≤ l ∧ start y j+1 = 2^klen y j*r ∧
      3^klen y j*r = 2^l*start y (j+1)+1 := by
  have hs := start_odd hy j
  obtain ⟨k,l,hk,hl,ho,hv,-,hb⟩ := block_spec hs
  have hkl : klen y j = k := by
    unfold klen
    rw [hb, (even_run hv).2, oddCount_of_odd ho]
  obtain ⟨r, hr⟩ := two_pow_dvd_of_odd_run ho
  rw [hkl]
  refine ⟨hk, r, l, hl, hr, ?_⟩
  have he := block_exact hs
  unfold klen at hkl
  rw [hkl,hb,hr,pow_add] at he
  rw [start_succ, hb]
  apply Nat.mul_left_cancel (Nat.two_pow_pos k)
  calc
    _ = 3^k*(2^k*r) := by ring
    _ = _ := by rw [← he]; ring

/-- Eliminate both intermediate starts while retaining all even steps. -/
theorem eliminate {k m l d r s t v : ℕ}
    (h1 : 3^k*r = 2^l*t+1) (ht : t+1 = 2^m*s)
    (h2 : 3^m*s = 2^d*v+1) :
    3^(k+m)*r + 3^m*2^l + 2^(l+m+d) =
      3^m + 2^(l+m) + 2^(l+m+d)*(v+1) := by
  calc
    _ = 3^m*(3^k*r) + 3^m*2^l + 2^(l+m+d) := by rw [pow_add]; ring
    _ = 3^m + 2^l*3^m*(t+1) + 2^(l+m+d) := by rw [h1]; ring
    _ = 3^m + 2^(l+m)*(3^m*s) + 2^(l+m+d) := by rw [ht, pow_add]; ring
    _ = _ := by rw [h2, pow_add (2:ℕ) (l+m) d]; ring

theorem residue {k m l d r s t v a D u c n : ℕ}
    (ha : a ≤ k) (hD : D ≤ l+m+d+n)
    (h1 : 3^k*r = 2^l*t+1) (ht : t+1 = 2^m*s)
    (h2 : 3^m*s = 2^d*v+1) (hv : 2^n ∣ v+1)
    (hu : 3^a*u ≡ 1 [MOD 2^D]) (hc : 3^(a+m)*c ≡ 2^m [MOD 2^D]) :
    3^(k-a)*r + u*2^l + c*2^(l+d) ≡ u+c*2^l [MOD 2^D] := by
  have hdiv : 2^D ∣ 2^(l+m+d)*(v+1) := by
    apply dvd_trans (pow_dvd_pow _ hD)
    rw [pow_add (2:ℕ) (l+m+d)]
    exact Nat.mul_dvd_mul_left _ hv
  have h0 := Nat.modEq_zero_iff_dvd.mpr hdiv
  have eq := h0.add_left (3^m+2^(l+m))
  rw [← eliminate h1 ht h2, add_zero] at eq
  have hu' : 3^(a+m)*u ≡ 3^m [MOD 2^D] := by
    rw [pow_add, mul_comm (3^a), mul_assoc]
    simpa only [mul_one] using hu.mul_left (3^m)
  have hz : 3^(a+m)*(3^(k-a)*r) = 3^(k+m)*r := by
    rw [← mul_assoc, ← pow_add, show a+m+(k-a) = k+m by omega]
  have hL := ((Nat.ModEq.refl (n:=2^D) (3^(k+m)*r)).add
    (hu'.mul_right (2^l))).add (hc.mul_right (2^(l+d)))
  have hR := hu'.add (hc.mul_right (2^l))
  rw [← pow_add (2:ℕ) m (l+d), show m+(l+d)=l+m+d by omega] at hL
  rw [← pow_add (2:ℕ) m l, add_comm m l] at hR
  apply Nat.ModEq.cancel_left_of_coprime
    (show Nat.Coprime (2^D) (3^(a+m)) from Nat.Coprime.pow _ _ (by decide))
  simp only [mul_add, hz, ← mul_assoc]
  exact hL.trans (eq.trans hR.symm)

/-- Clear the variable number of low bits by scaling into one common modulus.
In the resulting congruence, the second shift d and total shift j = l+d
occur separately. This permits an ordered interval query. -/
theorem align {z l d D J u c : ℕ} (hj : l+d ≤ J)
    (h : z + u*2^l + c*2^(l+d) ≡ u+c*2^l [MOD 2^(D+(l+d))]) :
    z*2^(J-(l+d)) + u*2^(J-d) + c*2^J ≡
      u*2^(J-(l+d)) + c*2^(J-d) [MOD 2^(D+J)] := by
  have hs := h.mul_right' (2^(J-(l+d)))
  have h1 : 2^l*2^(J-(l+d)) = 2^(J-d) := by
    rw [← pow_add, show l+(J-(l+d))=J-d by omega]
  have h2 : 2^(l+d)*2^(J-(l+d)) = 2^J := by rw [← pow_add,Nat.add_sub_of_le hj]
  rw [← pow_add (2:ℕ) (D+(l+d)), show D+(l+d)+(J-(l+d))=D+J by omega] at hs
  simp only [add_mul,mul_assoc,h1,h2] at hs
  exact hs

/-- A bound for both finite search ranges, with C = 3^b 2^(B-b) as one
possible input. The inequalities retain the dependence on the middle m. -/
theorem window {l d m t s v C : ℕ} (ht0 : 1 ≤ t) (hv : 1 ≤ v)
    (hs : 1 ≤ s) (hC : 2^l*t+1 ≤ C) (ht : t+1 = 2^m*s)
    (he : 3^m*s = 2^d*v+1) :
    2^m ≤ C ∧ 2^(l+d)*2^m ≤ 2*C*3^m := by
  have htc : t+1 ≤ C := by
    have := Nat.le_mul_of_pos_left t (Nat.two_pow_pos l)
    omega
  refine ⟨le_trans (Nat.le_mul_of_pos_right _ hs) (ht ▸ htc), ?_⟩
  have hub : 2^l*(t+1) ≤ 2*C := by
    rw [mul_add,mul_one]
    have := Nat.le_mul_of_pos_right (2^l) ht0
    omega
  have hlow : 2^d ≤ 3^m*s := by
    rw [he]
    exact (Nat.le_mul_of_pos_right _ hv).trans (Nat.le_add_right _ _)
  calc
    _ = 2^l*2^m*2^d := by rw [pow_add]; ring
    _ ≤ 2^l*2^m*(3^m*s) := Nat.mul_le_mul_left _ hlow
    _ = 2^l*(t+1)*3^m := by rw [ht]; ring
    _ ≤ _ := Nat.mul_le_mul_right _ hub

/-- Group the first length in [a,b]. The middle length m is explicit.
The only dependence on the two even lengths is through l and l+d. -/
theorem triple_condition {y j B H a b L : ℕ} (hy : y%2=1) (hs : start y j < 2^B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : H ≤ klen y j + klen y (j+1) + klen y (j+2)) :
    ∃ z l d : ℕ, 0 < z ∧ z ≤ 3^(b-a)*2^(B-b) ∧ 1 ≤ l ∧ 1 ≤ d ∧
      2^klen y (j+1) ≤ 3^b*2^(B-b) ∧
      2^(l+d)*2^klen y (j+1) ≤ 2*(3^b*2^(B-b))*3^klen y (j+1) ∧
      ∀ D u c : ℕ, D ≤ H-b+min (l+d) L →
        3^a*u ≡ 1 [MOD 2^D] → 3^(a+klen y (j+1))*c ≡ 2^klen y (j+1) [MOD 2^D] →
        z + u*2^l + c*2^(l+d) ≡ u+c*2^l [MOD 2^D] := by
  obtain ⟨-,r,l,hl,hr,h1⟩ := data hy j
  obtain ⟨-,s,d,hd,ht,h2⟩ := data hy (j+1)
  obtain ⟨-,v,_,_,hv,-⟩ := data hy (j+2)
  have hr0 : 0 < r := by
    by_contra! h
    rw [Nat.eq_zero_of_le_zero h, mul_zero] at hr
    omega
  have hr' : r ≤ 2^(B-klen y j) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos (klen y j))
    rw [← hr, ← pow_add, Nat.add_sub_of_le (hb.trans hB)]
    exact hs
  have hC : 2^l*start y (j+1)+1 ≤ 3^b*2^(B-b) := by
    rw [← h1]
    calc
      _ ≤ 3^klen y j*2^(B-klen y j) := Nat.mul_le_mul_left _ hr'
      _ = 3^klen y j*(2^(b-klen y j)*2^(B-b)) := by
        rw [← pow_add, show b-klen y j+(B-b)=B-klen y j by omega]
      _ ≤ 3^klen y j*(3^(b-klen y j)*2^(B-b)) := by gcongr; norm_num
      _ = _ := by rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hb]
  have hs0 : 1 ≤ s := by
    by_contra! h
    rw [show s=0 by omega, mul_zero] at ht
    omega
  have hw := window (by have := start_odd hy (j+1); omega)
    (by have := start_odd hy (j+1+1); omega) hs0 hC ht h2
  refine ⟨3^(klen y j-a)*r,l,d,by positivity,?_,hl,hd,hw.1,hw.2,?_⟩
  · calc
      _ ≤ 3^(klen y j-a)*2^(B-klen y j) := Nat.mul_le_mul_left _ hr'
      _ = 3^(klen y j-a)*(2^(b-klen y j)*2^(B-b)) := by
        rw [← pow_add, show b-klen y j+(B-b)=B-klen y j by omega]
      _ ≤ 3^(klen y j-a)*(3^(b-klen y j)*2^(B-b)) := by gcongr; norm_num
      _ = _ := by rw [← mul_assoc, ← pow_add, show klen y j-a+(b-klen y j)=b-a by omega]
  · intro D u c hD hu hc
    exact residue (n:=klen y (j+2)) ha (by omega) h1 ht h2 ⟨v,hv⟩ hu hc

/-- A large triple gives a point in one of the circular intervals queried
by aligned.py. The same modulus works for all total even lengths q ≤ J. -/
theorem ordered_interval {y j B H a b : ℕ} (hy : y%2=1) (hs : start y j < 2^B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : H ≤ klen y j + klen y (j+1) + klen y (j+2)) :
    let m := klen y (j+1)
    let C := 3^b*2^(B-b)
    let D := H-b
    1 ≤ m ∧ 2^m ≤ C ∧ ∃ q d : ℕ, 1 ≤ d ∧ d < q ∧ 2^q*2^m ≤ 2*C*3^m ∧
      ∀ J u c : ℕ, q ≤ J →
        3^a*u ≡ 1 [MOD 2^(D+J)] → 3^(a+m)*c ≡ 2^m [MOD 2^(D+J)] →
        ∃ w : ℕ, 0 < w ∧ w ≤ 3^(b-a)*2^(B-b)*2^(J-q) ∧
          w + u*2^(J-d) + c*2^J ≡ u*2^(J-q) + c*2^(J-d) [MOD 2^(D+J)] := by
  dsimp only
  let L := 2*(3^b*2^(B-b))*3^klen y (j+1)
  obtain ⟨z,l,d,hz,hz',hl,hd,hm,hq,hr⟩ := triple_condition (L:=L) hy hs ha hb hB hh
  have hL : l+d ≤ L := by
    have hh' : 2^(l+d) ≤ L := le_trans
      (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)) hq
    exact (Nat.lt_two_pow_self (n:=l+d)).le.trans hh'
  refine ⟨(data hy (j+1)).1,hm,l+d,d,hd,by omega,hq,?_⟩
  intro J u c hJ hu hc
  refine ⟨z*2^(J-(l+d)),by positivity,Nat.mul_le_mul_right _ hz',?_⟩
  have dv : 2^(H-b+(l+d)) ∣ 2^(H-b+J) := pow_dvd_pow _ (by omega)
  exact align hJ (hr _ u c (by omega) (hu.of_dvd dv) (hc.of_dvd dv))

#print axioms ordered_interval
#print axioms triple_condition
#print axioms align
#print axioms window
end TripleRuns
