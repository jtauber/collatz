import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Set
import Collatz.MCycles.Capacity
import Collatz.RiseCaps
import Collatz.FourRise.Cap74
import Collatz.FourRise.Cap125
import Collatz.FourRise.Cap203
import Collatz.FourRise.Size333.Complete
import Collatz.FourRise.Size532.Complete
import Collatz.FourRise.Size852.Complete
import Collatz.RiseCapsR3.Cap1371.Complete
import Collatz.RiseCapsR3.Cap2228.Complete
import Collatz.RiseCapsR3.Cap3499.Complete
import Collatz.RiseCapsR3.Cap5582.Complete
import Collatz.RiseCapsR3.Cap8903.Complete
import Collatz.RiseCapsR3.Cap14197.Complete
import Collatz.RiseCapsR3.Cap22633.Complete

/-! Run inside a checkout of duyvt6663/collatz at 759ef7f6bb00b148fe3ecd0167a692f87ec1eed7
(Lean 4.33.1), after building the modules imported above; see README.md in this folder.
It proves the 13 caps that collatz/collaboration/RunBridge.lean and JointBounds.lean take as
hypotheses, in exactly our predicate, from that project's theorems, and prints the axioms. -/

/-! Our definitions, copied verbatim from collatz/collaboration/RunBridge.lean (`rise`, `valley`,
`count`, `Cap`) and JointBounds.lean (`Common`) at the commit named in README.md. -/
namespace RunBridge

def rise (x : ℕ) := padicValNat 2 (x+1)

def valley (x : ℕ) :=
  let k := rise x
  let z := 3^k * ((x+1)/2^k) - 1
  z / 2^padicValNat 2 z

def «count» : ℕ → ℕ → ℕ
  | 0, _ => 0
  | r+1, x => rise x + «count» r (valley x)

def Cap (r B P : ℕ) := ∀ x : ℕ, x%2=1 → x < 2^B → «count» r x ≤ P

def Common : Prop :=
  Cap 4 125 144 ∧
  Cap 4 203 223 ∧
  Cap 4 333 354 ∧
  Cap 4 532 554 ∧
  Cap 4 852 879 ∧
  Cap 3 1371 1390 ∧
  Cap 3 2228 2246 ∧
  Cap 3 3499 3519 ∧
  Cap 3 5582 5604 ∧
  Cap 3 8903 8929 ∧
  Cap 3 14197 14227 ∧
  Cap 3 22633 22660

end RunBridge

/-! The bridge from `Collatz.RiseCaps.RiseCap.Valid` to `Collatz.MCycles.RiseCap.Valid`, copied
verbatim from duyvt6663/collatz at 759ef7f6bb00b148fe3ecd0167a692f87ec1eed7,
Collatz/MCyclesUnconditional.lean (MIT licence; notice at the end of this file), so that this
check does not need the rest of that module. -/
namespace CapCheck.Bridge
open Collatz Collatz.MCycles

lemma padicValNat_two_mul_odd_eq {k q : ℕ} (hq : q % 2 = 1) :
    padicValNat 2 (2 ^ k * q) = k := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hne : 2 ^ k * q ≠ 0 := by
    have hq0 : q ≠ 0 := by omega
    positivity
  apply le_antisymm
  · by_contra hlt
    have hk1 : k + 1 ≤ padicValNat 2 (2 ^ k * q) := by omega
    have hdvd : 2 ^ (k + 1) ∣ 2 ^ k * q := (padicValNat_dvd_iff_le hne).mpr hk1
    rw [Nat.pow_succ] at hdvd
    rcases hdvd with ⟨m, hm⟩
    have heq : 2 ^ k * q = 2 ^ k * (2 * m) := by linarith
    have hqm := Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 2 ^ k) heq
    omega
  · exact (padicValNat_dvd_iff_le hne).mp ⟨q, rfl⟩

theorem ctz_eq_padicValNat {x : ℕ} (hx : 0 < x) :
    Collatz.RiseCaps.ctz x = padicValNat 2 x := by
  have hmul : 2 ^ Collatz.RiseCaps.ctz x * (x / 2 ^ Collatz.RiseCaps.ctz x) = x :=
    Nat.mul_div_cancel' (Collatz.RiseCaps.two_pow_ctz_dvd x)
  have hodd : (x / 2 ^ Collatz.RiseCaps.ctz x) % 2 = 1 :=
    Collatz.RiseCaps.div_two_pow_ctz_odd hx
  conv_rhs => rw [← hmul]
  exact (padicValNat_two_mul_odd_eq hodd).symm

theorem riseLen_eq_riseStep_fst (n : ℕ) :
    Collatz.MCycles.riseLen n = (Collatz.RiseCaps.riseStep n).1 := by
  unfold Collatz.MCycles.riseLen Collatz.RiseCaps.riseStep
  exact (ctz_eq_padicValNat (Nat.succ_pos n)).symm

theorem nextValley_eq_riseStep_snd {n : ℕ} (hn : n % 2 = 1) :
    Collatz.MCycles.nextValley n = (Collatz.RiseCaps.riseStep n).2 := by
  unfold Collatz.MCycles.nextValley Collatz.RiseCaps.riseStep
  dsimp only
  rw [riseLen_eq_riseStep_fst]
  dsimp only [Collatz.RiseCaps.riseStep]
  set k := Collatz.RiseCaps.ctz (n + 1)
  set q := (n + 1) / 2 ^ k
  have hk_pos : 0 < k := (Collatz.RiseCaps.riseStep_spec hn).1
  have hq_odd : q % 2 = 1 := Collatz.RiseCaps.div_two_pow_ctz_odd (Nat.succ_pos n)
  have hq_pos : 1 ≤ q := Nat.pos_of_ne_zero fun h0 => by simp [h0] at hq_odd
  have h3_ge : 3 ≤ 3 ^ k := by
    simpa using Nat.pow_le_pow_right (by decide : 1 ≤ 3) hk_pos
  have h3q : 3 ≤ 3 ^ k * q := by nlinarith
  have hpeak_pos : 0 < 3 ^ k * q - 1 := by omega
  rw [ctz_eq_padicValNat hpeak_pos]

theorem oddStepsInBlocks_eq_riseSum :
    ∀ (r : ℕ) {n : ℕ}, n % 2 = 1 →
      Collatz.MCycles.oddStepsInBlocks r n = Collatz.RiseCaps.riseSum r n
  | 0, _, _ => rfl
  | r + 1, n, hn => by
    simp only [Collatz.MCycles.oddStepsInBlocks, Collatz.RiseCaps.riseSum]
    rw [riseLen_eq_riseStep_fst, nextValley_eq_riseStep_snd hn]
    have hn'_odd : (Collatz.RiseCaps.riseStep n).2 % 2 = 1 :=
      (Collatz.RiseCaps.riseStep_spec hn).2.2.1
    rw [oddStepsInBlocks_eq_riseSum r hn'_odd]

theorem mcycles_riseCap_valid_iff (r N B : ℕ) :
    (Collatz.MCycles.RiseCap.mk r N B).Valid ↔ Collatz.RiseCaps.RiseCap.Valid r N B := by
  constructor
  · intro h n hn hlt
    rw [← oddStepsInBlocks_eq_riseSum r hn]
    exact h n hn hlt
  · intro h n hn hlt
    rw [oddStepsInBlocks_eq_riseSum r hn]
    exact h n hn hlt

end CapCheck.Bridge

/-! The 13 caps in our own predicate, from the other project's theorems. -/
namespace CapCheck
open RunBridge

theorem count_eq_steps (r n : ℕ) : «count» r n = Collatz.FourRise.steps r n := by
  induction r generalizing n with
  | zero => rfl
  | succ r ih =>
    simp only [«count», Collatz.FourRise.steps]
    rw [ih]
    rfl

theorem count_eq_odd (r n : ℕ) : «count» r n = Collatz.MCycles.oddStepsInBlocks r n := by
  induction r generalizing n with
  | zero => rfl
  | succ r ih =>
    simp only [«count», Collatz.MCycles.oddStepsInBlocks]
    rw [ih]
    rfl

theorem four {N B : ℕ} (h : Collatz.FourRise.Cap N B) : Cap 4 N B := fun x hx hs =>
  (count_eq_steps 4 x).trans_le (h x hx hs)

theorem three {N B : ℕ} (h : Collatz.RiseCaps.RiseCap.Valid 3 N B) : Cap 3 N B := fun x hx hs =>
  (count_eq_odd 3 x).trans_le (((Bridge.mcycles_riseCap_valid_iff 3 N B).mpr h) x hx hs)

/-- The extra cap used by the 2^38 results. -/
theorem small : Cap 4 74 89 := four Collatz.FourRise.cap74

/-- The 12 caps of `RunBridge.Common`. -/
theorem common : Common :=
  ⟨four Collatz.FourRise.cap125, four Collatz.FourRise.cap203,
    four Collatz.FourRise.Dyadic.Run333.complete, four Collatz.FourRise.Dyadic.Run532.complete,
    four Collatz.FourRise.Dyadic.Run852.complete,
    three Collatz.RiseCapsR3.Cap1371.valid, three Collatz.RiseCapsR3.Cap2228.valid,
    three Collatz.RiseCapsR3.Cap3499.valid, three Collatz.RiseCapsR3.Cap5582.valid,
    three Collatz.RiseCapsR3.Cap8903.valid, three Collatz.RiseCapsR3.Cap14197.valid,
    three Collatz.RiseCapsR3.Cap22633.valid⟩

#print axioms small
#print axioms common

end CapCheck

/-
The bridge in `CapCheck.Bridge` is copied from duyvt6663/collatz under this licence:

MIT License

Copyright (c) 2026 Collatz open research map contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
-/
