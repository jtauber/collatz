import Five122.Complete
import FullBounds

/- A conditional extension of the *early* plan from Five122.Cycle99.
The lists come from Gemini's stored 203- and 329-bit search outputs.
The two exhaustiveness statements remain inputs, never axioms.
Neither statement is a bound on all integers without exceptions. -/
namespace NextRise
open Cycles Terras RunBridge Suffix Trade Finset
set_option maxRecDepth 20000
set_option maxHeartbeats 6000000

def exceptions202 : List ℕ :=
  [0x3e62e2e6e203f7dc871e3b57a87538958b5b3762e7fffffffff,
   0x2d6687d3e6014ba5b6ebe27b6d6a1a529d3afddd0ffffffffff,
   0xa777432f04f9e0b695006471d7d829ffffffffffffffffffff,
   0x14eee865e09f3c16d2a00c8e3afb053ffffffffffffffffffff]

def complete202 : Prop :=
  ∀ x : ℕ, x%2=1 → x < 2^202 → 225 < RunBridge.count 5 x → x ∈ exceptions202

theorem checked202 :
    exceptions202.all (fun x => decide (Escape.walk 12 x ≤ 2)) = true := by
  decide +kernel

def exceptions329 : List ℕ :=
  [0x1bfb94616a54ee28785d12769ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff,
   0x12a7b840f18df41afae8b6f9bffffffffffffffffffffffffffffffffffffffffffffffffffffffffff,
   0x16e574d5c541be82aa50142f3b9d89ffbb4fdd06e0edad401aae9ffffffffffffffffffffffffffffff,
   0x18dfa0569767f023f936494cfffffffffffffffffffffffffffffffffffffffffffffffffffffffffff,
   0x1f24aaf1afd0f820148a5b291454bc0867f41886d3098e8c4331e4ab9b29bffffffffffffffffffffff,
   0xc6fd02b4bb3f811fc9b24a67ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff]

def complete329 : Prop :=
  ∀ x : ℕ, x%2=1 → x < 2^329 → 356 < RunBridge.count 5 x → x ∈ exceptions329

theorem checked329 :
    exceptions329.all (fun x => decide (Escape.walk 12 x ≤ 2)) = true := by
  decide +kernel

private theorem ofList {B P : ℕ} {xs : List ℕ}
    (cover : ∀ x : ℕ, x%2=1 → x < 2^B → P < RunBridge.count 5 x → x ∈ xs)
    (test : xs.all (fun x => decide (Escape.walk 12 x ≤ 2)) = true) :
    Plan (306*B) 5 P := by
  intro y N hy hN hu a hs
  rw [← count_eq hy]
  by_contra! h
  rw [List.all_eq_true] at test
  have check := test _ (cover _ (start_odd hy a) (height_pow hs le_rfl) h)
  rw [decide_eq_true_eq,Escape.walk_eq] at check
  have low := (hu.shift (pos y a)).floor (2^12)
  change N-1 < T^[2^12] (start y a) at low
  omega

theorem firstTen (c : complete202) : Plan (306*122) 10 370 := by
  exact (Plan.ofCap Five122.cap5_122).join (ofList (B:=202) (P:=225) c checked202) (by decide)

private theorem appendPrice {e r P t s K n l : ℕ} (a : Plan e r P) (b : Plan t s K)
    (fit : e+179*P ≤ t+305*r) (hr : r+s = n) (hp : P+K = l) : Plan e n l := by
  rw [← hr, ← hp]
  exact a.join b fit

theorem early22 (c : complete202) : Plan (306*122) 22 2157 :=
  appendPrice (r:=18) (P:=1278)
    (appendPrice (r:=14) (P:=724)
      (appendPrice (firstTen c) (Plan.ofCap four333) (by decide) rfl rfl)
      (Plan.ofCap four532) (by decide) rfl rfl)
    (Plan.ofCap four852) (by decide) rfl rfl

theorem early23 (c : complete202) (d : complete329) : Plan (306*122) 23 2159 :=
  appendPrice (r:=19) (P:=1280)
    (appendPrice (r:=15) (P:=726)
      (appendPrice (firstTen c) (ofList (B:=329) (P:=356) d checked329) (by decide) rfl rfl)
      (Plan.ofCap four532) (by decide) rfl rfl)
    (Plan.ofCap four852) (by decide) rfl rfl

/-- With the 333/532/852 blocks left intact, 225 is the largest second
five-run allowance. It also permits a third five-run block at 329 bits. -/
theorem threshold (b : ℕ) :
    37332 + 179*(145+b+354+554) ≤ 306*852+305*18 ↔ b ≤ 225 := by omega

variable {y N : ℕ}

private theorem shift {r K : ℕ} (p : Plan (306*122) r K) (len : 16 ≤ r) (small : K ≤ 2288)
    (fit : 37332 + 179*K ≤ 440953 + 305*r)
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) :
    Envelope y 122 (shiftCost (r+13)) := by
  have late : Plan 532742806 29 (lastLimit-14) :=
    complete stage29 le_rfl (by decide +kernel)
  have W := p.splice (t:=440953) fit hy hN hu (middle34 late le_rfl hy hN hu)
  intro a j hs
  apply (W a j (height_of_lt hs)).trans
  simp only [shiftCost, tail]
  rw [show j-r-34-29 = j-50-(r+13) by omega]
  split_ifs <;> omega

theorem entry35 (c : complete202) (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) : Envelope y 122 (shiftCost 35) :=
  shift (early22 c) (by decide) (by decide) (by decide) hy hN hu

theorem entry36 (c : complete202) (d : complete329) (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) : Envelope y 122 (shiftCost 36) :=
  shift (early23 c d) (by decide) (by decide) (by decide) hy hN hu

#print axioms checked202
#print axioms checked329
#print axioms entry35
#print axioms entry36
end NextRise
