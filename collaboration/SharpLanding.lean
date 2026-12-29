import SharpMasks

/-!
Sharp local result independent of periodicity and of any reachability
input. The two extremal landings are certified by modular exponentiation.
-/
namespace SharpLanding
open Descent BitLanding Cycles Terras
set_option maxHeartbeats 3000000
set_option maxRecDepth 10000

private theorem hit {z j : ℕ} (hw : (z >>> j) % 2^31 = 2^31-1) :
    (ones31 z).testBit j = true := by
  have hh : ∀ i < 31, z.testBit (j+i) = true := by
    intro i hi
    have ht := congrArg (fun a : ℕ => a.testBit i) hw
    simpa only [Nat.testBit_mod_two_pow,Nat.testBit_two_pow_sub_one,Nat.testBit_shiftRight,
      decide_eq_true hi,Bool.true_and] using ht
  rw [ones31,Nat.testBit_and,Nat.testBit_shiftRight,Bool.and_eq_true]
  constructor
  · apply detect
    intro i hi
    exact hh i (by omega)
  · apply detect
    intro i hi
    rw [show 15+j+i=j+(15+i) by omega]
    exact hh _ (by omega)

private theorem pairPos {j a : ℕ} (h : ((3:ℕ) <<< a).testBit j = true) :
    j = a ∨ j = a+1 := by
  rw [Nat.testBit_shiftLeft,Bool.and_eq_true,decide_eq_true_eq] at h
  by_contra! hne
  have hh : 3 < (2:ℕ)^(j-a) :=
    lt_of_lt_of_le (by decide : 3 < (2:ℕ)^2) (Nat.pow_le_pow_right (by decide) (by omega))
  rw [Nat.testBit_eq_false_of_lt hh] at h
  simp at h

private theorem positions {i j : ℕ} (h : (expected i).testBit j = true) :
    i*1048576+j = 3070318013 ∨ i*1048576+j = 3070318014 ∨
    i*1048576+j = 8448114173 ∨ i*1048576+j = 8448114174 := by
  unfold expected at h
  split at h
  · have := pairPos h
    omega
  · split at h
    · have := pairPos h
      omega
    · simp at h

private theorem extract31 {x M R j : ℕ} (hj : j ≤ R) :
    (((x <<< (R+31))/M) >>> j) % 2^31 =
      LandingFilter.word (2^31) M (2^(R-j)*x) := by
  rw [LandingFilter.word_eq,Nat.shiftRight_eq_div_pow,Nat.shiftLeft_eq,
    Nat.div_right_comm,show R+31 = 31+(R-j)+j by omega,pow_add _ (31+(R-j)),
    ← mul_assoc,Nat.mul_div_cancel _ (Nat.two_pow_pos j),pow_add]
  ring_nf

private theorem top31 {M a t : ℕ} (ht : 0 < t) (h : 2^31*t < M) (he : a+t ≡ 0 [MOD M]) :
    LandingFilter.word (2^31) M a = 2^31-1 := by
  have hm : 0 < M := by omega
  have he' : a%M + t ≡ M [MOD M] := by
    refine ((Nat.mod_modEq a M).add_right t).trans (he.trans ?_)
    exact (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)).symm
  have ha : a%M < M := Nat.mod_lt _ hm
  have heq : a%M+t = M := by
    have hv : a%M+t ≡ 0 [MOD M] := he'.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _))
    obtain ⟨r,hr⟩ := Nat.modEq_zero_iff_dvd.mp hv
    have : r < 2 := by
      by_contra! h2
      have := Nat.mul_le_mul_left M h2
      omega
    interval_cases r <;> simp at hr <;> omega
  unfold LandingFilter.word
  apply Nat.div_eq_of_lt_le <;> omega

private theorem located {d t : ℕ} (hd : d < 10439860591) (ht : 0 < t)
    (ht' : t < 2^48) (he : 3^50 ∣ 2^d*t+1) :
    d = 3070318013 ∨ d = 3070318014 ∨ d = 8448114173 ∨ d = 8448114174 := by
  let M := 3^50
  let R := 1048576
  let i := d/R
  let x := mpow M ((M+1)/2) ((i+1)*R)
  have hc : Nat.Coprime M 2 := (by decide : Nat.Coprime 3 2).pow_left 50
  have hm : 1 < M := by decide
  have hhi : d ≤ (i+1)*R := by unfold i R; omega
  have hlo : i*R ≤ d := Nat.div_mul_le_self d R
  have h := masks
  rw [List.all_eq_true] at h
  specialize h i (List.mem_range.mpr (by unfold i R; omega))
  have hc' : (mpow M 2 ((i+1)*R)*x)%M = 1 ∧ ones31 ((x <<< (R+31))/M) = expected i := by
    simpa only [check50,x,M,R,Bool.and_eq_true,decide_eq_true_eq] using h
  have hx : 2^((i+1)*R)*x ≡ 1 [MOD M] := by
    apply ((mpow_mod M 2 ((i+1)*R)).mul_right x).symm.trans
    unfold Nat.ModEq
    rw [hc'.1,Nat.mod_eq_of_lt hm]
  rw [Nat.add_mul,one_mul] at hhi hx
  have ha : 2^(R-(d-i*R))*x + t ≡ 0 [MOD M] := by
    apply Nat.ModEq.cancel_left_of_coprime (hc.pow_right d)
    rw [mul_add,mul_zero,← mul_assoc,← pow_add,show d+(R-(d-i*R))=i*R+R by omega]
    refine (hx.add_right _).trans ?_
    rw [add_comm]
    exact Nat.modEq_zero_iff_dvd.mpr he
  have hsmall : 2^31*t < M :=
    (Nat.mul_lt_mul_of_pos_left ht' (by decide : 0 < 2^31)).trans_le (by decide)
  have hw := (extract31 (x:=x) (M:=M) (show d-i*R ≤ R by omega)).trans (top31 ht hsmall ha)
  have hh := hit hw
  rw [hc'.2] at hh
  have hpos := positions hh
  change i*R+(d-i*R) = _ ∨ i*R+(d-i*R) = _ ∨ i*R+(d-i*R) = _ ∨ i*R+(d-i*R) = _ at hpos
  rwa [Nat.add_sub_of_le hlo] at hpos

private theorem fromPower {d t : ℕ}
    (h : (mpow (3^50) 2 d*t+1) % (3^50) = 0) : 3^50 ∣ 2^d*t+1 := by
  exact Nat.modEq_zero_iff_dvd.mp ((((mpow_mod (3^50) 2 d).mul_right t).add_right 1).symm.trans
    (h.trans (Nat.zero_mod _).symm : _ ≡ 0 [MOD 3^50]))

private theorem unique {d t u : ℕ} (ht : t < 2^48) (hu : u < 2^48)
    (h : 3^50 ∣ 2^d*t+1) (g : 3^50 ∣ 2^d*u+1) : t = u := by
  have hh : t ≡ u [MOD 3^50] :=
    Nat.ModEq.cancel_left_of_coprime (((by decide : Nat.Coprime 3 2).pow_left 50).pow_right d)
      (Nat.ModEq.add_right_cancel' 1 ((Nat.modEq_zero_iff_dvd.mpr h).trans
        (Nat.modEq_zero_iff_dvd.mpr g).symm))
  exact hh.eq_of_lt_of_lt (ht.trans_le (by decide)) (hu.trans_le (by decide))

/-- The only two odd landings that permit 50 incoming odd steps. -/
theorem classify {d t : ℕ} (hd : d < 10439860591) (ho : t%2=1) (ht : t < 2^48) :
    3^50 ∣ 2^d*t+1 ↔
      (d = 3070318014 ∧ t = 94113436663961) ∨ (d = 8448114174 ∧ t = 84925476297089) := by
  constructor
  · intro he
    rcases located hd (by omega) ht he with h|h|h|h
    · have := unique (u:=188226873327922) ht (by decide) he (fromPower (by rw [h]; decide +kernel))
      omega
    · exact Or.inl ⟨h,unique ht (by decide) he (fromPower (by rw [h]; decide +kernel))⟩
    · have := unique (u:=169850952594178) ht (by decide) he (fromPower (by rw [h]; decide +kernel))
      omega
    · exact Or.inr ⟨h,unique ht (by decide) he (fromPower (by rw [h]; decide +kernel))⟩
  · rintro (⟨h,g⟩ | ⟨h,g⟩) <;> apply fromPower <;> rw [h,g] <;> decide +kernel

/-- Widen the existing 45-bit theorem to 48 bits with the same certificate. -/
theorem upper {d t m : ℕ} (hd : d < 10439860591) (ht : 0 < t)
    (ht' : t < 2^48) (he : 3^m ∣ 2^d*t+1) : m ≤ 50 := by
  by_contra! h
  have hp := packed
  rw [verifyChunk,List.all_eq_true] at hp
  have hq : d/1048576 < 664*15 := by omega
  apply reject (by decide : 1 < 3^51) ((by decide : Nat.Coprime 3 2).pow_left 51)
    (hp _ (List.mem_range.mpr hq)) (Nat.div_mul_le_self d 1048576) (by omega) ht
    ((Nat.mul_lt_mul_of_pos_left ht' (by decide : 0 < 2^32)).trans_le (by decide))
    (dvd_trans (pow_dvd_pow _ (show 51 ≤ m by omega)) he)

#print axioms upper
#print axioms classify

/-- A block of k odd steps and d even steps ending at t. In the
applications k,d are positive and t is odd, so both lengths are exact. -/
def Block (k d t : ℕ) : Prop :=
  ∃ y : ℕ, (∀ i < k, T^[i] y % 2 = 1) ∧
    (∀ i < d, T^[k+i] y % 2 = 0) ∧ T^[k+d] y = t

/-- An arithmetic witness can always be realised, even when the start
would have billions of digits. The proof never expands that start. -/
theorem block_iff {k d t : ℕ} : Block k d t ↔ 3^k ∣ 2^d*t+1 := by
  constructor
  · rintro ⟨y,ho,he,ht⟩
    obtain ⟨r, hr⟩ := two_pow_dvd_of_odd_run ho
    have h := odd_run ho
    rw [hr, ← even_steps_eq he, ht] at h
    exact ⟨r, Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos k) (h.trans (by ring))⟩
  · rintro ⟨r,hr⟩
    have hr0 : r ≠ 0 := by intro h; rw [h,mul_zero] at hr; omega
    let y := 2^k*r-1
    have hy : y+1 = 2^k*r := Nat.sub_add_cancel (Nat.mul_pos (Nat.two_pow_pos k)
      (Nat.pos_of_ne_zero hr0))
    have ho := odd_run_of_two_pow_dvd (show 2^k ∣ y+1 from ⟨r,hy⟩)
    have htop : T^[k] y = 2^d*t := by
      have h := odd_run ho
      rw [hy, mul_left_comm, ← hr] at h
      exact Nat.add_right_cancel (Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos k) h)
    have hdown : ∀ i ≤ d, T^[k+i] y = 2^(d-i)*t := by
      intro i
      induction i with
      | zero => intro; simpa using htop
      | succ i ih =>
        intro hi
        rw [← Nat.add_assoc, ← T_iterate_succ, ih (by omega),
          show d-i = d-(i+1)+1 by omega, pow_succ', mul_assoc]
        simp [T]
    refine ⟨y,ho,?_,by simpa using hdown d le_rfl⟩
    intro i hi
    rw [hdown i hi.le,show d-i = d-(i+1)+1 by omega,pow_succ',mul_assoc]
    simp

/-- Exact classification for genuine trajectories, with no cycle assumption. -/
theorem fifty_iff {d t : ℕ} (hd : d < 10439860591) (ho : t%2=1) (ht : t < 2^48) :
    Block 50 d t ↔
      (d = 3070318014 ∧ t = 94113436663961) ∨ (d = 8448114174 ∧ t = 84925476297089) :=
  block_iff.trans (classify hd ho ht)

/-- Among actual odd-to-odd blocks in the indicated range, 50 is optimal. -/
theorem maximum : IsGreatest {k : ℕ | 0 < k ∧ ∃ d t : ℕ, 0 < d ∧ d < 10439860591 ∧
    t%2 = 1 ∧ t < 2^48 ∧ Block k d t} 50 := by
  constructor
  · refine ⟨by decide,3070318014,94113436663961,by decide,by decide,by decide,by decide,?_⟩
    exact (fifty_iff (by decide) (by decide) (by decide)).mpr (Or.inl ⟨rfl,rfl⟩)
  · rintro k ⟨_,d,t,_,hd,ho,ht,hb⟩
    exact upper hd (by omega) ht (block_iff.mp hb)

/- The extremal landings both reach 1, so a trajectory that avoids 1
has a strictly stronger local bound. -/
theorem avoiding {k d t : ℕ} (hd : d < 10439860591) (ho : t%2=1)
    (ht : t < 2^48) (hb : Block k d t) (hn : ∀ i, T^[i] t ≠ 1) : k ≤ 49 := by
  have h := upper hd (by omega) ht (block_iff.mp hb)
  by_contra! h'
  rw [show k = 50 by omega] at hb
  rcases (fifty_iff hd ho ht).mp hb with ⟨_,h1⟩ | ⟨_,h2⟩
  · exact hn 197 (by rw [h1]; decide +kernel)
  · exact hn 297 (by rw [h2]; decide +kernel)

#print axioms avoiding
#print axioms fifty_iff
#print axioms maximum
end SharpLanding
