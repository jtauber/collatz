import FullBounds
import Four532
set_option Elab.async false
/-! Pass 13 J: every constant in the proof closure of the given theorem whose conclusion (after all
binders) is exactly `∃ i, T^[i] n = 1`, with all binder types; and every constant whose type has a
binder of the 71-bit reachability shape. -/
open Lean Elab Command Meta in
elab "#reach_conclusions " c:ident : command => do
  let env ← getEnv
  let lib (n : Name) : Bool :=
    match env.getModuleIdxFor? n with
    | none => false
    | some i =>
      let r := (env.header.moduleNames[i.toNat]!).getRoot
      r == `Init || r == `Std || r == `Lean || r == `Mathlib || r == `Batteries ||
      r == `Aesop || r == `Qq || r == `Plausible || r == `Lake || r == `ProofWidgets ||
      r == `LeanSearchClient || r == `ImportGraph
  let start ← getConstInfo c.getId
  let mut todo : Array Name := start.type.getUsedConstants
  if let some v := start.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let mut seen : NameSet := {}
  let mut hits : Array Name := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
    hits := hits.push n
  let isReach (e : Expr) : Bool :=
    e.isAppOfArity ``Exists 2 &&
      (match e.appArg! with
       | .lam _ _ b _ => b.isAppOfArity ``Eq 3 && (b.getArg! 2).nat? == some 1 &&
           (b.getArg! 1).isAppOf ``Nat.iterate && ((b.getArg! 1).getArg! 1).isConstOf ``Terras.T
       | _ => false)
  let mut out : Array MessageData := #[]
  let mut n71 : Array Name := #[]
  for n in hits do
    let ci ← getConstInfo n
    let r ← liftTermElabM <| forallTelescope ci.type fun xs body => do
      let mut bs : Array MessageData := #[]
      let mut has71 := false
      for x in xs do
        let d ← x.fvarId!.getDecl
        bs := bs.push m!"({d.userName} : {d.type})"
        let ty71 := (d.type.find? fun e => e.isAppOfArity ``Exists 2).isSome &&
          (d.type.find? fun e => match e with | .lit (.natVal 71) => true | _ => false).isSome &&
          (d.type.find? (·.isConstOf ``Terras.T)).isSome
        if ty71 then has71 := true
      if isReach body then
        return (some m!"REACH-CONCLUSION {n} [{ci.isThm}] binders: {bs.toList} ⊢ {body}", has71)
      else return (none, has71)
    if let some m := r.1 then out := out.push m
    if r.2 then n71 := n71.push n
  logInfo m!"{c.getId}: {hits.size} non-library constants; {out.size} with conclusion exactly ∃ i, T^[i] n = 1"
  for m in out do logInfo m
  let n71s := n71.qsort (·.toString < ·.toString)
  logInfo m!"{c.getId}: constants with a binder mentioning T, ∃ and the literal 71 ({n71s.size}): {n71s.toList}"
#reach_conclusions Suffix.runs_ge_141_at_71
#reach_conclusions Suffix.runs_ge_98_at_38
