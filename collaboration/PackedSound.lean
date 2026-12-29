import PackedCheck

/-! No carry crosses the width w. Extracting a lane gives the original
residue test even when the tested bit is very far below the top of a lane. -/
namespace PackedTriple
set_option maxHeartbeats 4000000
set_option maxRecDepth 10000

lemma next (w p x v : ℕ) :
    lanes w (p+1) x v = (x+v) + 2^w * lanes w p x (v*2) := by
  simp only [lanes,stripes,Nat.shiftLeft_eq,pow_succ]
  ring

lemma extract {w p x v i e : ℕ} (hi : i < p) (he : e < w)
    (bound : ∀ j < p, x+v*2^j < 2^w) :
    (lanes w p x v).testBit (w*i+e) = (x+v*2^i).testBit e := by
  induction i generalizing p v with
  | zero =>
    cases p with
    | zero => omega
    | succ p =>
      have lt : x+v < 2^w := by simpa using bound 0 (by omega)
      have eq : lanes w (p+1) x v % 2^w = x+v := by
        rw [next,Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt lt]
      have h := congrArg (fun z : ℕ => z.testBit e) eq
      simpa only [Nat.testBit_mod_two_pow,decide_eq_true he,Bool.true_and,
        pow_zero,mul_one,mul_zero,zero_add] using h
  | succ i ih =>
    cases p with
    | zero => omega
    | succ p =>
      have lt : x+v < 2^w := by simpa using bound 0 (by omega)
      have eq : lanes w (p+1) x v >>> w = lanes w p x (v*2) := by
        rw [next,Nat.shiftRight_eq_div_pow,Nat.add_mul_div_left _ _ (Nat.two_pow_pos w),
          Nat.div_eq_of_lt lt,zero_add]
      have hg (j : ℕ) (hj : j < p) : x+v*2*2^j < 2^w := by
        rw [mul_assoc, ← pow_succ']
        exact bound (j+1) (by omega)
      rw [show w*(i+1)+e = w+(w*i+e) by ring, ← Nat.testBit_shiftRight,eq,
        ih (by omega) hg, mul_assoc,← pow_succ']

lemma marked {w n e i : ℕ} (hi : i < n) (he : e < w) :
    (stripes w n <<< e).testBit (w*i+e) = true := by
  have b (j : ℕ) (_ : j < n) : 2^e+0*2^j < (2:ℕ)^w := by
    simpa using Nat.pow_lt_pow_right (by decide : 1 < 2) he
  have h := extract hi he b
  simpa only [lanes, Nat.shiftLeft_eq, mul_zero, zero_mul, add_zero,
    Nat.testBit_two_pow, decide_true] using h

/-- Adding the complement cannot change bit e if the residue is too small. -/
lemma no_flip {a T e : ℕ} (ht : T < 2^e) (ha : a%2^e ≤ T) :
    (a+(2^e-1-T)).testBit e = a.testBit e := by
  have he := Nat.div_add_mod a (2^e)
  have hh : (a+(2^e-1-T))/2^e = a/2^e := by
    apply Nat.div_eq_of_lt_le
    · rw [Nat.mul_comm (a/2^e)]; omega
    · rw [Nat.succ_mul,Nat.mul_comm (a/2^e)]; omega
  rw [Nat.testBit_eq_decide_div_mod_eq,Nat.testBit_eq_decide_div_mod_eq,hh]

theorem sweep_sound {p x v T e n i : ℕ} (he : e ≤ p) (ht : T < 2^e)
    (hx : x ≤ 2^p+(2^p)^2) (hv : v ≤ 4*2^p) (hn : n ≤ p)
    (hs : sweep p x v T e n = true) (hi : i < n) :
    T < (x+v*2^i)%2^e := by
  let w := 2*p+3
  have hw : e < w := by unfold w; omega
  have hp : 2^e ≤ (2:ℕ)^p := Nat.pow_le_pow_right (by decide) he
  have lt (j : ℕ) (hj : j < p) : x+(2^e-1-T)+v*2^j < 2^w := by
    have hu := Nat.mul_le_mul hv (Nat.pow_le_pow_right (by decide : 0<2) hj.le)
    have h1 := Nat.two_pow_pos p
    have h2 := Nat.mul_le_mul_left (2^p) (show 1 ≤ 2^p by omega)
    rw [show 2^w=8*(2^p)^2 by unfold w; rw [pow_add,mul_comm 2 p,pow_mul]; ring]
    have h3 : 2^e-1-T < 2^p := by omega
    nlinarith only [h1,h2,h3,hx,hu]
  have lt' (j : ℕ) (hj : j < p) : x+v*2^j < 2^w := by have := lt j hj; omega
  let a := lanes w p x v
  have hstep : a+stripes w p*(2^e-1-T) = lanes w p (x+(2^e-1-T)) v := by
    unfold a lanes
    ring
  change ((a ^^^ (a+stripes w p*(2^e-1-T))) &&& (stripes w n <<< e) ==
    stripes w n <<< e) = true at hs
  rw [beq_iff_eq,hstep] at hs
  have bit := congrArg (fun z : ℕ => z.testBit (w*i+e)) hs
  dsimp only [a] at bit
  rw [Nat.testBit_and,marked hi hw,Nat.testBit_xor,
    extract (hi.trans_le hn) hw lt',extract (hi.trans_le hn) hw lt] at bit
  by_contra! h
  rw [add_right_comm x (2^e-1-T), no_flip ht h] at bit
  simp at bit

theorem shifts_sound {T D L m u c : ℕ} (hu : u < 2^(D+L)) (hc : c < 2^(D+L))
    (h : shifts T D L m u c = true) : TripleCheck.testShifts T D L m u c = true := by
  let p := D+L
  let M := 2^p
  let v := 2*(c+M-u)
  simp only [shifts,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at h
  simp only [TripleCheck.testShifts,Bool.and_eq_true,decide_eq_true_eq,
    List.all_eq_true,List.mem_range]
  have hv : v ≤ 4*2^p := by unfold v M p; omega
  have ht := h.1.1
  constructor
  · intro i hi
    have hh := sweep_sound (by omega) (ht.trans_le (Nat.pow_le_pow_right (by decide : 0<2)
      (show D ≤ D+L by omega))) (hu.le.trans (Nat.le_add_right _ _)) hv le_rfl h.1.2 hi
    rw [pow_succ',← mul_assoc, mul_comm _ 2]
    exact hh
  · intro j hj i hi
    have hx : u+(M-c)*2^(j+2) ≤ 2^p+(2^p)^2 := by
      rw [sq]
      exact Nat.add_le_add hu.le (Nat.mul_le_mul (Nat.sub_le _ _)
        (Nat.pow_le_pow_right (by decide) (by unfold p; omega)))
    have hh := sweep_sound (e:=D+min (j+2) L) (by unfold p; omega)
      (ht.trans_le (Nat.pow_le_pow_right (by decide : 0<2) (by omega))) hx hv
      (by unfold p; omega) (h.2 j hj) hi
    rw [pow_succ' _ i,← mul_assoc, mul_comm _ 2]
    exact hh

#print axioms shifts_sound
end PackedTriple
