import Descent

/-!
The proposed two-run search. One dictionary works for every m. A stream
word is obtained by advancing one binary place per step. All exponents
are nonnegative. Only the precision inequality is evaluated at full size.
-/
namespace LandingFilter
open Cycles Terras
set_option maxHeartbeats 4000000

def invTwo (D : ℕ) := (3^D+1)/2

theorem invTwo_pow (D Q : ℕ) : 2^Q * invTwo D ^ Q ≡ 1 [MOD 3^D] := by
  have ho : 3^D%2=1 := by rw [Nat.pow_mod]; simp
  have he : 2 * invTwo D = 1+3^D := by unfold invTwo; omega
  have h : 2 * invTwo D ≡ 1 [MOD 3^D] := by
    rw [he]; exact Nat.add_mod_right _ _
  simpa only [mul_pow,one_pow] using h.pow Q

/-- The first log₂ W fractional bits of a/M, for W a power of two. -/
def word (W M a : ℕ) := W*(a%M)/M

theorem word_eq (W M a : ℕ) : word W M a = (W*a/M)%W := by
  rw [word,← Nat.mul_mod_mul_left, Nat.mod_mul_left_div_self]

/-- A positive translation by less than one word unit can advance the
word by at most one, including wraparound at the end of the circle. -/
theorem near {W M x y b : ℕ} (hm : 0 < M) (h : x ≡ y+b [MOD M]) (hb : W*b < M) :
    ∃ c : ℕ, c ≤ 1 ∧ word W M x = (word W M y + c) % W := by
  have e : word W M x = word W M (y+b) := by
    unfold word
    rw [show x % M = (y+b) % M from h]
  rw [e, word_eq, word_eq, mul_add]
  have lo : W*y/M ≤ (W*y+W*b)/M := Nat.div_le_div_right (by omega)
  have hi : (W*y+W*b)/M < W*y/M+2 := by
    apply (Nat.div_lt_iff_lt_mul hm).mpr
    have := (Nat.div_lt_iff_lt_mul hm).mp (Nat.lt_succ_self (W*y/M))
    rw [Nat.succ_mul] at this
    rw [add_mul]
    omega
  refine ⟨(W*y+W*b)/M-W*y/M, by omega, ?_⟩
  rw [Nat.mod_add_mod,Nat.add_sub_of_le lo]

def stream (D m L i : ℕ) := (3^m-2^m)*invTwo (D+m)^L*2^i
def key (D Q : ℕ) := invTwo D ^ Q

theorem split_mod {D k m l d r t L Q : ℕ} (hk : D ≤ k) (hQ : Q ≤ l+d)
    (hL : Q ≤ L)
    (eq : 3^(k+m)*r + 3^m*2^l = 3^m + 2^(l+m) + 2^(l+m+d)*t) :
    stream D m L (L+l-Q) ≡ 3^m*key D Q + 2^(l+d-Q+m)*t [MOD 3^(D+m)] := by
  have he : (3^m-2^m)*2^l ≡ 3^m+2^(l+m+d)*t [MOD 3^(D+m)] := by
    have h : 3^(k+m)*r ≡ 0 [MOD 3^(D+m)] :=
      Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left
        (pow_dvd_pow 3 (Nat.add_le_add_right hk m)) _)
    have h' := (h.add_right (3^m*2^l)).symm
    rw [zero_add,eq,show 3^m + 2^(l+m) + 2^(l+m+d)*t =
      3^m + 2^(l+m+d)*t + 2^m*2^l by rw [pow_add]; ring] at h'
    have hm := Nat.pow_le_pow_left (by decide : 2 ≤ 3) m
    apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (2^m*2^l))
    rw [← add_mul, Nat.sub_add_cancel hm]
    exact h'
  apply Nat.ModEq.cancel_left_of_coprime ((by decide : Nat.Coprime 3 2).pow (D+m) Q)
  have hx : 2^Q * stream D m L (L+l-Q) ≡ (3^m-2^m)*2^l [MOD 3^(D+m)] := by
    have h := (invTwo_pow (D+m) L).mul_right ((3^m-2^m)*2^l)
    rw [one_mul] at h
    convert h using 1
    unfold stream
    rw [show 2^Q*((3^m-2^m)*invTwo (D+m)^L*2^(L+l-Q)) =
      (2^Q*2^(L+l-Q))*((3^m-2^m)*invTwo (D+m)^L) by ring,
      ← pow_add,show Q+(L+l-Q) = L+l by omega,pow_add]
    ring
  refine hx.trans (he.trans ?_)
  have hy : 3^m*(2^Q*key D Q) ≡ 3^m [MOD 3^(D+m)] := by
    rw [show 3^(D+m) = 3^m*3^D by rw [add_comm,pow_add]]
    unfold Nat.ModEq
    have eq1 : 2^Q*key D Q % 3^D = 1 % 3^D := invTwo_pow D Q
    rw [Nat.mul_mod_mul_left,eq1,← Nat.mul_mod_mul_left,mul_one]
  rw [mul_add,mul_left_comm (2^Q) (3^m),← mul_assoc (2^Q) (2^(l+d-Q+m)),
    ← pow_add,show Q+(l+d-Q+m)=l+m+d by omega]
  exact hy.symm.add_right _

theorem hit {D k m l d r t L Q R w : ℕ} (hk : D ≤ k) (hQ : Q ≤ l+d)
    (hL : Q ≤ L) (hr : l+d-Q ≤ R) (ht : t < 2^45) (hw : 2^(R+45+w) < 3^D)
    (eq : 3^(k+m)*r + 3^m*2^l = 3^m + 2^(l+m) + 2^(l+m+d)*t) :
    ∃ c : ℕ, c ≤ 1 ∧ word (2^w) (3^(D+m)) (stream D m L (L+l-Q)) =
      (word (2^w) (3^D) (key D Q) + c) % (2^w) := by
  have hb : 2^w * (2^(l+d-Q+m)*t) < 3^(D+m) := by
    calc
      _ ≤ 2^w * (2^(R+m)*2^45) := Nat.mul_le_mul_left _ (Nat.mul_le_mul
        (Nat.pow_le_pow_right (by decide : 0<2) (Nat.add_le_add_right hr m)) ht.le)
      _ = 2^(R+45+w)*2^m := by
        rw [← pow_add,← pow_add,← pow_add,show w+(R+m+45)=R+45+w+m by omega]
      _ ≤ 2^(R+45+w)*3^m := Nat.mul_le_mul_left _
        (Nat.pow_le_pow_left (by decide : 2 ≤ 3) m)
      _ < _ := by rw [pow_add 3]; exact Nat.mul_lt_mul_of_pos_right hw (by positivity)
  have he : word (2^w) (3^(D+m)) (3^m*key D Q) = word (2^w) (3^D) (key D Q) := by
    rw [word_eq, word_eq, show 3^(D+m) = 3^m*3^D by rw [add_comm,pow_add],
      mul_left_comm (2^w),Nat.mul_div_mul_left _ _ (by positivity)]
  rw [← he]
  exact near (by positivity) (split_mod hk hQ hL eq) hb

def wordHit (m i b : ℕ) : Prop :=
  ∃ c : ℕ, c ≤ 1 ∧
    word (2^96) (3^(661800+m)) (stream 661800 m (3674*1048576) i) =
    (word (2^96) (3^661800) (key 661800 (b*1048576)) + c) % (2^96)

theorem precision : 2^(1048576+45+96) < 3^661800 := by decide +kernel

end LandingFilter
