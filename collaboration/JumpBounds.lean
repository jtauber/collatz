import FiveTransfer
import StrideJoint
import Late28
import Late29
import Late30
import Late31
import Late32

/-! A direct target for 96 / 139. It requires no 93, 94 or 95 proof.
Keep the first ten rows, then replace the entire end of the schedule.
The three Boolean hypotheses have NOT been evaluated in Lean here. -/
namespace Trade
open Suffix Cycles Terras RunBridge
set_option Elab.async false
set_option maxHeartbeats 32000000

theorem p20 : Plan 532742806 20 353826183 := by
  have tab : tableOK 532742806
      [(1827255,32),(2949080,32),(4647329,64),
       (7433187,64),(11889038,64),(19144669,50),
       (30996535,38),(50598114,28),(83626252,20),(140714734,14)] = true := by
    refine joinRow Suffix.next38 ?_
    refine joinRow last38 ?_
    refine joinRow more38 ?_
    refine joinRow row38_26 ?_
    refine joinRow row38_27 ?_
    refine joinRow late28 ?_
    refine joinRow late29 ?_
    refine joinRow late30 ?_
    refine joinRow late31 ?_
    refine joinRow late32 ?_
    rfl
  apply tablePlan tab
  decide +kernel

def jump1 := Stride.joint 4092505 1 215204302 51 348558444 41
def jump2 := Stride.joint 16370020 1 566156667 33 935873034 27
def jump3 := Stride.joint 65480080 1 1544345607 22 2564850514 18

theorem stage32 (t1 : jump1 = true) (t2 : jump2 = true) (t3 : jump3 = true) :
    Plan 532742806 32 6528814745 := by
  obtain ⟨h1,h2⟩ := Stride.joint_sound (t:=4092505) (m:=1)
    (H:=215204302) (G:=51) (J:=348558444) (F:=41) t1
  obtain ⟨h3,h4⟩ := Stride.joint_sound (t:=16370020) (m:=1)
    (H:=566156667) (G:=33) (J:=935873034) (F:=27) t2
  obtain ⟨h5,h6⟩ := Stride.joint_sound (t:=65480080) (m:=1)
    (H:=1544345607) (G:=22) (J:=2564850514) (F:=18) t3
  have p22 : Plan 532742806 22 569030484 :=
    Plan.join (e:=532742806) (t:=306*208717755) (r:=20) (s:=2)
      (P:=353826183) (K:=215204301) p20 (Plan.ofPair h1) (by decide +kernel)
  have p24 : Plan 532742806 24 917588927 :=
    Plan.join (e:=532742806) (t:=306*335585410) (r:=22) (s:=2)
      (P:=569030484) (K:=348558443) p22 (Plan.ofPair h2) (by decide +kernel)
  have p26 : Plan 532742806 26 1483745593 :=
    Plan.join (e:=532742806) (t:=306*540210660) (r:=24) (s:=2)
      (P:=917588927) (K:=566156666) p24 (Plan.ofPair h3) (by decide +kernel)
  have p28 : Plan 532742806 28 2419618626 :=
    Plan.join (e:=532742806) (t:=306*883981080) (r:=26) (s:=2)
      (P:=1483745593) (K:=935873033) p26 (Plan.ofPair h4) (by decide +kernel)
  have p30 : Plan 532742806 30 3963964232 :=
    Plan.join (e:=532742806) (t:=306*1440561760) (r:=28) (s:=2)
      (P:=2419618626) (K:=1544345606) p28 (Plan.ofPair h5) (by decide +kernel)
  have p32 : Plan 532742806 32 6528814745 :=
    Plan.join (e:=532742806) (t:=306*2357282880) (r:=30) (s:=2)
      (P:=3963964232) (K:=2564850513) p30 (Plan.ofPair h6) (by decide +kernel)
  exact p32

theorem afterJump (t1 : jump1 = true) (t2 : jump2 = true) (t3 : jump3 = true)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    96 ≤ runs p x ∧ (Five74 → 97 ≤ runs p x) ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) →
      139 ≤ runs p x ∧ (Five74 → 140 ≤ runs p x)) := by
  have a : Plan 532742806 32 lastLimit :=
    complete (stage32 t1 t2 t3) le_rfl (by decide +kernel)
  have b : Plan 532742806 32 (lastLimit-2) :=
    complete (stage32 t1 t2 t3) le_rfl (by decide +kernel)
  exact ⟨at38Last a (by decide) (by decide) hx hp hc hnt,
    fun five => five38Last b (by decide) (by decide) five hx hp hc hnt,
    fun hr => ⟨at71Last a (by decide) (by decide) hx hp hc hr hnt,
      fun five => five71Last b (by decide) (by decide) five hx hp hc hr hnt⟩⟩

#print axioms p20
#print axioms stage32
#check afterJump
#print axioms afterJump
end Trade
