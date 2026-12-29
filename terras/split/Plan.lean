/-!
# Planner for split kernel checks

A copy of the computable part of `Cycles/Checker.lean` (with `Nat` for `ℕ` and no Mathlib, so
it compiles to a fast native executable), plus a planner.

    lake build && .lake/build/bin/plan CN CD          run the check at c = CN/CD, timed
    .lake/build/bin/plan CN CD B > plan.txt           cut the tree into subtrees of <= B nodes

The planner rebuilds the tree by mirroring `kLoop` and `lLoop` with every recursive call
assumed to succeed, and cuts it at the shallowest nodes whose subtrees have at most `B` nodes.
`gen.py` turns its output into Lean modules. Nothing here is trusted: if the copy drifted
from `Checker.lean`, the kernel checks would fail or take longer, never succeed wrongly.
-/

namespace Cycles

def T (n : Nat) : Nat := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

structure St where
  M : Nat
  K : Nat
  g : Nat
  res : Nat
  v : Nat

/-- Push one parity bit `b ∈ {0, 1}`. -/
def push (s : St) (b : Nat) : St where
  M := s.M + 1
  K := s.K + b
  g := if b = 1 then 3 * s.g + 2 ^ s.M else s.g
  res := if s.v % 2 = b then s.res else s.res + 2 ^ s.M
  v := T (if s.v % 2 = b then s.v else s.v + 3 ^ s.K)

def pushN (s : St) (b : Nat) : Nat → St
  | 0 => s
  | j + 1 => push (pushN s b j) b

/-- The least `n0` for which `T^[s.M] n0 ≥ B`. -/
def need (B : Nat) (s : St) : Nat := (B * 2 ^ s.M - s.g + 3 ^ s.K - 1) / 3 ^ s.K

/-- The least number `≥ lb` that is `≡ res (mod 2^M)`. -/
def n0min (lb M res : Nat) : Nat :=
  if lb ≤ res then res else res + 2 ^ M * ((lb - res + 2 ^ M - 1) / 2 ^ M)

structure Node where
  s : St
  lb : Nat
  /-- The best cut `(g, o)` seen on the way down. -/
  best : Option (Nat × Nat)

def kmax : Nat := 400
def lmax : Nat := 400

section

variable (X0 cn cd : Nat)

def good (g o n : Nat) : Bool := decide (3 * X0 * cd * g ≤ cn * o * 3 ^ o * n)

def goodBest : Option (Nat × Nat) → Nat → Bool
  | none, _ => false
  | some (g, o), n => good X0 cn cd g o n

/-- Keep the cut with the smaller `g / (o 3^o)`. -/
def better : Option (Nat × Nat) → Nat → Nat → Option (Nat × Nat)
  | none, g, o => some (g, o)
  | some (g', o'), g, o => if g * 3 ^ o' * o' < g' * 3 ^ o * o then some (g, o) else some (g', o')

/-- The floor for a block start: F2 when at least two even steps follow the run. -/
def bnd (l : Nat) : Nat := if 2 ≤ l then 2 * X0 + 3 else X0 + 1

def evalKlump (nd : Node) (k : Nat) : Bool :=
  let s1 := pushN nd.s 1 k
  let n := n0min (max nd.lb (need (X0 + 1) nd.s)) s1.M s1.res
  goodBest X0 cn cd nd.best n || good X0 cn cd s1.g s1.K n

def evalBlock (nd : Node) (k l : Nat) (tail : Bool) : Bool :=
  let s2 := pushN (pushN nd.s 1 k) 0 l
  let lb := max (max nd.lb (need (bnd X0 l) nd.s)) (need (X0 + 1) s2)
  let s3 := if tail then push s2 1 else s2
  let n := n0min lb s3.M s3.res
  goodBest X0 cn cd nd.best n || good X0 cn cd s2.g s2.K n

def child (nd : Node) (k l : Nat) : Node :=
  let s2 := pushN (pushN nd.s 1 k) 0 l
  ⟨s2, max (max nd.lb (need (bnd X0 l) nd.s)) (need (X0 + 1) s2), better nd.best s2.g s2.K⟩

def lLoop (rec : Node → Bool) (nd : Node) (k : Nat) : Nat → Nat → Bool
  | _, 0 => false
  | l, f + 1 =>
    (decide (2 ≤ l) && evalBlock X0 cn cd nd k l false) ||
      ((evalBlock X0 cn cd nd k l true || rec (child X0 nd k l)) && lLoop rec nd k (l + 1) f)

def kLoop (rec : Node → Bool) (nd : Node) : Nat → Nat → Bool
  | _, 0 => false
  | k, f + 1 =>
    evalKlump X0 cn cd nd k ||
      ((evalBlock X0 cn cd nd k 1 false || lLoop X0 cn cd rec nd k 1 lmax) &&
        kLoop rec nd (k + 1) f)

def cover : Nat → Node → Bool
  | 0, _ => false
  | d + 1, nd => kLoop X0 cn cd (cover d) nd 1 kmax

def root : Node := ⟨⟨0, 0, 0, 0, 0⟩, X0 + 1, none⟩

/-- `check X0 cn cd depth`: every odd `n0` is covered, with trees at most `depth` deep. -/
def check (depth : Nat) : Bool := cover X0 cn cd depth (root X0)

end


/-! Planner: mirror kLoop / lLoop with every recursive call assumed to succeed, and collect
the children `(k, l)` that the real check would recurse into. -/

def lKids (X0 cn cd : Nat) (nd : Node) (k : Nat) : Nat → Nat → Array (Nat × Nat) → Option (Array (Nat × Nat))
  | _, 0, _ => none
  | l, f + 1, acc =>
    if decide (2 ≤ l) && evalBlock X0 cn cd nd k l false then some acc
    else
      let acc := if evalBlock X0 cn cd nd k l true then acc else acc.push (k, l)
      lKids X0 cn cd nd k (l + 1) f acc

def kKids (X0 cn cd : Nat) (nd : Node) : Nat → Nat → Array (Nat × Nat) → Option (Array (Nat × Nat))
  | _, 0, _ => none
  | k, f + 1, acc =>
    if evalKlump X0 cn cd nd k then some acc
    else if evalBlock X0 cn cd nd k 1 false then kKids X0 cn cd nd (k + 1) f acc
    else match lKids X0 cn cd nd k 1 lmax acc with
      | none => none
      | some acc => kKids X0 cn cd nd (k + 1) f acc

inductive Tree where
  | mk (size : Nat) (kids : Array ((Nat × Nat) × Tree))

instance : Inhabited Tree := ⟨.mk 0 #[]⟩

def Tree.size : Tree → Nat
  | .mk s _ => s

partial def build (X0 cn cd : Nat) (nd : Node) : Tree :=
  match kKids X0 cn cd nd 1 kmax #[] with
  | none => panic! "check fails"
  | some ks =>
    let kids := ks.map fun (k, l) => ((k, l), build X0 cn cd (child X0 nd k l))
    .mk (1 + kids.foldl (fun a c => a + c.2.size) 0) kids

/-- Cut at the shallowest nodes whose subtree has at most `B` nodes. Returns the leaves
`(path, size)` and the number of top nodes. -/
partial def cut (B : Nat) (path : List (Nat × Nat)) : Tree → Array (List (Nat × Nat) × Nat) × Nat
  | .mk s kids =>
    if s ≤ B && !path.isEmpty then (#[(path, s)], 0)
    else kids.foldl (fun (acc, top) ((kl, c)) =>
        let (a, b) := cut B (path ++ [kl]) c
        (acc ++ a, top + b)) (#[], 1)

end Cycles

def main (args : List String) : IO Unit := do
  let cn := args[0]!.toNat!
  let cd := args[1]!.toNat!
  if args.length > 2 then
    let B := args[2]!.toNat!
    let X0 := 2 ^ 71 - 1
    let t := Cycles.build X0 cn cd (Cycles.root X0)
    let (leaves, top) := Cycles.cut B [] t
    IO.println s!"total {t.size} top {top} leaves {leaves.size}"
    for (p, sz) in leaves do
      IO.println s!"{sz} {" ".intercalate (p.map fun (k, l) => s!"{k},{l}")}"
    return
  let t0 ← IO.monoMsNow
  let r := Cycles.check (2 ^ 71 - 1) cn cd 64
  let t1 ← IO.monoMsNow
  IO.println s!"c={cn}/{cd}: {r} in {t1 - t0} ms"
