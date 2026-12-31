import FurtherBounds

/-! Pass 11 audit A: FurtherBounds alone (93 / 136 and the two Five74 implications). -/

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
    let some v := ci.value? | throwError "{c.getId} has no value"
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
    let some v := ci.value? | throwError "{c.getId} has no value"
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
  let probe : List Name := [`RunBridge.Common, `RunBridge.Cap, `RunBridge.count, `RunBridge.FiveCut,
    `RunBridge.Five123, `RunBridge.RevisedWith, `RunBridge.Revised, `RunBridge.CutData,
    `RunBridge.outlier, `RunBridge.Five74, `RunBridge.highFive, `RunBridge.highFive_check,
    `RunBridge.Lands122, `RunBridge.LandsOn, `RunBridge.landTail, `RunBridge.lands_of_five74,
    `Suffix.NoWord76, `Suffix.NoWord77, `LandingFilter.wordHit, `Falls77.land_four,
    `Bands.fiveEscape, `Bands.prepend, `Bands.finishFive, `Bands.WideProfileTest,
    `Cycles.reach_38, `RunBridge.finishProfile, `Suffix.finishEndpoints,
    `Trade.Plan, `Trade.stage12, `Trade.twelve, `Trade.at38, `Trade.at71, `Trade.at38Last,
    `Trade.at71Last, `Trade.four, `Trade.available, `Trade.complete, `Trade.entries,
    `Trade.nextFive, `Trade.oneMore, `Trade.afterThree, `Trade.five38, `Trade.five71,
    `Trade.five38Last, `Trade.five71Last, `Trade.extra74, `Trade.extra77,
    `Bands.next38, `Bands.next71, `Bands.runs_ge_98_of_common_five, `Bands.widePrice,
    `Suffix.runs_ge_91_of_five74, `Suffix.runs_ge_134_of_five74,
    `Suffix.runs_ge_93_of_five74, `Suffix.runs_ge_136_of_five74,
    `Suffix.runs_ge_90_at_38, `Suffix.runs_ge_133_at_71, `Continuation.reaches_one,
    `Suffix.Wide.fast, `Suffix.Wide.sound, `Suffix.late28, `Suffix.late31, `Suffix.late34,
    `Five74Cert.five74, `Suffix.donePair35A, `Suffix.donePair35B, `Suffix.donePair36,
    `Trade.combined, `Trade.stage29, `Trade.afterStride, `Trade.push, `Trade.stage30,
    `Trade.strideTarget, `Trade.first26, `Trade.stage26, `Suffix.ScalePair.sound,
    `Suffix.Stride.joint_sound, `Suffix.runs_ge_92_at_38, `Suffix.runs_ge_135_at_71,
    `Suffix.runs_ge_93_at_38, `Suffix.runs_ge_136_at_71, `Suffix.runs_ge_94_of_five74,
    `Suffix.runs_ge_137_of_five74, `FiveTile.certify_Five74_of_groups, `FiveTile.five74_g13,
    `FiveTile.certify_FiveCut_of_groups, `FiveTile.certify_Five123_of_groups, `FiveTile.cap2_74,
    `Five74Cert.cap3_74, `Local74.upper, `WindowTriple.upper77, `FullModulus.tight79,
    `FiveTile.five74_tail, `FiveTile.five74_headers_G14, `RunBridge.lands_of_five74]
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
/-- Pass 11: for a list of modules, count theorems and print the conclusion head of each theorem
(the constant applied on the left of `= true`), to confirm what the shards prove. -/
elab "#shard_summary " ms:ident* : command => do
  let env ← getEnv
  let mut total : Nat := 0
  let mut heads : Std.HashMap String Nat := {}
  let mut argsBad : Array Name := #[]
  for m in ms do
    let some idx := env.getModuleIdx? m.getId | throwError "no module {m.getId}"
    let names := env.header.moduleData[idx.toNat]!.constNames
    let mut k : Nat := 0
    for c in names do
      let some ci := env.find? c | continue
      if let .thmInfo _ := ci then
        if c.isInternal then continue
        k := k + 1
        let ty := ci.type
        let hd := match ty.eq? with
          | some (_, l, r) => if r.isConstOf ``Bool.true then toString (l.getAppFn.constName?.getD `none) else "not-eq-true"
          | none => "not-eq"
        heads := heads.insert hd (heads.getD hd 0 + 1)
        -- the first 11 arguments must be: highFive 1 0 74 90 10 14 84 87 89 160
        match ty.eq? with
        | some (_, l, _) =>
          let as := l.getAppArgs
          let lits := (as.extract 1 11).toList.map fun a => a.nat?.getD 999999
          unless as.size ≥ 11 && as[0]!.isConstOf `RunBridge.highFive && lits == [1, 0, 74, 90, 10, 14, 84, 87, 89, 160] do
            argsBad := argsBad.push c
        | none => argsBad := argsBad.push c
    total := total + k
    logInfo m!"SHARD {m.getId}: {k} theorems"
  logInfo m!"SHARDS total theorems: {total}; conclusion heads: {heads.toList}; theorems whose first 11 args are not (highFive 1 0 74 90 10 14 84 87 89 160): {argsBad}"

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


set_option pp.fullNames true
set_option pp.funBinderTypes true

-- ===== 1. exact names, modules, binders =====
#check @Suffix.runs_ge_93_at_38
#module_of Suffix.runs_ge_93_at_38
#binders Suffix.runs_ge_93_at_38
#check @Suffix.runs_ge_136_at_71
#module_of Suffix.runs_ge_136_at_71
#binders Suffix.runs_ge_136_at_71
#check @Suffix.runs_ge_94_of_five74
#module_of Suffix.runs_ge_94_of_five74
#binders Suffix.runs_ge_94_of_five74
#check @Suffix.runs_ge_137_of_five74
#module_of Suffix.runs_ge_137_of_five74
#binders Suffix.runs_ge_137_of_five74
#check @Trade.stage29
#module_of Trade.stage29
#binders Trade.stage29
#check @Trade.oneMore
#module_of Trade.oneMore
#binders Trade.oneMore
#check @Trade.afterThree
#module_of Trade.afterThree
#binders Trade.afterThree
#check @Trade.combined
#module_of Trade.combined
#binders Trade.combined
#check @Suffix.donePair35A
#module_of Suffix.donePair35A
#binders Suffix.donePair35A
#check @Suffix.donePair35B
#module_of Suffix.donePair35B
#binders Suffix.donePair35B
#check @Suffix.donePair36
#module_of Suffix.donePair36
#binders Suffix.donePair36
#kinds Suffix.runs_ge_93_at_38 Suffix.runs_ge_136_at_71 Suffix.runs_ge_94_of_five74 Suffix.runs_ge_137_of_five74 Trade.stage29 Trade.oneMore Trade.afterThree Trade.combined Suffix.donePair35A Suffix.donePair35B Suffix.donePair36 Trade.stage12 Suffix.ScalePair.sound Suffix.ok

-- ===== 1. statements against typed text =====
#same_type Suffix.runs_ge_93_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    93 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_136_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    136 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_94_of_five74 :
  RunBridge.Five74 → ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_137_of_five74 :
  RunBridge.Five74 → ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    137 ≤ Cycles.runs p x
#same_type_unfolding Suffix.runs_ge_94_of_five74 [RunBridge.Five74, RunBridge.highFive] :
  (∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ [2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471]) →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x
#same_type_unfolding Suffix.runs_ge_137_of_five74 [RunBridge.Five74, RunBridge.highFive] :
  (∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ [2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471]) →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    137 ≤ Cycles.runs p x
#same_type Trade.stage29 : Trade.Plan 532742806 29 6319156047
#same_type Suffix.donePair35A : Suffix.ok 601374787 919094643 3 1 = true
#same_type Suffix.donePair35B : Suffix.ok 601374787 919094643 3 2 = true
#same_type Suffix.donePair36 : Suffix.ok 1139015114 2041666041 2 1 = true
#same_type Trade.oneMore :
  Suffix.ok 601374787 919094643 3 1 = true → Suffix.ok 601374787 919094643 3 2 = true → Suffix.ok 1139015114 2041666041 2 1 = true → Trade.Plan 532742806 24 1025072341 → Trade.Plan 532742806 29 6319156047
#same_type Trade.afterThree :
  Suffix.ok 601374787 919094643 3 1 = true → Suffix.ok 601374787 919094643 3 2 = true → Suffix.ok 1139015114 2041666041 2 1 = true → Trade.Plan 532742806 24 1025072341 →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    93 ≤ Cycles.runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → 136 ≤ Cycles.runs p x)
#same_type Trade.combined :
  Suffix.ok 601374787 919094643 3 1 = true → Suffix.ok 601374787 919094643 3 2 = true → Suffix.ok 1139015114 2041666041 2 1 = true → RunBridge.Five74 →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → 137 ≤ Cycles.runs p x)
-- the new headlines differ from the audited 92 / 135 headlines only in the number
#same_type_mod_lit Suffix.runs_ge_92_at_38 Suffix.runs_ge_93_at_38 92 93
#same_type_mod_lit Suffix.runs_ge_135_at_71 Suffix.runs_ge_136_at_71 135 136

-- ===== 1b. negative controls (each must print false/false/false, or a type mismatch) =====
-- 94 with no hypothesis from FurtherBounds alone
#same_type Suffix.runs_ge_93_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x
#check_failure (Suffix.runs_ge_93_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x)
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    137 ≤ Cycles.runs p x
-- 137 with the reach binder from FurtherBounds alone
#same_type Suffix.runs_ge_136_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    137 ≤ Cycles.runs p x
-- 136 without the reach binder
#same_type Suffix.runs_ge_136_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    136 ≤ Cycles.runs p x
-- 2^72 in place of 2^71
#same_type Suffix.runs_ge_136_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 72 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    136 ≤ Cycles.runs p x
-- 93 with an extra reach binder
#same_type Suffix.runs_ge_93_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    93 ≤ Cycles.runs p x
-- the Five74 implications without the Five74 binder, and with 95 / 138
#same_type Suffix.runs_ge_94_of_five74 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_94_of_five74 :
  RunBridge.Five74 → ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    95 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_137_of_five74 :
  RunBridge.Five74 → ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    138 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_137_of_five74 :
  RunBridge.Five74 → ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 72 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    137 ≤ Cycles.runs p x
-- positive find_type (which constants in this environment have each headline type)
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    93 ≤ Cycles.runs p x
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    136 ≤ Cycles.runs p x
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    92 ≤ Cycles.runs p x
#find_type ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    135 ≤ Cycles.runs p x

-- ===== 5d. the audited 92 / 135 headlines and the reach fact, re-matched in this build =====
#same_type Suffix.runs_ge_92_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    92 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_135_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    135 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_90_at_38 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    90 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_133_at_71 :
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    133 ≤ Cycles.runs p x
#same_type Cycles.reach_38 : ∀ n, 1 ≤ n → n ≤ 2 ^ 38 - 1 → ∃ i, Terras.T^[i] n = 1
#module_of Suffix.runs_ge_92_at_38
#module_of Suffix.runs_ge_135_at_71
#module_of Cycles.reach_38
#module_of Terras.T
#module_of Cycles.runs
#module_of RunBridge.Five74
#module_of RunBridge.highFive
#module_of Suffix.ok
#same_value RunBridge.Five74 : ∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ RunBridge.highFive
#same_value RunBridge.highFive : ([2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471] : List ℕ)
#same_last_names
#foreign_check

-- ===== 6. how the three certificates enter =====
set_option pp.explicit true in
#print Suffix.runs_ge_93_at_38
set_option pp.explicit true in
#print Suffix.runs_ge_136_at_71
set_option pp.explicit true in
#print Suffix.runs_ge_94_of_five74
set_option pp.explicit true in
#print Suffix.runs_ge_137_of_five74
set_option pp.explicit true in
#print Trade.stage29
#print Suffix.donePair35A
#print Suffix.donePair35B
#print Suffix.donePair36
#print Suffix.ScalePair.fast
#print Suffix.ScalePair.power
#check @Suffix.ScalePair.sound

-- ===== 6. constant closures =====
#closure Suffix.runs_ge_93_at_38 type
#closure Suffix.runs_ge_93_at_38 proof
#closure Suffix.runs_ge_136_at_71 type
#closure Suffix.runs_ge_136_at_71 proof
#closure Suffix.runs_ge_94_of_five74 proof
#closure Suffix.runs_ge_137_of_five74 proof
#cap_facts Suffix.runs_ge_93_at_38
#cap_facts Suffix.runs_ge_136_at_71
#facts_mentioning_opt Suffix.runs_ge_93_at_38 [RunBridge.Five74, RunBridge.highFive, RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123,
  RunBridge.RevisedWith, RunBridge.Revised, RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122,
  RunBridge.LandsOn, Suffix.NoWord76, Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]
#reach_producers Suffix.runs_ge_93_at_38
#facts_mentioning_opt Suffix.runs_ge_136_at_71 [RunBridge.Five74, RunBridge.highFive, RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123,
  RunBridge.RevisedWith, RunBridge.Revised, RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122,
  RunBridge.LandsOn, Suffix.NoWord76, Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]
#reach_producers Suffix.runs_ge_136_at_71
#facts_mentioning_opt Suffix.runs_ge_94_of_five74 [RunBridge.Five74, RunBridge.highFive, RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123,
  RunBridge.RevisedWith, RunBridge.Revised, RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122,
  RunBridge.LandsOn, Suffix.NoWord76, Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]
#reach_producers Suffix.runs_ge_94_of_five74
#facts_mentioning_opt Suffix.runs_ge_137_of_five74 [RunBridge.Five74, RunBridge.highFive, RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123,
  RunBridge.RevisedWith, RunBridge.Revised, RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122,
  RunBridge.LandsOn, Suffix.NoWord76, Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]
#reach_producers Suffix.runs_ge_137_of_five74
#literal_scan Suffix.runs_ge_93_at_38 71
#literal_scan Suffix.runs_ge_93_at_38 72
#literal_scan Suffix.runs_ge_93_at_38 74
#literal_scan Suffix.runs_ge_93_at_38 2361183241434822606848
#literal_scan Suffix.runs_ge_93_at_38 2361183241434822606847
#literal_scan Suffix.runs_ge_93_at_38 18889465931478580854784
#literal_scan Suffix.runs_ge_136_at_71 71
#literal_scan Suffix.runs_ge_136_at_71 72
#literal_scan Suffix.runs_ge_136_at_71 74
#literal_scan Suffix.runs_ge_136_at_71 2361183241434822606848
#literal_scan Suffix.runs_ge_136_at_71 2361183241434822606847
#literal_scan Suffix.runs_ge_136_at_71 18889465931478580854784
#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Suffix.ok]
#facts_mentioning_opt Suffix.runs_ge_136_at_71 [Suffix.ok]
#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Trade.Plan]
#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Suffix.ScalePair.fast]
#check @Continuation.reaches_one
#print axioms Continuation.reaches_one

-- ===== fingerprints (pp.all and structural hashes), same layout as pass 10 =====
set_option pp.all true
#print Terras.T
#print Cycles.runs
#print Cycles.start
#print Cycles.klen
#print Cycles.Unreachable
#print RunBridge.Cap
#print RunBridge.count
#print RunBridge.rise
#print RunBridge.valley
#print RunBridge.Common
#check @Cycles.reach_38
#fingerprint Terras.T
#fingerprint Cycles.runs
#fingerprint Cycles.start
#fingerprint Cycles.klen
#fingerprint Cycles.Unreachable
#fingerprint RunBridge.Cap
#fingerprint RunBridge.count
#fingerprint RunBridge.rise
#fingerprint RunBridge.valley
#fingerprint RunBridge.Common
#fingerprint Cycles.reach_38
#fingerprint Trade.Plan
#fingerprint Suffix.tableOK
#fingerprint Suffix.row
#fingerprint Suffix.arcBound
#fingerprint Suffix.Wide.fast
#fingerprint Suffix.ok
#fingerprint RunBridge.Five74
#fingerprint RunBridge.highFive
set_option pp.all false

-- ===== 5c. axioms =====
#axioms_of_module ScalePair
#axioms_of_module Pair35A
#axioms_of_module Pair35B
#axioms_of_module StrideInverse
#axioms_of_module StridePair
#axioms_of_module StrideJoint
#axioms_of_module CombinedSteps
#axioms_of_module StrideTarget
#axioms_of_module StrideReady
#axioms_of_module Pair36
#axioms_of_module FurtherBounds
#print axioms Suffix.runs_ge_93_at_38
#print axioms Suffix.runs_ge_136_at_71
#print axioms Suffix.runs_ge_94_of_five74
#print axioms Suffix.runs_ge_137_of_five74
#print axioms Trade.stage29
#print axioms Suffix.donePair35A
#print axioms Suffix.donePair35B
#print axioms Suffix.donePair36
#print axioms Trade.combined
#print axioms Trade.oneMore
#print axioms Trade.afterThree
#print axioms Suffix.ScalePair.sound
#print axioms Suffix.runs_ge_92_at_38
#print axioms Suffix.runs_ge_135_at_71
#print axioms Cycles.reach_38
