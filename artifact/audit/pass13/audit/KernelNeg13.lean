import FullBounds
set_option Elab.async false
/-! Pass 13 kernel-only controls (pass-12 #kernel_try harness): hand `theorem n : t := v` straight to
the kernel with addDecl (no elaborator unification) and report acceptance. The negative ones are the
controls that the elaborator rejected with "maximum recursion depth" in NegControls13, plus a few
clean ones; the positive ones use the same path with the audited numbers. -/
open Lean Elab Command Meta in
elab "#kernel_try " n:ident " : " t:term " := " v:term : command => do
  liftTermElabM do
    let ty ← Term.elabTerm t none
    let val ← Term.elabTerm v none
    Term.synthesizeSyntheticMVarsNoPostponing
    let ty ← instantiateMVars ty
    let val ← instantiateMVars val
    let decl := Declaration.thmDecl { name := n.getId, levelParams := [], type := ty, value := val }
    try
      addDecl decl
      logInfo m!"KERNEL ACCEPTED {n.getId}"
    catch e =>
      let s := (← e.toMessageData.toString)
      logInfo m!"KERNEL REJECTED {n.getId}: {s.take 300}"

-- positive controls
#kernel_try pos_858 : RunBridge.Cap 2 858 867 := Pair858.upper
#kernel_try pos_858b : RunBridge.Cap 2 858 867 := FiveTile.cap2_of_checkPair Pair858.check
#kernel_try pos_check : FullModulus.checkPair 858 868 = true := Pair858.check
#kernel_try pos_532 : RunBridge.Cap 4 532 554 := Trade.four532
#kernel_try pos_852 : RunBridge.Cap 4 852 879 := Trade.four852
#kernel_try pos_pair : (∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 → Collatz.FourRise.steps 2 z ≤ 867) →
    Collatz.FourRise.Cap 852 879 := Collatz.FourRise.Dyadic.Run852.complete_of_pair
#kernel_try pos_98 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 98 ≤ Cycles.runs p x := @Suffix.runs_ge_98_at_38
#kernel_try pos_141 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 141 ≤ Cycles.runs p x := @Suffix.runs_ge_141_at_71
-- negative controls
#kernel_try neg_K19 : RunBridge.Cap 2 858 866 := FiveTile.cap2_of_checkPair Pair858.check
#kernel_try neg_K20 : RunBridge.Cap 2 858 866 := Pair858.upper
#kernel_try neg_K23 : RunBridge.Cap 4 533 554 := Trade.four532
#kernel_try neg_K24 : RunBridge.Cap 4 853 879 := Trade.four852
#kernel_try neg_K25 : RunBridge.Cap 2 859 867 := Pair858.upper
#kernel_try neg_K26 : FullModulus.checkPair 858 867 = true := Pair858.check
#kernel_try neg_K28 : (∀ z : ℕ, z % 2 = 1 → z < 2 ^ 857 → Collatz.FourRise.steps 2 z ≤ 867) →
    Collatz.FourRise.Cap 852 879 := Collatz.FourRise.Dyadic.Run852.complete_of_pair
#kernel_try neg_K14 : RunBridge.Cap 4 532 553 := Trade.four532
#kernel_try neg_K17 : RunBridge.Cap 4 852 878 := Trade.four852
#kernel_try neg_K99 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 99 ≤ Cycles.runs p x := @Suffix.runs_ge_98_at_38
#kernel_try neg_K142 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 142 ≤ Cycles.runs p x := @Suffix.runs_ge_141_at_71
#kernel_try neg_K141_72 : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ m, 1 ≤ m → m ≤ 2^72-1 → ∃ i, Nat.iterate Terras.T i m = 1) →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 141 ≤ Cycles.runs p x := @Suffix.runs_ge_141_at_71
#kernel_try neg_K141_nohyp : ∀ {x p : ℕ}, 0 < x → 0 < p → Nat.iterate Terras.T p x = x →
    (∀ i, Nat.iterate Terras.T i x ≠ 1) → 141 ≤ Cycles.runs p x := @Suffix.runs_ge_141_at_71
#print axioms pos_858
#print axioms pos_98
#print axioms pos_141
