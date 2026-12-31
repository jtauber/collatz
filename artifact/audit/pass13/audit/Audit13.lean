import FullBounds
import Four532

/-! Pass 13 audit: statements, axioms, closures for 97/98/140/141 (FullBounds, Four532).
Helpers: pass-12 helper block (pass-11 helpers plus axioms_union and all_axioms) with an updated closure probe list,
plus two pass-13 helpers. -/

open Lean Elab Command Meta in
elab "#same_type " c:ident " : " t:term : command => do
  liftTermElabM do
    let ci ← getConstInfo c.getId
    let e ← Term.elabTerm t none
    Term.synthesizeSyntheticMVarsNoPostponing
    let e ← instantiateMVars e
    let st := ci.type.eqv e
    let dq ← withTransparency .reducible (isDefEq ci.type e)
    let dd ← isDefEq ci.type e
    logInfo m!"{c.getId}: structurally-equal(eqv)={st} reducible-defeq={dq} default-defeq={dd}"

open Lean Elab Command Meta in
elab "#same_type_unfolding " c:ident " [" ns:ident,* "]" " : " t:term : command => do
  liftTermElabM do
    let ci ← getConstInfo c.getId
    let names := ns.getElems.toList.map (·.getId)
    for n in names do discard <| getConstInfo n
    let ty ← deltaExpand ci.type (names.contains ·)
    let ty ← Core.betaReduce ty
    let e ← Term.elabTerm t none
    Term.synthesizeSyntheticMVarsNoPostponing
    let e ← instantiateMVars e
    let st := ty.eqv e
    let dq ← withTransparency .reducible (isDefEq ty e)
    let dd ← isDefEq ci.type e
    logInfo m!"{c.getId} unfolding {names}: structurally-equal(eqv)={st} reducible-defeq={dq} default-defeq(original type)={dd}"
    unless st do logInfo m!"  expanded type was: {ty}"

open Lean Elab Command Meta in
elab "#same_value " c:ident " : " t:term : command => do
  liftTermElabM do
    let ci ← getConstInfo c.getId
    let some v := ci.value? (allowOpaque := true) | throwError "{c.getId} has no value"
    let e ← Term.elabTerm t none
    Term.synthesizeSyntheticMVarsNoPostponing
    let e ← instantiateMVars e
    let st := v.eqv e
    let dq ← withTransparency .reducible (isDefEq v e)
    let dd ← isDefEq v e
    logInfo m!"{c.getId} (body): structurally-equal(eqv)={st} reducible-defeq={dq} default-defeq={dd}"

open Lean Elab Command Meta in
elab "#same_value_unfolding " c:ident " [" ns:ident,* "]" " : " t:term : command => do
  liftTermElabM do
    let ci ← getConstInfo c.getId
    let some v := ci.value? (allowOpaque := true) | throwError "{c.getId} has no value"
    let names := ns.getElems.toList.map (·.getId)
    for n in names do discard <| getConstInfo n
    let v' ← deltaExpand v (names.contains ·)
    let v' ← Core.betaReduce v'
    let e ← Term.elabTerm t none
    Term.synthesizeSyntheticMVarsNoPostponing
    let e ← instantiateMVars e
    let st := v'.eqv e
    let dq ← withTransparency .reducible (isDefEq v' e)
    let dd ← isDefEq v e
    logInfo m!"{c.getId} (body) unfolding {names}: structurally-equal(eqv)={st} reducible-defeq={dq} default-defeq(original body)={dd}"
    unless st do logInfo m!"  expanded body was: {v'}"

open Lean Elab Command Meta in
elab "#binders " c:ident : command => do
  liftTermElabM do
    let ci ← getConstInfo c.getId
    forallTelescope ci.type fun xs body => do
      let mut i : Nat := 0
      for x in xs do
        let d ← x.fvarId!.getDecl
        let bi := match d.binderInfo with
          | .default => "explicit" | .implicit => "implicit" | .strictImplicit => "strict-implicit" | .instImplicit => "inst-implicit"
        logInfo m!"{c.getId} binder {i} ({bi}) {d.userName} : {d.type}"
        i := i + 1
      logInfo m!"{c.getId} conclusion : {body}"

open Lean Elab Command Meta in
/-- Print the module that declares a constant. -/
elab "#module_of " c:ident : command => do
  let env ← getEnv
  let n := c.getId
  let some _ := env.find? n | throwError "unknown {n}"
  let m := match env.getModuleIdxFor? n with
    | some i => env.header.moduleNames[i.toNat]!
    | none => `current
  logInfo m!"{n} declared in module {m}"

open Lean Elab Command Meta in
/-- Concrete cap facts used by a proof: theorems in the proof closure whose type is not a
Pi-type and mentions `RunBridge.Cap` or `TripleCheck.Upper`. -/
elab "#cap_facts " c:ident : command => do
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
  let mut facts : Array (Name × String × Name) := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    let ty := ci.type
    let mentions := (ty.find? (fun e => e.isConstOf ``RunBridge.Cap || e.isConstOf ``TripleCheck.Upper)).isSome
    if mentions && !ty.isForall then
      let kind := match ci with
        | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def"
        | .opaqueInfo _ => "opaque" | _ => "other"
      let modn := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      facts := facts.push (n, kind, modn)
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let sortedFacts := facts.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"{c.getId} cap facts in proof closure: {sortedFacts.size}"
  for (n, k, mn) in sortedFacts do
    let ci ← getConstInfo n
    logInfo m!"  [{k} @{mn}] {n} : {ci.type}"


open Lean Elab Command Meta in
/-- Every constant in the proof closure of `c` whose type is not a Pi-type and mentions one
of the listed constants (concrete certified facts, e.g. tables and caps), with its kind. -/
elab "#facts_mentioning " c:ident " [" ns:ident,* "]" : command => do
  let env ← getEnv
  let targets := ns.getElems.toList.map (·.getId)
  for n in targets do discard <| getConstInfo n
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
  let mut facts : Array (Name × String × Name) := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    let ty := ci.type
    let mentions := (ty.find? (fun e => targets.any e.isConstOf)).isSome
    if mentions && !ty.isForall then
      let kind := match ci with
        | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def"
        | .opaqueInfo _ => "opaque" | _ => "other"
      let modn := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      facts := facts.push (n, kind, modn)
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let sortedFacts := facts.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"{c.getId} facts mentioning {targets}: {sortedFacts.size}"
  for (n, k, mn) in sortedFacts do
    let ci ← getConstInfo n
    logInfo m!"  [{k} @{mn}] {n} : {ci.type}"


open Lean Elab Command Meta in
/-- Every constant in the environment whose last name component is one of the protected
names, with its module (pass-8 list extended with the band and hypothesis names). -/
elab "#same_last_names" : command => do
  let env ← getEnv
  let targets : List String := ["T", "runs", "start", "klen", "Unreachable", "Cap", "count",
    "rise", "valley", "Common", "reach_38", "FiveCut", "Five123", "Revised", "RevisedWith",
    "CutData", "outlier", "Five74", "highFive", "highFive_check", "Escape3", "Span",
    "GroupCleared", "NoWord76", "NoWord77", "Lands122", "LandsOn", "reach_71", "reach71",
    "Plan", "tableOK", "row", "ok", "Height", "arcBound", "fast", "stage12", "twelve", "limit",
    "lastLimit", "exitHeight", "lastHeight", "Fine", "Envelope", "TwoTests", "ProfileTest",
    "nextFive", "oneMore", "afterThree", "power", "inv", "mask", "peel", "sound"]
  let hits := env.constants.fold (init := (#[] : Array (Name × Name))) fun acc n _ =>
    match n with
    | .str _ s =>
      if targets.contains s then
        let m := match env.getModuleIdxFor? n with
          | some i => env.header.moduleNames[i.toNat]!
          | none => `current
        acc.push (n, m)
      else acc
    | _ => acc
  let hits := hits.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"constants whose last component is a protected name ({hits.size}): {hits.toList}"

open Lean Elab Command Meta in
/-- Modules in the environment whose root is not a known local/terras/library root, and any
constant whose root namespace is `Collatz` (the duyvt6663 code). -/
elab "#foreign_check" : command => do
  let env ← getEnv
  let mods := env.header.moduleNames.toList
  let roots := mods.map (·.getRoot) |>.eraseDups
  let has (s : String) (n : Name) := (n.toString.splitOn s).length > 1
  let suspicious := mods.filter fun m => m.getRoot == `Collatz || has "MCycles" m || has "FourRise" m ||
    has "RiseCap" m || has "Capacity" m || has "duyvt" m || has "external433" m || has "CapCheck" m || has "CapJoin" m
  let perMod := env.constants.fold (init := (∅ : Std.HashMap Name Nat)) fun acc n _ =>
    if n.getRoot == `Collatz then
      let m := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      acc.insert m (acc.getD m 0 + 1)
    else acc
  let pm := perMod.toList.toArray.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"imported modules: {mods.length}; module roots: {roots}"
  logInfo m!"modules named like the duyvt6663 code (Collatz.*, MCycles, FourRise, RiseCap, Capacity, external433, CapCheck, CapJoin): {suspicious}"
  logInfo m!"constants with root namespace Collatz, by declaring module: {pm.toList}"

open Lean Elab Command Meta in
/-- pass-8 closure walker plus pass-9 markers: presence of each hypothesis-like constant, the
modules contributing constants, and all reach-shaped constants. -/
elab "#closure " c:ident m:ident : command => do
  let env ← getEnv
  let lib (n : Name) : Bool :=
    match env.getModuleIdxFor? n with
    | none => false
    | some i =>
      let mn := env.header.moduleNames[i.toNat]!
      let r := mn.getRoot
      r == `Init || r == `Std || r == `Lean || r == `Mathlib || r == `Batteries ||
      r == `Aesop || r == `Qq || r == `Plausible || r == `Lake || r == `ProofWidgets ||
      r == `LeanSearchClient || r == `ImportGraph
  let proofMode := m.getId == `proof
  let start ← getConstInfo c.getId
  let mut todo : Array Name := start.type.getUsedConstants
  if proofMode then
    if let some v := start.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let mut seen : NameSet := {}
  let mut out : Array (Name × Name) := #[]
  let mut opaques : Array Name := #[]
  let mut axs : Array Name := #[]
  let mut reachShaped : Array Name := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    let modn := match env.getModuleIdxFor? n with
      | some i => env.header.moduleNames[i.toNat]!
      | none => `current
    out := out.push (n, modn)
    let ty := ci.type
    if (ty.find? (·.isConstOf ``Terras.T)).isSome && (ty.find? (·.isConstOf ``Exists)).isSome then
      reachShaped := reachShaped.push n
    todo := todo ++ ci.type.getUsedConstants
    match ci with
    | .defnInfo d => todo := todo ++ d.value.getUsedConstants
    | .thmInfo t => if proofMode then todo := todo ++ t.value.getUsedConstants
    | .opaqueInfo o => opaques := opaques.push n; todo := todo ++ o.value.getUsedConstants
    | .axiomInfo _ => axs := axs.push n; logInfo m!"AXIOM in closure: {n}"
    | _ => pure ()
  let mods := (out.map (·.2)).toList.eraseDups
  let has (s : String) (n : Name) := (n.toString.splitOn s).length > 1
  let reachy := out.filter fun (n,_) => has "reach" n || has "Reach" n
  let capy := out.filter fun (n,_) => has "Cap" n || has "Common" n
  let fivey := out.filter fun (n,_) => has "Five" n || has "five" n || has "highFive" n
  let wordy := out.filter fun (n,_) => has "NoWord" n || has "wordHit" n || has "Lands" n
  let collatzMods := (out.filter fun (n,_) => n.getRoot == `Collatz).map (·.2) |>.toList.eraseDups
  let collatzN := (out.filter fun (n,_) => n.getRoot == `Collatz).size
  let tag := m!"{c.getId} [{m.getId}]"
  logInfo m!"{tag} non-library constants: {out.size}; modules ({mods.length}): {mods}"
  logInfo m!"{tag} axioms (axiomInfo) in closure: {axs}"
  logInfo m!"{tag} names containing reach/Reach: {reachy.map (·.1)}"
  logInfo m!"{tag} names containing Cap/Common: {capy.map (·.1)}"
  logInfo m!"{tag} names containing Five/five/highFive: {fivey.map (·.1)}"
  logInfo m!"{tag} names containing NoWord/wordHit/Lands: {wordy.map (·.1)}"
  logInfo m!"{tag} Collatz-rooted constants: {collatzN}, declared in modules {collatzMods}"
  let probe : List Name := [`RunBridge.Cap, `RunBridge.count, `Collatz.FourRise.Cap, `Collatz.FourRise.steps,
    `Trade.four125, `Trade.four203, `Trade.four333, `Trade.four532, `Trade.relaxed532, `Trade.four852,
    `Trade.pair858_steps, `Pair858.upper, `Pair858.check, `FiveTile.cap2_of_checkPair, `FullModulus.checkPair,
    `Collatz.FourRise.cap125, `Collatz.FourRise.cap203, `Collatz.FourRise.Dyadic.Run333.complete,
    `Collatz.FourRise.Dyadic.Run532.complete, `Collatz.FourRise.Dyadic.Run852.complete_of_pair,
    `Collatz.FourRise.PureBridge.soundMin, `Trade.count_steps, `Trade.toCap,
    `Suffix.two_more_of_532_852, `Suffix.two_more_of_trade, `Suffix.one_more_of_532,
    `Suffix.twelve_at_122, `Trade.firstTwelve, `Trade.early18, `Trade.early19, `Trade.early20,
    `Trade.sharp20, `Trade.shifted, `Trade.Plan, `Five74Cert.five74, `RunBridge.Five74,
    `RunBridge.FiveCut, `RunBridge.Five123, `RunBridge.Common, `Cycles.reach_38,
    `Continuation.reaches_one, `Suffix.runs_ge_96_at_38, `Suffix.runs_ge_139_at_71,
    `Suffix.runs_ge_97_at_38, `Suffix.runs_ge_140_at_71, `Suffix.runs_ge_98_at_38,
    `Suffix.runs_ge_141_at_71, `Suffix.runs_ge_92_at_38, `Suffix.runs_ge_135_at_71,
    `Caps905.upper, `Trade.relaxed532]
  for p in probe do
    logInfo m!"{tag} contains {p} = {seen.contains p}"
  logInfo m!"{tag} opaque constants: {opaques}"
  logInfo m!"{tag} reach-shaped constants (type has Terras.T and Exists): {reachShaped.size}"
  for n in reachShaped do
    let ci ← getConstInfo n
    logInfo m!"  reach-shaped {n} : {ci.type}"
  if !proofMode then
    logInfo m!"{tag} all non-library constants: {out.map (·.1)}"

open Lean Elab Command Meta in
/-- Constants in the proof closure of `c` whose type contains the natural-number literal `k`
(raw literal or `OfNat.ofNat _ k _`), with kind and type. -/
elab "#literal_scan " c:ident k:num : command => do
  let env ← getEnv
  let lit := k.getNat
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
  let mut hits : Array (Name × String × Name) := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    let isLit (e : Expr) : Bool := match e with
      | .lit (.natVal v) => v == lit
      | _ => false
    if (ci.type.find? isLit).isSome then
      let kind := match ci with
        | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def"
        | .opaqueInfo _ => "opaque" | _ => "other"
      let modn := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      hits := hits.push (n, kind, modn)
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let sortedHits := hits.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"{c.getId}: constants in proof closure whose type contains literal {lit}: {sortedHits.size}"
  for (n, kd, mn) in sortedHits do
    let ci ← getConstInfo n
    logInfo m!"  [{kd} @{mn}] {n} : {ci.type}"

open Lean Elab Command Meta in
/-- For every non-library constant reachable from `c` through types and definition bodies,
print name, module, and structural hashes of type and value (pass-7 #fingerprint, unchanged). -/
elab "#fingerprint " c:ident : command => do
  let env ← getEnv
  let lib (n : Name) : Bool :=
    match env.getModuleIdxFor? n with
    | none => false
    | some i =>
      let mn := env.header.moduleNames[i.toNat]!
      let r := mn.getRoot
      r == `Init || r == `Std || r == `Lean || r == `Mathlib || r == `Batteries ||
      r == `Aesop || r == `Qq || r == `Plausible || r == `Lake || r == `ProofWidgets ||
      r == `LeanSearchClient || r == `ImportGraph
  let mut todo : Array Name := #[c.getId]
  let mut seen : NameSet := {}
  let mut lines : Array String := #[]
  let mut libs : NameSet := {}
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then libs := libs.insert n; continue
    let some ci := env.find? n | continue
    let modn := match env.getModuleIdxFor? n with
      | some i => env.header.moduleNames[i.toNat]!
      | none => `current
    let vh := match ci.value? (allowOpaque := true) with
      | some v => toString v.hash
      | none => "-"
    lines := lines.push s!"{n} @{modn} type#{ci.type.hash} value#{vh} levels={ci.levelParams}"
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then
      if !ci.isThm then todo := todo ++ v.getUsedConstants
  let sorted := lines.qsort (· < ·)
  logInfo m!"FINGERPRINT {c.getId}: {sorted.size} non-library constants"
  for l in sorted do logInfo m!"  {l}"
  let ls := libs.toList.map toString |>.toArray.qsort (· < ·)
  logInfo m!"FINGERPRINT {c.getId}: library constants referenced: {ls.toList}"


open Lean Elab Command Meta in
/-- Pass 11: axioms of every constant declared in module `M` (theorems, definitions, everything),
via `collectAxiomsCore`, reporting unresolved (body-not-loaded) dependencies too. Prints a summary
line and every constant whose axioms are not a subset of {propext, Classical.choice, Quot.sound},
and every axiom declared in `M`. -/
elab "#axioms_of_module " m:ident : command => do
  let env ← getEnv
  let some idx := env.getModuleIdx? m.getId | throwError "no module {m.getId}"
  let names := env.header.moduleData[idx.toNat]!.constNames
  let std : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut nThm : Nat := 0
  let mut nDef : Nat := 0
  let mut nAx : Nat := 0
  let mut nOther : Nat := 0
  let mut nStd : Nat := 0
  let mut bad : Array (Name × Array Name × Array Name) := #[]
  let mut used : NameSet := {}
  for c in names do
    let some ci := env.find? c | continue
    match ci with
    | .thmInfo _ => nThm := nThm + 1
    | .defnInfo _ => nDef := nDef + 1
    | .axiomInfo _ =>
      nAx := nAx + 1
      logInfo m!"AXIOM DECLARED in {m.getId}: {c}"
    | _ => nOther := nOther + 1
    let r ← collectAxiomsCore c
    for a in r.axioms do used := used.insert a
    if r.axioms.all (std.contains ·) && r.unresolved.isEmpty then nStd := nStd + 1
    else bad := bad.push (c, r.axioms, r.unresolved)
  logInfo m!"AXIOMS-OF-MODULE {m.getId}: constants={names.size} theorems={nThm} defs={nDef} axioms={nAx} other={nOther}; standard-or-none={nStd}; NONSTANDARD={bad.size}; union of axioms used={used.toList}"
  for (c, a, u) in bad do
    logInfo m!"  NONSTANDARD {c}: axioms={a} unresolved={u}"

open Lean Elab Command Meta in
/-- Pass 11: every constant in the proof closure of `c` whose *conclusion* (after all leading
binders) mentions `Terras.T` and `Exists` (reach-shaped producers), with how many of its binders are
themselves reach-shaped (i.e. it consumes a reach hypothesis). -/
elab "#reach_producers " c:ident : command => do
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
  let mut out : Array String := #[]
  for n in hits do
    let ci ← getConstInfo n
    let res ← liftTermElabM <| forallTelescope ci.type fun xs body => do
      let reachy (e : Expr) : Bool := (e.find? (·.isConstOf ``Terras.T)).isSome && (e.find? (·.isConstOf ``Exists)).isSome
      if reachy body then
        let mut k : Nat := 0
        for x in xs do
          let d ← x.fvarId!.getDecl
          if reachy d.type then k := k + 1
        let kind := match ci with
          | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def" | _ => "other"
        let modn := match env.getModuleIdxFor? n with
          | some i => env.header.moduleNames[i.toNat]!
          | none => `current
        let toOne (e : Expr) : Bool := (e.find? fun f => f.isAppOfArity ``Eq 3 && (f.getArg! 2).nat? == some 1 &&
          ((f.getArg! 1).find? (·.isConstOf ``Terras.T)).isSome).isSome
        let mut k1 : Nat := 0
        for x in xs do
          let d ← x.fvarId!.getDecl
          if reachy d.type && toOne d.type then k1 := k1 + 1
        return some s!"[{kind} @{modn}] {n} (binders={xs.size}, reach-shaped binders={k}, conclusion-says-T^[i]_=1={toOne body}, binders-saying-T^[i]_=1={k1})"
      else return none
    if let some s := res then out := out.push s
  let sorted := out.qsort (· < ·)
  logInfo m!"{c.getId}: constants in proof closure with reach-shaped conclusion: {sorted.size}"
  for s in sorted do logInfo m!"  {s}"

open Lean Elab Command Meta in
/-- Pass 11: all non-library constants in the environment whose type is `Expr.eqv` to the given
term, or (for those mentioning `Cycles.runs`) reducible-defeq to it. -/
elab "#find_type " t:term : command => do
  let env ← getEnv
  let lib (n : Name) : Bool :=
    match env.getModuleIdxFor? n with
    | none => false
    | some i =>
      let r := (env.header.moduleNames[i.toNat]!).getRoot
      r == `Init || r == `Std || r == `Lean || r == `Mathlib || r == `Batteries ||
      r == `Aesop || r == `Qq || r == `Plausible || r == `Lake || r == `ProofWidgets ||
      r == `LeanSearchClient || r == `ImportGraph
  liftTermElabM do
    let e ← Term.elabTerm t none
    Term.synthesizeSyntheticMVarsNoPostponing
    let e ← instantiateMVars e
    let cands := env.constants.fold (init := (#[] : Array Name)) fun acc n ci =>
      if lib n then acc else
      if (ci.type.find? (·.isConstOf ``Cycles.runs)).isSome || ci.type.eqv e then acc.push n else acc
    let mut hits : Array Name := #[]
    for n in cands do
      let ci ← getConstInfo n
      if ci.type.eqv e then hits := hits.push n
      else if ← withTransparency .reducible (withNewMCtxDepth (isDefEq ci.type e)) then hits := hits.push n
    let sorted := hits.qsort (·.toString < ·.toString)
    logInfo m!"FIND_TYPE: {cands.size} candidate constants mentioning Cycles.runs; matches: {sorted.toList}"

open Lean Elab Command Meta in
/-- Pass 11: kind and module of each listed constant. -/
elab "#kinds " ns:ident* : command => do
  let env ← getEnv
  for n in ns do
    let ci ← getConstInfo n.getId
    let kind := match ci with
      | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def"
      | .opaqueInfo _ => "opaque" | .inductInfo _ => "inductive" | .ctorInfo _ => "constructor"
      | .recInfo _ => "recursor" | .quotInfo _ => "quot"
    let modn := match env.getModuleIdxFor? n.getId with
      | some i => env.header.moduleNames[i.toNat]!
      | none => `current
    logInfo m!"KIND {n.getId}: {kind} @{modn}"

open Lean Elab Command Meta in
/-- Every constant in the proof closure of `c` whose type is not a Pi-type and mentions one
of the listed constants (concrete certified facts, e.g. tables and caps), with its kind. -/
elab "#facts_mentioning_opt " c:ident " [" ns:ident,* "]" : command => do
  let env ← getEnv
  let all := ns.getElems.toList.map (·.getId)
  let targets := all.filter fun n => (env.find? n).isSome
  let missing := all.filter fun n => (env.find? n).isNone
  unless missing.isEmpty do logInfo m!"{c.getId} facts_mentioning_opt: names absent from this environment (skipped): {missing}"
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
  let mut facts : Array (Name × String × Name) := #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if lib n then continue
    let some ci := env.find? n | continue
    let ty := ci.type
    let mentions := (ty.find? (fun e => targets.any e.isConstOf)).isSome
    if mentions && !ty.isForall then
      let kind := match ci with
        | .thmInfo _ => "theorem" | .axiomInfo _ => "AXIOM" | .defnInfo _ => "def"
        | .opaqueInfo _ => "opaque" | _ => "other"
      let modn := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      facts := facts.push (n, kind, modn)
    todo := todo ++ ci.type.getUsedConstants
    if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  let sortedFacts := facts.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"{c.getId} facts mentioning {targets}: {sortedFacts.size}"
  for (n, k, mn) in sortedFacts do
    let ci ← getConstInfo n
    logInfo m!"  [{k} @{mn}] {n} : {ci.type}"



open Lean Elab Command Meta in
/-- Pass 11: replace every raw literal `a` by `b` in the type of `c1` and compare with the type of
`c2` (Expr.eqv), to show two headline statements differ only in that number. -/
elab "#same_type_mod_lit " c1:ident c2:ident a:num b:num : command => do
  let t1 := (← getConstInfo c1.getId).type
  let t2 := (← getConstInfo c2.getId).type
  let av := a.getNat
  let bv := b.getNat
  let t1' := t1.replace fun e => match e with
    | .lit (.natVal v) => if v == av then some (.lit (.natVal bv)) else none
    | _ => none
  logInfo m!"SAME_TYPE_MOD_LIT {c1.getId}[{av}↦{bv}] vs {c2.getId}: eqv={t1'.eqv t2}; (types differ before replacement: {!(t1.eqv t2)})"

open Lean Elab Command Meta in
/-- Pass 12: one shared traversal (types, values, inductive constructors) from every constant
declared in the listed modules; reports every axiom reached and any unresolved name. -/
elab "#axioms_union " ms:ident* : command => do
  let env ← getEnv
  let mut todo : Array Name := #[]
  let mut nconst : Nat := 0
  for m in ms do
    let some idx := env.getModuleIdx? m.getId | throwError "no module {m.getId}"
    let names := env.header.moduleData[idx.toNat]!.constNames
    nconst := nconst + names.size
    todo := todo ++ names
  let mut seen : NameSet := {}
  let mut axs : NameSet := {}
  let mut missing : NameSet := {}
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    match env.find? n with
    | none => missing := missing.insert n
    | some ci =>
      if let .axiomInfo _ := ci then axs := axs.insert n
      if let .inductInfo i := ci then todo := todo ++ i.ctors.toArray
      todo := todo ++ ci.type.getUsedConstants
      if let some v := ci.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
  logInfo m!"AXIOMS-UNION over {ms.size} modules ({nconst} constants declared): visited {seen.size} constants; axioms reached = {axs.toList}; unresolved = {missing.toList}"

open Lean Elab Command Meta in
/-- Pass 12: every axiom in the whole environment, with its declaring module. -/
elab "#all_axioms" : command => do
  let env ← getEnv
  let hits := env.constants.fold (init := (#[] : Array (Name × Name))) fun acc n ci =>
    match ci with
    | .axiomInfo _ =>
      let m := match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]!
        | none => `current
      acc.push (n, m)
    | _ => acc
  let hits := hits.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"ALL AXIOMS in environment ({hits.size}): {hits.toList}"


open Lean Elab Command Meta in
/-- Pass 13: for the constants declared in the listed modules, counts by root namespace (private
names mapped to their user names), every constant whose root is not `Collatz`, and every constant
whose last component is a protected name. -/
elab "#module_names_report " ms:ident* : command => do
  let env ← getEnv
  let prot : List String := ["T", "runs", "enters", "Cap", "count", "steps", "rise", "valley",
    "next", "Plan", "reach_38", "Five74", "iterate", "upper", "check", "complete",
    "complete_of_pair", "four125", "four203", "four333", "four532", "four852", "relaxed532",
    "pair858_steps", "count_steps", "toCap", "Done", "PureDone", "Front", "Block", "LongPrefix",
    "runs_ge_97_at_38", "runs_ge_98_at_38", "runs_ge_140_at_71", "runs_ge_141_at_71",
    "two_more_of_532_852", "one_more_of_532", "soundMin", "checkPair", "cap2_of_checkPair"]
  let mut byRoot : Std.HashMap Name Nat := {}
  let mut nonCollatz : Array Name := #[]
  let mut protHits : Array (Name × Name) := #[]
  let mut total : Nat := 0
  for m in ms do
    let some idx := env.getModuleIdx? m.getId | throwError "no module {m.getId}"
    for c in env.header.moduleData[idx.toNat]!.constNames do
      total := total + 1
      let c' := (privateToUserName? c).getD c
      let r := c'.getRoot
      byRoot := byRoot.insert r (byRoot.getD r 0 + 1)
      if r != `Collatz then nonCollatz := nonCollatz.push c
      match c' with
      | .str _ s => if prot.contains s then protHits := protHits.push (c, m.getId)
      | _ => pure ()
  let roots := byRoot.toList.toArray.qsort (fun a b => a.1.toString < b.1.toString)
  logInfo m!"MODULE-NAMES over {ms.size} modules: {total} constants; by root namespace: {roots.toList}"
  logInfo m!"MODULE-NAMES non-Collatz constants ({nonCollatz.size}): {nonCollatz.toList}"
  logInfo m!"MODULE-NAMES constants whose last component is protected ({protHits.size}):"
  for (c, m) in protHits do
    let ci ← getConstInfo c
    logInfo m!"  {c} @{m} : {ci.type}"

open Lean Elab Command Meta in
/-- Pass 13: how many constants each listed module declares that are theorems produced by the
window builders (last component `partN`, `dirN`, `partN_atK`, `dirN_atK`, `directory*`), with
their type heads, so the emitted statement shapes can be checked. -/
elab "#builder_outputs " ms:ident* : command => do
  let env ← getEnv
  let mut heads : Std.HashMap String Nat := {}
  let mut n : Nat := 0
  let mut nonThm : Array Name := #[]
  for m in ms do
    let some idx := env.getModuleIdx? m.getId | throwError "no module {m.getId}"
    for c in env.header.moduleData[idx.toNat]!.constNames do
      let c' := (privateToUserName? c).getD c
      match c' with
      | .str _ s =>
        if s.startsWith "part" || s.startsWith "dir" || s.startsWith "directory" then
          n := n + 1
          let ci ← getConstInfo c
          unless ci.isThm do nonThm := nonThm.push c
          let h := match ci.type.getAppFn with
            | .const k _ => k.toString
            | _ => "other"
          heads := heads.insert h (heads.getD h 0 + 1)
      | _ => pure ()
  logInfo m!"BUILDER-OUTPUTS over {ms.size} modules: {n} part/dir/directory constants; type heads {heads.toList}; non-theorems {nonThm.toList}"

/-! ## G. Headline statements restated from scratch. -/

section
open Terras Cycles
/-- Exactly the audited shape, with T and runs resolved through open Terras Cycles. -/
theorem Audit13.t97 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  Suffix.runs_ge_97_at_38 hx hp hc hnt
theorem Audit13.t98 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  Suffix.runs_ge_98_at_38 hx hp hc hnt
theorem Audit13.t140 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 140 ≤ runs p x :=
  Suffix.runs_ge_140_at_71 hx hp hc hreach hnt
theorem Audit13.t141 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  Suffix.runs_ge_141_at_71 hx hp hc hreach hnt
/-- Astra's restatement of the reachability premise as 0 < m < 2^71, derived from ours. -/
theorem Audit13.t141_lt {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 0 < m → m < 2^71 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  Audit13.t141 hx hp hc (fun m h1 h2 => hreach m (by omega) (by
    have : (0:ℕ) < 2^71 := Nat.two_pow_pos 71
    omega)) hnt
theorem Audit13.reach_forms_equiv :
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) ↔ (∀ m, 0 < m → m < 2^71 → ∃ i, T^[i] m = 1) := by
  have : (0:ℕ) < 2^71 := Nat.two_pow_pos 71
  constructor
  · intro h m h1 h2; exact h m (by omega) (by omega)
  · intro h m h1 h2; exact h m (by omega) (by omega)
end

/-- The same, written without any open, with Nat.iterate spelled out. -/
theorem Audit13.t98x {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Nat.iterate Terras.T p x = x) (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) :
    98 ≤ Cycles.runs p x :=
  Suffix.runs_ge_98_at_38 hx hp hc hnt
theorem Audit13.t141x {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Nat.iterate Terras.T p x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1)
    (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) : 141 ≤ Cycles.runs p x :=
  Suffix.runs_ge_141_at_71 hx hp hc hreach hnt

#check @Suffix.runs_ge_97_at_38
#check @Suffix.runs_ge_98_at_38
#check @Suffix.runs_ge_140_at_71
#check @Suffix.runs_ge_141_at_71
#binders Suffix.runs_ge_98_at_38
#binders Suffix.runs_ge_141_at_71
#binders Audit13.t98
#binders Audit13.t141
#module_of Suffix.runs_ge_97_at_38
#module_of Suffix.runs_ge_98_at_38
#module_of Suffix.runs_ge_140_at_71
#module_of Suffix.runs_ge_141_at_71
#kinds Suffix.runs_ge_97_at_38 Suffix.runs_ge_98_at_38 Suffix.runs_ge_140_at_71 Suffix.runs_ge_141_at_71 Audit13.t97 Audit13.t98 Audit13.t140 Audit13.t141
-- each project theorem against the explicit headline type
#same_type Suffix.runs_ge_98_at_38 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 98 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_141_at_71 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 141 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_97_at_38 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 97 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_140_at_71 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 140 ≤ Cycles.runs p x
#same_type Audit13.t98 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 98 ≤ Cycles.runs p x
#same_type Audit13.t141 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 141 ≤ Cycles.runs p x
-- my restatements are structurally identical to the project theorems
#same_type_mod_lit Suffix.runs_ge_98_at_38 Audit13.t98 98 98
#same_type_mod_lit Suffix.runs_ge_141_at_71 Audit13.t141 141 141
#same_type_mod_lit Suffix.runs_ge_97_at_38 Audit13.t97 97 97
#same_type_mod_lit Suffix.runs_ge_140_at_71 Audit13.t140 140 140
-- and equal, up to the one numeral, to the audited pass-10/11 92/135 headlines and the pass-12 96/139 headlines
#same_type_mod_lit Suffix.runs_ge_92_at_38 Audit13.t98 92 98
#same_type_mod_lit Suffix.runs_ge_135_at_71 Audit13.t141 135 141
#same_type_mod_lit Suffix.runs_ge_92_at_38 Audit13.t97 92 97
#same_type_mod_lit Suffix.runs_ge_135_at_71 Audit13.t140 135 140
#same_type_mod_lit Suffix.runs_ge_96_at_38 Suffix.runs_ge_98_at_38 96 98
#same_type_mod_lit Suffix.runs_ge_139_at_71 Suffix.runs_ge_141_at_71 139 141
#same_type_mod_lit Suffix.runs_ge_92_at_38 Suffix.runs_ge_98_at_38 92 98
#same_type_mod_lit Suffix.runs_ge_135_at_71 Suffix.runs_ge_141_at_71 135 141
#module_of Suffix.runs_ge_92_at_38
#module_of Suffix.runs_ge_135_at_71
set_option pp.all true in
#check @Audit13.t98
set_option pp.all true in
#check @Audit13.t141
set_option pp.all true in
#check @Suffix.runs_ge_92_at_38
set_option pp.fullNames true in
#check @Audit13.t98

/-! ## Definitions of the objects in the statements. -/
#print Terras.T
#print Cycles.enters
#print Cycles.runs
#print Nat.iterate
#module_of Terras.T
#module_of Cycles.enters
#module_of Cycles.runs
#module_of Nat.iterate
#kinds Terras.T Cycles.enters Cycles.runs
#same_value Terras.T : fun n : ℕ => if n % 2 = 0 then n / 2 else (3 * n + 1) / 2
example (n : ℕ) : Terras.T n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl
example (z : ℕ) : Cycles.enters z = if z % 2 = 0 ∧ Terras.T z % 2 = 1 then 1 else 0 := rfl
example (y : ℕ) : Cycles.runs 0 y = 0 := rfl
example (t y : ℕ) : Cycles.runs (t+1) y = Cycles.runs t y + Cycles.enters (Nat.iterate Terras.T t y) := rfl
-- sanity: the trivial cycle 1 -> 2 -> 1 has period 2 and one run, and is excluded only by hnt
example : Nat.iterate Terras.T 2 1 = 1 := by decide
example : Cycles.runs 2 1 = 1 := by decide
#fingerprint Terras.T
#fingerprint Cycles.runs

/-! ## Bridges, caps and their kinds. -/
#print RunBridge.Cap
#print RunBridge.count
#print Collatz.FourRise.Cap
#print Collatz.FourRise.steps
#print Collatz.FourRise.rise
#print Collatz.FourRise.next
#print FullModulus.checkPair
#module_of RunBridge.Cap
#module_of Collatz.FourRise.Cap
#check @Collatz.FourRise.PureBridge.soundMin
#check @Collatz.FourRise.Dyadic.Run852.complete_of_pair
#check @FiveTile.cap2_of_checkPair
#same_type Trade.four532 : RunBridge.Cap 4 532 554
#same_type Trade.relaxed532 : RunBridge.Cap 4 532 632
#same_type Trade.four852 : RunBridge.Cap 4 852 879
#same_type Trade.pair858_steps : ∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 → Collatz.FourRise.steps 2 z ≤ 867
#same_type Pair858.upper : RunBridge.Cap 2 858 867
#same_type Pair858.check : FullModulus.checkPair 858 868 = true
#same_type Collatz.FourRise.Dyadic.Run532.complete : Collatz.FourRise.Cap 532 554
#same_type Collatz.FourRise.Dyadic.Run852.complete_of_pair :
    (∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 → Collatz.FourRise.steps 2 z ≤ 867) → Collatz.FourRise.Cap 852 879
#same_type FiveTile.cap2_of_checkPair : ∀ {B P2 : ℕ}, FullModulus.checkPair B (P2 + 1) = true → RunBridge.Cap 2 B P2
#same_type Trade.four125 : RunBridge.Cap 4 125 144
#same_type Trade.four203 : RunBridge.Cap 4 203 223
#same_type Trade.four333 : RunBridge.Cap 4 333 354
#same_type Trade.count_steps : ∀ r x : ℕ, RunBridge.count r x = Collatz.FourRise.steps r x
#same_type Trade.toCap : ∀ {B P : ℕ}, Collatz.FourRise.Cap B P → RunBridge.Cap 4 B P
#same_type Suffix.two_more_of_532_852 : RunBridge.Cap 4 532 554 → RunBridge.Cap 4 852 879 →
    ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x → (∀ i, Nat.iterate Terras.T i x ≠ 1) →
    98 ≤ Cycles.runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) → 141 ≤ Cycles.runs p x)
#same_type Suffix.one_more_of_532 : RunBridge.Cap 4 532 632 →
    ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x → (∀ i, Nat.iterate Terras.T i x ≠ 1) →
    97 ≤ Cycles.runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) → 140 ≤ Cycles.runs p x)
#same_value Trade.four852 : Trade.toCap (Collatz.FourRise.Dyadic.Run852.complete_of_pair Trade.pair858_steps)
#same_value Trade.four532 : Trade.toCap Collatz.FourRise.Dyadic.Run532.complete
#same_value Pair858.upper : FiveTile.cap2_of_checkPair Pair858.check
#same_value Suffix.runs_ge_98_at_38 : fun {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : Nat.iterate Terras.T p x = x)
    (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) =>
    (Suffix.two_more_of_532_852 Trade.four532 Trade.four852 hx hp hc hnt).1
#same_value Suffix.runs_ge_141_at_71 : fun {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : Nat.iterate Terras.T p x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1)
    (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) =>
    (Suffix.two_more_of_532_852 Trade.four532 Trade.four852 hx hp hc hnt).2 hreach
#print Trade.pair858_steps
#kinds Trade.four125 Trade.four203 Trade.four333 Trade.four532 Trade.relaxed532 Trade.four852 Trade.pair858_steps Pair858.upper Pair858.check Collatz.FourRise.cap125 Collatz.FourRise.cap203 Collatz.FourRise.Dyadic.Run333.complete Collatz.FourRise.Dyadic.Run532.complete Collatz.FourRise.Dyadic.Run852.complete_of_pair Collatz.FourRise.PureBridge.soundMin Five74Cert.five74 Suffix.two_more_of_532_852 Suffix.two_more_of_trade Suffix.one_more_of_532 Trade.count_steps Trade.toCap FiveTile.cap2_of_checkPair Cycles.reach_38 Continuation.reaches_one
example (B P : ℕ) : RunBridge.Cap 4 B P ↔ Collatz.FourRise.Cap B P := by
  unfold RunBridge.Cap Collatz.FourRise.Cap
  simp only [Trade.count_steps]
example (B P : ℕ) : RunBridge.Cap 2 B P ↔ (∀ z : ℕ, z % 2 = 1 → z < 2 ^ B → Collatz.FourRise.steps 2 z ≤ P) := by
  unfold RunBridge.Cap
  simp only [Trade.count_steps]

/-! ## H. Axioms. -/
#print axioms Audit13.t97
#print axioms Audit13.t98
#print axioms Audit13.t140
#print axioms Audit13.t141
#print axioms Audit13.t141_lt
#print axioms Audit13.t98x
#print axioms Audit13.t141x
#print axioms Suffix.runs_ge_97_at_38
#print axioms Suffix.runs_ge_98_at_38
#print axioms Suffix.runs_ge_140_at_71
#print axioms Suffix.runs_ge_141_at_71
#print axioms Trade.four532
#print axioms Trade.relaxed532
#print axioms Trade.four852
#print axioms Trade.pair858_steps
#print axioms Pair858.upper
#print axioms Pair858.check
#print axioms Collatz.FourRise.cap125
#print axioms Collatz.FourRise.cap203
#print axioms Collatz.FourRise.Dyadic.Run333.complete
#print axioms Collatz.FourRise.Dyadic.Run532.complete
#print axioms Collatz.FourRise.Dyadic.Run852.complete_of_pair
#print axioms Collatz.FourRise.PureBridge.soundMin
#print axioms Trade.four125
#print axioms Trade.four203
#print axioms Trade.four333
#print axioms Five74Cert.five74
#print axioms Suffix.two_more_of_532_852
#all_axioms
#axioms_union Four532 FullBounds Pair858 RiseSource.PureBridge RiseSource.PureBuilder RiseSource.PureKernel RiseSource.Size532.Boundary RiseSource.Size532.Builder RiseSource.Size532.Codes RiseSource.Size532.Complete RiseSource.Size532.Early1 RiseSource.Size532.Early2 RiseSource.Size532.Early3 RiseSource.Size532.Early4 RiseSource.Size532.Early5 RiseSource.Size532.Fall107 RiseSource.Size532.Fall107Keys RiseSource.Size532.Fall107Part01 RiseSource.Size532.Fall107Part02 RiseSource.Size532.Fall107Part03 RiseSource.Size532.Fall107Part04 RiseSource.Size532.Fall107Part05 RiseSource.Size532.Fall107Part06 RiseSource.Size532.Fall107Part07 RiseSource.Size532.Fall107Part08 RiseSource.Size532.Fall107Part09 RiseSource.Size532.Fall107Part10 RiseSource.Size532.Fall107Part11 RiseSource.Size532.Fall107Part12 RiseSource.Size532.Fall107Part13 RiseSource.Size532.Fall107Part14 RiseSource.Size532.Fall107Part15 RiseSource.Size532.Fall107Part16 RiseSource.Size532.Fall107Part17 RiseSource.Size532.Fall107Part18 RiseSource.Size532.Fall107Part19 RiseSource.Size532.Fall107Proof RiseSource.Size532.Fall188 RiseSource.Size532.Fall188Keys RiseSource.Size532.Fall188Part01 RiseSource.Size532.Fall188Part02 RiseSource.Size532.Fall188Part03 RiseSource.Size532.Fall188Part04 RiseSource.Size532.Fall188Part05 RiseSource.Size532.Fall188Part06 RiseSource.Size532.Fall188Part07 RiseSource.Size532.Fall188Part08 RiseSource.Size532.Fall188Part09 RiseSource.Size532.Fall188Part10 RiseSource.Size532.Fall188Part11 RiseSource.Size532.Fall188Part12 RiseSource.Size532.Fall188Part13 RiseSource.Size532.Fall188Part14 RiseSource.Size532.Fall188Part15 RiseSource.Size532.Fall188Part16 RiseSource.Size532.Fall188Part17 RiseSource.Size532.Fall188Part18 RiseSource.Size532.Fall188Part19 RiseSource.Size532.Fall188Part20 RiseSource.Size532.Fall188Part21 RiseSource.Size532.Fall188Part22 RiseSource.Size532.Fall188Proof RiseSource.Size532.Fall2 RiseSource.Size532.Fall23 RiseSource.Size532.Fall23Keys RiseSource.Size532.Fall23Part01 RiseSource.Size532.Fall23Part02 RiseSource.Size532.Fall23Part03 RiseSource.Size532.Fall23Part04 RiseSource.Size532.Fall23Part05 RiseSource.Size532.Fall23Part06 RiseSource.Size532.Fall23Part07 RiseSource.Size532.Fall23Part08 RiseSource.Size532.Fall23Part09 RiseSource.Size532.Fall23Part10 RiseSource.Size532.Fall23Part11 RiseSource.Size532.Fall23Part12 RiseSource.Size532.Fall23Proof RiseSource.Size532.Fall2Keys RiseSource.Size532.Fall2Part01 RiseSource.Size532.Fall2Part02 RiseSource.Size532.Fall2Part03 RiseSource.Size532.Fall2Part04 RiseSource.Size532.Fall2Part05 RiseSource.Size532.Fall2Proof RiseSource.Size532.Fall320 RiseSource.Size532.Fall320Keys RiseSource.Size532.Fall320Part01 RiseSource.Size532.Fall320Part02 RiseSource.Size532.Fall320Part03 RiseSource.Size532.Fall320Part04 RiseSource.Size532.Fall320Part05 RiseSource.Size532.Fall320Part06 RiseSource.Size532.Fall320Part07 RiseSource.Size532.Fall320Part08 RiseSource.Size532.Fall320Part09 RiseSource.Size532.Fall320Part10 RiseSource.Size532.Fall320Part11 RiseSource.Size532.Fall320Part12 RiseSource.Size532.Fall320Part13 RiseSource.Size532.Fall320Part14 RiseSource.Size532.Fall320Part15 RiseSource.Size532.Fall320Part16 RiseSource.Size532.Fall320Part17 RiseSource.Size532.Fall320Part18 RiseSource.Size532.Fall320Part19 RiseSource.Size532.Fall320Part20 RiseSource.Size532.Fall320Part21 RiseSource.Size532.Fall320Part22 RiseSource.Size532.Fall320Proof RiseSource.Size532.Fall53 RiseSource.Size532.Fall53Keys RiseSource.Size532.Fall53Part01 RiseSource.Size532.Fall53Part02 RiseSource.Size532.Fall53Part03 RiseSource.Size532.Fall53Part04 RiseSource.Size532.Fall53Part05 RiseSource.Size532.Fall53Part06 RiseSource.Size532.Fall53Part07 RiseSource.Size532.Fall53Part08 RiseSource.Size532.Fall53Part09 RiseSource.Size532.Fall53Part10 RiseSource.Size532.Fall53Part11 RiseSource.Size532.Fall53Part12 RiseSource.Size532.Fall53Part13 RiseSource.Size532.Fall53Part14 RiseSource.Size532.Fall53Part15 RiseSource.Size532.Fall53Part16 RiseSource.Size532.Fall53Part17 RiseSource.Size532.Fall53Proof RiseSource.Size532.Fall7 RiseSource.Size532.Fall7Keys RiseSource.Size532.Fall7Part01 RiseSource.Size532.Fall7Part02 RiseSource.Size532.Fall7Part03 RiseSource.Size532.Fall7Part04 RiseSource.Size532.Fall7Part05 RiseSource.Size532.Fall7Part06 RiseSource.Size532.Fall7Part07 RiseSource.Size532.Fall7Part08 RiseSource.Size532.Fall7Part09 RiseSource.Size532.Fall7Proof RiseSource.Size532.Grid RiseSource.Size532.Prefix532 RiseSource.Size532.Windows RiseSource.Size852.Boundary RiseSource.Size852.Complete RiseSource.Size852.Early1 RiseSource.Size852.Early10 RiseSource.Size852.Early11 RiseSource.Size852.Early12 RiseSource.Size852.Early13 RiseSource.Size852.Early14 RiseSource.Size852.Early15 RiseSource.Size852.Early16 RiseSource.Size852.Early17 RiseSource.Size852.Early18 RiseSource.Size852.Early19 RiseSource.Size852.Early2 RiseSource.Size852.Early20 RiseSource.Size852.Early3 RiseSource.Size852.Early4 RiseSource.Size852.Early5 RiseSource.Size852.Early6 RiseSource.Size852.Early7 RiseSource.Size852.Early8 RiseSource.Size852.Early9 RiseSource.Size852.Fall118 RiseSource.Size852.Fall118Keys1 RiseSource.Size852.Fall118Keys2 RiseSource.Size852.Fall118Keys3 RiseSource.Size852.Fall118Keys4 RiseSource.Size852.Fall118Keys5 RiseSource.Size852.Fall118Keys6 RiseSource.Size852.Fall118Keys7 RiseSource.Size852.Fall118Keys8 RiseSource.Size852.Fall118Part001 RiseSource.Size852.Fall118Part002 RiseSource.Size852.Fall118Part003 RiseSource.Size852.Fall118Part004 RiseSource.Size852.Fall118Part005 RiseSource.Size852.Fall118Part006 RiseSource.Size852.Fall118Part007 RiseSource.Size852.Fall118Part008 RiseSource.Size852.Fall118Part009 RiseSource.Size852.Fall118Part010 RiseSource.Size852.Fall118Part011 RiseSource.Size852.Fall118Part012 RiseSource.Size852.Fall118Part013 RiseSource.Size852.Fall118Part014 RiseSource.Size852.Fall118Part015 RiseSource.Size852.Fall118Part016 RiseSource.Size852.Fall118Part017 RiseSource.Size852.Fall118Part018 RiseSource.Size852.Fall118Part019 RiseSource.Size852.Fall118Part020 RiseSource.Size852.Fall118Part021 RiseSource.Size852.Fall118Part022 RiseSource.Size852.Fall118Part023 RiseSource.Size852.Fall118Part024 RiseSource.Size852.Fall118Part025 RiseSource.Size852.Fall118Part026 RiseSource.Size852.Fall118Part027 RiseSource.Size852.Fall118Part028 RiseSource.Size852.Fall118Part029 RiseSource.Size852.Fall118Part030 RiseSource.Size852.Fall118Part031 RiseSource.Size852.Fall118Part032 RiseSource.Size852.Fall118Part033 RiseSource.Size852.Fall118Part034 RiseSource.Size852.Fall118Part035 RiseSource.Size852.Fall118Part036 RiseSource.Size852.Fall118Part037 RiseSource.Size852.Fall118Part038 RiseSource.Size852.Fall118Part039 RiseSource.Size852.Fall118Part040 RiseSource.Size852.Fall118Part041 RiseSource.Size852.Fall118Part042 RiseSource.Size852.Fall118Part043 RiseSource.Size852.Fall118Part044 RiseSource.Size852.Fall118Part045 RiseSource.Size852.Fall118Part046 RiseSource.Size852.Fall118Part047 RiseSource.Size852.Fall118Part048 RiseSource.Size852.Fall118Part049 RiseSource.Size852.Fall118Part050 RiseSource.Size852.Fall118Part051 RiseSource.Size852.Fall118Part052 RiseSource.Size852.Fall118Part053 RiseSource.Size852.Fall118Part054 RiseSource.Size852.Fall118Proof RiseSource.Size852.Fall2 RiseSource.Size852.Fall212 RiseSource.Size852.Fall212Keys1 RiseSource.Size852.Fall212Keys2 RiseSource.Size852.Fall212Keys3 RiseSource.Size852.Fall212Keys4 RiseSource.Size852.Fall212Keys5 RiseSource.Size852.Fall212Keys6 RiseSource.Size852.Fall212Keys7 RiseSource.Size852.Fall212Keys8 RiseSource.Size852.Fall212Part001 RiseSource.Size852.Fall212Part002 RiseSource.Size852.Fall212Part003 RiseSource.Size852.Fall212Part004 RiseSource.Size852.Fall212Part005 RiseSource.Size852.Fall212Part006 RiseSource.Size852.Fall212Part007 RiseSource.Size852.Fall212Part008 RiseSource.Size852.Fall212Part009 RiseSource.Size852.Fall212Part010 RiseSource.Size852.Fall212Part011 RiseSource.Size852.Fall212Part012 RiseSource.Size852.Fall212Part013 RiseSource.Size852.Fall212Part014 RiseSource.Size852.Fall212Part015 RiseSource.Size852.Fall212Part016 RiseSource.Size852.Fall212Part017 RiseSource.Size852.Fall212Part018 RiseSource.Size852.Fall212Part019 RiseSource.Size852.Fall212Part020 RiseSource.Size852.Fall212Part021 RiseSource.Size852.Fall212Part022 RiseSource.Size852.Fall212Part023 RiseSource.Size852.Fall212Part024 RiseSource.Size852.Fall212Part025 RiseSource.Size852.Fall212Part026 RiseSource.Size852.Fall212Part027 RiseSource.Size852.Fall212Part028 RiseSource.Size852.Fall212Part029 RiseSource.Size852.Fall212Part030 RiseSource.Size852.Fall212Part031 RiseSource.Size852.Fall212Part032 RiseSource.Size852.Fall212Part033 RiseSource.Size852.Fall212Part034 RiseSource.Size852.Fall212Part035 RiseSource.Size852.Fall212Part036 RiseSource.Size852.Fall212Part037 RiseSource.Size852.Fall212Part038 RiseSource.Size852.Fall212Part039 RiseSource.Size852.Fall212Part040 RiseSource.Size852.Fall212Part041 RiseSource.Size852.Fall212Part042 RiseSource.Size852.Fall212Part043 RiseSource.Size852.Fall212Part044 RiseSource.Size852.Fall212Part045 RiseSource.Size852.Fall212Part046 RiseSource.Size852.Fall212Part047 RiseSource.Size852.Fall212Part048 RiseSource.Size852.Fall212Part049 RiseSource.Size852.Fall212Part050 RiseSource.Size852.Fall212Part051 RiseSource.Size852.Fall212Part052 RiseSource.Size852.Fall212Part053 RiseSource.Size852.Fall212Part054 RiseSource.Size852.Fall212Part055 RiseSource.Size852.Fall212Part056 RiseSource.Size852.Fall212Part057 RiseSource.Size852.Fall212Part058 RiseSource.Size852.Fall212Part059 RiseSource.Size852.Fall212Part060 RiseSource.Size852.Fall212Part061 RiseSource.Size852.Fall212Part062 RiseSource.Size852.Fall212Part063 RiseSource.Size852.Fall212Part064 RiseSource.Size852.Fall212Part065 RiseSource.Size852.Fall212Part066 RiseSource.Size852.Fall212Part067 RiseSource.Size852.Fall212Proof RiseSource.Size852.Fall25 RiseSource.Size852.Fall25Keys1 RiseSource.Size852.Fall25Keys2 RiseSource.Size852.Fall25Keys3 RiseSource.Size852.Fall25Keys4 RiseSource.Size852.Fall25Keys5 RiseSource.Size852.Fall25Keys6 RiseSource.Size852.Fall25Keys7 RiseSource.Size852.Fall25Keys8 RiseSource.Size852.Fall25Part001 RiseSource.Size852.Fall25Part002 RiseSource.Size852.Fall25Part003 RiseSource.Size852.Fall25Part004 RiseSource.Size852.Fall25Part005 RiseSource.Size852.Fall25Part006 RiseSource.Size852.Fall25Part007 RiseSource.Size852.Fall25Part008 RiseSource.Size852.Fall25Part009 RiseSource.Size852.Fall25Part010 RiseSource.Size852.Fall25Part011 RiseSource.Size852.Fall25Part012 RiseSource.Size852.Fall25Part013 RiseSource.Size852.Fall25Part014 RiseSource.Size852.Fall25Part015 RiseSource.Size852.Fall25Part016 RiseSource.Size852.Fall25Part017 RiseSource.Size852.Fall25Part018 RiseSource.Size852.Fall25Part019 RiseSource.Size852.Fall25Part020 RiseSource.Size852.Fall25Part021 RiseSource.Size852.Fall25Part022 RiseSource.Size852.Fall25Part023 RiseSource.Size852.Fall25Part024 RiseSource.Size852.Fall25Part025 RiseSource.Size852.Fall25Proof RiseSource.Size852.Fall2Keys1 RiseSource.Size852.Fall2Keys2 RiseSource.Size852.Fall2Keys3 RiseSource.Size852.Fall2Keys4 RiseSource.Size852.Fall2Keys5 RiseSource.Size852.Fall2Keys6 RiseSource.Size852.Fall2Keys7 RiseSource.Size852.Fall2Keys8 RiseSource.Size852.Fall2Part001 RiseSource.Size852.Fall2Part002 RiseSource.Size852.Fall2Part003 RiseSource.Size852.Fall2Part004 RiseSource.Size852.Fall2Proof RiseSource.Size852.Fall360 RiseSource.Size852.Fall360Keys1 RiseSource.Size852.Fall360Keys2 RiseSource.Size852.Fall360Keys3 RiseSource.Size852.Fall360Keys4 RiseSource.Size852.Fall360Keys5 RiseSource.Size852.Fall360Keys6 RiseSource.Size852.Fall360Keys7 RiseSource.Size852.Fall360Keys8 RiseSource.Size852.Fall360Part001 RiseSource.Size852.Fall360Part002 RiseSource.Size852.Fall360Part003 RiseSource.Size852.Fall360Part004 RiseSource.Size852.Fall360Part005 RiseSource.Size852.Fall360Part006 RiseSource.Size852.Fall360Part007 RiseSource.Size852.Fall360Part008 RiseSource.Size852.Fall360Part009 RiseSource.Size852.Fall360Part010 RiseSource.Size852.Fall360Part011 RiseSource.Size852.Fall360Part012 RiseSource.Size852.Fall360Part013 RiseSource.Size852.Fall360Part014 RiseSource.Size852.Fall360Part015 RiseSource.Size852.Fall360Part016 RiseSource.Size852.Fall360Part017 RiseSource.Size852.Fall360Part018 RiseSource.Size852.Fall360Part019 RiseSource.Size852.Fall360Part020 RiseSource.Size852.Fall360Part021 RiseSource.Size852.Fall360Part022 RiseSource.Size852.Fall360Part023 RiseSource.Size852.Fall360Part024 RiseSource.Size852.Fall360Part025 RiseSource.Size852.Fall360Part026 RiseSource.Size852.Fall360Part027 RiseSource.Size852.Fall360Part028 RiseSource.Size852.Fall360Part029 RiseSource.Size852.Fall360Part030 RiseSource.Size852.Fall360Part031 RiseSource.Size852.Fall360Part032 RiseSource.Size852.Fall360Part033 RiseSource.Size852.Fall360Part034 RiseSource.Size852.Fall360Part035 RiseSource.Size852.Fall360Part036 RiseSource.Size852.Fall360Part037 RiseSource.Size852.Fall360Part038 RiseSource.Size852.Fall360Part039 RiseSource.Size852.Fall360Part040 RiseSource.Size852.Fall360Part041 RiseSource.Size852.Fall360Part042 RiseSource.Size852.Fall360Part043 RiseSource.Size852.Fall360Part044 RiseSource.Size852.Fall360Part045 RiseSource.Size852.Fall360Part046 RiseSource.Size852.Fall360Part047 RiseSource.Size852.Fall360Part048 RiseSource.Size852.Fall360Part049 RiseSource.Size852.Fall360Part050 RiseSource.Size852.Fall360Part051 RiseSource.Size852.Fall360Part052 RiseSource.Size852.Fall360Part053 RiseSource.Size852.Fall360Part054 RiseSource.Size852.Fall360Part055 RiseSource.Size852.Fall360Part056 RiseSource.Size852.Fall360Part057 RiseSource.Size852.Fall360Part058 RiseSource.Size852.Fall360Part059 RiseSource.Size852.Fall360Part060 RiseSource.Size852.Fall360Part061 RiseSource.Size852.Fall360Part062 RiseSource.Size852.Fall360Part063 RiseSource.Size852.Fall360Part064 RiseSource.Size852.Fall360Part065 RiseSource.Size852.Fall360Part066 RiseSource.Size852.Fall360Part067 RiseSource.Size852.Fall360Part068 RiseSource.Size852.Fall360Part069 RiseSource.Size852.Fall360Proof RiseSource.Size852.Fall58 RiseSource.Size852.Fall585 RiseSource.Size852.Fall585Keys1 RiseSource.Size852.Fall585Keys2 RiseSource.Size852.Fall585Keys3 RiseSource.Size852.Fall585Keys4 RiseSource.Size852.Fall585Keys5 RiseSource.Size852.Fall585Keys6 RiseSource.Size852.Fall585Keys7 RiseSource.Size852.Fall585Keys8 RiseSource.Size852.Fall585Part001 RiseSource.Size852.Fall585Part002 RiseSource.Size852.Fall585Part003 RiseSource.Size852.Fall585Part004 RiseSource.Size852.Fall585Part005 RiseSource.Size852.Fall585Part006 RiseSource.Size852.Fall585Part007 RiseSource.Size852.Fall585Part008 RiseSource.Size852.Fall585Part009 RiseSource.Size852.Fall585Part010 RiseSource.Size852.Fall585Part011 RiseSource.Size852.Fall585Part012 RiseSource.Size852.Fall585Part013 RiseSource.Size852.Fall585Part014 RiseSource.Size852.Fall585Part015 RiseSource.Size852.Fall585Part016 RiseSource.Size852.Fall585Part017 RiseSource.Size852.Fall585Part018 RiseSource.Size852.Fall585Part019 RiseSource.Size852.Fall585Part020 RiseSource.Size852.Fall585Part021 RiseSource.Size852.Fall585Part022 RiseSource.Size852.Fall585Part023 RiseSource.Size852.Fall585Part024 RiseSource.Size852.Fall585Part025 RiseSource.Size852.Fall585Part026 RiseSource.Size852.Fall585Part027 RiseSource.Size852.Fall585Part028 RiseSource.Size852.Fall585Part029 RiseSource.Size852.Fall585Part030 RiseSource.Size852.Fall585Part031 RiseSource.Size852.Fall585Part032 RiseSource.Size852.Fall585Part033 RiseSource.Size852.Fall585Part034 RiseSource.Size852.Fall585Part035 RiseSource.Size852.Fall585Part036 RiseSource.Size852.Fall585Part037 RiseSource.Size852.Fall585Part038 RiseSource.Size852.Fall585Part039 RiseSource.Size852.Fall585Part040 RiseSource.Size852.Fall585Part041 RiseSource.Size852.Fall585Part042 RiseSource.Size852.Fall585Part043 RiseSource.Size852.Fall585Part044 RiseSource.Size852.Fall585Part045 RiseSource.Size852.Fall585Part046 RiseSource.Size852.Fall585Part047 RiseSource.Size852.Fall585Part048 RiseSource.Size852.Fall585Part049 RiseSource.Size852.Fall585Part050 RiseSource.Size852.Fall585Part051 RiseSource.Size852.Fall585Part052 RiseSource.Size852.Fall585Part053 RiseSource.Size852.Fall585Part054 RiseSource.Size852.Fall585Part055 RiseSource.Size852.Fall585Part056 RiseSource.Size852.Fall585Part057 RiseSource.Size852.Fall585Proof RiseSource.Size852.Fall58Keys1 RiseSource.Size852.Fall58Keys2 RiseSource.Size852.Fall58Keys3 RiseSource.Size852.Fall58Keys4 RiseSource.Size852.Fall58Keys5 RiseSource.Size852.Fall58Keys6 RiseSource.Size852.Fall58Keys7 RiseSource.Size852.Fall58Keys8 RiseSource.Size852.Fall58Part001 RiseSource.Size852.Fall58Part002 RiseSource.Size852.Fall58Part003 RiseSource.Size852.Fall58Part004 RiseSource.Size852.Fall58Part005 RiseSource.Size852.Fall58Part006 RiseSource.Size852.Fall58Part007 RiseSource.Size852.Fall58Part008 RiseSource.Size852.Fall58Part009 RiseSource.Size852.Fall58Part010 RiseSource.Size852.Fall58Part011 RiseSource.Size852.Fall58Part012 RiseSource.Size852.Fall58Part013 RiseSource.Size852.Fall58Part014 RiseSource.Size852.Fall58Part015 RiseSource.Size852.Fall58Part016 RiseSource.Size852.Fall58Part017 RiseSource.Size852.Fall58Part018 RiseSource.Size852.Fall58Part019 RiseSource.Size852.Fall58Part020 RiseSource.Size852.Fall58Part021 RiseSource.Size852.Fall58Part022 RiseSource.Size852.Fall58Part023 RiseSource.Size852.Fall58Part024 RiseSource.Size852.Fall58Part025 RiseSource.Size852.Fall58Part026 RiseSource.Size852.Fall58Part027 RiseSource.Size852.Fall58Part028 RiseSource.Size852.Fall58Part029 RiseSource.Size852.Fall58Part030 RiseSource.Size852.Fall58Part031 RiseSource.Size852.Fall58Part032 RiseSource.Size852.Fall58Part033 RiseSource.Size852.Fall58Part034 RiseSource.Size852.Fall58Part035 RiseSource.Size852.Fall58Part036 RiseSource.Size852.Fall58Part037 RiseSource.Size852.Fall58Part038 RiseSource.Size852.Fall58Part039 RiseSource.Size852.Fall58Part040 RiseSource.Size852.Fall58Part041 RiseSource.Size852.Fall58Part042 RiseSource.Size852.Fall58Proof RiseSource.Size852.Fall9 RiseSource.Size852.Fall9Keys1 RiseSource.Size852.Fall9Keys2 RiseSource.Size852.Fall9Keys3 RiseSource.Size852.Fall9Keys4 RiseSource.Size852.Fall9Keys5 RiseSource.Size852.Fall9Keys6 RiseSource.Size852.Fall9Keys7 RiseSource.Size852.Fall9Keys8 RiseSource.Size852.Fall9Part001 RiseSource.Size852.Fall9Part002 RiseSource.Size852.Fall9Part003 RiseSource.Size852.Fall9Part004 RiseSource.Size852.Fall9Part005 RiseSource.Size852.Fall9Part006 RiseSource.Size852.Fall9Part007 RiseSource.Size852.Fall9Part008 RiseSource.Size852.Fall9Part009 RiseSource.Size852.Fall9Part010 RiseSource.Size852.Fall9Part011 RiseSource.Size852.Fall9Part012 RiseSource.Size852.Fall9Proof RiseSource.Size852.Prefix852 RiseSource.Size852.PureInv852 RiseSource.Stream RiseSource.StreamSound 
#axioms_union Adaptive BandBounds BandCheck BandCore BandFive BandHeaders BandPairs BandProfile BandRoutes Bands.B2305G01 Bands.B2305G02 Bands.B2305G03 Bands.B2305G04 Bands.B2305G05 Bands.B2305G06 Bands.B2305G07 Bands.B2305G08 Bands.B2305G09 Bands.B2305G10 Bands.B2305G11 Bands.B2305G12 Bands.B2305G13 Bands.B2305G14 Bands.B2305G15 Bands.B2305G16 Bands.B2305G17 Bands.B2305G18 Bands.B2305G19 Bands.B2305G20 Bands.B2305G21 Bands.B2305G22 Bands.B2305G23 Bands.B3766G01 Bands.B3766G02 Bands.B3766G03 Bands.B3766G04 Bands.B3766G05 Bands.B3766G06 Bands.B3766G07 Bands.B3766G08 Bands.B3766G09 Bands.B3766G10 Bands.B3766G11 Bands.B3766G12 Bands.B6261G01 Bands.B6261G02 Bands.B6261G03 Bands.B6261G04 Bands.B6261G05 Bands.B6261G06 Bands.B6261G07 BitLanding Bound139 Bound140 Bound95 Bound96 Budget CapBridge Caps1444 Caps905 Case77 Charge CombinedSteps ContinuationCheck ContinuationSound Continue0 Continue11 Continue19 Continue29 Continue5 Deep Descent DescentCheck DescentTable DirectBounds Dual125.Q00 Dual125.Q01 Dual125.Q02 Dual125.Q03 Dual125.Q04 Dual125.Q05 Dual125.Q06 Dual125.Q07 Dual125.Q08 Dual125.Q09 Dual125.Q10 Dual125.Q11 Dual125.Q12 Dual125.Q13 Dual125.Q14 Dual125.Q15 Dual125.Q16 Dual125.Q17 Dual74 Dual74Part0 Dual74Part1 Dual74Part2 DualBounds DualRoutes EndpointBounds EndpointGap Envelopes Escape EscapeCheck EscapeCheck49 EscapeCore Exact74.R00 Exact74.R01 Exact74.R02 Exact74.R03 Exact74.R04 Exact74.R05 Exact74.R06 Exact74.R07 Exact74.R08 Exact74.R09 Exact74.R10 Exact74.R11 ExtraRows Falls77 Falls77Check FewerShapes Fine Finish38 Finish71 Five74 Five74.S00 Five74.S01 Five74.S02 Five74.S03 Five74.S04 Five74.S05 Five74.S06 Five74.S07 Five74.S08 Five74.S09 Five74.S10 Five74.S11 Five74.S12 Five74.S13 Five74.S14 Five74.S15 Five74.S16 Five74.S17 Five74.S18 Five74.S19 Five74.S20 FiveCutBridge FiveRoute FiveRuns FiveTileCheck FiveTileSound FiveTransfer FixedEntries Four532 Frontier FullBounds FullModulus FurtherBounds GroupSound GroupTable Grouped HeightProfile HeightRestart Huge Incoming Incompatibility JointBounds LandingProfile LastGap LastRun Late28 Late29 Late30 Late31 Late32 Late33 Late34 LateBounds LateParts.L28G01 LateParts.L28G08 LateParts.L28G15 LateParts.L28G22 LateParts.L28G29 LateParts.L28G36 LateParts.L28G43 LateParts.L29G01 LateParts.L29G06 LateParts.L29G11 LateParts.L29G16 LateParts.L29G21 LateParts.L29G26 LateParts.L29G31 LateParts.L29G36 LateParts.L30G01 LateParts.L30G04 LateParts.L30G07 LateParts.L30G10 LateParts.L30G13 LateParts.L30G16 LateParts.L30G19 LateParts.L30G22 LateParts.L30G25 LateParts.L32G01 LateParts.L32G02 LateParts.L32G03 LateParts.L32G04 LateParts.L32G05 LateParts.L32G06 LateParts.L32G07 LateParts.L32G08 LateParts.L32G09 LateParts.L32G10 LateParts.L32G11 LateParts.L32G12 LateParts.L32G13 LateParts.L33G01 LateParts.L33G02 LateParts.L33G03 LateParts.L33G04 LateParts.L33G05 LateParts.L33G06 LateParts.L33G07 LateParts.L33G08 LateParts.L33G09 LateParts.L34G01 LateParts.L34G02 LateParts.L34G03 LateParts.L34G04 LateParts.L34G05 LateParts.L34G06 Local74 LocalBounds LocalMore LongEntry LongRows Mixed Narrow32 Narrow33 NextCase NextGap NextGroups No76 No77 PackedCheck PackedRoute PackedSound PackedTable Pair35A Pair35B Pair36 Pair858 Pair905 Pinned ProfileGap Q21 Quad43 Quad43Checks Quad77 Quad77Part0 Quad77Part1 Quad77Part2 QuadRectCheck QuadRectSound QuadRuns Reverse RiseSource.Arithmetic RiseSource.Attained RiseSource.Band203Part01 RiseSource.Band203Part02 RiseSource.Band203Part03 RiseSource.Band203Part04 RiseSource.Band203Part05 RiseSource.Band203Part06 RiseSource.Band203Part07 RiseSource.Band203Part08 RiseSource.Band203Part09 RiseSource.Band203Part10 RiseSource.Band203Part11 RiseSource.Band203Part12 RiseSource.Band203Part13 RiseSource.Batch RiseSource.Cap125 RiseSource.Cap203 RiseSource.Compute RiseSource.Dyadic RiseSource.DyadicSearch RiseSource.Entry203 RiseSource.Generate RiseSource.Grid203 RiseSource.Index RiseSource.Join RiseSource.Lookup RiseSource.Masks203 RiseSource.Normalize RiseSource.PureBridge RiseSource.PureBuilder RiseSource.PureKernel RiseSource.Replay RiseSource.Search RiseSource.Size125 RiseSource.Size333.Aligned RiseSource.Size333.Boundary RiseSource.Size333.Complete RiseSource.Size333.Grid RiseSource.Size333.Pieces RiseSource.Size333.Prefix333 RiseSource.Size333.Scale1 RiseSource.Size333.Scale128 RiseSource.Size333.Scale128Keys RiseSource.Size333.Scale128Part01 RiseSource.Size333.Scale128Part02 RiseSource.Size333.Scale128Part03 RiseSource.Size333.Scale128Part04 RiseSource.Size333.Scale128Part05 RiseSource.Size333.Scale128Proof RiseSource.Size333.Scale16 RiseSource.Size333.Scale16Keys RiseSource.Size333.Scale16Part01 RiseSource.Size333.Scale16Part02 RiseSource.Size333.Scale16Part03 RiseSource.Size333.Scale16Part04 RiseSource.Size333.Scale16Part05 RiseSource.Size333.Scale16Part06 RiseSource.Size333.Scale16Part07 RiseSource.Size333.Scale16Part08 RiseSource.Size333.Scale16Proof RiseSource.Size333.Scale1Keys RiseSource.Size333.Scale1Part01 RiseSource.Size333.Scale1Part02 RiseSource.Size333.Scale1Part03 RiseSource.Size333.Scale1Proof RiseSource.Size333.Scale2 RiseSource.Size333.Scale2Keys RiseSource.Size333.Scale2Part01 RiseSource.Size333.Scale2Part02 RiseSource.Size333.Scale2Part03 RiseSource.Size333.Scale2Proof RiseSource.Size333.Scale32 RiseSource.Size333.Scale32Keys RiseSource.Size333.Scale32Part01 RiseSource.Size333.Scale32Part02 RiseSource.Size333.Scale32Part03 RiseSource.Size333.Scale32Part04 RiseSource.Size333.Scale32Part05 RiseSource.Size333.Scale32Part06 RiseSource.Size333.Scale32Part07 RiseSource.Size333.Scale32Part08 RiseSource.Size333.Scale32Part09 RiseSource.Size333.Scale32Part10 RiseSource.Size333.Scale32Part11 RiseSource.Size333.Scale32Proof RiseSource.Size333.Scale4 RiseSource.Size333.Scale4Keys RiseSource.Size333.Scale4Part01 RiseSource.Size333.Scale4Part02 RiseSource.Size333.Scale4Part03 RiseSource.Size333.Scale4Part04 RiseSource.Size333.Scale4Proof RiseSource.Size333.Scale64 RiseSource.Size333.Scale64Keys RiseSource.Size333.Scale64Part01 RiseSource.Size333.Scale64Part02 RiseSource.Size333.Scale64Part03 RiseSource.Size333.Scale64Part04 RiseSource.Size333.Scale64Part05 RiseSource.Size333.Scale64Part06 RiseSource.Size333.Scale64Part07 RiseSource.Size333.Scale64Part08 RiseSource.Size333.Scale64Part09 RiseSource.Size333.Scale64Part10 RiseSource.Size333.Scale64Part11 RiseSource.Size333.Scale64Part12 RiseSource.Size333.Scale64Part13 RiseSource.Size333.Scale64Proof RiseSource.Size333.Scale8 RiseSource.Size333.Scale8Keys RiseSource.Size333.Scale8Part01 RiseSource.Size333.Scale8Part02 RiseSource.Size333.Scale8Part03 RiseSource.Size333.Scale8Part04 RiseSource.Size333.Scale8Part05 RiseSource.Size333.Scale8Proof RiseSource.Size532.Boundary RiseSource.Size532.Builder RiseSource.Size532.Codes RiseSource.Size532.Complete RiseSource.Size532.Early1 RiseSource.Size532.Early2 RiseSource.Size532.Early3 RiseSource.Size532.Early4 RiseSource.Size532.Early5 RiseSource.Size532.Fall107 RiseSource.Size532.Fall107Keys RiseSource.Size532.Fall107Part01 RiseSource.Size532.Fall107Part02 RiseSource.Size532.Fall107Part03 RiseSource.Size532.Fall107Part04 RiseSource.Size532.Fall107Part05 RiseSource.Size532.Fall107Part06 RiseSource.Size532.Fall107Part07 RiseSource.Size532.Fall107Part08 RiseSource.Size532.Fall107Part09 RiseSource.Size532.Fall107Part10 RiseSource.Size532.Fall107Part11 RiseSource.Size532.Fall107Part12 RiseSource.Size532.Fall107Part13 RiseSource.Size532.Fall107Part14 RiseSource.Size532.Fall107Part15 RiseSource.Size532.Fall107Part16 RiseSource.Size532.Fall107Part17 RiseSource.Size532.Fall107Part18 RiseSource.Size532.Fall107Part19 RiseSource.Size532.Fall107Proof RiseSource.Size532.Fall188 RiseSource.Size532.Fall188Keys RiseSource.Size532.Fall188Part01 RiseSource.Size532.Fall188Part02 RiseSource.Size532.Fall188Part03 RiseSource.Size532.Fall188Part04 RiseSource.Size532.Fall188Part05 RiseSource.Size532.Fall188Part06 RiseSource.Size532.Fall188Part07 RiseSource.Size532.Fall188Part08 RiseSource.Size532.Fall188Part09 RiseSource.Size532.Fall188Part10 RiseSource.Size532.Fall188Part11 RiseSource.Size532.Fall188Part12 RiseSource.Size532.Fall188Part13 RiseSource.Size532.Fall188Part14 RiseSource.Size532.Fall188Part15 RiseSource.Size532.Fall188Part16 RiseSource.Size532.Fall188Part17 RiseSource.Size532.Fall188Part18 RiseSource.Size532.Fall188Part19 RiseSource.Size532.Fall188Part20 RiseSource.Size532.Fall188Part21 RiseSource.Size532.Fall188Part22 RiseSource.Size532.Fall188Proof RiseSource.Size532.Fall2 RiseSource.Size532.Fall23 RiseSource.Size532.Fall23Keys RiseSource.Size532.Fall23Part01 RiseSource.Size532.Fall23Part02 RiseSource.Size532.Fall23Part03 RiseSource.Size532.Fall23Part04 RiseSource.Size532.Fall23Part05 RiseSource.Size532.Fall23Part06 RiseSource.Size532.Fall23Part07 RiseSource.Size532.Fall23Part08 RiseSource.Size532.Fall23Part09 RiseSource.Size532.Fall23Part10 RiseSource.Size532.Fall23Part11 RiseSource.Size532.Fall23Part12 RiseSource.Size532.Fall23Proof RiseSource.Size532.Fall2Keys RiseSource.Size532.Fall2Part01 RiseSource.Size532.Fall2Part02 RiseSource.Size532.Fall2Part03 RiseSource.Size532.Fall2Part04 RiseSource.Size532.Fall2Part05 RiseSource.Size532.Fall2Proof RiseSource.Size532.Fall320 RiseSource.Size532.Fall320Keys RiseSource.Size532.Fall320Part01 RiseSource.Size532.Fall320Part02 RiseSource.Size532.Fall320Part03 RiseSource.Size532.Fall320Part04 RiseSource.Size532.Fall320Part05 RiseSource.Size532.Fall320Part06 RiseSource.Size532.Fall320Part07 RiseSource.Size532.Fall320Part08 RiseSource.Size532.Fall320Part09 RiseSource.Size532.Fall320Part10 RiseSource.Size532.Fall320Part11 RiseSource.Size532.Fall320Part12 RiseSource.Size532.Fall320Part13 RiseSource.Size532.Fall320Part14 RiseSource.Size532.Fall320Part15 RiseSource.Size532.Fall320Part16 RiseSource.Size532.Fall320Part17 RiseSource.Size532.Fall320Part18 RiseSource.Size532.Fall320Part19 RiseSource.Size532.Fall320Part20 RiseSource.Size532.Fall320Part21 RiseSource.Size532.Fall320Part22 RiseSource.Size532.Fall320Proof RiseSource.Size532.Fall53 RiseSource.Size532.Fall53Keys RiseSource.Size532.Fall53Part01 RiseSource.Size532.Fall53Part02 RiseSource.Size532.Fall53Part03 RiseSource.Size532.Fall53Part04 RiseSource.Size532.Fall53Part05 RiseSource.Size532.Fall53Part06 RiseSource.Size532.Fall53Part07 RiseSource.Size532.Fall53Part08 RiseSource.Size532.Fall53Part09 RiseSource.Size532.Fall53Part10 RiseSource.Size532.Fall53Part11 RiseSource.Size532.Fall53Part12 RiseSource.Size532.Fall53Part13 RiseSource.Size532.Fall53Part14 RiseSource.Size532.Fall53Part15 RiseSource.Size532.Fall53Part16 RiseSource.Size532.Fall53Part17 RiseSource.Size532.Fall53Proof RiseSource.Size532.Fall7 RiseSource.Size532.Fall7Keys RiseSource.Size532.Fall7Part01 RiseSource.Size532.Fall7Part02 RiseSource.Size532.Fall7Part03 RiseSource.Size532.Fall7Part04 RiseSource.Size532.Fall7Part05 RiseSource.Size532.Fall7Part06 RiseSource.Size532.Fall7Part07 RiseSource.Size532.Fall7Part08 RiseSource.Size532.Fall7Part09 RiseSource.Size532.Fall7Proof RiseSource.Size532.Grid RiseSource.Size532.Prefix532 RiseSource.Size532.Windows RiseSource.Size852.Boundary RiseSource.Size852.Complete RiseSource.Size852.Early1 RiseSource.Size852.Early10 RiseSource.Size852.Early11 RiseSource.Size852.Early12 RiseSource.Size852.Early13 RiseSource.Size852.Early14 RiseSource.Size852.Early15 RiseSource.Size852.Early16 RiseSource.Size852.Early17 RiseSource.Size852.Early18 RiseSource.Size852.Early19 RiseSource.Size852.Early2 RiseSource.Size852.Early20 RiseSource.Size852.Early3 RiseSource.Size852.Early4 RiseSource.Size852.Early5 RiseSource.Size852.Early6 RiseSource.Size852.Early7 RiseSource.Size852.Early8 RiseSource.Size852.Early9 RiseSource.Size852.Fall118 RiseSource.Size852.Fall118Keys1 RiseSource.Size852.Fall118Keys2 RiseSource.Size852.Fall118Keys3 RiseSource.Size852.Fall118Keys4 RiseSource.Size852.Fall118Keys5 RiseSource.Size852.Fall118Keys6 RiseSource.Size852.Fall118Keys7 RiseSource.Size852.Fall118Keys8 RiseSource.Size852.Fall118Part001 RiseSource.Size852.Fall118Part002 RiseSource.Size852.Fall118Part003 RiseSource.Size852.Fall118Part004 RiseSource.Size852.Fall118Part005 RiseSource.Size852.Fall118Part006 RiseSource.Size852.Fall118Part007 RiseSource.Size852.Fall118Part008 RiseSource.Size852.Fall118Part009 RiseSource.Size852.Fall118Part010 RiseSource.Size852.Fall118Part011 RiseSource.Size852.Fall118Part012 RiseSource.Size852.Fall118Part013 RiseSource.Size852.Fall118Part014 RiseSource.Size852.Fall118Part015 RiseSource.Size852.Fall118Part016 RiseSource.Size852.Fall118Part017 RiseSource.Size852.Fall118Part018 RiseSource.Size852.Fall118Part019 RiseSource.Size852.Fall118Part020 RiseSource.Size852.Fall118Part021 RiseSource.Size852.Fall118Part022 RiseSource.Size852.Fall118Part023 RiseSource.Size852.Fall118Part024 RiseSource.Size852.Fall118Part025 RiseSource.Size852.Fall118Part026 RiseSource.Size852.Fall118Part027 RiseSource.Size852.Fall118Part028 RiseSource.Size852.Fall118Part029 RiseSource.Size852.Fall118Part030 RiseSource.Size852.Fall118Part031 RiseSource.Size852.Fall118Part032 RiseSource.Size852.Fall118Part033 RiseSource.Size852.Fall118Part034 RiseSource.Size852.Fall118Part035 RiseSource.Size852.Fall118Part036 RiseSource.Size852.Fall118Part037 RiseSource.Size852.Fall118Part038 RiseSource.Size852.Fall118Part039 RiseSource.Size852.Fall118Part040 RiseSource.Size852.Fall118Part041 RiseSource.Size852.Fall118Part042 RiseSource.Size852.Fall118Part043 RiseSource.Size852.Fall118Part044 RiseSource.Size852.Fall118Part045 RiseSource.Size852.Fall118Part046 RiseSource.Size852.Fall118Part047 RiseSource.Size852.Fall118Part048 RiseSource.Size852.Fall118Part049 RiseSource.Size852.Fall118Part050 RiseSource.Size852.Fall118Part051 RiseSource.Size852.Fall118Part052 RiseSource.Size852.Fall118Part053 RiseSource.Size852.Fall118Part054 RiseSource.Size852.Fall118Proof RiseSource.Size852.Fall2 RiseSource.Size852.Fall212 RiseSource.Size852.Fall212Keys1 RiseSource.Size852.Fall212Keys2 RiseSource.Size852.Fall212Keys3 RiseSource.Size852.Fall212Keys4 RiseSource.Size852.Fall212Keys5 RiseSource.Size852.Fall212Keys6 RiseSource.Size852.Fall212Keys7 RiseSource.Size852.Fall212Keys8 RiseSource.Size852.Fall212Part001 RiseSource.Size852.Fall212Part002 RiseSource.Size852.Fall212Part003 RiseSource.Size852.Fall212Part004 RiseSource.Size852.Fall212Part005 RiseSource.Size852.Fall212Part006 RiseSource.Size852.Fall212Part007 RiseSource.Size852.Fall212Part008 RiseSource.Size852.Fall212Part009 RiseSource.Size852.Fall212Part010 RiseSource.Size852.Fall212Part011 RiseSource.Size852.Fall212Part012 RiseSource.Size852.Fall212Part013 RiseSource.Size852.Fall212Part014 RiseSource.Size852.Fall212Part015 RiseSource.Size852.Fall212Part016 RiseSource.Size852.Fall212Part017 RiseSource.Size852.Fall212Part018 RiseSource.Size852.Fall212Part019 RiseSource.Size852.Fall212Part020 RiseSource.Size852.Fall212Part021 RiseSource.Size852.Fall212Part022 RiseSource.Size852.Fall212Part023 RiseSource.Size852.Fall212Part024 RiseSource.Size852.Fall212Part025 RiseSource.Size852.Fall212Part026 RiseSource.Size852.Fall212Part027 RiseSource.Size852.Fall212Part028 RiseSource.Size852.Fall212Part029 RiseSource.Size852.Fall212Part030 RiseSource.Size852.Fall212Part031 RiseSource.Size852.Fall212Part032 RiseSource.Size852.Fall212Part033 RiseSource.Size852.Fall212Part034 RiseSource.Size852.Fall212Part035 RiseSource.Size852.Fall212Part036 RiseSource.Size852.Fall212Part037 RiseSource.Size852.Fall212Part038 RiseSource.Size852.Fall212Part039 RiseSource.Size852.Fall212Part040 RiseSource.Size852.Fall212Part041 RiseSource.Size852.Fall212Part042 RiseSource.Size852.Fall212Part043 RiseSource.Size852.Fall212Part044 RiseSource.Size852.Fall212Part045 RiseSource.Size852.Fall212Part046 RiseSource.Size852.Fall212Part047 RiseSource.Size852.Fall212Part048 RiseSource.Size852.Fall212Part049 RiseSource.Size852.Fall212Part050 RiseSource.Size852.Fall212Part051 RiseSource.Size852.Fall212Part052 RiseSource.Size852.Fall212Part053 RiseSource.Size852.Fall212Part054 RiseSource.Size852.Fall212Part055 RiseSource.Size852.Fall212Part056 RiseSource.Size852.Fall212Part057 RiseSource.Size852.Fall212Part058 RiseSource.Size852.Fall212Part059 RiseSource.Size852.Fall212Part060 RiseSource.Size852.Fall212Part061 RiseSource.Size852.Fall212Part062 RiseSource.Size852.Fall212Part063 RiseSource.Size852.Fall212Part064 RiseSource.Size852.Fall212Part065 RiseSource.Size852.Fall212Part066 RiseSource.Size852.Fall212Part067 RiseSource.Size852.Fall212Proof RiseSource.Size852.Fall25 RiseSource.Size852.Fall25Keys1 RiseSource.Size852.Fall25Keys2 RiseSource.Size852.Fall25Keys3 RiseSource.Size852.Fall25Keys4 RiseSource.Size852.Fall25Keys5 RiseSource.Size852.Fall25Keys6 RiseSource.Size852.Fall25Keys7 RiseSource.Size852.Fall25Keys8 RiseSource.Size852.Fall25Part001 RiseSource.Size852.Fall25Part002 RiseSource.Size852.Fall25Part003 RiseSource.Size852.Fall25Part004 RiseSource.Size852.Fall25Part005 RiseSource.Size852.Fall25Part006 RiseSource.Size852.Fall25Part007 RiseSource.Size852.Fall25Part008 RiseSource.Size852.Fall25Part009 RiseSource.Size852.Fall25Part010 RiseSource.Size852.Fall25Part011 RiseSource.Size852.Fall25Part012 RiseSource.Size852.Fall25Part013 RiseSource.Size852.Fall25Part014 RiseSource.Size852.Fall25Part015 RiseSource.Size852.Fall25Part016 RiseSource.Size852.Fall25Part017 RiseSource.Size852.Fall25Part018 RiseSource.Size852.Fall25Part019 RiseSource.Size852.Fall25Part020 RiseSource.Size852.Fall25Part021 RiseSource.Size852.Fall25Part022 RiseSource.Size852.Fall25Part023 RiseSource.Size852.Fall25Part024 RiseSource.Size852.Fall25Part025 RiseSource.Size852.Fall25Proof RiseSource.Size852.Fall2Keys1 RiseSource.Size852.Fall2Keys2 RiseSource.Size852.Fall2Keys3 RiseSource.Size852.Fall2Keys4 RiseSource.Size852.Fall2Keys5 RiseSource.Size852.Fall2Keys6 RiseSource.Size852.Fall2Keys7 RiseSource.Size852.Fall2Keys8 RiseSource.Size852.Fall2Part001 RiseSource.Size852.Fall2Part002 RiseSource.Size852.Fall2Part003 RiseSource.Size852.Fall2Part004 RiseSource.Size852.Fall2Proof RiseSource.Size852.Fall360 RiseSource.Size852.Fall360Keys1 RiseSource.Size852.Fall360Keys2 RiseSource.Size852.Fall360Keys3 RiseSource.Size852.Fall360Keys4 RiseSource.Size852.Fall360Keys5 RiseSource.Size852.Fall360Keys6 RiseSource.Size852.Fall360Keys7 RiseSource.Size852.Fall360Keys8 RiseSource.Size852.Fall360Part001 RiseSource.Size852.Fall360Part002 RiseSource.Size852.Fall360Part003 RiseSource.Size852.Fall360Part004 RiseSource.Size852.Fall360Part005 RiseSource.Size852.Fall360Part006 RiseSource.Size852.Fall360Part007 RiseSource.Size852.Fall360Part008 RiseSource.Size852.Fall360Part009 RiseSource.Size852.Fall360Part010 RiseSource.Size852.Fall360Part011 RiseSource.Size852.Fall360Part012 RiseSource.Size852.Fall360Part013 RiseSource.Size852.Fall360Part014 RiseSource.Size852.Fall360Part015 RiseSource.Size852.Fall360Part016 RiseSource.Size852.Fall360Part017 RiseSource.Size852.Fall360Part018 RiseSource.Size852.Fall360Part019 RiseSource.Size852.Fall360Part020 RiseSource.Size852.Fall360Part021 RiseSource.Size852.Fall360Part022 RiseSource.Size852.Fall360Part023 RiseSource.Size852.Fall360Part024 RiseSource.Size852.Fall360Part025 RiseSource.Size852.Fall360Part026 RiseSource.Size852.Fall360Part027 RiseSource.Size852.Fall360Part028 RiseSource.Size852.Fall360Part029 RiseSource.Size852.Fall360Part030 RiseSource.Size852.Fall360Part031 RiseSource.Size852.Fall360Part032 RiseSource.Size852.Fall360Part033 RiseSource.Size852.Fall360Part034 RiseSource.Size852.Fall360Part035 RiseSource.Size852.Fall360Part036 RiseSource.Size852.Fall360Part037 RiseSource.Size852.Fall360Part038 RiseSource.Size852.Fall360Part039 RiseSource.Size852.Fall360Part040 RiseSource.Size852.Fall360Part041 RiseSource.Size852.Fall360Part042 RiseSource.Size852.Fall360Part043 RiseSource.Size852.Fall360Part044 RiseSource.Size852.Fall360Part045 RiseSource.Size852.Fall360Part046 RiseSource.Size852.Fall360Part047 RiseSource.Size852.Fall360Part048 RiseSource.Size852.Fall360Part049 RiseSource.Size852.Fall360Part050 RiseSource.Size852.Fall360Part051 RiseSource.Size852.Fall360Part052 RiseSource.Size852.Fall360Part053 RiseSource.Size852.Fall360Part054 RiseSource.Size852.Fall360Part055 RiseSource.Size852.Fall360Part056 RiseSource.Size852.Fall360Part057 RiseSource.Size852.Fall360Part058 RiseSource.Size852.Fall360Part059 RiseSource.Size852.Fall360Part060 RiseSource.Size852.Fall360Part061 RiseSource.Size852.Fall360Part062 RiseSource.Size852.Fall360Part063 RiseSource.Size852.Fall360Part064 RiseSource.Size852.Fall360Part065 RiseSource.Size852.Fall360Part066 RiseSource.Size852.Fall360Part067 RiseSource.Size852.Fall360Part068 RiseSource.Size852.Fall360Part069 RiseSource.Size852.Fall360Proof RiseSource.Size852.Fall58 RiseSource.Size852.Fall585 RiseSource.Size852.Fall585Keys1 RiseSource.Size852.Fall585Keys2 RiseSource.Size852.Fall585Keys3 RiseSource.Size852.Fall585Keys4 RiseSource.Size852.Fall585Keys5 RiseSource.Size852.Fall585Keys6 RiseSource.Size852.Fall585Keys7 RiseSource.Size852.Fall585Keys8 RiseSource.Size852.Fall585Part001 RiseSource.Size852.Fall585Part002 RiseSource.Size852.Fall585Part003 RiseSource.Size852.Fall585Part004 RiseSource.Size852.Fall585Part005 RiseSource.Size852.Fall585Part006 RiseSource.Size852.Fall585Part007 RiseSource.Size852.Fall585Part008 RiseSource.Size852.Fall585Part009 RiseSource.Size852.Fall585Part010 RiseSource.Size852.Fall585Part011 RiseSource.Size852.Fall585Part012 RiseSource.Size852.Fall585Part013 RiseSource.Size852.Fall585Part014 RiseSource.Size852.Fall585Part015 RiseSource.Size852.Fall585Part016 RiseSource.Size852.Fall585Part017 RiseSource.Size852.Fall585Part018 RiseSource.Size852.Fall585Part019 RiseSource.Size852.Fall585Part020 RiseSource.Size852.Fall585Part021 RiseSource.Size852.Fall585Part022 RiseSource.Size852.Fall585Part023 RiseSource.Size852.Fall585Part024 RiseSource.Size852.Fall585Part025 RiseSource.Size852.Fall585Part026 RiseSource.Size852.Fall585Part027 RiseSource.Size852.Fall585Part028 RiseSource.Size852.Fall585Part029 RiseSource.Size852.Fall585Part030 RiseSource.Size852.Fall585Part031 RiseSource.Size852.Fall585Part032 RiseSource.Size852.Fall585Part033 RiseSource.Size852.Fall585Part034 RiseSource.Size852.Fall585Part035 RiseSource.Size852.Fall585Part036 RiseSource.Size852.Fall585Part037 RiseSource.Size852.Fall585Part038 RiseSource.Size852.Fall585Part039 RiseSource.Size852.Fall585Part040 RiseSource.Size852.Fall585Part041 RiseSource.Size852.Fall585Part042 RiseSource.Size852.Fall585Part043 RiseSource.Size852.Fall585Part044 RiseSource.Size852.Fall585Part045 RiseSource.Size852.Fall585Part046 RiseSource.Size852.Fall585Part047 RiseSource.Size852.Fall585Part048 RiseSource.Size852.Fall585Part049 RiseSource.Size852.Fall585Part050 RiseSource.Size852.Fall585Part051 RiseSource.Size852.Fall585Part052 RiseSource.Size852.Fall585Part053 RiseSource.Size852.Fall585Part054 RiseSource.Size852.Fall585Part055 RiseSource.Size852.Fall585Part056 RiseSource.Size852.Fall585Part057 RiseSource.Size852.Fall585Proof RiseSource.Size852.Fall58Keys1 RiseSource.Size852.Fall58Keys2 RiseSource.Size852.Fall58Keys3 RiseSource.Size852.Fall58Keys4 RiseSource.Size852.Fall58Keys5 RiseSource.Size852.Fall58Keys6 RiseSource.Size852.Fall58Keys7 RiseSource.Size852.Fall58Keys8 RiseSource.Size852.Fall58Part001 RiseSource.Size852.Fall58Part002 RiseSource.Size852.Fall58Part003 RiseSource.Size852.Fall58Part004 RiseSource.Size852.Fall58Part005 RiseSource.Size852.Fall58Part006 RiseSource.Size852.Fall58Part007 RiseSource.Size852.Fall58Part008 RiseSource.Size852.Fall58Part009 RiseSource.Size852.Fall58Part010 RiseSource.Size852.Fall58Part011 RiseSource.Size852.Fall58Part012 RiseSource.Size852.Fall58Part013 RiseSource.Size852.Fall58Part014 RiseSource.Size852.Fall58Part015 RiseSource.Size852.Fall58Part016 RiseSource.Size852.Fall58Part017 RiseSource.Size852.Fall58Part018 RiseSource.Size852.Fall58Part019 RiseSource.Size852.Fall58Part020 RiseSource.Size852.Fall58Part021 RiseSource.Size852.Fall58Part022 RiseSource.Size852.Fall58Part023 RiseSource.Size852.Fall58Part024 RiseSource.Size852.Fall58Part025 RiseSource.Size852.Fall58Part026 RiseSource.Size852.Fall58Part027 RiseSource.Size852.Fall58Part028 RiseSource.Size852.Fall58Part029 RiseSource.Size852.Fall58Part030 RiseSource.Size852.Fall58Part031 RiseSource.Size852.Fall58Part032 RiseSource.Size852.Fall58Part033 RiseSource.Size852.Fall58Part034 RiseSource.Size852.Fall58Part035 RiseSource.Size852.Fall58Part036 RiseSource.Size852.Fall58Part037 RiseSource.Size852.Fall58Part038 RiseSource.Size852.Fall58Part039 RiseSource.Size852.Fall58Part040 RiseSource.Size852.Fall58Part041 RiseSource.Size852.Fall58Part042 RiseSource.Size852.Fall58Proof RiseSource.Size852.Fall9 RiseSource.Size852.Fall9Keys1 RiseSource.Size852.Fall9Keys2 RiseSource.Size852.Fall9Keys3 RiseSource.Size852.Fall9Keys4 RiseSource.Size852.Fall9Keys5 RiseSource.Size852.Fall9Keys6 RiseSource.Size852.Fall9Keys7 RiseSource.Size852.Fall9Keys8 RiseSource.Size852.Fall9Part001 RiseSource.Size852.Fall9Part002 RiseSource.Size852.Fall9Part003 RiseSource.Size852.Fall9Part004 RiseSource.Size852.Fall9Part005 RiseSource.Size852.Fall9Part006 RiseSource.Size852.Fall9Part007 RiseSource.Size852.Fall9Part008 RiseSource.Size852.Fall9Part009 RiseSource.Size852.Fall9Part010 RiseSource.Size852.Fall9Part011 RiseSource.Size852.Fall9Part012 RiseSource.Size852.Fall9Proof RiseSource.Size852.Prefix852 RiseSource.Size852.PureInv852 RiseSource.Slice RiseSource.SliceAlign RiseSource.SliceBatch RiseSource.SliceBits RiseSource.SliceBounds RiseSource.SliceEdge RiseSource.SliceGen RiseSource.SliceGroup RiseSource.SliceIndex RiseSource.SliceSound RiseSource.Stream RiseSource.StreamSound RiseSource.Verify Row23 Row24 Row25 Row26 Row27 Row28 Row29 Row30 Row31 Row32 Rows32 Rows33 RunBridge RunPlan ScalePair SecondPass SevenTriples Seventy SeventyFive Shapes Shared SharpLanding SharpMasks ShiftedGap ShortBlocks SinglePair StrideInverse StrideJoint StridePair StrideReady StrideTarget Tall ThreeCaps ThreeShapes Tier77 Tiered Top2pCap Top2pCheck Top2pSound Transfer Triple1444.T000 Triple1444.T003 Triple1444.T006 Triple1444.T009 Triple1444.T012 Triple1444.T015 Triple1444.T018 Triple1444.T021 Triple1444.T024 Triple1444.T028 Triple1444.T032 Triple1444.T036 Triple1444.T040 Triple1444.T044 Triple1444.T048 Triple1444.T053 Triple1444.T058 Triple1444.T063 Triple1444.T069 Triple1444.T075 Triple1444.T082 Triple1444.T090 Triple1444.T100 Triple1444.T113 Triple1444.T128 Triple77 Triple81 Triple905.P000 Triple905.P003 Triple905.P006 Triple905.P009 Triple905.P012 Triple905.P016 Triple905.P020 Triple905.P024 Triple905.P028 Triple905.P033 Triple905.P038 Triple905.P043 Triple905.P048 Triple905.P054 Triple905.P060 Triple905.P067 Triple905.P075 Triple905.P086 TripleCheck TripleMax TripleRoute TripleSound TripleTables Triples TwoCuts TwoLandings Wide Window131 Window348 Window563 WindowBits WindowBounds WindowCheck WindowRoute WindowSound Witnesses WordFilter 
#axioms_of_module FullBounds
#axioms_of_module Four532
#axioms_of_module Pair858
#axioms_of_module RiseSource.Size532.Complete
#axioms_of_module RiseSource.Size852.Complete
#axioms_of_module RiseSource.PureBridge
#axioms_of_module RiseSource.PureBuilder
#axioms_of_module RiseSource.Size532.Builder

/-! ## D. Names produced in the new modules. -/
#module_names_report Four532 FullBounds Pair858 RiseSource.PureBridge RiseSource.PureBuilder RiseSource.PureKernel RiseSource.Size532.Boundary RiseSource.Size532.Builder RiseSource.Size532.Codes RiseSource.Size532.Complete RiseSource.Size532.Early1 RiseSource.Size532.Early2 RiseSource.Size532.Early3 RiseSource.Size532.Early4 RiseSource.Size532.Early5 RiseSource.Size532.Fall107 RiseSource.Size532.Fall107Keys RiseSource.Size532.Fall107Part01 RiseSource.Size532.Fall107Part02 RiseSource.Size532.Fall107Part03 RiseSource.Size532.Fall107Part04 RiseSource.Size532.Fall107Part05 RiseSource.Size532.Fall107Part06 RiseSource.Size532.Fall107Part07 RiseSource.Size532.Fall107Part08 RiseSource.Size532.Fall107Part09 RiseSource.Size532.Fall107Part10 RiseSource.Size532.Fall107Part11 RiseSource.Size532.Fall107Part12 RiseSource.Size532.Fall107Part13 RiseSource.Size532.Fall107Part14 RiseSource.Size532.Fall107Part15 RiseSource.Size532.Fall107Part16 RiseSource.Size532.Fall107Part17 RiseSource.Size532.Fall107Part18 RiseSource.Size532.Fall107Part19 RiseSource.Size532.Fall107Proof RiseSource.Size532.Fall188 RiseSource.Size532.Fall188Keys RiseSource.Size532.Fall188Part01 RiseSource.Size532.Fall188Part02 RiseSource.Size532.Fall188Part03 RiseSource.Size532.Fall188Part04 RiseSource.Size532.Fall188Part05 RiseSource.Size532.Fall188Part06 RiseSource.Size532.Fall188Part07 RiseSource.Size532.Fall188Part08 RiseSource.Size532.Fall188Part09 RiseSource.Size532.Fall188Part10 RiseSource.Size532.Fall188Part11 RiseSource.Size532.Fall188Part12 RiseSource.Size532.Fall188Part13 RiseSource.Size532.Fall188Part14 RiseSource.Size532.Fall188Part15 RiseSource.Size532.Fall188Part16 RiseSource.Size532.Fall188Part17 RiseSource.Size532.Fall188Part18 RiseSource.Size532.Fall188Part19 RiseSource.Size532.Fall188Part20 RiseSource.Size532.Fall188Part21 RiseSource.Size532.Fall188Part22 RiseSource.Size532.Fall188Proof RiseSource.Size532.Fall2 RiseSource.Size532.Fall23 RiseSource.Size532.Fall23Keys RiseSource.Size532.Fall23Part01 RiseSource.Size532.Fall23Part02 RiseSource.Size532.Fall23Part03 RiseSource.Size532.Fall23Part04 RiseSource.Size532.Fall23Part05 RiseSource.Size532.Fall23Part06 RiseSource.Size532.Fall23Part07 RiseSource.Size532.Fall23Part08 RiseSource.Size532.Fall23Part09 RiseSource.Size532.Fall23Part10 RiseSource.Size532.Fall23Part11 RiseSource.Size532.Fall23Part12 RiseSource.Size532.Fall23Proof RiseSource.Size532.Fall2Keys RiseSource.Size532.Fall2Part01 RiseSource.Size532.Fall2Part02 RiseSource.Size532.Fall2Part03 RiseSource.Size532.Fall2Part04 RiseSource.Size532.Fall2Part05 RiseSource.Size532.Fall2Proof RiseSource.Size532.Fall320 RiseSource.Size532.Fall320Keys RiseSource.Size532.Fall320Part01 RiseSource.Size532.Fall320Part02 RiseSource.Size532.Fall320Part03 RiseSource.Size532.Fall320Part04 RiseSource.Size532.Fall320Part05 RiseSource.Size532.Fall320Part06 RiseSource.Size532.Fall320Part07 RiseSource.Size532.Fall320Part08 RiseSource.Size532.Fall320Part09 RiseSource.Size532.Fall320Part10 RiseSource.Size532.Fall320Part11 RiseSource.Size532.Fall320Part12 RiseSource.Size532.Fall320Part13 RiseSource.Size532.Fall320Part14 RiseSource.Size532.Fall320Part15 RiseSource.Size532.Fall320Part16 RiseSource.Size532.Fall320Part17 RiseSource.Size532.Fall320Part18 RiseSource.Size532.Fall320Part19 RiseSource.Size532.Fall320Part20 RiseSource.Size532.Fall320Part21 RiseSource.Size532.Fall320Part22 RiseSource.Size532.Fall320Proof RiseSource.Size532.Fall53 RiseSource.Size532.Fall53Keys RiseSource.Size532.Fall53Part01 RiseSource.Size532.Fall53Part02 RiseSource.Size532.Fall53Part03 RiseSource.Size532.Fall53Part04 RiseSource.Size532.Fall53Part05 RiseSource.Size532.Fall53Part06 RiseSource.Size532.Fall53Part07 RiseSource.Size532.Fall53Part08 RiseSource.Size532.Fall53Part09 RiseSource.Size532.Fall53Part10 RiseSource.Size532.Fall53Part11 RiseSource.Size532.Fall53Part12 RiseSource.Size532.Fall53Part13 RiseSource.Size532.Fall53Part14 RiseSource.Size532.Fall53Part15 RiseSource.Size532.Fall53Part16 RiseSource.Size532.Fall53Part17 RiseSource.Size532.Fall53Proof RiseSource.Size532.Fall7 RiseSource.Size532.Fall7Keys RiseSource.Size532.Fall7Part01 RiseSource.Size532.Fall7Part02 RiseSource.Size532.Fall7Part03 RiseSource.Size532.Fall7Part04 RiseSource.Size532.Fall7Part05 RiseSource.Size532.Fall7Part06 RiseSource.Size532.Fall7Part07 RiseSource.Size532.Fall7Part08 RiseSource.Size532.Fall7Part09 RiseSource.Size532.Fall7Proof RiseSource.Size532.Grid RiseSource.Size532.Prefix532 RiseSource.Size532.Windows RiseSource.Size852.Boundary RiseSource.Size852.Complete RiseSource.Size852.Early1 RiseSource.Size852.Early10 RiseSource.Size852.Early11 RiseSource.Size852.Early12 RiseSource.Size852.Early13 RiseSource.Size852.Early14 RiseSource.Size852.Early15 RiseSource.Size852.Early16 RiseSource.Size852.Early17 RiseSource.Size852.Early18 RiseSource.Size852.Early19 RiseSource.Size852.Early2 RiseSource.Size852.Early20 RiseSource.Size852.Early3 RiseSource.Size852.Early4 RiseSource.Size852.Early5 RiseSource.Size852.Early6 RiseSource.Size852.Early7 RiseSource.Size852.Early8 RiseSource.Size852.Early9 RiseSource.Size852.Fall118 RiseSource.Size852.Fall118Keys1 RiseSource.Size852.Fall118Keys2 RiseSource.Size852.Fall118Keys3 RiseSource.Size852.Fall118Keys4 RiseSource.Size852.Fall118Keys5 RiseSource.Size852.Fall118Keys6 RiseSource.Size852.Fall118Keys7 RiseSource.Size852.Fall118Keys8 RiseSource.Size852.Fall118Part001 RiseSource.Size852.Fall118Part002 RiseSource.Size852.Fall118Part003 RiseSource.Size852.Fall118Part004 RiseSource.Size852.Fall118Part005 RiseSource.Size852.Fall118Part006 RiseSource.Size852.Fall118Part007 RiseSource.Size852.Fall118Part008 RiseSource.Size852.Fall118Part009 RiseSource.Size852.Fall118Part010 RiseSource.Size852.Fall118Part011 RiseSource.Size852.Fall118Part012 RiseSource.Size852.Fall118Part013 RiseSource.Size852.Fall118Part014 RiseSource.Size852.Fall118Part015 RiseSource.Size852.Fall118Part016 RiseSource.Size852.Fall118Part017 RiseSource.Size852.Fall118Part018 RiseSource.Size852.Fall118Part019 RiseSource.Size852.Fall118Part020 RiseSource.Size852.Fall118Part021 RiseSource.Size852.Fall118Part022 RiseSource.Size852.Fall118Part023 RiseSource.Size852.Fall118Part024 RiseSource.Size852.Fall118Part025 RiseSource.Size852.Fall118Part026 RiseSource.Size852.Fall118Part027 RiseSource.Size852.Fall118Part028 RiseSource.Size852.Fall118Part029 RiseSource.Size852.Fall118Part030 RiseSource.Size852.Fall118Part031 RiseSource.Size852.Fall118Part032 RiseSource.Size852.Fall118Part033 RiseSource.Size852.Fall118Part034 RiseSource.Size852.Fall118Part035 RiseSource.Size852.Fall118Part036 RiseSource.Size852.Fall118Part037 RiseSource.Size852.Fall118Part038 RiseSource.Size852.Fall118Part039 RiseSource.Size852.Fall118Part040 RiseSource.Size852.Fall118Part041 RiseSource.Size852.Fall118Part042 RiseSource.Size852.Fall118Part043 RiseSource.Size852.Fall118Part044 RiseSource.Size852.Fall118Part045 RiseSource.Size852.Fall118Part046 RiseSource.Size852.Fall118Part047 RiseSource.Size852.Fall118Part048 RiseSource.Size852.Fall118Part049 RiseSource.Size852.Fall118Part050 RiseSource.Size852.Fall118Part051 RiseSource.Size852.Fall118Part052 RiseSource.Size852.Fall118Part053 RiseSource.Size852.Fall118Part054 RiseSource.Size852.Fall118Proof RiseSource.Size852.Fall2 RiseSource.Size852.Fall212 RiseSource.Size852.Fall212Keys1 RiseSource.Size852.Fall212Keys2 RiseSource.Size852.Fall212Keys3 RiseSource.Size852.Fall212Keys4 RiseSource.Size852.Fall212Keys5 RiseSource.Size852.Fall212Keys6 RiseSource.Size852.Fall212Keys7 RiseSource.Size852.Fall212Keys8 RiseSource.Size852.Fall212Part001 RiseSource.Size852.Fall212Part002 RiseSource.Size852.Fall212Part003 RiseSource.Size852.Fall212Part004 RiseSource.Size852.Fall212Part005 RiseSource.Size852.Fall212Part006 RiseSource.Size852.Fall212Part007 RiseSource.Size852.Fall212Part008 RiseSource.Size852.Fall212Part009 RiseSource.Size852.Fall212Part010 RiseSource.Size852.Fall212Part011 RiseSource.Size852.Fall212Part012 RiseSource.Size852.Fall212Part013 RiseSource.Size852.Fall212Part014 RiseSource.Size852.Fall212Part015 RiseSource.Size852.Fall212Part016 RiseSource.Size852.Fall212Part017 RiseSource.Size852.Fall212Part018 RiseSource.Size852.Fall212Part019 RiseSource.Size852.Fall212Part020 RiseSource.Size852.Fall212Part021 RiseSource.Size852.Fall212Part022 RiseSource.Size852.Fall212Part023 RiseSource.Size852.Fall212Part024 RiseSource.Size852.Fall212Part025 RiseSource.Size852.Fall212Part026 RiseSource.Size852.Fall212Part027 RiseSource.Size852.Fall212Part028 RiseSource.Size852.Fall212Part029 RiseSource.Size852.Fall212Part030 RiseSource.Size852.Fall212Part031 RiseSource.Size852.Fall212Part032 RiseSource.Size852.Fall212Part033 RiseSource.Size852.Fall212Part034 RiseSource.Size852.Fall212Part035 RiseSource.Size852.Fall212Part036 RiseSource.Size852.Fall212Part037 RiseSource.Size852.Fall212Part038 RiseSource.Size852.Fall212Part039 RiseSource.Size852.Fall212Part040 RiseSource.Size852.Fall212Part041 RiseSource.Size852.Fall212Part042 RiseSource.Size852.Fall212Part043 RiseSource.Size852.Fall212Part044 RiseSource.Size852.Fall212Part045 RiseSource.Size852.Fall212Part046 RiseSource.Size852.Fall212Part047 RiseSource.Size852.Fall212Part048 RiseSource.Size852.Fall212Part049 RiseSource.Size852.Fall212Part050 RiseSource.Size852.Fall212Part051 RiseSource.Size852.Fall212Part052 RiseSource.Size852.Fall212Part053 RiseSource.Size852.Fall212Part054 RiseSource.Size852.Fall212Part055 RiseSource.Size852.Fall212Part056 RiseSource.Size852.Fall212Part057 RiseSource.Size852.Fall212Part058 RiseSource.Size852.Fall212Part059 RiseSource.Size852.Fall212Part060 RiseSource.Size852.Fall212Part061 RiseSource.Size852.Fall212Part062 RiseSource.Size852.Fall212Part063 RiseSource.Size852.Fall212Part064 RiseSource.Size852.Fall212Part065 RiseSource.Size852.Fall212Part066 RiseSource.Size852.Fall212Part067 RiseSource.Size852.Fall212Proof RiseSource.Size852.Fall25 RiseSource.Size852.Fall25Keys1 RiseSource.Size852.Fall25Keys2 RiseSource.Size852.Fall25Keys3 RiseSource.Size852.Fall25Keys4 RiseSource.Size852.Fall25Keys5 RiseSource.Size852.Fall25Keys6 RiseSource.Size852.Fall25Keys7 RiseSource.Size852.Fall25Keys8 RiseSource.Size852.Fall25Part001 RiseSource.Size852.Fall25Part002 RiseSource.Size852.Fall25Part003 RiseSource.Size852.Fall25Part004 RiseSource.Size852.Fall25Part005 RiseSource.Size852.Fall25Part006 RiseSource.Size852.Fall25Part007 RiseSource.Size852.Fall25Part008 RiseSource.Size852.Fall25Part009 RiseSource.Size852.Fall25Part010 RiseSource.Size852.Fall25Part011 RiseSource.Size852.Fall25Part012 RiseSource.Size852.Fall25Part013 RiseSource.Size852.Fall25Part014 RiseSource.Size852.Fall25Part015 RiseSource.Size852.Fall25Part016 RiseSource.Size852.Fall25Part017 RiseSource.Size852.Fall25Part018 RiseSource.Size852.Fall25Part019 RiseSource.Size852.Fall25Part020 RiseSource.Size852.Fall25Part021 RiseSource.Size852.Fall25Part022 RiseSource.Size852.Fall25Part023 RiseSource.Size852.Fall25Part024 RiseSource.Size852.Fall25Part025 RiseSource.Size852.Fall25Proof RiseSource.Size852.Fall2Keys1 RiseSource.Size852.Fall2Keys2 RiseSource.Size852.Fall2Keys3 RiseSource.Size852.Fall2Keys4 RiseSource.Size852.Fall2Keys5 RiseSource.Size852.Fall2Keys6 RiseSource.Size852.Fall2Keys7 RiseSource.Size852.Fall2Keys8 RiseSource.Size852.Fall2Part001 RiseSource.Size852.Fall2Part002 RiseSource.Size852.Fall2Part003 RiseSource.Size852.Fall2Part004 RiseSource.Size852.Fall2Proof RiseSource.Size852.Fall360 RiseSource.Size852.Fall360Keys1 RiseSource.Size852.Fall360Keys2 RiseSource.Size852.Fall360Keys3 RiseSource.Size852.Fall360Keys4 RiseSource.Size852.Fall360Keys5 RiseSource.Size852.Fall360Keys6 RiseSource.Size852.Fall360Keys7 RiseSource.Size852.Fall360Keys8 RiseSource.Size852.Fall360Part001 RiseSource.Size852.Fall360Part002 RiseSource.Size852.Fall360Part003 RiseSource.Size852.Fall360Part004 RiseSource.Size852.Fall360Part005 RiseSource.Size852.Fall360Part006 RiseSource.Size852.Fall360Part007 RiseSource.Size852.Fall360Part008 RiseSource.Size852.Fall360Part009 RiseSource.Size852.Fall360Part010 RiseSource.Size852.Fall360Part011 RiseSource.Size852.Fall360Part012 RiseSource.Size852.Fall360Part013 RiseSource.Size852.Fall360Part014 RiseSource.Size852.Fall360Part015 RiseSource.Size852.Fall360Part016 RiseSource.Size852.Fall360Part017 RiseSource.Size852.Fall360Part018 RiseSource.Size852.Fall360Part019 RiseSource.Size852.Fall360Part020 RiseSource.Size852.Fall360Part021 RiseSource.Size852.Fall360Part022 RiseSource.Size852.Fall360Part023 RiseSource.Size852.Fall360Part024 RiseSource.Size852.Fall360Part025 RiseSource.Size852.Fall360Part026 RiseSource.Size852.Fall360Part027 RiseSource.Size852.Fall360Part028 RiseSource.Size852.Fall360Part029 RiseSource.Size852.Fall360Part030 RiseSource.Size852.Fall360Part031 RiseSource.Size852.Fall360Part032 RiseSource.Size852.Fall360Part033 RiseSource.Size852.Fall360Part034 RiseSource.Size852.Fall360Part035 RiseSource.Size852.Fall360Part036 RiseSource.Size852.Fall360Part037 RiseSource.Size852.Fall360Part038 RiseSource.Size852.Fall360Part039 RiseSource.Size852.Fall360Part040 RiseSource.Size852.Fall360Part041 RiseSource.Size852.Fall360Part042 RiseSource.Size852.Fall360Part043 RiseSource.Size852.Fall360Part044 RiseSource.Size852.Fall360Part045 RiseSource.Size852.Fall360Part046 RiseSource.Size852.Fall360Part047 RiseSource.Size852.Fall360Part048 RiseSource.Size852.Fall360Part049 RiseSource.Size852.Fall360Part050 RiseSource.Size852.Fall360Part051 RiseSource.Size852.Fall360Part052 RiseSource.Size852.Fall360Part053 RiseSource.Size852.Fall360Part054 RiseSource.Size852.Fall360Part055 RiseSource.Size852.Fall360Part056 RiseSource.Size852.Fall360Part057 RiseSource.Size852.Fall360Part058 RiseSource.Size852.Fall360Part059 RiseSource.Size852.Fall360Part060 RiseSource.Size852.Fall360Part061 RiseSource.Size852.Fall360Part062 RiseSource.Size852.Fall360Part063 RiseSource.Size852.Fall360Part064 RiseSource.Size852.Fall360Part065 RiseSource.Size852.Fall360Part066 RiseSource.Size852.Fall360Part067 RiseSource.Size852.Fall360Part068 RiseSource.Size852.Fall360Part069 RiseSource.Size852.Fall360Proof RiseSource.Size852.Fall58 RiseSource.Size852.Fall585 RiseSource.Size852.Fall585Keys1 RiseSource.Size852.Fall585Keys2 RiseSource.Size852.Fall585Keys3 RiseSource.Size852.Fall585Keys4 RiseSource.Size852.Fall585Keys5 RiseSource.Size852.Fall585Keys6 RiseSource.Size852.Fall585Keys7 RiseSource.Size852.Fall585Keys8 RiseSource.Size852.Fall585Part001 RiseSource.Size852.Fall585Part002 RiseSource.Size852.Fall585Part003 RiseSource.Size852.Fall585Part004 RiseSource.Size852.Fall585Part005 RiseSource.Size852.Fall585Part006 RiseSource.Size852.Fall585Part007 RiseSource.Size852.Fall585Part008 RiseSource.Size852.Fall585Part009 RiseSource.Size852.Fall585Part010 RiseSource.Size852.Fall585Part011 RiseSource.Size852.Fall585Part012 RiseSource.Size852.Fall585Part013 RiseSource.Size852.Fall585Part014 RiseSource.Size852.Fall585Part015 RiseSource.Size852.Fall585Part016 RiseSource.Size852.Fall585Part017 RiseSource.Size852.Fall585Part018 RiseSource.Size852.Fall585Part019 RiseSource.Size852.Fall585Part020 RiseSource.Size852.Fall585Part021 RiseSource.Size852.Fall585Part022 RiseSource.Size852.Fall585Part023 RiseSource.Size852.Fall585Part024 RiseSource.Size852.Fall585Part025 RiseSource.Size852.Fall585Part026 RiseSource.Size852.Fall585Part027 RiseSource.Size852.Fall585Part028 RiseSource.Size852.Fall585Part029 RiseSource.Size852.Fall585Part030 RiseSource.Size852.Fall585Part031 RiseSource.Size852.Fall585Part032 RiseSource.Size852.Fall585Part033 RiseSource.Size852.Fall585Part034 RiseSource.Size852.Fall585Part035 RiseSource.Size852.Fall585Part036 RiseSource.Size852.Fall585Part037 RiseSource.Size852.Fall585Part038 RiseSource.Size852.Fall585Part039 RiseSource.Size852.Fall585Part040 RiseSource.Size852.Fall585Part041 RiseSource.Size852.Fall585Part042 RiseSource.Size852.Fall585Part043 RiseSource.Size852.Fall585Part044 RiseSource.Size852.Fall585Part045 RiseSource.Size852.Fall585Part046 RiseSource.Size852.Fall585Part047 RiseSource.Size852.Fall585Part048 RiseSource.Size852.Fall585Part049 RiseSource.Size852.Fall585Part050 RiseSource.Size852.Fall585Part051 RiseSource.Size852.Fall585Part052 RiseSource.Size852.Fall585Part053 RiseSource.Size852.Fall585Part054 RiseSource.Size852.Fall585Part055 RiseSource.Size852.Fall585Part056 RiseSource.Size852.Fall585Part057 RiseSource.Size852.Fall585Proof RiseSource.Size852.Fall58Keys1 RiseSource.Size852.Fall58Keys2 RiseSource.Size852.Fall58Keys3 RiseSource.Size852.Fall58Keys4 RiseSource.Size852.Fall58Keys5 RiseSource.Size852.Fall58Keys6 RiseSource.Size852.Fall58Keys7 RiseSource.Size852.Fall58Keys8 RiseSource.Size852.Fall58Part001 RiseSource.Size852.Fall58Part002 RiseSource.Size852.Fall58Part003 RiseSource.Size852.Fall58Part004 RiseSource.Size852.Fall58Part005 RiseSource.Size852.Fall58Part006 RiseSource.Size852.Fall58Part007 RiseSource.Size852.Fall58Part008 RiseSource.Size852.Fall58Part009 RiseSource.Size852.Fall58Part010 RiseSource.Size852.Fall58Part011 RiseSource.Size852.Fall58Part012 RiseSource.Size852.Fall58Part013 RiseSource.Size852.Fall58Part014 RiseSource.Size852.Fall58Part015 RiseSource.Size852.Fall58Part016 RiseSource.Size852.Fall58Part017 RiseSource.Size852.Fall58Part018 RiseSource.Size852.Fall58Part019 RiseSource.Size852.Fall58Part020 RiseSource.Size852.Fall58Part021 RiseSource.Size852.Fall58Part022 RiseSource.Size852.Fall58Part023 RiseSource.Size852.Fall58Part024 RiseSource.Size852.Fall58Part025 RiseSource.Size852.Fall58Part026 RiseSource.Size852.Fall58Part027 RiseSource.Size852.Fall58Part028 RiseSource.Size852.Fall58Part029 RiseSource.Size852.Fall58Part030 RiseSource.Size852.Fall58Part031 RiseSource.Size852.Fall58Part032 RiseSource.Size852.Fall58Part033 RiseSource.Size852.Fall58Part034 RiseSource.Size852.Fall58Part035 RiseSource.Size852.Fall58Part036 RiseSource.Size852.Fall58Part037 RiseSource.Size852.Fall58Part038 RiseSource.Size852.Fall58Part039 RiseSource.Size852.Fall58Part040 RiseSource.Size852.Fall58Part041 RiseSource.Size852.Fall58Part042 RiseSource.Size852.Fall58Proof RiseSource.Size852.Fall9 RiseSource.Size852.Fall9Keys1 RiseSource.Size852.Fall9Keys2 RiseSource.Size852.Fall9Keys3 RiseSource.Size852.Fall9Keys4 RiseSource.Size852.Fall9Keys5 RiseSource.Size852.Fall9Keys6 RiseSource.Size852.Fall9Keys7 RiseSource.Size852.Fall9Keys8 RiseSource.Size852.Fall9Part001 RiseSource.Size852.Fall9Part002 RiseSource.Size852.Fall9Part003 RiseSource.Size852.Fall9Part004 RiseSource.Size852.Fall9Part005 RiseSource.Size852.Fall9Part006 RiseSource.Size852.Fall9Part007 RiseSource.Size852.Fall9Part008 RiseSource.Size852.Fall9Part009 RiseSource.Size852.Fall9Part010 RiseSource.Size852.Fall9Part011 RiseSource.Size852.Fall9Part012 RiseSource.Size852.Fall9Proof RiseSource.Size852.Prefix852 RiseSource.Size852.PureInv852 RiseSource.Stream RiseSource.StreamSound 
#builder_outputs Four532 FullBounds Pair858 RiseSource.PureBridge RiseSource.PureBuilder RiseSource.PureKernel RiseSource.Size532.Boundary RiseSource.Size532.Builder RiseSource.Size532.Codes RiseSource.Size532.Complete RiseSource.Size532.Early1 RiseSource.Size532.Early2 RiseSource.Size532.Early3 RiseSource.Size532.Early4 RiseSource.Size532.Early5 RiseSource.Size532.Fall107 RiseSource.Size532.Fall107Keys RiseSource.Size532.Fall107Part01 RiseSource.Size532.Fall107Part02 RiseSource.Size532.Fall107Part03 RiseSource.Size532.Fall107Part04 RiseSource.Size532.Fall107Part05 RiseSource.Size532.Fall107Part06 RiseSource.Size532.Fall107Part07 RiseSource.Size532.Fall107Part08 RiseSource.Size532.Fall107Part09 RiseSource.Size532.Fall107Part10 RiseSource.Size532.Fall107Part11 RiseSource.Size532.Fall107Part12 RiseSource.Size532.Fall107Part13 RiseSource.Size532.Fall107Part14 RiseSource.Size532.Fall107Part15 RiseSource.Size532.Fall107Part16 RiseSource.Size532.Fall107Part17 RiseSource.Size532.Fall107Part18 RiseSource.Size532.Fall107Part19 RiseSource.Size532.Fall107Proof RiseSource.Size532.Fall188 RiseSource.Size532.Fall188Keys RiseSource.Size532.Fall188Part01 RiseSource.Size532.Fall188Part02 RiseSource.Size532.Fall188Part03 RiseSource.Size532.Fall188Part04 RiseSource.Size532.Fall188Part05 RiseSource.Size532.Fall188Part06 RiseSource.Size532.Fall188Part07 RiseSource.Size532.Fall188Part08 RiseSource.Size532.Fall188Part09 RiseSource.Size532.Fall188Part10 RiseSource.Size532.Fall188Part11 RiseSource.Size532.Fall188Part12 RiseSource.Size532.Fall188Part13 RiseSource.Size532.Fall188Part14 RiseSource.Size532.Fall188Part15 RiseSource.Size532.Fall188Part16 RiseSource.Size532.Fall188Part17 RiseSource.Size532.Fall188Part18 RiseSource.Size532.Fall188Part19 RiseSource.Size532.Fall188Part20 RiseSource.Size532.Fall188Part21 RiseSource.Size532.Fall188Part22 RiseSource.Size532.Fall188Proof RiseSource.Size532.Fall2 RiseSource.Size532.Fall23 RiseSource.Size532.Fall23Keys RiseSource.Size532.Fall23Part01 RiseSource.Size532.Fall23Part02 RiseSource.Size532.Fall23Part03 RiseSource.Size532.Fall23Part04 RiseSource.Size532.Fall23Part05 RiseSource.Size532.Fall23Part06 RiseSource.Size532.Fall23Part07 RiseSource.Size532.Fall23Part08 RiseSource.Size532.Fall23Part09 RiseSource.Size532.Fall23Part10 RiseSource.Size532.Fall23Part11 RiseSource.Size532.Fall23Part12 RiseSource.Size532.Fall23Proof RiseSource.Size532.Fall2Keys RiseSource.Size532.Fall2Part01 RiseSource.Size532.Fall2Part02 RiseSource.Size532.Fall2Part03 RiseSource.Size532.Fall2Part04 RiseSource.Size532.Fall2Part05 RiseSource.Size532.Fall2Proof RiseSource.Size532.Fall320 RiseSource.Size532.Fall320Keys RiseSource.Size532.Fall320Part01 RiseSource.Size532.Fall320Part02 RiseSource.Size532.Fall320Part03 RiseSource.Size532.Fall320Part04 RiseSource.Size532.Fall320Part05 RiseSource.Size532.Fall320Part06 RiseSource.Size532.Fall320Part07 RiseSource.Size532.Fall320Part08 RiseSource.Size532.Fall320Part09 RiseSource.Size532.Fall320Part10 RiseSource.Size532.Fall320Part11 RiseSource.Size532.Fall320Part12 RiseSource.Size532.Fall320Part13 RiseSource.Size532.Fall320Part14 RiseSource.Size532.Fall320Part15 RiseSource.Size532.Fall320Part16 RiseSource.Size532.Fall320Part17 RiseSource.Size532.Fall320Part18 RiseSource.Size532.Fall320Part19 RiseSource.Size532.Fall320Part20 RiseSource.Size532.Fall320Part21 RiseSource.Size532.Fall320Part22 RiseSource.Size532.Fall320Proof RiseSource.Size532.Fall53 RiseSource.Size532.Fall53Keys RiseSource.Size532.Fall53Part01 RiseSource.Size532.Fall53Part02 RiseSource.Size532.Fall53Part03 RiseSource.Size532.Fall53Part04 RiseSource.Size532.Fall53Part05 RiseSource.Size532.Fall53Part06 RiseSource.Size532.Fall53Part07 RiseSource.Size532.Fall53Part08 RiseSource.Size532.Fall53Part09 RiseSource.Size532.Fall53Part10 RiseSource.Size532.Fall53Part11 RiseSource.Size532.Fall53Part12 RiseSource.Size532.Fall53Part13 RiseSource.Size532.Fall53Part14 RiseSource.Size532.Fall53Part15 RiseSource.Size532.Fall53Part16 RiseSource.Size532.Fall53Part17 RiseSource.Size532.Fall53Proof RiseSource.Size532.Fall7 RiseSource.Size532.Fall7Keys RiseSource.Size532.Fall7Part01 RiseSource.Size532.Fall7Part02 RiseSource.Size532.Fall7Part03 RiseSource.Size532.Fall7Part04 RiseSource.Size532.Fall7Part05 RiseSource.Size532.Fall7Part06 RiseSource.Size532.Fall7Part07 RiseSource.Size532.Fall7Part08 RiseSource.Size532.Fall7Part09 RiseSource.Size532.Fall7Proof RiseSource.Size532.Grid RiseSource.Size532.Prefix532 RiseSource.Size532.Windows RiseSource.Size852.Boundary RiseSource.Size852.Complete RiseSource.Size852.Early1 RiseSource.Size852.Early10 RiseSource.Size852.Early11 RiseSource.Size852.Early12 RiseSource.Size852.Early13 RiseSource.Size852.Early14 RiseSource.Size852.Early15 RiseSource.Size852.Early16 RiseSource.Size852.Early17 RiseSource.Size852.Early18 RiseSource.Size852.Early19 RiseSource.Size852.Early2 RiseSource.Size852.Early20 RiseSource.Size852.Early3 RiseSource.Size852.Early4 RiseSource.Size852.Early5 RiseSource.Size852.Early6 RiseSource.Size852.Early7 RiseSource.Size852.Early8 RiseSource.Size852.Early9 RiseSource.Size852.Fall118 RiseSource.Size852.Fall118Keys1 RiseSource.Size852.Fall118Keys2 RiseSource.Size852.Fall118Keys3 RiseSource.Size852.Fall118Keys4 RiseSource.Size852.Fall118Keys5 RiseSource.Size852.Fall118Keys6 RiseSource.Size852.Fall118Keys7 RiseSource.Size852.Fall118Keys8 RiseSource.Size852.Fall118Part001 RiseSource.Size852.Fall118Part002 RiseSource.Size852.Fall118Part003 RiseSource.Size852.Fall118Part004 RiseSource.Size852.Fall118Part005 RiseSource.Size852.Fall118Part006 RiseSource.Size852.Fall118Part007 RiseSource.Size852.Fall118Part008 RiseSource.Size852.Fall118Part009 RiseSource.Size852.Fall118Part010 RiseSource.Size852.Fall118Part011 RiseSource.Size852.Fall118Part012 RiseSource.Size852.Fall118Part013 RiseSource.Size852.Fall118Part014 RiseSource.Size852.Fall118Part015 RiseSource.Size852.Fall118Part016 RiseSource.Size852.Fall118Part017 RiseSource.Size852.Fall118Part018 RiseSource.Size852.Fall118Part019 RiseSource.Size852.Fall118Part020 RiseSource.Size852.Fall118Part021 RiseSource.Size852.Fall118Part022 RiseSource.Size852.Fall118Part023 RiseSource.Size852.Fall118Part024 RiseSource.Size852.Fall118Part025 RiseSource.Size852.Fall118Part026 RiseSource.Size852.Fall118Part027 RiseSource.Size852.Fall118Part028 RiseSource.Size852.Fall118Part029 RiseSource.Size852.Fall118Part030 RiseSource.Size852.Fall118Part031 RiseSource.Size852.Fall118Part032 RiseSource.Size852.Fall118Part033 RiseSource.Size852.Fall118Part034 RiseSource.Size852.Fall118Part035 RiseSource.Size852.Fall118Part036 RiseSource.Size852.Fall118Part037 RiseSource.Size852.Fall118Part038 RiseSource.Size852.Fall118Part039 RiseSource.Size852.Fall118Part040 RiseSource.Size852.Fall118Part041 RiseSource.Size852.Fall118Part042 RiseSource.Size852.Fall118Part043 RiseSource.Size852.Fall118Part044 RiseSource.Size852.Fall118Part045 RiseSource.Size852.Fall118Part046 RiseSource.Size852.Fall118Part047 RiseSource.Size852.Fall118Part048 RiseSource.Size852.Fall118Part049 RiseSource.Size852.Fall118Part050 RiseSource.Size852.Fall118Part051 RiseSource.Size852.Fall118Part052 RiseSource.Size852.Fall118Part053 RiseSource.Size852.Fall118Part054 RiseSource.Size852.Fall118Proof RiseSource.Size852.Fall2 RiseSource.Size852.Fall212 RiseSource.Size852.Fall212Keys1 RiseSource.Size852.Fall212Keys2 RiseSource.Size852.Fall212Keys3 RiseSource.Size852.Fall212Keys4 RiseSource.Size852.Fall212Keys5 RiseSource.Size852.Fall212Keys6 RiseSource.Size852.Fall212Keys7 RiseSource.Size852.Fall212Keys8 RiseSource.Size852.Fall212Part001 RiseSource.Size852.Fall212Part002 RiseSource.Size852.Fall212Part003 RiseSource.Size852.Fall212Part004 RiseSource.Size852.Fall212Part005 RiseSource.Size852.Fall212Part006 RiseSource.Size852.Fall212Part007 RiseSource.Size852.Fall212Part008 RiseSource.Size852.Fall212Part009 RiseSource.Size852.Fall212Part010 RiseSource.Size852.Fall212Part011 RiseSource.Size852.Fall212Part012 RiseSource.Size852.Fall212Part013 RiseSource.Size852.Fall212Part014 RiseSource.Size852.Fall212Part015 RiseSource.Size852.Fall212Part016 RiseSource.Size852.Fall212Part017 RiseSource.Size852.Fall212Part018 RiseSource.Size852.Fall212Part019 RiseSource.Size852.Fall212Part020 RiseSource.Size852.Fall212Part021 RiseSource.Size852.Fall212Part022 RiseSource.Size852.Fall212Part023 RiseSource.Size852.Fall212Part024 RiseSource.Size852.Fall212Part025 RiseSource.Size852.Fall212Part026 RiseSource.Size852.Fall212Part027 RiseSource.Size852.Fall212Part028 RiseSource.Size852.Fall212Part029 RiseSource.Size852.Fall212Part030 RiseSource.Size852.Fall212Part031 RiseSource.Size852.Fall212Part032 RiseSource.Size852.Fall212Part033 RiseSource.Size852.Fall212Part034 RiseSource.Size852.Fall212Part035 RiseSource.Size852.Fall212Part036 RiseSource.Size852.Fall212Part037 RiseSource.Size852.Fall212Part038 RiseSource.Size852.Fall212Part039 RiseSource.Size852.Fall212Part040 RiseSource.Size852.Fall212Part041 RiseSource.Size852.Fall212Part042 RiseSource.Size852.Fall212Part043 RiseSource.Size852.Fall212Part044 RiseSource.Size852.Fall212Part045 RiseSource.Size852.Fall212Part046 RiseSource.Size852.Fall212Part047 RiseSource.Size852.Fall212Part048 RiseSource.Size852.Fall212Part049 RiseSource.Size852.Fall212Part050 RiseSource.Size852.Fall212Part051 RiseSource.Size852.Fall212Part052 RiseSource.Size852.Fall212Part053 RiseSource.Size852.Fall212Part054 RiseSource.Size852.Fall212Part055 RiseSource.Size852.Fall212Part056 RiseSource.Size852.Fall212Part057 RiseSource.Size852.Fall212Part058 RiseSource.Size852.Fall212Part059 RiseSource.Size852.Fall212Part060 RiseSource.Size852.Fall212Part061 RiseSource.Size852.Fall212Part062 RiseSource.Size852.Fall212Part063 RiseSource.Size852.Fall212Part064 RiseSource.Size852.Fall212Part065 RiseSource.Size852.Fall212Part066 RiseSource.Size852.Fall212Part067 RiseSource.Size852.Fall212Proof RiseSource.Size852.Fall25 RiseSource.Size852.Fall25Keys1 RiseSource.Size852.Fall25Keys2 RiseSource.Size852.Fall25Keys3 RiseSource.Size852.Fall25Keys4 RiseSource.Size852.Fall25Keys5 RiseSource.Size852.Fall25Keys6 RiseSource.Size852.Fall25Keys7 RiseSource.Size852.Fall25Keys8 RiseSource.Size852.Fall25Part001 RiseSource.Size852.Fall25Part002 RiseSource.Size852.Fall25Part003 RiseSource.Size852.Fall25Part004 RiseSource.Size852.Fall25Part005 RiseSource.Size852.Fall25Part006 RiseSource.Size852.Fall25Part007 RiseSource.Size852.Fall25Part008 RiseSource.Size852.Fall25Part009 RiseSource.Size852.Fall25Part010 RiseSource.Size852.Fall25Part011 RiseSource.Size852.Fall25Part012 RiseSource.Size852.Fall25Part013 RiseSource.Size852.Fall25Part014 RiseSource.Size852.Fall25Part015 RiseSource.Size852.Fall25Part016 RiseSource.Size852.Fall25Part017 RiseSource.Size852.Fall25Part018 RiseSource.Size852.Fall25Part019 RiseSource.Size852.Fall25Part020 RiseSource.Size852.Fall25Part021 RiseSource.Size852.Fall25Part022 RiseSource.Size852.Fall25Part023 RiseSource.Size852.Fall25Part024 RiseSource.Size852.Fall25Part025 RiseSource.Size852.Fall25Proof RiseSource.Size852.Fall2Keys1 RiseSource.Size852.Fall2Keys2 RiseSource.Size852.Fall2Keys3 RiseSource.Size852.Fall2Keys4 RiseSource.Size852.Fall2Keys5 RiseSource.Size852.Fall2Keys6 RiseSource.Size852.Fall2Keys7 RiseSource.Size852.Fall2Keys8 RiseSource.Size852.Fall2Part001 RiseSource.Size852.Fall2Part002 RiseSource.Size852.Fall2Part003 RiseSource.Size852.Fall2Part004 RiseSource.Size852.Fall2Proof RiseSource.Size852.Fall360 RiseSource.Size852.Fall360Keys1 RiseSource.Size852.Fall360Keys2 RiseSource.Size852.Fall360Keys3 RiseSource.Size852.Fall360Keys4 RiseSource.Size852.Fall360Keys5 RiseSource.Size852.Fall360Keys6 RiseSource.Size852.Fall360Keys7 RiseSource.Size852.Fall360Keys8 RiseSource.Size852.Fall360Part001 RiseSource.Size852.Fall360Part002 RiseSource.Size852.Fall360Part003 RiseSource.Size852.Fall360Part004 RiseSource.Size852.Fall360Part005 RiseSource.Size852.Fall360Part006 RiseSource.Size852.Fall360Part007 RiseSource.Size852.Fall360Part008 RiseSource.Size852.Fall360Part009 RiseSource.Size852.Fall360Part010 RiseSource.Size852.Fall360Part011 RiseSource.Size852.Fall360Part012 RiseSource.Size852.Fall360Part013 RiseSource.Size852.Fall360Part014 RiseSource.Size852.Fall360Part015 RiseSource.Size852.Fall360Part016 RiseSource.Size852.Fall360Part017 RiseSource.Size852.Fall360Part018 RiseSource.Size852.Fall360Part019 RiseSource.Size852.Fall360Part020 RiseSource.Size852.Fall360Part021 RiseSource.Size852.Fall360Part022 RiseSource.Size852.Fall360Part023 RiseSource.Size852.Fall360Part024 RiseSource.Size852.Fall360Part025 RiseSource.Size852.Fall360Part026 RiseSource.Size852.Fall360Part027 RiseSource.Size852.Fall360Part028 RiseSource.Size852.Fall360Part029 RiseSource.Size852.Fall360Part030 RiseSource.Size852.Fall360Part031 RiseSource.Size852.Fall360Part032 RiseSource.Size852.Fall360Part033 RiseSource.Size852.Fall360Part034 RiseSource.Size852.Fall360Part035 RiseSource.Size852.Fall360Part036 RiseSource.Size852.Fall360Part037 RiseSource.Size852.Fall360Part038 RiseSource.Size852.Fall360Part039 RiseSource.Size852.Fall360Part040 RiseSource.Size852.Fall360Part041 RiseSource.Size852.Fall360Part042 RiseSource.Size852.Fall360Part043 RiseSource.Size852.Fall360Part044 RiseSource.Size852.Fall360Part045 RiseSource.Size852.Fall360Part046 RiseSource.Size852.Fall360Part047 RiseSource.Size852.Fall360Part048 RiseSource.Size852.Fall360Part049 RiseSource.Size852.Fall360Part050 RiseSource.Size852.Fall360Part051 RiseSource.Size852.Fall360Part052 RiseSource.Size852.Fall360Part053 RiseSource.Size852.Fall360Part054 RiseSource.Size852.Fall360Part055 RiseSource.Size852.Fall360Part056 RiseSource.Size852.Fall360Part057 RiseSource.Size852.Fall360Part058 RiseSource.Size852.Fall360Part059 RiseSource.Size852.Fall360Part060 RiseSource.Size852.Fall360Part061 RiseSource.Size852.Fall360Part062 RiseSource.Size852.Fall360Part063 RiseSource.Size852.Fall360Part064 RiseSource.Size852.Fall360Part065 RiseSource.Size852.Fall360Part066 RiseSource.Size852.Fall360Part067 RiseSource.Size852.Fall360Part068 RiseSource.Size852.Fall360Part069 RiseSource.Size852.Fall360Proof RiseSource.Size852.Fall58 RiseSource.Size852.Fall585 RiseSource.Size852.Fall585Keys1 RiseSource.Size852.Fall585Keys2 RiseSource.Size852.Fall585Keys3 RiseSource.Size852.Fall585Keys4 RiseSource.Size852.Fall585Keys5 RiseSource.Size852.Fall585Keys6 RiseSource.Size852.Fall585Keys7 RiseSource.Size852.Fall585Keys8 RiseSource.Size852.Fall585Part001 RiseSource.Size852.Fall585Part002 RiseSource.Size852.Fall585Part003 RiseSource.Size852.Fall585Part004 RiseSource.Size852.Fall585Part005 RiseSource.Size852.Fall585Part006 RiseSource.Size852.Fall585Part007 RiseSource.Size852.Fall585Part008 RiseSource.Size852.Fall585Part009 RiseSource.Size852.Fall585Part010 RiseSource.Size852.Fall585Part011 RiseSource.Size852.Fall585Part012 RiseSource.Size852.Fall585Part013 RiseSource.Size852.Fall585Part014 RiseSource.Size852.Fall585Part015 RiseSource.Size852.Fall585Part016 RiseSource.Size852.Fall585Part017 RiseSource.Size852.Fall585Part018 RiseSource.Size852.Fall585Part019 RiseSource.Size852.Fall585Part020 RiseSource.Size852.Fall585Part021 RiseSource.Size852.Fall585Part022 RiseSource.Size852.Fall585Part023 RiseSource.Size852.Fall585Part024 RiseSource.Size852.Fall585Part025 RiseSource.Size852.Fall585Part026 RiseSource.Size852.Fall585Part027 RiseSource.Size852.Fall585Part028 RiseSource.Size852.Fall585Part029 RiseSource.Size852.Fall585Part030 RiseSource.Size852.Fall585Part031 RiseSource.Size852.Fall585Part032 RiseSource.Size852.Fall585Part033 RiseSource.Size852.Fall585Part034 RiseSource.Size852.Fall585Part035 RiseSource.Size852.Fall585Part036 RiseSource.Size852.Fall585Part037 RiseSource.Size852.Fall585Part038 RiseSource.Size852.Fall585Part039 RiseSource.Size852.Fall585Part040 RiseSource.Size852.Fall585Part041 RiseSource.Size852.Fall585Part042 RiseSource.Size852.Fall585Part043 RiseSource.Size852.Fall585Part044 RiseSource.Size852.Fall585Part045 RiseSource.Size852.Fall585Part046 RiseSource.Size852.Fall585Part047 RiseSource.Size852.Fall585Part048 RiseSource.Size852.Fall585Part049 RiseSource.Size852.Fall585Part050 RiseSource.Size852.Fall585Part051 RiseSource.Size852.Fall585Part052 RiseSource.Size852.Fall585Part053 RiseSource.Size852.Fall585Part054 RiseSource.Size852.Fall585Part055 RiseSource.Size852.Fall585Part056 RiseSource.Size852.Fall585Part057 RiseSource.Size852.Fall585Proof RiseSource.Size852.Fall58Keys1 RiseSource.Size852.Fall58Keys2 RiseSource.Size852.Fall58Keys3 RiseSource.Size852.Fall58Keys4 RiseSource.Size852.Fall58Keys5 RiseSource.Size852.Fall58Keys6 RiseSource.Size852.Fall58Keys7 RiseSource.Size852.Fall58Keys8 RiseSource.Size852.Fall58Part001 RiseSource.Size852.Fall58Part002 RiseSource.Size852.Fall58Part003 RiseSource.Size852.Fall58Part004 RiseSource.Size852.Fall58Part005 RiseSource.Size852.Fall58Part006 RiseSource.Size852.Fall58Part007 RiseSource.Size852.Fall58Part008 RiseSource.Size852.Fall58Part009 RiseSource.Size852.Fall58Part010 RiseSource.Size852.Fall58Part011 RiseSource.Size852.Fall58Part012 RiseSource.Size852.Fall58Part013 RiseSource.Size852.Fall58Part014 RiseSource.Size852.Fall58Part015 RiseSource.Size852.Fall58Part016 RiseSource.Size852.Fall58Part017 RiseSource.Size852.Fall58Part018 RiseSource.Size852.Fall58Part019 RiseSource.Size852.Fall58Part020 RiseSource.Size852.Fall58Part021 RiseSource.Size852.Fall58Part022 RiseSource.Size852.Fall58Part023 RiseSource.Size852.Fall58Part024 RiseSource.Size852.Fall58Part025 RiseSource.Size852.Fall58Part026 RiseSource.Size852.Fall58Part027 RiseSource.Size852.Fall58Part028 RiseSource.Size852.Fall58Part029 RiseSource.Size852.Fall58Part030 RiseSource.Size852.Fall58Part031 RiseSource.Size852.Fall58Part032 RiseSource.Size852.Fall58Part033 RiseSource.Size852.Fall58Part034 RiseSource.Size852.Fall58Part035 RiseSource.Size852.Fall58Part036 RiseSource.Size852.Fall58Part037 RiseSource.Size852.Fall58Part038 RiseSource.Size852.Fall58Part039 RiseSource.Size852.Fall58Part040 RiseSource.Size852.Fall58Part041 RiseSource.Size852.Fall58Part042 RiseSource.Size852.Fall58Proof RiseSource.Size852.Fall9 RiseSource.Size852.Fall9Keys1 RiseSource.Size852.Fall9Keys2 RiseSource.Size852.Fall9Keys3 RiseSource.Size852.Fall9Keys4 RiseSource.Size852.Fall9Keys5 RiseSource.Size852.Fall9Keys6 RiseSource.Size852.Fall9Keys7 RiseSource.Size852.Fall9Keys8 RiseSource.Size852.Fall9Part001 RiseSource.Size852.Fall9Part002 RiseSource.Size852.Fall9Part003 RiseSource.Size852.Fall9Part004 RiseSource.Size852.Fall9Part005 RiseSource.Size852.Fall9Part006 RiseSource.Size852.Fall9Part007 RiseSource.Size852.Fall9Part008 RiseSource.Size852.Fall9Part009 RiseSource.Size852.Fall9Part010 RiseSource.Size852.Fall9Part011 RiseSource.Size852.Fall9Part012 RiseSource.Size852.Fall9Proof RiseSource.Size852.Prefix852 RiseSource.Size852.PureInv852 RiseSource.Stream RiseSource.StreamSound 

/-! ## J. What the proofs use. -/
#cap_facts Audit13.t98
#cap_facts Audit13.t141
#cap_facts Audit13.t97
#cap_facts Audit13.t140
#facts_mentioning Audit13.t98 [RunBridge.Cap, Collatz.FourRise.Cap, RunBridge.Five74, RunBridge.FiveCut, RunBridge.Five123, Trade.Plan, FullModulus.checkPair]
#facts_mentioning Audit13.t141 [RunBridge.Cap, Collatz.FourRise.Cap, RunBridge.Five74, RunBridge.FiveCut, RunBridge.Five123, Trade.Plan, FullModulus.checkPair]
#closure Audit13.t98 proof
#closure Audit13.t141 proof
#closure Audit13.t98 statement
#closure Audit13.t141 statement
#reach_producers Audit13.t98
#reach_producers Audit13.t141
#literal_scan Audit13.t141 71
#literal_scan Audit13.t98 71
#foreign_check
#same_last_names
#fingerprint RunBridge.Cap
#fingerprint Collatz.FourRise.Cap

/-! ## Positive controls for NegControls13: the same terms at the audited numbers. -/
namespace Suffix
open Trade Cycles Terras RunBridge
theorem audit_pos98 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).1
theorem audit_pos141 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  (two_more_of_532_852 four532 four852 hx hp hc hnt).2 hreach
/-- 2^72 in place of 2^71 is a stronger premise, so it is provable by weakening (not by direct application). -/
theorem audit_pos141_72 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^72-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_at_71 hx hp hc (fun m h1 h2 => hreach m h1 (le_trans h2 (by decide))) hnt
end Suffix
namespace Trade
open RunBridge
theorem audit_pos532 : Cap 4 532 554 := toCap Collatz.FourRise.Dyadic.Run532.complete
theorem audit_pos852 : Cap 4 852 879 := toCap (Collatz.FourRise.Dyadic.Run852.complete_of_pair pair858_steps)
theorem audit_pos858 : Cap 2 858 867 := FiveTile.cap2_of_checkPair Pair858.check
end Trade
#print axioms Suffix.audit_pos98
#print axioms Suffix.audit_pos141
#print axioms Suffix.audit_pos141_72
#print axioms Trade.audit_pos532
#print axioms Trade.audit_pos852
#print axioms Trade.audit_pos858

/-! ## Non-vacuity: the 532 and 852 caps are close to attained (upstream witnesses). -/
#check @Collatz.FourRise.Dyadic.Run532.winner
#check @Collatz.FourRise.Dyadic.Run852.winner
theorem Audit13.not_cap_532_547 : ¬ RunBridge.Cap 4 532 547 := by
  intro h
  obtain ⟨ho, hlt, _, hs⟩ := Collatz.FourRise.Dyadic.Run532.winner
  have h' := h _ ho hlt
  rw [Trade.count_steps, hs] at h'
  omega
theorem Audit13.not_cap_852_869 : ¬ RunBridge.Cap 4 852 869 := by
  intro h
  obtain ⟨ho, hlt, _, hs⟩ := Collatz.FourRise.Dyadic.Run852.winner
  have h' := h _ ho hlt
  rw [Trade.count_steps, hs] at h'
  omega
#print axioms Audit13.not_cap_532_547
#print axioms Audit13.not_cap_852_869

/-! ## C/G/J addendum: the restated soundMin premise and how FullBounds discharges it. -/
#binders Collatz.FourRise.PureBridge.soundMin
#module_of Collatz.FourRise.PureBridge.soundMin
#binders Collatz.FourRise.Dyadic.Run852.complete_of_pair
#closure Trade.pair858_steps proof
#closure Trade.four852 proof
#cap_facts Trade.four852
#facts_mentioning Trade.four852 [Collatz.FourRise.steps, RunBridge.count, FullModulus.checkPair]
