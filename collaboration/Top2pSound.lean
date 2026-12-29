import Top2pCheck
import WindowSound
import GroupSound

/-!
# Soundness of `Top2p`

Proves that a passing `Top2p.groupTop` table (or `m`-sliced `Top2p.groupTopSlice`
shards, plus `FullModulus.checkPair`) certifies the 3-run bound
`klen y j + klen y (j+1) + klen y (j+2) ≤ K` using only the standard axioms.
See `CapBridge.lean` for the adapter into `RunBridge.Cap 3 B K` and `RunBridge.Cap 4 B K`.
Includes a self-contained `B = 49` verification + planted counterexample at `K = 59` (`M3(49) = 60`).
-/
namespace Top2p
open Cycles Terras WindowTriple PackedTriple Suffix
set_option maxHeartbeats 40000000
set_option maxRecDepth 20000

private lemma two_pow_mod_three (p : ℕ) :
    2 ^ p % 3 = if p % 2 == 0 then 1 else 2 := by
  induction p with
  | zero => decide
  | succ p ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    cases h : (p % 2 == 0)
    · have hp : p % 2 = 1 := by simp at h; omega
      have h' : ((p + 1) % 2 == 0) = true := by simp; omega
      simp [h']
    · have hp : p % 2 = 0 := by simpa using h
      have h' : ((p + 1) % 2 == 0) = false := by simp; omega
      simp [h']

theorem stepC_sound {p a m c : ℕ} (hm : m < p) (hc : c < 2 ^ p)
    (hdv : 2 ^ m ∣ c) (hmod : 3 ^ (a + m) * c ≡ 2 ^ m [MOD 2 ^ p]) :
    let c' := stepC p (2 ^ p - 1) (p % 2 == 0) c
    c' < 2 ^ p ∧ 2 ^ (m + 1) ∣ c' ∧ 3 ^ (a + (m + 1)) * c' ≡ 2 ^ (m + 1) [MOD 2 ^ p] := by
  dsimp only [stepC]
  set r := c % 3
  set k := if r == 0 then 0 else if (p % 2 == 0) then 3 - r else r
  set q := (c + (k <<< p)) / 3
  set c' := (q <<< 1) &&& (2 ^ p - 1)
  have hM : 0 < 2 ^ p := Nat.two_pow_pos p
  have hdiv3 : 3 ∣ c + k * 2 ^ p := by
    have h2 := two_pow_mod_three p
    have hr3 : r = 0 ∨ r = 1 ∨ r = 2 := by omega
    rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.mul_mod, h2]
    cases hp : (p % 2 == 0) <;>
      (rcases hr3 with h0 | h1 | h2'
       · simp [k, hp, show c % 3 = r from rfl, h0]
       · simp [k, hp, show c % 3 = r from rfl, h1]
       · simp [k, hp, show c % 3 = r from rfl, h2'])
  have hq_eq : 3 * q = c + k * 2 ^ p := by
    unfold q
    rw [Nat.shiftLeft_eq]
    exact Nat.mul_div_cancel' hdiv3
  have hc'_eq : c' = (2 * q) % 2 ^ p := by
    unfold c'
    rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq, pow_one, mul_comm]
  refine ⟨?_, ?_, ?_⟩
  · rw [hc'_eq]
    exact Nat.mod_lt _ hM
  · rw [hc'_eq]
    have h2m_dvd_sum : 2 ^ m ∣ c + k * 2 ^ p :=
      dvd_add hdv (dvd_mul_of_dvd_right (pow_dvd_pow 2 hm.le) k)
    have h2m_dvd_q : 2 ^ m ∣ q := by
      have hcop : Nat.Coprime (2 ^ m) 3 := (by decide : Nat.Coprime 2 3).pow_left m
      exact hcop.dvd_of_dvd_mul_left (hq_eq ▸ h2m_dvd_sum)
    have h2m1_dvd_2q : 2 ^ (m + 1) ∣ 2 * q := by
      rw [pow_succ']
      exact Nat.mul_dvd_mul_left 2 h2m_dvd_q
    exact (Nat.dvd_mod_iff (pow_dvd_pow 2 hm)).mpr h2m1_dvd_2q
  · rw [hc'_eq]
    have hq_mod : 3 * q ≡ c [MOD 2 ^ p] := by
      rw [hq_eq]
      simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left (2 ^ p) k)).add_left c
    have hstep : 3 * ((2 * q) % 2 ^ p) ≡ 2 * c [MOD 2 ^ p] := by
      calc
        3 * ((2 * q) % 2 ^ p) ≡ 3 * (2 * q) [MOD 2 ^ p] := (Nat.mod_modEq _ _).mul_left 3
        _ = 2 * (3 * q) := by ring
        _ ≡ 2 * c [MOD 2 ^ p] := hq_mod.mul_left 2
    calc
      3 ^ (a + (m + 1)) * ((2 * q) % 2 ^ p)
          = 3 ^ (a + m) * (3 * ((2 * q) % 2 ^ p)) := by
              rw [show a + (m + 1) = (a + m) + 1 by omega, pow_succ]; ring
      _ ≡ 3 ^ (a + m) * (2 * c) [MOD 2 ^ p] := hstep.mul_left _
      _ = 2 * (3 ^ (a + m) * c) := by ring
      _ ≡ 2 * 2 ^ m [MOD 2 ^ p] := hmod.mul_left 2
      _ = 2 ^ (m + 1) := by rw [pow_succ']

private lemma xor_and_add (a b : ℕ) : (a ^^^ (a &&& b)) + (a &&& b) = a := by
  induction a using Nat.strongRecOn generalizing b with
  | ind a ih =>
    by_cases ha : a = 0
    · subst ha; simp
    · have hdiv_and : (a &&& b) / 2 = (a / 2) &&& (b / 2) := by
        apply Nat.eq_of_testBit_eq; intro i
        simp only [Nat.testBit_div_two, Nat.testBit_and]
      have hdiv_xor : (a ^^^ (a &&& b)) / 2 = (a / 2) ^^^ ((a / 2) &&& (b / 2)) := by
        apply Nat.eq_of_testBit_eq; intro i
        simp only [Nat.testBit_div_two, Nat.testBit_xor, Nat.testBit_and]
      have hmod_and : (a &&& b) % 2 = (a % 2) &&& (b % 2) := by
        have h := congrArg (fun t => t.testBit 0) (rfl : (a &&& b) = (a &&& b))
        simp only [Nat.testBit_and, Nat.testBit_zero] at h
        have h1 : a % 2 < 2 := Nat.mod_lt _ (by decide)
        have h2 : b % 2 < 2 := Nat.mod_lt _ (by decide)
        have h3 : (a &&& b) % 2 < 2 := Nat.mod_lt _ (by decide)
        have : ((a &&& b) % 2 == 1) = ((a % 2 == 1) && (b % 2 == 1)) := by
          simpa [Nat.testBit_zero] using Nat.testBit_and a b 0
        interval_cases (a % 2) <;> interval_cases (b % 2) <;> simp at this ⊢ <;> omega
      have hmod_xor : (a ^^^ (a &&& b)) % 2 = (a % 2) ^^^ ((a % 2) &&& (b % 2)) := by
        have : ((a ^^^ (a &&& b)) % 2 == 1) =
            ((a % 2 == 1) ^^ ((a % 2 == 1) && (b % 2 == 1))) := by
          simpa [Nat.testBit_zero, Nat.testBit_and] using Nat.testBit_xor a (a &&& b) 0
        have h1 : a % 2 < 2 := Nat.mod_lt _ (by decide)
        have h2 : b % 2 < 2 := Nat.mod_lt _ (by decide)
        have h3 : (a ^^^ (a &&& b)) % 2 < 2 := Nat.mod_lt _ (by decide)
        interval_cases (a % 2) <;> interval_cases (b % 2) <;> simp at this ⊢ <;> omega
      have hih := ih (a / 2) (by omega) (b / 2)
      have ha1 : a % 2 < 2 := Nat.mod_lt _ (by decide)
      have hb1 : b % 2 < 2 := Nat.mod_lt _ (by decide)
      have hmod_sum : (a % 2) ^^^ ((a % 2) &&& (b % 2)) + ((a % 2) &&& (b % 2)) = a % 2 := by
        interval_cases (a % 2) <;> interval_cases (b % 2) <;> decide
      have h1 := Nat.div_add_mod (a ^^^ (a &&& b)) 2
      have h2 := Nat.div_add_mod (a &&& b) 2
      have h3 := Nat.div_add_mod a 2
      rw [hdiv_xor, hmod_xor] at h1
      rw [hdiv_and, hmod_and] at h2
      omega

private lemma testBit_sub_and {a b k : ℕ} (ha : a.testBit k = true) (hb : b.testBit k = false) :
    (a - (a &&& b)).testBit k = true := by
  have hxor : a - (a &&& b) = a ^^^ (a &&& b) := by
    have := xor_and_add a b; omega
  rw [hxor, Nat.testBit_xor, Nat.testBit_and, ha, hb]
  rfl

theorem liveTop_survives {u v n acc pos : ℕ}
    (hacc : acc.testBit (pos + n) = true)
    (hbits : ∀ i < n, u.testBit (pos + i) = v.testBit i) :
    (liveTop u v n acc).testBit pos = true := by
  induction n generalizing acc with
  | zero =>
    cases acc with
    | zero => simp at hacc
    | succ acc' => simpa [liveTop] using hacc
  | succ n ih =>
    cases acc with
    | zero => simp at hacc
    | succ acc' =>
      set acc0 := acc' + 1
      change (liveTop u v n
        (if v.testBit n then (acc0 >>> 1) &&& u else (acc0 >>> 1) - ((acc0 >>> 1) &&& u))).testBit pos = true
      apply ih
      · have ha1 : (acc0 >>> 1).testBit (pos + n) = true := by
          rw [Nat.testBit_shiftRight, show 1 + (pos + n) = pos + (n + 1) by omega]
          exact hacc
        have hu : u.testBit (pos + n) = v.testBit n := hbits n (Nat.lt_succ_self n)
        split
        · rename_i hvt
          rw [Nat.testBit_and, ha1, hu, hvt]; rfl
        · rename_i hvf
          have hvf' : v.testBit n = false := by cases h : v.testBit n <;> simp_all
          exact testBit_sub_and ha1 (hu.trans hvf')
      · intro i hi
        exact hbits i (Nat.lt_succ_of_lt hi)

theorem liveTop_split (u v m k acc : ℕ) :
    liveTop u v (m + k) acc = liveTop u v k (liveTop u (v >>> k) m acc) := by
  induction m generalizing acc with
  | zero =>
    cases acc with
    | zero => cases k <;> simp [liveTop]
    | succ acc' => simp [liveTop]
  | succ m ih =>
    cases acc with
    | zero => cases k <;> simp [liveTop]
    | succ acc' =>
      set acc0 := acc' + 1
      rw [Nat.succ_add]
      change liveTop u v (m + k)
          (if v.testBit (m + k) then (acc0 >>> 1) &&& u else (acc0 >>> 1) - ((acc0 >>> 1) &&& u)) =
        liveTop u v k (liveTop u (v >>> k) m
          (if (v >>> k).testBit m then (acc0 >>> 1) &&& u else (acc0 >>> 1) - ((acc0 >>> 1) &&& u)))
      have htb : (v >>> k).testBit m = v.testBit (m + k) := by
        rw [Nat.testBit_shiftRight, Nat.add_comm]
      rw [htb]
      exact ih _

theorem checkBoth_eq_zero {z valid w aTop kDiff aShared needA1 : ℕ}
    (hk : kDiff ≤ w) (hs1 : aTop >>> kDiff = aShared)
    (hs2 : (aTop - 1) >>> kDiff = aShared)
    (h : checkBoth z valid w aTop kDiff aShared needA1 = true) :
    liveTop z aTop w valid = 0 ∧ (needA1 = 0 ∨ liveTop z (aTop - 1) w valid = 0) := by
  have hw : w = (w - kDiff) + kDiff := (Nat.sub_add_cancel hk).symm
  rw [hw, liveTop_split, liveTop_split, hs1, hs2]
  simp only [checkBoth] at h
  split at h
  · rename_i hz
    have hz' : liveTop z aShared (w - kDiff) valid = 0 := by simpa using hz
    rw [hz']
    have h0 : ∀ v, liveTop z v kDiff 0 = 0 := fun v => by cases kDiff <;> simp [liveTop]
    exact ⟨h0 _, Or.inr (h0 _)⟩
  · simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at h
    exact h

private lemma validL_bit {s p m n j l w : ℕ} (hj : j < n) (hl : 1 ≤ l) (hl' : l < p - m)
    (hm : m + 1 < p) (hs : s = 2 * p + 2) :
    ((copies s (((1 <<< (p - m - 1)) - 1) <<< (m + 1)) n) <<< w).testBit (s * j + (p - l) + w) = true := by
  rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : w ≤ s * j + (p - l) + w),
    Bool.true_and, Nat.add_sub_cancel]
  set unit := ((1 <<< (p - m - 1)) - 1) <<< (m + 1)
  have hunit_lt : unit < 2 ^ s := by
    unfold unit
    rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, one_mul]
    have h1 : (2 ^ (p - m - 1) - 1) * 2 ^ (m + 1) < 2 ^ p := by
      have : (2 ^ (p - m - 1) - 1) * 2 ^ (m + 1) < 2 ^ (p - m - 1) * 2 ^ (m + 1) :=
        Nat.mul_lt_mul_of_pos_right (Nat.sub_lt (Nat.two_pow_pos _) (by decide)) (Nat.two_pow_pos _)
      rw [← pow_add, show p - m - 1 + (m + 1) = p by omega] at this
      exact this
    exact h1.trans (Nat.pow_lt_pow_right (by decide) (by omega))
  have hb (a : ℕ) (_ : a < n) : unit + 0 * 2 ^ a < (2 : ℕ) ^ s := by simpa using hunit_lt
  have hex := PackedTriple.extract hj (by omega : p - l < s) hb
  simp only [lanes, zero_mul, mul_zero, add_zero] at hex
  rw [WindowTriple.copies_eq, hex]
  unfold unit
  rw [Nat.testBit_shiftLeft, decide_eq_true (by omega : m + 1 ≤ p - l), Bool.true_and,
    Nat.shiftLeft_eq, one_mul, Nat.testBit_two_pow_sub_one, decide_eq_true (by omega)]

private lemma readBit_shifted {p n w x c j l i : ℕ}
    (hj : j < n) (hl : 1 ≤ l) (hl' : l ≤ p) (hw : w ≤ p) (hi : i < w)
    (bound : ∀ a < n, x + 2 * c * 2 ^ a < (2 : ℕ) ^ (2 * p + 2)) :
    let s := 2 * p + 2
    let mask := copies s (2 ^ p - 1) n
    let z := ((copies s x n + copies (s + 1) (c <<< 1) n) &&& mask) <<< w
    z.testBit (s * j + (p - l) + i) =
      ((((x + 2 * c * 2 ^ j) <<< l) % 2 ^ p) >>> (p - w)).testBit i := by
  intro s mask z
  have hs : s = 2 * p + 2 := rfl
  have hc1 : c <<< 1 = 2 * c := by rw [Nat.shiftLeft_eq, pow_one, mul_comm]
  have hdi : p - w + i < p := by omega
  have hmaskBit : ∀ {a e : ℕ}, a < n → e < s → mask.testBit (s * a + e) = decide (e < p) := by
    intro a e ha he
    have hb (q : ℕ) (_ : q < n) : 2 ^ p - 1 + 0 * 2 ^ q < (2 : ℕ) ^ s := by
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (show p ≤ s by omega)
      have := Nat.two_pow_pos p
      simp only [zero_mul, add_zero]; omega
    have hex := PackedTriple.extract ha he hb
    simpa only [mask, lanes, copies_eq, zero_mul, mul_zero, add_zero, Nat.testBit_two_pow_sub_one] using hex
  rw [Nat.testBit_shiftRight, Nat.testBit_mod_two_pow, decide_eq_true hdi, Bool.true_and]
  rw [show z.testBit (s * j + (p - l) + i) =
      (decide (w ≤ s * j + (p - l) + i) &&
        ((copies s x n + copies (s + 1) (c <<< 1) n) &&& mask).testBit (s * j + (p - l) + i - w)) from
      Nat.testBit_shiftLeft _ _ _]
  rw [Nat.testBit_shiftLeft]
  by_cases h : l ≤ p - w + i
  · have hge : w ≤ s * j + (p - l) + i := by omega
    rw [decide_eq_true hge, decide_eq_true h, Bool.true_and, Bool.true_and]
    have hidx : s * j + (p - l) + i - w = s * j + (p - w + i - l) := by omega
    rw [hidx, Nat.testBit_and, hmaskBit hj (by omega),
      decide_eq_true (by omega : p - w + i - l < p), Bool.and_true, hc1, copies_eq, copies_eq]
    exact PackedTriple.extract hj (by omega) bound
  · rw [decide_eq_false h, Bool.false_and]
    cases j with
    | zero =>
      simp only [mul_zero, zero_add]
      rw [decide_eq_false (by omega : ¬ w ≤ p - l + i), Bool.false_and]
    | succ j =>
      have hge : w ≤ s * (j + 1) + (p - l) + i := by rw [Nat.mul_succ]; omega
      have he : p ≤ s + (p - l) + i - w := by omega
      have hidx : s * (j + 1) + (p - l) + i - w = s * j + (s + (p - l) + i - w) := by
        rw [Nat.mul_succ]; omega
      rw [decide_eq_true hge, Bool.true_and, hidx, Nat.testBit_and,
        hmaskBit (by omega) (by omega), decide_eq_false (not_lt_of_ge he), Bool.and_false]

private lemma missTop {p m T w aTop kDiff aShared needA1 u c j l z : ℕ}
    (hu : u < 2 ^ p) (hc : c < 2 ^ p)
    (hw0 : 0 < w) (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u % 2 ^ (p - w))
    (hj : j < p - m) (hl : 1 ≤ l) (hl' : l < p - m)
    (hcl : clearTop p (2 ^ p) (2 ^ p - 1) m w aTop kDiff aShared needA1 u c = true)
    (hz : z ≤ T)
    (eq : z + (u + 2 ^ p - c + 2 * c * 2 ^ j) * 2 ^ l ≡ u [MOD 2 ^ p]) : False := by
  simp only [clearTop, Bool.and_eq_true, decide_eq_true_eq] at hcl
  obtain ⟨hm1, hboth⟩ := hcl
  obtain ⟨h0, h1⟩ := checkBoth_eq_zero hk hs1 hs2 hboth
  let x := u + 2 ^ p - c
  let R := 2 ^ (p - w)
  let v := ((x + 2 * c * 2 ^ j) <<< l) % 2 ^ p
  have bound (a : ℕ) (ha : a < p - m) : x + 2 * c * 2 ^ a < (2 : ℕ) ^ (2 * p + 2) := by
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left 2 hc.le)
      (Nat.pow_le_pow_right (by decide : 0 < 2) (show a ≤ p by omega))
    have hx : x < 2 * 2 ^ p := by unfold x; omega
    have hr := Nat.two_pow_pos p
    rw [pow_add, mul_comm 2 p, pow_mul]
    nlinarith only [hh, hx, hr]
  have hv : v < 2 ^ p := Nat.mod_lt _ (Nat.two_pow_pos p)
  have he : (z + v) % 2 ^ p = u := by
    unfold v x
    rw [Nat.add_mod_mod, Nat.shiftLeft_eq]
    exact (show (z + _) % 2 ^ p = u % 2 ^ p from eq).trans (Nat.mod_eq_of_lt hu)
  have hr : 0 < R := Nat.two_pow_pos _
  have hr' : R ≤ 2 ^ p := Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _)
  have haDiv : aTop = u / R := by rw [haEq, Nat.shiftRight_eq_div_pow]
  have hru : R ≤ u := by
    by_contra! hlt
    rw [Nat.div_eq_of_lt hlt] at haDiv
    omega
  have e : z + v = u := by
    rcases split_mod hu ((hz.trans_lt hT).trans_le hr') hv he with h | h
    · exact h
    · omega
  have killed (target : ℕ) (htarg : target = v / R)
      (hzero : liveTop (((copies (2 * p + 2) x (p - m) +
        copies (2 * p + 2 + 1) (c <<< 1) (p - m)) &&&
        copies (2 * p + 2) (2 ^ p - 1) (p - m)) <<< w) target w
        ((copies (2 * p + 2) (((1 <<< (p - m - 1)) - 1) <<< (m + 1)) (p - m)) <<< w) = 0) : False := by
    have hsurv := liveTop_survives (v := target) (pos := (2 * p + 2) * j + (p - l))
      (validL_bit hj hl hl' hm1 rfl) (fun i hi => by
        rw [readBit_shifted hj hl (by omega) hw hi bound, Nat.shiftRight_eq_div_pow]
        exact congrArg (fun a => a.testBit i) htarg.symm)
    rw [hzero, Nat.zero_testBit] at hsurv
    exact Bool.false_ne_true hsurv
  have lo : v / R ≤ u / R := Nat.div_le_div_right (by omega)
  have ne : u / R ≠ v / R := fun heq => killed aTop (haDiv.trans heq) h0
  rcases h1 with h1 | h1
  · have hmod : T ≤ u % R := hneed h1
    have := Nat.div_add_mod u R
    have hh : u / R ≤ v / R := (Nat.le_div_iff_mul_le hr).mpr (by rw [mul_comm]; omega)
    omega
  · have hi : u / R ≤ v / R + 1 := by
      rw [← Nat.add_div_right v hr]
      exact Nat.div_le_div_right (by omega)
    exact killed (aTop - 1) (by omega) h1

private lemma zero_term {p m c d : ℕ} (hc : 2 ^ m ∣ c) (hd : p ≤ m + d) :
    c * 2 ^ d ≡ 0 [MOD 2 ^ p] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  apply dvd_trans (pow_dvd_pow 2 hd)
  rw [pow_add]
  exact Nat.mul_dvd_mul_right hc _

private lemma clearTop_reject {p m T w aTop kDiff aShared needA1 u c l d z : ℕ}
    (hu : u < 2 ^ p) (hc : c < 2 ^ p) (hdv : 2 ^ m ∣ c)
    (hw0 : 0 < w) (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u % 2 ^ (p - w))
    (hpair : ∀ l < p, T < (u + (2 ^ p - u) * (1 <<< (l + 1))) &&& (2 ^ p - 1))
    (hl : 1 ≤ l) (hl' : l ≤ p) (hd : 1 ≤ d)
    (hcl : clearTop p (2 ^ p) (2 ^ p - 1) m w aTop kDiff aShared needA1 u c = true)
    (hz : z ≤ T)
    (eq : z + (u + 2 ^ p - c + c * 2 ^ d) * 2 ^ l ≡ u [MOD 2 ^ p]) : False := by
  have hm : m + 1 < p := by
    simp only [clearTop, Bool.and_eq_true, decide_eq_true_eq] at hcl; exact hcl.1
  by_cases hlm : l < p - m
  · let j := min d (p - m) - 1
    have hj : j + 1 = min d (p - m) := by unfold j; omega
    have e : 2 * c * 2 ^ j ≡ c * 2 ^ d [MOD 2 ^ p] := by
      rw [mul_comm 2 c, mul_assoc, ← pow_succ', hj]
      rcases le_total d (p - m) with hs | hs
      · rw [min_eq_left hs]
      · rw [min_eq_right hs]
        exact (zero_term hdv (by omega)).trans (zero_term hdv (by omega)).symm
    exact missTop hu hc hw0 hw haTop hk hT haEq hs1 hs2 hneed (by omega : j < p - m) hl hlm hcl hz
      ((((e.add_left (u + 2 ^ p - c)).mul_right (2 ^ l)).add_left z).trans eq)
  · have hcl0 : c * 2 ^ l ≡ 0 [MOD 2 ^ p] := zero_term hdv (by omega)
    have hcld0 : c * 2 ^ (l + d) ≡ 0 [MOD 2 ^ p] := zero_term hdv (by omega)
    have hred : z + u * 2 ^ l ≡ u [MOD 2 ^ p] := by
      have h1 : (u + 2 ^ p - c + c * 2 ^ d) * 2 ^ l + c * 2 ^ l =
          u * 2 ^ l + 2 ^ p * 2 ^ l + c * 2 ^ (l + d) := by
        have := Nat.sub_add_cancel (show c ≤ u + 2 ^ p by omega)
        rw [pow_add]
        linear_combination 2 ^ l * this
      have h2 : (u + 2 ^ p - c + c * 2 ^ d) * 2 ^ l ≡ u * 2 ^ l [MOD 2 ^ p] := by
        have hL : (u + 2 ^ p - c + c * 2 ^ d) * 2 ^ l + c * 2 ^ l ≡
            (u + 2 ^ p - c + c * 2 ^ d) * 2 ^ l [MOD 2 ^ p] := by
          simpa only [add_zero] using hcl0.add_left _
        have hR : u * 2 ^ l + 2 ^ p * 2 ^ l + c * 2 ^ (l + d) ≡ u * 2 ^ l [MOD 2 ^ p] := by
          have hz1 : 2 ^ p * 2 ^ l ≡ 0 [MOD 2 ^ p] :=
            Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)
          simpa only [add_zero] using (hz1.add_left (u * 2 ^ l)).add hcld0
        exact hL.symm.trans (h1 ▸ hR)
      exact ((h2.add_left z).symm).trans eq
    have hp_val := hpair (l - 1) (by omega)
    rw [Nat.sub_add_cancel hl, Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq, one_mul] at hp_val
    have hsum : (u + (2 ^ p - u) * 2 ^ l) + u * 2 ^ l = u + 2 ^ p * 2 ^ l := by
      have := Nat.sub_add_cancel hu.le
      linear_combination 2 ^ l * this
    have hz_mod : z ≡ u + (2 ^ p - u) * 2 ^ l [MOD 2 ^ p] := by
      have h1 : (u + (2 ^ p - u) * 2 ^ l) + u * 2 ^ l ≡ u [MOD 2 ^ p] := by
        rw [hsum]
        simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right (2 ^ p) (2 ^ l))).add_left u
      exact Nat.ModEq.add_right_cancel' (u * 2 ^ l) (hred.trans h1.symm)
    have hz_lt : z < 2 ^ p :=
      (hz.trans_lt hT).trans_le (Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _))
    have hzeq : z = (u + (2 ^ p - u) * 2 ^ l) % 2 ^ p := by
      change z % 2 ^ p = (u + (2 ^ p - u) * 2 ^ l) % 2 ^ p at hz_mod
      rwa [Nat.mod_eq_of_lt hz_lt] at hz_mod
    omega

/-- Exact triple growth lower bound: if `start y j < 2^B`, `klen y j ≤ b`,
and `H ≤ k + m + n`, then `2^(H - b + 1) ≤ 3^m * (3^b * 2^(B - b) + 1)`. -/
private lemma triple_growth_bound {y j B H b : ℕ} (hy : y % 2 = 1) (hs : start y j < 2 ^ B)
    (hb : klen y j ≤ b) (hB : b ≤ B) (hh : H ≤ klen y j + klen y (j + 1) + klen y (j + 2)) :
    2 ^ (H - b + 1) ≤ 3 ^ klen y (j + 1) * (3 ^ b * 2 ^ (B - b) + 1) := by
  obtain ⟨_, r, l, hl, hr, h1⟩ := TripleRuns.data hy j
  obtain ⟨_, s, d, hd, ht, h2⟩ := TripleRuns.data hy (j + 1)
  obtain ⟨_, v, _, _, hv, _⟩ := TripleRuns.data hy (j + 2)
  rw [show j + 1 + 1 = j + 2 by omega] at h2
  set k := klen y j
  set m := klen y (j + 1)
  set n := klen y (j + 2)
  set C := 3 ^ b * 2 ^ (B - b)
  have hr' : r ≤ 2 ^ (B - k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [← hr, ← pow_add, Nat.add_sub_of_le (hb.trans hB)]
    exact hs
  have hC : 2 ^ l * start y (j + 1) + 1 ≤ C := by
    rw [← h1]
    calc
      3 ^ k * r ≤ 3 ^ k * 2 ^ (B - k) := Nat.mul_le_mul_left _ hr'
      _ = 3 ^ k * (2 ^ (b - k) * 2 ^ (B - b)) := by
        rw [← pow_add, show b - k + (B - b) = B - k by omega]
      _ ≤ 3 ^ k * (3 ^ (b - k) * 2 ^ (B - b)) := by gcongr; norm_num
      _ = C := by unfold C; rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hb]
  have h2t : 2 * (start y (j + 1) + 1) ≤ C + 1 := by
    have h2l : 2 * start y (j + 1) ≤ 2 ^ l * start y (j + 1) :=
      Nat.mul_le_mul_right _ (by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hl)
    omega
  have hv1 : 1 ≤ start y (j + 2) := by have := start_odd hy (j + 2); omega
  have h2d : 2 ^ d * (start y (j + 2) + 1) ≤ 2 * (3 ^ m * s) := by
    have hle : 2 ^ d ≤ 2 ^ d * start y (j + 2) := Nat.le_mul_of_pos_right _ hv1
    rw [mul_add, mul_one]; omega
  have h2n : 2 ^ n ≤ start y (j + 2) + 1 := by
    have hv0 : 1 ≤ v := by
      by_contra! h0
      rw [show v = 0 by omega, mul_zero] at hv; omega
    exact hv ▸ Nat.le_mul_of_pos_right _ hv0
  calc
    2 ^ (H - b + 1) ≤ 2 ^ (m + d + n) := Nat.pow_le_pow_right (by decide) (by omega)
    _ = 2 ^ m * (2 ^ d * 2 ^ n) := by rw [pow_add, pow_add]; ring
    _ ≤ 2 ^ m * (2 ^ d * (start y (j + 2) + 1)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h2n)
    _ ≤ 2 ^ m * (2 * (3 ^ m * s)) := Nat.mul_le_mul_left _ h2d
    _ = 3 ^ m * (2 * (2 ^ m * s)) := by ring
    _ = 3 ^ m * (2 * (start y (j + 1) + 1)) := by rw [← ht]
    _ ≤ 3 ^ m * (C + 1) := Nat.mul_le_mul_left _ h2t

private lemma testTop_sound {D L T w aTop kDiff aShared needA1 m u c : ℕ}
    (hu : u < 2 ^ (D + L)) (hc : c < 2 ^ (D + L)) (hdv : 2 ^ m ∣ c)
    (hw0 : 0 < w) (hw : w ≤ D + L) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (D + L - w)) (haEq : aTop = u >>> (D + L - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u % 2 ^ (D + L - w))
    (hpair : ∀ l < D + L, T < (u + (2 ^ (D + L) - u) * (1 <<< (l + 1))) &&& (2 ^ (D + L) - 1))
    (h : ((clearTop (D + L) (2 ^ (D + L)) (2 ^ (D + L) - 1) m w aTop kDiff aShared needA1 u c &&
          small T D L u c) || shifts T D L m u c) = true) :
    TripleCheck.testShifts T D L m u c = true := by
  simp only [Bool.or_eq_true, Bool.and_eq_true] at h
  rcases h with ⟨hcl, hsm⟩ | hsh
  case inr => exact PackedTriple.shifts_sound hu hc hsh
  let p := D + L
  let M := 2 ^ p
  have huM : u < M := hu
  have hcM : c < M := hc
  have hm : m + 1 < p := by
    simp only [clearTop, Bool.and_eq_true, decide_eq_true_eq] at hcl; exact hcl.1
  simp only [TripleCheck.testShifts, List.all_eq_true, List.mem_range,
    Bool.and_eq_true, decide_eq_true_eq]
  have e (l : ℕ) : u + (c + M - u) * 2 ^ l + (u + M - c) * 2 ^ l ≡ u [MOD M] := by
    have hd : (c + M - u) * 2 ^ l + (u + M - c) * 2 ^ l ≡ 0 [MOD M] := by
      rw [← add_mul, show c + M - u + (u + M - c) = M * 2 by omega]
      exact Nat.modEq_zero_iff_dvd.mpr (by simp [mul_assoc])
    rw [add_assoc]
    simpa only [add_zero] using hd.add_left u
  constructor
  · intro i hi
    by_contra! hz
    apply clearTop_reject hu hc hdv hw0 hw haTop hk hT haEq hs1 hs2 hneed hpair
      (Nat.succ_pos i) hi (by omega : 1 ≤ p - m) hcl hz
    refine ((Nat.mod_modEq _ M).add_right _).trans ?_
    have he := (zero_term hdv (show p ≤ m + (p - m) by omega)).add_left (u + M - c)
    rw [add_zero] at he
    exact ((he.mul_right _).add_left _).trans (e _)
  · intro r hr i hi
    let q := r + 2
    by_cases hq : q < L
    · simp only [small, List.all_eq_true, List.mem_range, decide_eq_true_eq, Nat.shiftLeft_eq] at hsm
      rw [min_eq_left hq.le]
      exact hsm r (by unfold q at hq; omega) i hi
    rw [min_eq_right (not_lt.mp hq)]
    let l := i + 1
    let d := q - l
    have he : q = l + d := by unfold d l q; omega
    by_contra! hz
    apply clearTop_reject hu hc hdv hw0 hw haTop hk hT haEq hs1 hs2 hneed hpair
      (by unfold l; omega : 1 ≤ l) (by unfold l; omega : l ≤ p)
      (by unfold d q l; omega : 1 ≤ d) hcl hz
    refine ((Nat.mod_modEq _ M).add_right _).trans ?_
    have eq : u + (M - c) * 2 ^ q + (c + M - u) * 2 ^ l + (u + M - c + c * 2 ^ d) * 2 ^ l =
        u + (c + M - u) * 2 ^ l + (u + M - c) * 2 ^ l + M * 2 ^ q := by
      have ht := Nat.sub_add_cancel (show c ≤ M from hc.le)
      rw [he, pow_add]
      linear_combination 2 ^ l * 2 ^ d * ht
    change u + (M - c) * 2 ^ q + (c + M - u) * 2 ^ l + (u + M - c + c * 2 ^ d) * 2 ^ l ≡ u [MOD M]
    rw [eq]
    exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right M (2 ^ q))).add_left _).trans
      (by rw [add_zero]; exact e _)

private lemma loopTop_sound {B H L a b p D T w aTop kDiff aShared needA1 u base rhs y j : ℕ}
    (hy : y % 2 = 1) (hs : start y j < 2 ^ B)
    (ha : a ≤ klen y j) (hb : klen y j ≤ b) (hB : b ≤ B)
    (hh : H ≤ klen y j + klen y (j + 1) + klen y (j + 2))
    (hD : D = H - b) (hp : p = D + L)
    (hT_eq : T = 3 ^ (b - a) * 2 ^ (B - b))
    (hbase : base = 3 ^ b * 2 ^ (B - b) + 1) (hrhs : rhs = 2 ^ (D + 1))
    (hu_lt : u < 2 ^ p) (hu_mod : 3 ^ a * u ≡ 1 [MOD 2 ^ p])
    (hw0 : 0 < w) (hw : w ≤ p) (haTop : 1 < aTop) (hk : kDiff ≤ w)
    (hT : T < 2 ^ (p - w)) (haEq : aTop = u >>> (p - w))
    (hs1 : aTop >>> kDiff = aShared) (hs2 : (aTop - 1) >>> kDiff = aShared)
    (hneed : needA1 = 0 → T ≤ u % 2 ^ (p - w))
    (hpair : ∀ l < p, T < (u + (2 ^ p - u) * (1 <<< (l + 1))) &&& (2 ^ p - 1)) :
    ∀ rem m p3 c,
      m ≤ klen y (j + 1) → klen y (j + 1) < m + rem → m + rem ≤ D + 1 →
      p3 = 3 ^ m → c < 2 ^ p → 2 ^ m ∣ c → 3 ^ (a + m) * c ≡ 2 ^ m [MOD 2 ^ p] →
      loopTop p (2 ^ p) (2 ^ p - 1) D L T w aTop kDiff aShared needA1 u base rhs
        (p % 2 == 0) rem m p3 c = true → False := by
  intro rem
  induction rem with
  | zero => intro m _ _ hlo hhi; omega
  | succ rem ih =>
    intro m p3 c hlo hhi hlim hp3 hc hdv hmod hloop
    simp only [loopTop, Bool.and_eq_true] at hloop
    obtain ⟨hok, hnext⟩ := hloop
    by_cases heq : klen y (j + 1) = m
    · by_cases hgrow : p3 * base < rhs
      · have hgb := triple_growth_bound hy hs hb hB hh
        rw [heq, ← hD, ← hp3, ← hbase, ← hrhs] at hgb
        omega
      · simp only [hgrow, ↓reduceIte] at hok
        have hts := testTop_sound (hp ▸ hu_lt) (hp ▸ hc) hdv hw0 (hp ▸ hw) haTop hk
          (hp ▸ hT) (hp ▸ haEq) hs1 hs2 (hp ▸ hneed) (hp ▸ hpair) (hp ▸ hok)
        obtain ⟨z, l, d, _, hz, hl, hd, _, _, hres⟩ :=
          TripleRuns.triple_condition (L := L) hy hs ha hb hB hh
        have hm1 : 1 ≤ m := by rw [← heq]; exact (FullModulus.block_data hy (j + 1)).1
        have hmD : m ≤ D := by omega
        have hdiv : 2 ^ (D + min (l + d) L) ∣ 2 ^ (D + L) :=
          pow_dvd_pow 2 (by omega)
        rw [heq] at hres
        exact TripleCheck.shifts_sound (D := D) (L := L) (m := m) hm1 hmD
          (hp ▸ hu_lt) (hp ▸ hc) hdv (hT_eq ▸ hz) hl hd hts
          (hres _ u c (by rw [hD]) ((hp ▸ hu_mod).of_dvd hdiv) ((hp ▸ hmod).of_dvd hdiv))
    · have hm_lt_p : m < p := by omega
      have hsc := stepC_sound hm_lt_p hc hdv hmod
      exact ih (m + 1) (3 * p3) (stepC p (2 ^ p - 1) (p % 2 == 0) c)
        (by omega) (by omega) (by omega)
        (by rw [hp3, pow_succ']) hsc.1 hsc.2.1 hsc.2.2 hnext

/-- Per-group clearance proposition: enables mixing whole-group shards and `m`-sliced shards. -/
def GroupCleared (B H G P i : ℕ) : Prop :=
  ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
    i * B / G + 1 ≤ klen y j → klen y j ≤ (i + 1) * B / G →
    klen y j + klen y (j + 1) ≤ P →
    ¬ H ≤ klen y j + klen y (j + 1) + klen y (j + 2)

/-- Prove `GroupCleared` from a single passing `groupTop` call. -/
theorem groupCleared_of_groupTop {B H L G P i : ℕ} (hbB : (i + 1) * B / G ≤ B)
    (hrow : groupTop B H L G P i = true) : GroupCleared B H G P i := by
  intro y j hy hs ha hb hp2 hbig
  set a := i * B / G + 1
  set b := (i + 1) * B / G
  have hab : ¬ b < a := by omega
  simp only [groupTop, groupTopHeader, hab, ↓reduceIte, Bool.and_eq_true,
    decide_eq_true_eq, List.all_eq_true, List.mem_range] at hrow
  obtain ⟨⟨⟨hPa, hw0, hw, haTop, hkDiff, hT, hs2, hu_lt, hu_mod⟩, hpair⟩, hloop⟩ := hrow
  have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
  simp only [hsh] at hPa hw0 hw haTop hkDiff hT hs2 hu_lt hu_mod hpair hloop
  have hu_mod' : 3 ^ a * FullModulus.inverse (3 ^ a) (H - b + L)
      ((H - b + L).log2 + 1) ≡ 1 [MOD 2 ^ (H - b + L)] := hu_mod
  have h0p : 0 < H - b + L := by omega
  have hsc1 := stepC_sound (a := a) (m := 0) h0p hu_lt (by simp) (by simpa using hu_mod')
  have hm := (FullModulus.block_data hy (j + 1)).1
  have hneed : (if 3 ^ (b - a) * 2 ^ (B - b) ≤
      FullModulus.inverse (3 ^ a) (H - b + L) ((H - b + L).log2 + 1) %
        2 ^ (H - b + L - (H - b + L - ((3 ^ (b - a) * 2 ^ (B - b)).log2 + 1)))
      then 0 else 1) = 0 →
      3 ^ (b - a) * 2 ^ (B - b) ≤
      FullModulus.inverse (3 ^ a) (H - b + L) ((H - b + L).log2 + 1) %
        2 ^ (H - b + L - (H - b + L - ((3 ^ (b - a) * 2 ^ (B - b)).log2 + 1))) := by
    split <;> intro h <;> [assumption; omega]
  exact loopTop_sound hy hs ha hb hbB hbig rfl rfl rfl rfl rfl
    hu_lt hu_mod' hw0 hw haTop hkDiff hT rfl rfl hs2 hneed
    (fun l hl => by simpa only [hsh] using hpair l hl)
    (P - a) 1 3 _ hm (by omega) (by omega) rfl hsc1.1 hsc1.2.1 hsc1.2.2 hloop

/-- Prove `GroupCleared` from `groupTopHeader` plus arbitrary `m`-slices covering `[1, P - a]`. -/
theorem groupCleared_of_slices {B H L G P i : ℕ} (hbB : (i + 1) * B / G ≤ B)
    (hhdr : groupTopHeader B H L G P i = true)
    (hslices : ∀ m, 1 ≤ m → m ≤ P - (i * B / G + 1) →
      ∃ mStart len, mStart ≤ m ∧ m < mStart + len ∧
        groupTopSlice B H L G P i mStart len = true) :
    GroupCleared B H G P i := by
  intro y j hy hs ha hb hp2 hbig
  set a := i * B / G + 1
  set b := (i + 1) * B / G
  have hab : ¬ b < a := by omega
  have hm1 := (FullModulus.block_data hy (j + 1)).1
  obtain ⟨mStart, len, hmlo, hmhi, hsl⟩ := hslices (klen y (j + 1)) hm1 (by omega)
  have hlen0 : (len == 0) = false := by simp; omega
  simp only [groupTopHeader, hab, ↓reduceIte, Bool.and_eq_true,
    decide_eq_true_eq, List.all_eq_true, List.mem_range] at hhdr
  obtain ⟨⟨hPa, hw0, hw, haTop, hkDiff, hT, hs2, hu_lt, hu_mod⟩, hpair⟩ := hhdr
  simp only [groupTopSlice, hab, hlen0, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at hsl
  obtain ⟨⟨hlim, hc0_mod⟩, hloop⟩ := hsl
  have hsh : ∀ e, (1 <<< e) = 2 ^ e := fun e => by rw [Nat.shiftLeft_eq, one_mul]
  simp only [hsh] at hPa hw0 hw haTop hkDiff hT hs2 hu_lt hu_mod hpair hlim hc0_mod hloop
  have hu_mod' : 3 ^ a * FullModulus.inverse (3 ^ a) (H - b + L)
      ((H - b + L).log2 + 1) ≡ 1 [MOD 2 ^ (H - b + L)] := hu_mod
  set p := H - b + L
  set inv := FullModulus.inverse (3 ^ (a + mStart)) p (p.log2 + 1)
  set c0 := (inv <<< mStart) &&& (2 ^ p - 1)
  have hc0_eq : c0 = (inv * 2 ^ mStart) % 2 ^ p := by
    unfold c0
    rw [Nat.and_two_pow_sub_one_eq_mod, Nat.shiftLeft_eq]
  have hc0_lt : c0 < 2 ^ p := by rw [hc0_eq]; exact Nat.mod_lt _ (Nat.two_pow_pos p)
  have hc0_dvd : 2 ^ mStart ∣ c0 := by
    rw [hc0_eq]
    exact (Nat.dvd_mod_iff (pow_dvd_pow 2 (by omega : mStart ≤ p))).mpr (dvd_mul_left _ _)
  have hc0_mod' : 3 ^ (a + mStart) * c0 ≡ 2 ^ mStart [MOD 2 ^ p] := hc0_mod
  have hneed : (if 3 ^ (b - a) * 2 ^ (B - b) ≤
      FullModulus.inverse (3 ^ a) p (p.log2 + 1) %
        2 ^ (p - (p - ((3 ^ (b - a) * 2 ^ (B - b)).log2 + 1)))
      then 0 else 1) = 0 →
      3 ^ (b - a) * 2 ^ (B - b) ≤
      FullModulus.inverse (3 ^ a) p (p.log2 + 1) %
        2 ^ (p - (p - ((3 ^ (b - a) * 2 ^ (B - b)).log2 + 1))) := by
    split <;> intro h <;> [assumption; omega]
  exact loopTop_sound hy hs ha hb hbB hbig rfl rfl rfl rfl rfl
    hu_lt hu_mod' hw0 hw haTop hkDiff hT rfl rfl hs2 hneed
    (fun l hl => by simpa only [hsh] using hpair l hl)
    len mStart (3 ^ mStart) c0 hmlo hmhi hlim rfl hc0_lt hc0_dvd hc0_mod' hloop

/-- Certify the 3-run upper bound from per-group clearances (whole-group or `m`-sliced). -/
theorem certify_upper_of_groups {B K G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P + 1) = true)
    (groups : ∀ i < G, GroupCleared B (K + 1) G P i) :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ K := by
  intro y j hy hs
  have hp2 := Nat.le_of_lt_succ (FullModulus.two_runs pair hy hs)
  obtain ⟨hk, hd, -⟩ := FullModulus.block_data hy j
  have hkb : klen y j ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans hs)
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  obtain ⟨i, hi, ha, hb⟩ := Suffix.bucket (B := B) (g := G) (G := G) hk (hG.symm ▸ hkb)
  by_contra! hbig
  exact groups i hi hy hs ha hb hp2 (by omega)

/-- Certify the 3-run upper bound from a passing `Top2p.groupTop` table. -/
theorem certify_upper {B K L G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P + 1) = true)
    (rows : (List.range G).all (groupTop B (K + 1) L G P) = true) :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ K := by
  simp only [List.all_eq_true, List.mem_range] at rows
  have hG : G * B / G = B := Nat.mul_div_cancel_left B hg
  exact certify_upper_of_groups hg pair fun i hi =>
    groupCleared_of_groupTop
      ((Nat.div_le_div_right (Nat.mul_le_mul_right B hi)).trans hG.le)
      (rows i hi)

/-- Sharding helper: prove `(List.range (a + b)).all f = true` from two contiguous shards. -/
theorem all_range_add {f : ℕ → Bool} {a b : ℕ}
    (ha : (List.range a).all f = true)
    (hb : (List.range b).all (fun j => f (a + j)) = true) :
    (List.range (a + b)).all f = true := by
  simp only [List.all_eq_true, List.mem_range] at ha hb ⊢
  intro i hi
  by_cases h : i < a
  · exact ha i h
  · have := hb (i - a) (by omega)
    rwa [Nat.add_sub_of_le (by omega)] at this

-- =============================================================================
-- Self-contained verification + planted counterexample at B = 49 (M3(49) = 60)
-- =============================================================================

/-- Passing certificate: proves the 3-run cap 60 below `2^49` via `Top2p` (`decide +kernel`). -/
theorem demo_upper_49 :
    ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ 49 →
      klen y j + klen y (j + 1) + klen y (j + 2) ≤ 60 :=
  certify_upper (L := 16) (G := 49) (P := 56) (by decide)
    (by decide +kernel : FullModulus.checkPair 49 57 = true)
    (by decide +kernel)

/-- Passing `m`-sliced check on group 0 of `B = 49` (2 slices covering `[1, 55]`). -/
theorem demo_sliced_49_g0 : GroupCleared 49 61 49 56 0 :=
  groupCleared_of_slices (L := 16) (by decide) (by decide +kernel) fun m hm1 hm2 => by
    by_cases h : m < 28
    · exact ⟨1, 27, by omega, by omega, by decide +kernel⟩
    · exact ⟨28, 28, by omega, by omega, by decide +kernel⟩

/-- Planted counterexample: since `M3(49) = 60` is exact, `K = 59` (`H = 60`) MUST fail. -/
theorem demo_counterexample_49 :
    (List.range 49).all (groupTop 49 60 16 49 56) = false := by
  decide +kernel

#print axioms certify_upper
#print axioms certify_upper_of_groups
#print axioms demo_upper_49
#print axioms demo_sliced_49_g0
#print axioms demo_counterexample_49
end Top2p
