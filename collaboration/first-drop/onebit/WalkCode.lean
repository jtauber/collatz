import Std

/-! Binary coding in §§2 and 5 of the Sharma draft. Store valuation l as
the natural number l-1. Time is binary time, and i counts completed ones. -/
namespace OneBit.WalkCode

def enc : List Nat → List Bool
  | [] => []
  | a :: xs => true :: (List.replicate a false ++ enc xs)

def time : List Nat → Nat
  | [] => 0
  | a :: xs => a+1+time xs

theorem length (xs : List Nat) : (enc xs).length = time xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [enc, time, ih]; omega

theorem ones (xs : List Nat) : (enc xs).count true = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [enc, ih, List.count_replicate]

theorem append (xs ys : List Nat) : enc (xs++ys) = enc xs ++ enc ys := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [enc, ih]

theorem onto (bs : List Bool) : ∃ a xs, enc (a::xs) = true::bs := by
  induction bs with
  | nil => exact ⟨0, [], rfl⟩
  | cons b bs ih =>
    obtain ⟨a,xs,h⟩ := ih
    cases b with
    | true => exact ⟨0, a::xs, by simp [enc, show List.replicate a false ++ enc xs = bs from List.cons.inj h |>.2]⟩
    | false =>
      exact ⟨a+1, xs, by
        have h' : List.replicate a false ++ enc xs = bs := (List.cons.inj h).2
        simp [enc, List.replicate_succ, h']⟩

theorem strip (a b : Nat) (u v : List Bool) :
    (List.replicate a false ++ true::u = List.replicate b false ++ true::v) ↔
    a=b ∧ u=v := by
  induction a generalizing b with
  | zero => cases b <;> simp [List.replicate_succ]
  | succ a ih => cases b <;> simp [List.replicate_succ, ih]

theorem starts (xs : List Nat) : ∃ bs, enc xs ++ [true] = true::bs := by
  cases xs with
  | nil => exact ⟨[], rfl⟩
  | cons a xs => exact ⟨_, rfl⟩

theorem injective (xs ys : List Nat) (he : enc xs = enc ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp_all [enc]
  | cons a xs ih =>
    cases ys with
    | nil => simp [enc] at he
    | cons b ys =>
      obtain ⟨u,hu⟩ := starts xs
      obtain ⟨v,hv⟩ := starts ys
      have hh := congrArg (fun l => l ++ [true]) he
      simp only [enc, List.cons_append, List.append_assoc, hu, hv,
        List.cons.injEq, true_and, strip] at hh
      obtain ⟨rfl,rfl⟩ := hh
      exact congrArg (List.cons a) (ih ys (List.append_cancel_right (hu.trans hv.symm)))

/-- A completed prefix can be read precisely when followed by a delimiter. -/
theorem marked (xs ys : List Nat) (bs : List Bool) :
    enc xs ++ true::bs = enc ys ↔
    ∃ a zs, ys = xs ++ a::zs ∧ bs = List.replicate a false ++ enc zs := by
  constructor
  · intro h
    obtain ⟨a,zs,hz⟩ := onto bs
    refine ⟨a,zs,injective _ _ ?_,(List.cons.inj hz).2.symm⟩
    rw [append, hz, h]
  · rintro ⟨a,zs,rfl,rfl⟩
    rw [append, enc]

def path (R : Nat → Nat → Prop) (i t : Nat) : List Bool → Prop
  | [] => True
  | b::bs => R (if b then i+1 else i) (t+1) ∧ path R (if b then i+1 else i) (t+1) bs

def blocks (R : Nat → Nat → Prop) (i t : Nat) : List Nat → Prop
  | [] => True
  | a::xs => R (i+1) (t+1+a) ∧ blocks R (i+1) (t+1+a) xs

variable {R : Nat → Nat → Prop}

theorem runZeros (h : ∀ i t, R i (t+1) → R i t) (i t n : Nat) (bs : List Bool) :
    R i t ∧ path R i t (List.replicate n false ++ bs) ↔
    R i (t+n) ∧ path R i (t+n) bs := by
  induction n generalizing t with
  | zero => simp
  | succ n ih =>
    rw [List.replicate_succ, List.cons_append, path]
    simp only [Bool.false_eq_true, ite_false]
    rw [← Nat.add_assoc, Nat.add_right_comm t n 1, ← ih (t+1)]
    exact ⟨fun z => z.2, fun z => ⟨h i t z.1,z⟩⟩

theorem survival (h : ∀ i t, R i (t+1) → R i t) (i t : Nat) (xs : List Nat) :
    path R i t (enc xs) ↔ blocks R i t xs := by
  induction xs generalizing i t with
  | nil => simp [enc,path,blocks]
  | cons a xs ih =>
    simp only [enc, path, ite_true, blocks]
    rw [runZeros h, ih]

theorem sharma (xs : List Nat) :
    path (fun i t => 2^t < 3^i) 0 0 (enc xs) ↔
    blocks (fun i t => 2^t < 3^i) 0 0 xs := by
  apply survival
  intro i t h
  simp only [Nat.pow_succ] at h
  omega

#print axioms sharma
#print axioms marked
#print axioms onto
end OneBit.WalkCode
