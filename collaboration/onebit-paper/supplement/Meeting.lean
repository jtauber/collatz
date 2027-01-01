import Std

/-!
A finite calculation with two signed populations. The index is the number of
edges still to expose backwards before the cutoff. The next split separates
the sources with a zero on the edge from those with a one. When the counts
coincide the whole rectangle contributes a product, including at the cutoff.
-/

namespace OneBit

variable {α : Type}

def tally (v : α → Int) : List α → Int
  | [] => 0
  | x :: xs => v x + tally v xs

def zeros (b : α → Bool) (xs : List α) := xs.filter (fun x => !(b x))
def ones (b : α → Bool) (xs : List α) := xs.filter b

theorem partition (v : α → Int) (b : α → Bool) (xs : List α) :
    tally v xs = tally v (zeros b xs) + tally v (ones b xs) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    unfold zeros ones at *
    cases h : b x <;> simp [h, tally] <;> omega

structure Report where
  met : Int
  rest : Int
  budget : Int
deriving Repr, DecidableEq

def Report.plus (r s : Report) : Report :=
  ⟨r.met + s.met, r.rest + s.rest, r.budget + s.budget⟩

def Report.Valid (r : Report) (p : Int) : Prop :=
  r.met + r.rest = p ∧ -r.budget ≤ r.rest ∧ r.rest ≤ r.budget

theorem Report.combine {r s : Report} {p q : Int}
    (h : r.Valid p) (g : s.Valid q) : (r.plus s).Valid (p+q) := by
  simp only [Valid, plus] at *
  omega

def stop (a b p : Int) : Report :=
  if a = b then ⟨p, 0, 0⟩ else ⟨0, p, p.natAbs⟩

theorem stop_valid (a b p : Int) : (stop a b p).Valid p := by
  unfold stop Report.Valid
  split <;> simp only <;> omega

def scan (v : α → Int) (edge : Nat → α → Bool) :
    Nat → Int → Int → List α → List α → Report
  | 0, a, b, xs, ys => stop a b (tally v xs * tally v ys)
  | d+1, a, b, xs, ys =>
    if a = b then ⟨tally v xs * tally v ys, 0, 0⟩
    else
      let x₀ := zeros (edge d) xs
      let x₁ := ones (edge d) xs
      let y₀ := zeros (edge d) ys
      let y₁ := ones (edge d) ys
      let top := (scan v edge d a b x₀ y₀).plus (scan v edge d a (b-1) x₀ y₁)
      let bot := (scan v edge d (a-1) b x₁ y₀).plus (scan v edge d (a-1) (b-1) x₁ y₁)
      top.plus bot

/-- Last-common-count identity and simultaneous two-sided error bound. -/
theorem scan_valid (v : α → Int) (edge : Nat → α → Bool)
    (d : Nat) (a b : Int) (xs ys : List α) :
    (scan v edge d a b xs ys).Valid (tally v xs * tally v ys) := by
  induction d generalizing a b xs ys with
  | zero => exact stop_valid _ _ _
  | succ d ih =>
    rw [scan]
    split
    · simp [Report.Valid]
    · rw [partition v (edge d) xs, partition v (edge d) ys,
          Int.add_mul, Int.mul_add, Int.mul_add]
      exact Report.combine
        (Report.combine (ih _ _ _ _) (ih _ _ _ _))
        (Report.combine (ih _ _ _ _) (ih _ _ _ _))

def Opposite (p q : Int) : Prop := (p < 0 ∧ 0 < q) ∨ (q < 0 ∧ 0 < p)

theorem product_neg {p q : Int} (h : p * q < 0) : Opposite p q := by
  by_cases a : 0 ≤ p
  · by_cases b : 0 ≤ q
    · have := Int.mul_nonneg a b
      omega
    · by_cases z : p = 0
      · simp [z] at h
      · unfold Opposite
        omega
  · by_cases b : 0 < q
    · exact .inl ⟨by omega, b⟩
    · have := Int.mul_nonneg (show 0 ≤ -p by omega) (show 0 ≤ -q by omega)
      rw [Int.neg_mul_neg] at this
      omega

theorem certificate (v : α → Int) (edge : Nat → α → Bool)
    (d : Nat) (a b : Int) (xs ys : List α)
    (win : (scan v edge d a b xs ys).met + (scan v edge d a b xs ys).budget < 0) :
    Opposite (tally v xs) (tally v ys) := by
  have h := scan_valid v edge d a b xs ys
  unfold Report.Valid at h
  apply product_neg
  omega

/-! The forecasting application. All lists below consist of starting integers.
We use literal comparison with the initial value at every step. -/

def step (x : Nat) : Nat := if x % 2 = 0 then x / 2 else (3*x+1)/2

def state : Nat → Nat → Nat
  | 0, z => z
  | t+1, z => step (state t z)

def oddAt (i z : Nat) : Bool := state i z % 2 == 1

def survives (z : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | t+1, y => let u := step y; decide (z ≤ u) && survives z t u

def weight : Nat → Nat → Nat
  | 0, _ => 0
  | t+1, z => z % 2 + weight t (step z)

/-- The survivors of exactly the stated odd count among a consecutive interval. -/
def pool (x width n k : Nat) : List Nat :=
  ((List.range width).map (fun i => x+i)).filter
    (fun z => survives z n z && (weight n z == k))

def dropSoon (n h z : Nat) : Bool := !(survives z h (state n z))

def signed (event : α → Bool) (x : α) : Int := if event x then 1 else -1

/-- Number of correct predictions if we always predict the given answer. -/
def hits (event : α → Bool) (answer : Bool) (xs : List α) : Int :=
  tally (fun x => if event x == answer then 1 else 0) xs

def best (event : α → Bool) (xs : List α) : Int :=
  max (hits event true xs) (hits event false xs)

theorem signed_eq (event : α → Bool) (xs : List α) :
    tally (signed event) xs = hits event true xs - hits event false xs := by
  unfold hits
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : event x <;> simp [tally, signed, h] at * <;> omega

theorem gain (event b : α → Bool) (xs : List α)
    (h : Opposite (tally (signed event) (ones b xs)) (tally (signed event) (zeros b xs))) :
    best event xs < best event (ones b xs) + best event (zeros b xs) := by
  rw [signed_eq, signed_eq] at h
  have splitHit (ans : Bool) :
      hits event ans xs = hits event ans (zeros b xs) + hits event ans (ones b xs) :=
    partition _ _ _
  unfold Opposite at h
  unfold best
  rw [splitHit true, splitHit false]
  omega

/-- Use a cutoff at time j and d more edges up to the preterminal time.
The terminal date is n = j + d + 1, the horizon is h, and the count is k. -/
def report (x width j d k h : Nat) : Report :=
  let xs := pool x width (j+d+1) k
  let b := oddAt (j+d)
  scan (signed (dropSoon (j+d+1) h)) (fun t => oddAt (j+t)) d
    ((k : Int)-1) k (ones b xs) (zeros b xs)

def Improves (x width n k h : Nat) : Prop :=
  let xs := pool x width n k
  let b := oddAt (n-1)
  let e := dropSoon n h
  best e xs < best e (ones b xs) + best e (zeros b xs)

/-- Strict improvement in the number of correct predictions at the chosen count. -/
theorem forecast (x width j d k h : Nat)
    (win : (report x width j d k h).met + (report x width j d k h).budget < 0) :
    Improves x width (j+d+1) k h := by
  exact gain _ _ _ (certificate _ _ d ((k : Int)-1) k _ _ win)

/-- Recursion for odd counts in the reverse order used by the scan. -/
theorem state_shift (n z : Nat) : state n (step z) = state (n+1) z := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg step ih

theorem weight_last (n z : Nat) :
    weight (n+1) z = weight n z + state n z % 2 := by
  induction n generalizing z with
  | zero => simp [weight, state]
  | succ n ih =>
    rw [weight, ih, state_shift, weight]
    omega

def Same (n : Nat) (a : Int) (xs : List Nat) : Prop :=
  ∀ z ∈ xs, (weight n z : Int) = a

theorem Same.back {n : Nat} {a : Int} {xs : List Nat} (h : Same (n+1) a xs) :
    Same n a (zeros (oddAt n) xs) ∧ Same n (a-1) (ones (oddAt n) xs) := by
  constructor <;> intro z hz <;>
    obtain ⟨hz, he⟩ := List.mem_filter.mp hz <;>
    specialize h z hz <;> rw [weight_last] at h <;> simp [oddAt] at he <;> omega

/-- At the origin every nonempty pair has met. -/
theorem exhausted (v : Nat → Int) (n : Nat) (a b : Int) (xs ys : List Nat)
    (hx : Same n a xs) (hy : Same n b ys) :
    (scan v oddAt n a b xs ys).budget = 0 := by
  induction n generalizing a b xs ys with
  | zero =>
    cases xs with
    | nil => simp [scan, stop, tally]
    | cons x xs =>
      cases ys with
      | nil => simp [scan, stop, tally]
      | cons y ys =>
        have e : a = b := (hx x (by simp)).symm.trans (hy y (by simp))
        simp [scan, stop, e]
  | succ n ih =>
    obtain ⟨h0,h1⟩ := hx.back
    obtain ⟨g0,g1⟩ := hy.back
    rw [scan]
    split
    · rfl
    · simp [Report.plus, ih _ _ _ _ h0 g0, ih _ _ _ _ h0 g1,
            ih _ _ _ _ h1 g0, ih _ _ _ _ h1 g1]

theorem complete (x width d k h : Nat) :
    (report x width 0 d k h).budget = 0 := by
  have ht : Same (d+1) k (pool x width (d+1) k) := by
    intro z hz
    obtain ⟨_,hk⟩ := List.mem_filter.mp hz
    simp at hk
    exact congrArg Int.ofNat hk.2
  simp only [report, Nat.zero_add]
  exact exhausted _ _ _ _ _ _ ht.back.2 ht.back.1

theorem date5 : Improves 288 32 5 4 3 := by
  apply forecast 288 32 2 2 4 3
  decide +kernel

set_option maxHeartbeats 3000000 in
theorem date10 : Improves 1024 1024 10 7 3 := by
  apply forecast 1024 1024 8 1 7 3
  decide +kernel

set_option maxHeartbeats 6000000 in
theorem date13 : Improves 49152 8192 13 9 3 := by
  apply forecast 49152 8192 11 1 9 3
  decide +kernel

set_option maxHeartbeats 8000000 in
theorem cases5 :
    Improves 288 32 5 4 3 ∧ Improves 288 32 5 4 4 ∧
    Improves 64 96 5 4 3 ∧ Improves 64 96 5 4 4 := by
  refine ⟨date5, forecast 288 32 2 2 4 4 ?_, forecast 64 96 2 2 4 3 ?_,
    forecast 64 96 2 2 4 4 ?_⟩ <;> decide +kernel

set_option maxHeartbeats 8000000 in
theorem cases10 :
    Improves 1024 1024 10 7 3 ∧ Improves 1024 1024 10 7 4 ∧
    Improves 4096 3072 10 7 3 ∧ Improves 4096 3072 10 7 4 := by
  refine ⟨date10, forecast 1024 1024 8 1 7 4 ?_, forecast 4096 3072 8 1 7 3 ?_,
    forecast 4096 3072 8 1 7 4 ?_⟩ <;> decide +kernel

set_option maxHeartbeats 16000000 in
set_option maxRecDepth 100000 in
theorem cases13 :
    Improves 49152 8192 13 9 3 ∧ Improves 49152 8192 13 9 4 ∧
    Improves 35840 24576 13 9 3 ∧ Improves 35840 24576 13 9 4 := by
  refine ⟨date13, forecast 49152 8192 11 1 9 4 ?_, forecast 35840 24576 11 1 9 3 ?_,
    forecast 35840 24576 11 1 9 4 ?_⟩ <;> decide +kernel

#print axioms cases5
#print axioms cases10
#print axioms cases13
#print axioms complete
#print axioms date13
#print axioms date10
#print axioms scan_valid
#print axioms forecast
#print axioms date5

end OneBit
