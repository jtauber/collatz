import DirectBounds

/-! Pass 12 audit: statements, axioms and bridge checks for Suffix.runs_ge_96_at_38 and
Suffix.runs_ge_139_at_71 (DirectBounds). Helpers: pass-11 Helpers11.lean.txt verbatim except
`#shard_summary` (lines 540-573, omitted: it binds a local named `as`, which RiseSource makes a
keyword), plus two pass-12 helpers at the end of the helper block. -/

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

/-! ## H. Headline statements restated from scratch (no `open`, explicit `Nat.iterate`). -/

theorem Audit12.runs96 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Nat.iterate Terras.T p x = x) (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) :
    96 ≤ Cycles.runs p x :=
  Suffix.runs_ge_96_at_38 hx hp hc hnt

theorem Audit12.runs139 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : Nat.iterate Terras.T p x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1)
    (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) : 139 ≤ Cycles.runs p x :=
  Suffix.runs_ge_139_at_71 hx hp hc hreach hnt

section
open Terras Cycles
/-- The same with the binders exactly as in the claim (`T^[p] x`, `runs p x`). -/
theorem Audit12.runs96' {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 96 ≤ runs p x :=
  Suffix.runs_ge_96_at_38 hx hp hc hnt
theorem Audit12.runs139' {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  Suffix.runs_ge_139_at_71 hx hp hc hreach hnt
end

#check @Suffix.runs_ge_96_at_38
#check @Suffix.runs_ge_139_at_71
#binders Suffix.runs_ge_96_at_38
#binders Suffix.runs_ge_139_at_71
#module_of Suffix.runs_ge_96_at_38
#module_of Suffix.runs_ge_139_at_71
#same_type Suffix.runs_ge_96_at_38 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 96 ≤ Cycles.runs p x
#same_type Suffix.runs_ge_139_at_71 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 139 ≤ Cycles.runs p x
-- types equal those of the audited pass-10 / pass-11 headlines up to the one numeral
#same_type_mod_lit Suffix.runs_ge_96_at_38 Suffix.runs_ge_92_at_38 96 92
#same_type_mod_lit Suffix.runs_ge_139_at_71 Suffix.runs_ge_135_at_71 139 135
#same_type_mod_lit Suffix.runs_ge_96_at_38 Suffix.runs_ge_93_at_38 96 93
#same_type_mod_lit Suffix.runs_ge_139_at_71 Suffix.runs_ge_136_at_71 139 136
set_option pp.all true in
#check @Suffix.runs_ge_96_at_38
set_option pp.all true in
#check @Suffix.runs_ge_139_at_71

/-! ## Definitions of the objects in the statements. -/
#print Terras.T
#print Cycles.enters
#print Cycles.runs
#print Nat.iterate
#module_of Terras.T
#module_of Cycles.enters
#module_of Cycles.runs
#module_of Nat.iterate
#same_value Terras.T : fun n : ℕ => if n % 2 = 0 then n / 2 else (3 * n + 1) / 2
example (n : ℕ) : Terras.T n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl
example (z : ℕ) : Cycles.enters z = if z % 2 = 0 ∧ Terras.T z % 2 = 1 then 1 else 0 := rfl
example (y : ℕ) : Cycles.runs 0 y = 0 := rfl
example (t y : ℕ) : Cycles.runs (t+1) y = Cycles.runs t y + Cycles.enters (Nat.iterate Terras.T t y) := rfl
example (f : ℕ → ℕ) (x : ℕ) : Nat.iterate f 0 x = x := rfl
example (f : ℕ → ℕ) (n x : ℕ) : Nat.iterate f (n+1) x = Nat.iterate f n (f x) := Function.iterate_succ_apply f n x  -- (term rfl is rejected by the elaborator here; see REPORT)

/-! ## G. Bridge between the FourRise caps and RunBridge.Cap. -/
#print RunBridge.Cap
#print RunBridge.count
#print RunBridge.rise
#print RunBridge.valley
#print Collatz.FourRise.Cap
#print Collatz.FourRise.steps
#print Collatz.FourRise.rise
#print Collatz.FourRise.next
#module_of RunBridge.Cap
#module_of Collatz.FourRise.Cap
#module_of Collatz.FourRise.steps
#check @Collatz.FourRise.cap125
#check @Collatz.FourRise.cap203
#check @Collatz.FourRise.Dyadic.Run333.complete
#same_type Collatz.FourRise.cap125 : Collatz.FourRise.Cap 125 144
#same_type Collatz.FourRise.cap203 : Collatz.FourRise.Cap 203 223
#same_type Collatz.FourRise.Dyadic.Run333.complete : Collatz.FourRise.Cap 333 354
#same_type Trade.count_steps : ∀ r x : ℕ, RunBridge.count r x = Collatz.FourRise.steps r x
#same_type Trade.toCap : ∀ {B P : ℕ}, Collatz.FourRise.Cap B P → RunBridge.Cap 4 B P
#same_type Trade.four125 : RunBridge.Cap 4 125 144
#same_type Trade.four203 : RunBridge.Cap 4 203 223
#same_type Trade.four333 : RunBridge.Cap 4 333 354
#same_value RunBridge.rise : fun x : ℕ => padicValNat 2 (x+1)
#same_value Collatz.FourRise.rise : fun x : ℕ => padicValNat 2 (x+1)
-- the two step functions and the two Cap predicates agree definitionally (by rfl)
example (x : ℕ) : RunBridge.valley x = Collatz.FourRise.next x := rfl
example (r x : ℕ) : RunBridge.count (r+1) x = RunBridge.rise x + RunBridge.count r (RunBridge.valley x) := rfl
example (r x : ℕ) : Collatz.FourRise.steps (r+1) x = Collatz.FourRise.rise x + Collatz.FourRise.steps r (Collatz.FourRise.next x) := rfl
example (B P : ℕ) : RunBridge.Cap 4 B P ↔ Collatz.FourRise.Cap B P := by
  unfold RunBridge.Cap Collatz.FourRise.Cap
  simp only [Trade.count_steps]
#kinds Trade.four125 Trade.four203 Trade.four333 Trade.count_steps Trade.toCap Collatz.FourRise.cap125 Collatz.FourRise.cap203 Collatz.FourRise.Dyadic.Run333.complete Five74Cert.five74 Suffix.twelve_at_122 Trade.firstTwelve Trade.early18 Trade.shifted Trade.exchangeRuns

/-! ## Axioms. -/
#print axioms Suffix.runs_ge_96_at_38
#print axioms Suffix.runs_ge_139_at_71
#print axioms Audit12.runs96
#print axioms Audit12.runs139
#print axioms Audit12.runs96'
#print axioms Audit12.runs139'
#print axioms Trade.four125
#print axioms Trade.four203
#print axioms Trade.four333
#print axioms Five74Cert.five74
#print axioms Suffix.one_more_of_532
#print axioms Suffix.two_more_of_trade
#print axioms Suffix.two_more_of_532_852
#print axioms Collatz.FourRise.cap125
#print axioms Collatz.FourRise.cap203
#print axioms Collatz.FourRise.Dyadic.Run333.complete
#print axioms Trade.count_steps
#print axioms Trade.toCap
#print axioms Trade.shifted
#print axioms Trade.exchangeRuns
#print axioms Suffix.twelve_at_122
#all_axioms
#axioms_union DirectBounds LongEntry RiseSource.Arithmetic RiseSource.Attained RiseSource.Band203Part01 RiseSource.Band203Part02 RiseSource.Band203Part03 RiseSource.Band203Part04 RiseSource.Band203Part05 RiseSource.Band203Part06 RiseSource.Band203Part07 RiseSource.Band203Part08 RiseSource.Band203Part09 RiseSource.Band203Part10 RiseSource.Band203Part11 RiseSource.Band203Part12 RiseSource.Band203Part13 RiseSource.Batch RiseSource.Cap125 RiseSource.Cap203 RiseSource.Compute RiseSource.Dyadic RiseSource.DyadicSearch RiseSource.Entry203 RiseSource.Generate RiseSource.Grid203 RiseSource.Index RiseSource.Join RiseSource.Lookup RiseSource.Masks203 RiseSource.Normalize RiseSource.Replay RiseSource.Search RiseSource.Size125 RiseSource.Size333.Aligned RiseSource.Size333.Boundary RiseSource.Size333.Complete RiseSource.Size333.Grid RiseSource.Size333.Pieces RiseSource.Size333.Prefix333 RiseSource.Size333.Scale1 RiseSource.Size333.Scale128 RiseSource.Size333.Scale128Keys RiseSource.Size333.Scale128Part01 RiseSource.Size333.Scale128Part02 RiseSource.Size333.Scale128Part03 RiseSource.Size333.Scale128Part04 RiseSource.Size333.Scale128Part05 RiseSource.Size333.Scale128Proof RiseSource.Size333.Scale16 RiseSource.Size333.Scale16Keys RiseSource.Size333.Scale16Part01 RiseSource.Size333.Scale16Part02 RiseSource.Size333.Scale16Part03 RiseSource.Size333.Scale16Part04 RiseSource.Size333.Scale16Part05 RiseSource.Size333.Scale16Part06 RiseSource.Size333.Scale16Part07 RiseSource.Size333.Scale16Part08 RiseSource.Size333.Scale16Proof RiseSource.Size333.Scale1Keys RiseSource.Size333.Scale1Part01 RiseSource.Size333.Scale1Part02 RiseSource.Size333.Scale1Part03 RiseSource.Size333.Scale1Proof RiseSource.Size333.Scale2 RiseSource.Size333.Scale2Keys RiseSource.Size333.Scale2Part01 RiseSource.Size333.Scale2Part02 RiseSource.Size333.Scale2Part03 RiseSource.Size333.Scale2Proof RiseSource.Size333.Scale32 RiseSource.Size333.Scale32Keys RiseSource.Size333.Scale32Part01 RiseSource.Size333.Scale32Part02 RiseSource.Size333.Scale32Part03 RiseSource.Size333.Scale32Part04 RiseSource.Size333.Scale32Part05 RiseSource.Size333.Scale32Part06 RiseSource.Size333.Scale32Part07 RiseSource.Size333.Scale32Part08 RiseSource.Size333.Scale32Part09 RiseSource.Size333.Scale32Part10 RiseSource.Size333.Scale32Part11 RiseSource.Size333.Scale32Proof RiseSource.Size333.Scale4 RiseSource.Size333.Scale4Keys RiseSource.Size333.Scale4Part01 RiseSource.Size333.Scale4Part02 RiseSource.Size333.Scale4Part03 RiseSource.Size333.Scale4Part04 RiseSource.Size333.Scale4Proof RiseSource.Size333.Scale64 RiseSource.Size333.Scale64Keys RiseSource.Size333.Scale64Part01 RiseSource.Size333.Scale64Part02 RiseSource.Size333.Scale64Part03 RiseSource.Size333.Scale64Part04 RiseSource.Size333.Scale64Part05 RiseSource.Size333.Scale64Part06 RiseSource.Size333.Scale64Part07 RiseSource.Size333.Scale64Part08 RiseSource.Size333.Scale64Part09 RiseSource.Size333.Scale64Part10 RiseSource.Size333.Scale64Part11 RiseSource.Size333.Scale64Part12 RiseSource.Size333.Scale64Part13 RiseSource.Size333.Scale64Proof RiseSource.Size333.Scale8 RiseSource.Size333.Scale8Keys RiseSource.Size333.Scale8Part01 RiseSource.Size333.Scale8Part02 RiseSource.Size333.Scale8Part03 RiseSource.Size333.Scale8Part04 RiseSource.Size333.Scale8Part05 RiseSource.Size333.Scale8Proof RiseSource.Slice RiseSource.SliceAlign RiseSource.SliceBatch RiseSource.SliceBits RiseSource.SliceBounds RiseSource.SliceEdge RiseSource.SliceGen RiseSource.SliceGroup RiseSource.SliceIndex RiseSource.SliceSound RiseSource.Verify ThreeCaps 
#axioms_of_module DirectBounds
#axioms_of_module ThreeCaps
#axioms_of_module LongEntry

/-! ## What the proofs use. -/
#cap_facts Suffix.runs_ge_96_at_38
#cap_facts Suffix.runs_ge_139_at_71
#closure Suffix.runs_ge_96_at_38 proof
#closure Suffix.runs_ge_139_at_71 proof
#closure Suffix.runs_ge_96_at_38 statement
#closure Suffix.runs_ge_139_at_71 statement
#reach_producers Suffix.runs_ge_139_at_71
#foreign_check
#same_last_names
#fingerprint Terras.T
#fingerprint Cycles.runs
#fingerprint RunBridge.Cap

/-! ## Positive controls for the negative-control file: the library proof terms, re-elaborated
here verbatim, prove exactly 96 / 139 / Cap 4 125 144. -/
namespace Suffix
open Trade Cycles Terras RunBridge
set_option maxHeartbeats 1500000
theorem audit_pos96 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 96 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).1
theorem audit_pos139 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  (shifted (r:=31) (early18 twelve_at_122) (by decide) (by decide) (by decide)
    Five74Cert.five74 hx hp hc hnt).2 hreach
end Suffix
theorem Trade.audit_pos125 : RunBridge.Cap 4 125 144 := Trade.toCap Collatz.FourRise.cap125
theorem Trade.audit_pos9 : Collatz.FourRise.Cap 125 144 :=
  Collatz.FourRise.search_sound (t := Collatz.FourRise.Size125.table) (r := 126)
    ⟨by decide, by decide, by decide, Collatz.FourRise.Size125.inv, Collatz.FourRise.Size125.keys⟩
    Collatz.FourRise.Size125.square
#same_type Suffix.audit_pos96 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 96 ≤ Cycles.runs p x
#print axioms Suffix.audit_pos96
#print axioms Suffix.audit_pos139
#print axioms Trade.audit_pos125
#print axioms Trade.audit_pos9
