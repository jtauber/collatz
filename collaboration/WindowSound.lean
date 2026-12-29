import WindowBits

namespace WindowTriple
open PackedTriple Suffix
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

private lemma miss {p m T u c j l z : ℕ} (hu : u < 2^p) (hc : c < 2^p)
    (hj : j < p-m) (hl : 1 ≤ l) (hl' : l ≤ p) (h : clear p m T u c = true)
    (hz : z ≤ T)
    (eq : z + (u+2^p-c+2*c*2^j)*2^l ≡ u [MOD 2^p]) : False := by
  let w := p-(T.log2+1)
  let x := u+2^p-c
  let R := 2^(p-w)
  let v := ((x+2*c*2^j) <<< l)%2^p
  have b (a : ℕ) (ha : a < p-m) : x+2*c*2^a < (2:ℕ)^(2*p+2) := by
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left 2 hc.le)
      (Nat.pow_le_pow_right (by decide : 0<2) (show a ≤ p by omega))
    have hx : x < 2*2^p := by unfold x; omega
    have hr := Nat.two_pow_pos p
    rw [pow_add,mul_comm 2 p,pow_mul]
    nlinarith only [hh,hx,hr]
  simp only [clear,Bool.and_eq_true,Bool.or_eq_true,beq_iff_eq,decide_eq_true_eq,
    Nat.shiftRight_eq_div_pow] at h
  change ((_ ∧ 0 < w ∧ w ≤ p ∧ 1 < u/R ∧ T < R) ∧
    keep p (p-m) w x c (u/R) = 0) ∧
    (T ≤ u%R ∨ keep p (p-m) w x c (u/R-1) = 0) at h
  obtain ⟨⟨⟨-,_,hw,hx,ht⟩,h0⟩,h1⟩ := h
  have hv : v < 2^p := Nat.mod_lt _ (Nat.two_pow_pos p)
  have he : (z+v)%2^p = u := by
    unfold v x
    rw [Nat.add_mod_mod,Nat.shiftLeft_eq]
    exact (show (z+_ )%2^p = u%2^p from eq).trans (Nat.mod_eq_of_lt hu)
  have hr : 0 < R := Nat.two_pow_pos _
  have hr' : R ≤ 2^p := Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _)
  have hru : R ≤ u := by
    by_contra! h
    rw [Nat.div_eq_of_lt h] at hx
    omega
  have e : z+v=u := by
    rcases split_mod hu ((hz.trans_lt ht).trans_le hr') hv he with h|h
    · exact h
    · omega
  have ne : u/R ≠ v/R := by
    intro heq
    apply survives hj hl hl' hw b _ h0
    rw [Nat.shiftRight_eq_div_pow]
    exact heq
  have lo : v / R ≤ u / R := Nat.div_le_div_right (by omega)
  rcases h1 with h1|h1
  · have := Nat.div_add_mod u R
    have hh : u/R ≤ v/R := (Nat.le_div_iff_mul_le hr).mpr (by rw [mul_comm]; omega)
    omega
  · have hi : u / R ≤ v / R + 1 := by
      rw [← Nat.add_div_right v hr]
      exact Nat.div_le_div_right (by omega)
    apply survives hj hl hl' hw b _ h1
    rw [Nat.shiftRight_eq_div_pow]
    exact (show u/R-1 = v/R by omega)

private lemma zero_term {p m c d : ℕ} (hc : 2^m ∣ c) (hd : p ≤ m+d) :
    c*2^d ≡ 0 [MOD 2^p] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  apply dvd_trans (pow_dvd_pow 2 hd)
  rw [pow_add]
  exact Nat.mul_dvd_mul_right hc _

private lemma reject {p m T u c l d z : ℕ} (hu : u < 2^p) (hc : c < 2^p)
    (hdv : 2^m ∣ c) (hl : 1 ≤ l) (hl' : l ≤ p) (hd : 1 ≤ d)
    (h : clear p m T u c = true) (hz : z ≤ T)
    (eq : z+(u+2^p-c+c*2^d)*2^l ≡ u [MOD 2^p]) : False := by
  have hm : m < p := by simp only [clear, Bool.and_eq_true,decide_eq_true_eq] at h; exact h.1.1.1
  let j := min d (p-m) - 1
  have hj : j+1 = min d (p-m) := by unfold j; omega
  have e : 2*c*2^j ≡ c*2^d [MOD 2^p] := by
    rw [mul_comm 2 c,mul_assoc,← pow_succ',hj]
    rcases le_total d (p-m) with hs|hs
    · rw [min_eq_left hs]
    · rw [min_eq_right hs]
      exact (zero_term hdv (by omega)).trans (zero_term hdv (by omega)).symm
  exact miss hu hc (by omega : j < p-m) hl hl' h hz
    ((((e.add_left (u+2^p-c)).mul_right (2^l)).add_left z).trans eq)

private lemma diff {p u c l : ℕ} (hu : u < 2^p) (hc : c < 2^p) :
    (c+2^p-u)*2^l + (u+2^p-c)*2^l ≡ 0 [MOD 2^p] := by
  rw [← add_mul,show c+2^p-u+(u+2^p-c)=2^p*2 by omega]
  exact Nat.modEq_zero_iff_dvd.mpr (by simp [mul_assoc])

theorem test_sound {D L T m u c : ℕ} (hu : u < 2^(D+L)) (hc : c < 2^(D+L))
    (hdv : 2^m ∣ c) (h : test T D L m u c = true) :
    TripleCheck.testShifts T D L m u c = true := by
  simp only [test,Bool.or_eq_true,Bool.and_eq_true] at h
  rcases h with ⟨h,hs⟩|h
  case inr => exact PackedTriple.shifts_sound hu hc h
  let p := D+L
  let M := 2^p
  have hm : m < p := by simp only [clear, Bool.and_eq_true,decide_eq_true_eq] at h; exact h.1.1.1
  simp only [TripleCheck.testShifts,List.all_eq_true,List.mem_range,
    Bool.and_eq_true,decide_eq_true_eq]
  have e (l : ℕ) : u+(c+M-u)*2^l+(u+M-c)*2^l ≡ u [MOD M] := by
    rw [add_assoc]
    simpa only [add_zero] using (diff (l:=l) hu hc).add_left u
  constructor
  · intro i hi
    by_contra! hz
    apply reject hu hc hdv (Nat.succ_pos i) hi (by omega : 1 ≤ p-m) h hz
    refine ((Nat.mod_modEq _ M).add_right _).trans ?_
    have he := (zero_term hdv (show p ≤ m+(p-m) by omega)).add_left (u+M-c)
    rw [add_zero] at he
    exact ((he.mul_right _).add_left _).trans (e _)
  · intro r hr i hi
    let q := r+2
    by_cases hq : q < L
    · simp only [small,List.all_eq_true,List.mem_range,decide_eq_true_eq,Nat.shiftLeft_eq] at hs
      rw [min_eq_left hq.le]
      exact hs r (by unfold q at hq; omega) i hi
    rw [min_eq_right (not_lt.mp hq)]
    let l := i+1
    let d := q-l
    have he : q = l+d := by unfold d l q; omega
    by_contra! hz
    apply reject hu hc hdv (by unfold l; omega : 1 ≤ l)
      (by unfold l; omega : l ≤ D+L) (by unfold d q l; omega : 1 ≤ d) h hz
    refine ((Nat.mod_modEq _ M).add_right _).trans ?_
    have eq : u+(M-c)*2^q+(c+M-u)*2^l+(u+M-c+c*2^d)*2^l =
        u+(c+M-u)*2^l+(u+M-c)*2^l+M*2^q := by
      have ht := Nat.sub_add_cancel (show c ≤ M from hc.le)
      rw [he,pow_add]
      linear_combination 2^l*2^d*ht
    change u+(M-c)*2^q+(c+M-u)*2^l+(u+M-c+c*2^d)*2^l ≡ u [MOD M]
    rw [eq]
    exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right M (2^q))).add_left _).trans
      (by rw [add_zero]; exact e _)

#print axioms test_sound
end WindowTriple
