import Cycles.Floor

/-!
# The case-tree checker

An exact-integer version of the prover in `cycles/tsum.py`, written so that the kernel can run
it and `Cycles.Sound` can prove it sound. Fix `X0` and a constant `c = cn / cd`.

For a start `n0`, after `t` steps with `o` odd ones, `2^t T^[t] n0 = 3^o n0 + g` (`affine`).
A prefix is **good** when `3 X0 cd g ≤ cn o 3^o n0`, i.e. when `2^t T^[t] n0 / (3^o n0)`, which
is the product of `1 + 1/(3x)` over the odd members `x` passed, is at most `1 + c o / (3 X0)`.

The checker walks the parity patterns of `n0` block by block (a run of `k ≥ 1` odd steps, then
`l ≥ 1` even ones). A state `St` records the bits pushed so far: their number `M`, the odd count
`K`, the offset `g`, the residue `res` that every `n0` with these bits has modulo `2^M`, and
`v = T^[M] res`. Lower bounds on `n0` come from the floors of `Cycles.Floor` (`need`) and from
the residue (`n0min`). A node is closed when some prefix is good for the smallest `n0` it allows.

As in the Python prover, a node tries, for `k = 1, 2, ...`:
* `evalKlump k`: the run has at least `k` odd steps;
* `evalBlock k 1 false`: the run has exactly `k` (any number of even steps after);
* for `l = 1, 2, ...`: `evalBlock k l false` (at least `l` even steps, `l ≥ 2`), then
  `evalBlock k l true` (exactly `l`), and otherwise the child node for the block `(k, l)`.
-/

namespace Cycles

open Terras

structure St where
  M : ℕ
  K : ℕ
  g : ℕ
  res : ℕ
  v : ℕ
deriving DecidableEq

/-- Push one parity bit `b ∈ {0, 1}`. -/
def push (s : St) (b : ℕ) : St where
  M := s.M + 1
  K := s.K + b
  g := if b = 1 then 3 * s.g + 2 ^ s.M else s.g
  res := if s.v % 2 = b then s.res else s.res + 2 ^ s.M
  v := T (if s.v % 2 = b then s.v else s.v + 3 ^ s.K)

def pushN (s : St) (b : ℕ) : ℕ → St
  | 0 => s
  | j + 1 => push (pushN s b j) b

/-- The least `n0` for which `T^[s.M] n0 ≥ B`. -/
def need (B : ℕ) (s : St) : ℕ := (B * 2 ^ s.M - s.g + 3 ^ s.K - 1) / 3 ^ s.K

/-- The least number `≥ lb` that is `≡ res (mod 2^M)`. -/
def n0min (lb M res : ℕ) : ℕ :=
  if lb ≤ res then res else res + 2 ^ M * ((lb - res + 2 ^ M - 1) / 2 ^ M)

structure Node where
  s : St
  lb : ℕ
  /-- The best cut `(g, o)` seen on the way down. -/
  best : Option (ℕ × ℕ)
deriving DecidableEq

def kmax : ℕ := 400
def lmax : ℕ := 400

section

variable (X0 cn cd : ℕ)

def good (g o n : ℕ) : Bool := decide (3 * X0 * cd * g ≤ cn * o * 3 ^ o * n)

def goodBest : Option (ℕ × ℕ) → ℕ → Bool
  | none, _ => false
  | some (g, o), n => good X0 cn cd g o n

/-- Keep the cut with the smaller `g / (o 3^o)`. -/
def better : Option (ℕ × ℕ) → ℕ → ℕ → Option (ℕ × ℕ)
  | none, g, o => some (g, o)
  | some (g', o'), g, o => if g * 3 ^ o' * o' < g' * 3 ^ o * o then some (g, o) else some (g', o')

/-- The floor for a block start: F2 when at least two even steps follow the run. -/
def bnd (l : ℕ) : ℕ := if 2 ≤ l then 2 * X0 + 3 else X0 + 1

def evalKlump (nd : Node) (k : ℕ) : Bool :=
  let s1 := pushN nd.s 1 k
  let n := n0min (max nd.lb (need (X0 + 1) nd.s)) s1.M s1.res
  goodBest X0 cn cd nd.best n || good X0 cn cd s1.g s1.K n

def evalBlock (nd : Node) (k l : ℕ) (tail : Bool) : Bool :=
  let s2 := pushN (pushN nd.s 1 k) 0 l
  let lb := max (max nd.lb (need (bnd X0 l) nd.s)) (need (X0 + 1) s2)
  let s3 := if tail then push s2 1 else s2
  let n := n0min lb s3.M s3.res
  goodBest X0 cn cd nd.best n || good X0 cn cd s2.g s2.K n

def child (nd : Node) (k l : ℕ) : Node :=
  let s2 := pushN (pushN nd.s 1 k) 0 l
  ⟨s2, max (max nd.lb (need (bnd X0 l) nd.s)) (need (X0 + 1) s2), better nd.best s2.g s2.K⟩

def lLoop (rec : Node → Bool) (nd : Node) (k : ℕ) : ℕ → ℕ → Bool
  | _, 0 => false
  | l, f + 1 =>
    (decide (2 ≤ l) && evalBlock X0 cn cd nd k l false) ||
      ((evalBlock X0 cn cd nd k l true || rec (child X0 nd k l)) && lLoop rec nd k (l + 1) f)

def kLoop (rec : Node → Bool) (nd : Node) : ℕ → ℕ → Bool
  | _, 0 => false
  | k, f + 1 =>
    evalKlump X0 cn cd nd k ||
      ((evalBlock X0 cn cd nd k 1 false || lLoop X0 cn cd rec nd k 1 lmax) &&
        kLoop rec nd (k + 1) f)

def cover : ℕ → Node → Bool
  | 0, _ => false
  | d + 1, nd => kLoop X0 cn cd (cover d) nd 1 kmax

def root : Node := ⟨⟨0, 0, 0, 0, 0⟩, X0 + 1, none⟩

/-- `check X0 cn cd depth`: every odd `n0` is covered, with trees at most `depth` deep. -/
def check (depth : ℕ) : Bool := cover X0 cn cd depth (root X0)

/-! ### Split checks

A large tree is checked in pieces: `coverWith S` is `cover` with the nodes in `S` taken as already
checked, and each node of `S` is checked by `cover` in a separate declaration, so that no single
kernel check holds the whole tree. -/

/-- The node reached from the root by the blocks `(k, l)` of `path`. -/
def sub (path : List (ℕ × ℕ)) : Node :=
  path.foldl (fun nd kl => child X0 nd kl.1 kl.2) (root X0)

/-- `cover`, except that the nodes in `S` count as checked. -/
def coverWith (S : List Node) : ℕ → Node → Bool
  | 0, _ => false
  | d + 1, nd => decide (nd ∈ S) || kLoop X0 cn cd (coverWith S d) nd 1 kmax

end

end Cycles
