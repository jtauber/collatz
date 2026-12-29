import WindowCheck
import PackedSound

/-! Generalisation of the search for an incoming block. For fixed u,c
look simultaneously for all first descents l in all the binary streams
u-c+c*2^d, one for each possible second descent d. Padding the lanes
with zeros makes short prefixes obey the same rule as full windows. -/
namespace WindowTriple
open PackedTriple Suffix
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

private lemma stripes_add (s p q : ℕ) :
    stripes s (p+q) = stripes s p + 2^(s*p)*stripes s q := by
  induction p with
  | zero => simp [stripes]
  | succ p ih =>
    rw [Nat.succ_add, stripes, ih, stripes,Nat.mul_succ,pow_add]
    simp only [Nat.shiftLeft_eq]
    ring

lemma copies_eq (s x n : ℕ) : copies s x n = stripes s n * x := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    cases n with
    | zero => simp [copies,stripes]
    | succ n =>
      let k := (n+1)/2
      have h := ih k (by unfold k; omega)
      rw [copies]
      change (if (n+1)%2 = 0 then copies s x k + (copies s x k <<< (k*s)) else
        x + ((copies s x k + (copies s x k <<< (k*s))) <<< s)) = _
      rw [h,Nat.mul_comm k s]
      split
      · rw [show n+1=k+k by unfold k; omega,stripes_add,Nat.shiftLeft_eq]
        ring
      · rw [show n+1=k+k+1 by unfold k; omega,stripes,stripes_add]
        simp only [Nat.shiftLeft_eq]
        ring

private lemma maskBit {s n p j e : ℕ} (hj : j < n) (hp : p ≤ s) (he : e < s) :
    (copies s (2^p-1) n).testBit (s*j+e) = decide (e < p) := by
  have b (i : ℕ) (_ : i < n) : 2^p-1+0*2^i < (2:ℕ)^s := by
    have := Nat.pow_le_pow_right (by decide : 0<2) hp
    have := Nat.two_pow_pos p
    simp only [zero_mul,add_zero]
    omega
  have h := PackedTriple.extract hj he b
  simpa only [lanes,copies_eq,zero_mul,mul_zero,add_zero,Nat.testBit_two_pow_sub_one] using h

/-- At every window offset i, a bit may come from the preceding
lane. In that case the zero padding supplies exactly the missing bit. -/
private lemma readBit {p n w x c j l i : ℕ}
    (hj : j < n) (hl : 1 ≤ l) (hl' : l ≤ p) (hw : w ≤ p) (hi : i < w)
    (bound : ∀ a < n, x+2*c*2^a < (2:ℕ)^(2*p+2)) :
    let s := 2*p+2
    let mask := copies s (2^p-1) n
    let z := (copies s x n + copies (s+1) (2*c) n) &&& mask
    (z <<< (w-i)).testBit (s*j+(p-l)) =
      ((((x+2*c*2^j) <<< l) % 2^p) >>> (p-w)).testBit i := by
  intro s mask z
  have hs : s = 2*p+2 := rfl
  have hdi : p-w+i < p := by omega
  rw [Nat.testBit_shiftRight,Nat.testBit_mod_two_pow,decide_eq_true hdi,Bool.true_and,
    Nat.testBit_shiftLeft,Nat.testBit_shiftLeft]
  by_cases h : l ≤ p-w+i
  · have h' : w-i ≤ s*j+(p-l) := by omega
    rw [decide_eq_true h',decide_eq_true h,Bool.true_and,Bool.true_and,
      show s*j+(p-l)-(w-i)=s*j+(p-w+i-l) by omega]
    unfold z mask
    rw [Nat.testBit_and,maskBit hj (by omega) (by omega),
      decide_eq_true (by omega : p-w+i-l<p),Bool.and_true,copies_eq,copies_eq]
    exact PackedTriple.extract hj (by omega) bound
  · rw [decide_eq_false h,Bool.false_and]
    cases j with
    | zero =>
      simp only [mul_zero,zero_add,decide_eq_false (by omega : ¬ p-l ≥ w-i),Bool.false_and]
    | succ j =>
      have he : p ≤ s+(p-l)-(w-i) := by omega
      unfold z mask
      rw [Nat.mul_succ, show s*j+s+(p-l)-(w-i)=s*j+(s+(p-l)-(w-i)) by omega,
        Nat.testBit_and,maskBit (by omega) (by omega) (by omega),
        decide_eq_false (not_lt_of_ge he),Bool.and_false,Bool.and_false]

theorem survives {p n w x c j l v : ℕ} (hj : j < n) (hl : 1 ≤ l) (hl' : l ≤ p)
    (hw : w ≤ p) (bound : ∀ a < n, x+2*c*2^a < (2:ℕ)^(2*p+2))
    (hv : v = (((x+2*c*2^j) <<< l) % 2^p) >>> (p-w)) :
    keep p n w x c v ≠ 0 := by
  let s := 2*p+2
  let mask := copies s (2^p-1) n
  let z := (copies s x n + copies (s+1) (2*c) n) &&& mask
  let r := s*j+(p-l)
  have hs : s = 2*p+2 := rfl
  have hr : r < s*n := by
    have := Nat.mul_le_mul_left s hj
    rw [Nat.mul_succ] at this
    unfold r
    omega
  have check : ∀ i ≤ w, (live (s*n) w z v i).testBit r = true := by
    intro i
    induction i with
    | zero => simp [live,hr]
    | succ i ih =>
      intro hi
      let a := (z <<< (w-i)) &&& (2^(s*n)-1)
      have hb : a.testBit r = v.testBit i := by
        rw [hv]
        unfold a
        rw [Nat.testBit_and,Nat.testBit_two_pow_sub_one,decide_eq_true hr,Bool.and_true]
        exact readBit hj hl hl' hw hi bound
      have ha : a < 2^(s*n) := by
        unfold a
        rw [Nat.and_two_pow_sub_one_eq_mod]
        exact Nat.mod_lt _ (Nat.two_pow_pos _)
      rw [live,Nat.testBit_and,ih (by omega),Bool.true_and]
      change (if v.testBit i then a else 2^(s*n)-1-a).testBit r = true
      split
      · exact hb.trans (by assumption)
      · rename_i hf
        rw [show 2^(s*n)-1-a = 2^(s*n)-(a+1) by omega,Nat.testBit_two_pow_sub_succ ha,hb]
        simp [hr,hf]
  intro hz
  change mask &&& live (s*n) w z v w = 0 at hz
  have h := congrArg (fun a : ℕ => a.testBit r) hz
  have hm : mask.testBit r = true := by
    unfold mask r
    rw [maskBit hj (by omega) (by omega),decide_eq_true (by omega)]
  simp [hm,check w le_rfl] at h

end WindowTriple
