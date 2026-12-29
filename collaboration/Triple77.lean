import WindowRoute

/-! A triple that just fits from exponent 77 to exponent 125. -/
namespace WindowTriple
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem upper77 : TripleCheck.Upper 77 87 := by
  apply certify (L:=16) (P:=84) (by decide : 0 < 77)
    (by decide +kernel : FullModulus.checkPair 77 85 = true)
  iterate 77
    refine stitch (by decide +kernel) ?_
  rfl
#print axioms upper77
end WindowTriple
