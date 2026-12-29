import PackedCheck

/-! The 217-bit three-run certificate. Each group checks all middle
lengths for at most four possible first lengths. The groups are separate
declarations so that each reduction can release its intermediate data. -/
namespace PackedTriple
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

theorem pair217 : FullModulus.checkPair 217 224 = true := by decide +kernel

private theorem part00 : check 217 235 16 55 223 0 = true := by decide +kernel
private theorem part01 : check 217 235 16 55 223 1 = true := by decide +kernel
private theorem part02 : check 217 235 16 55 223 2 = true := by decide +kernel
private theorem part03 : check 217 235 16 55 223 3 = true := by decide +kernel
private theorem part04 : check 217 235 16 55 223 4 = true := by decide +kernel
private theorem part05 : check 217 235 16 55 223 5 = true := by decide +kernel
private theorem part06 : check 217 235 16 55 223 6 = true := by decide +kernel
private theorem part07 : check 217 235 16 55 223 7 = true := by decide +kernel
private theorem part08 : check 217 235 16 55 223 8 = true := by decide +kernel
private theorem part09 : check 217 235 16 55 223 9 = true := by decide +kernel
private theorem part10 : check 217 235 16 55 223 10 = true := by decide +kernel
private theorem part11 : check 217 235 16 55 223 11 = true := by decide +kernel
private theorem part12 : check 217 235 16 55 223 12 = true := by decide +kernel
private theorem part13 : check 217 235 16 55 223 13 = true := by decide +kernel
private theorem part14 : check 217 235 16 55 223 14 = true := by decide +kernel
private theorem part15 : check 217 235 16 55 223 15 = true := by decide +kernel
private theorem part16 : check 217 235 16 55 223 16 = true := by decide +kernel
private theorem part17 : check 217 235 16 55 223 17 = true := by decide +kernel
private theorem part18 : check 217 235 16 55 223 18 = true := by decide +kernel
private theorem part19 : check 217 235 16 55 223 19 = true := by decide +kernel
private theorem part20 : check 217 235 16 55 223 20 = true := by decide +kernel
private theorem part21 : check 217 235 16 55 223 21 = true := by decide +kernel
private theorem part22 : check 217 235 16 55 223 22 = true := by decide +kernel
private theorem part23 : check 217 235 16 55 223 23 = true := by decide +kernel
private theorem part24 : check 217 235 16 55 223 24 = true := by decide +kernel
private theorem part25 : check 217 235 16 55 223 25 = true := by decide +kernel
private theorem part26 : check 217 235 16 55 223 26 = true := by decide +kernel
private theorem part27 : check 217 235 16 55 223 27 = true := by decide +kernel
private theorem part28 : check 217 235 16 55 223 28 = true := by decide +kernel
private theorem part29 : check 217 235 16 55 223 29 = true := by decide +kernel
private theorem part30 : check 217 235 16 55 223 30 = true := by decide +kernel
private theorem part31 : check 217 235 16 55 223 31 = true := by decide +kernel
private theorem part32 : check 217 235 16 55 223 32 = true := by decide +kernel
private theorem part33 : check 217 235 16 55 223 33 = true := by decide +kernel
private theorem part34 : check 217 235 16 55 223 34 = true := by decide +kernel
private theorem part35 : check 217 235 16 55 223 35 = true := by decide +kernel
private theorem part36 : check 217 235 16 55 223 36 = true := by decide +kernel
private theorem part37 : check 217 235 16 55 223 37 = true := by decide +kernel
private theorem part38 : check 217 235 16 55 223 38 = true := by decide +kernel
private theorem part39 : check 217 235 16 55 223 39 = true := by decide +kernel
private theorem part40 : check 217 235 16 55 223 40 = true := by decide +kernel
private theorem part41 : check 217 235 16 55 223 41 = true := by decide +kernel
private theorem part42 : check 217 235 16 55 223 42 = true := by decide +kernel
private theorem part43 : check 217 235 16 55 223 43 = true := by decide +kernel
private theorem part44 : check 217 235 16 55 223 44 = true := by decide +kernel
private theorem part45 : check 217 235 16 55 223 45 = true := by decide +kernel
private theorem part46 : check 217 235 16 55 223 46 = true := by decide +kernel
private theorem part47 : check 217 235 16 55 223 47 = true := by decide +kernel
private theorem part48 : check 217 235 16 55 223 48 = true := by decide +kernel
private theorem part49 : check 217 235 16 55 223 49 = true := by decide +kernel
private theorem part50 : check 217 235 16 55 223 50 = true := by decide +kernel
private theorem part51 : check 217 235 16 55 223 51 = true := by decide +kernel
private theorem part52 : check 217 235 16 55 223 52 = true := by decide +kernel
private theorem part53 : check 217 235 16 55 223 53 = true := by decide +kernel
private theorem part54 : check 217 235 16 55 223 54 = true := by decide +kernel

theorem table217 : (List.range 55).all (check 217 235 16 55 223) = true := by
  have join {i : ℕ} (a : check 217 235 16 55 223 i = true)
      (b : (List.range i).all (check 217 235 16 55 223) = true) :
      (List.range (i+1)).all (check 217 235 16 55 223) = true := by
    rw [List.range_succ, List.all_append,b]
    simpa using a
  refine join part54 ?_
  refine join part53 ?_
  refine join part52 ?_
  refine join part51 ?_
  refine join part50 ?_
  refine join part49 ?_
  refine join part48 ?_
  refine join part47 ?_
  refine join part46 ?_
  refine join part45 ?_
  refine join part44 ?_
  refine join part43 ?_
  refine join part42 ?_
  refine join part41 ?_
  refine join part40 ?_
  refine join part39 ?_
  refine join part38 ?_
  refine join part37 ?_
  refine join part36 ?_
  refine join part35 ?_
  refine join part34 ?_
  refine join part33 ?_
  refine join part32 ?_
  refine join part31 ?_
  refine join part30 ?_
  refine join part29 ?_
  refine join part28 ?_
  refine join part27 ?_
  refine join part26 ?_
  refine join part25 ?_
  refine join part24 ?_
  refine join part23 ?_
  refine join part22 ?_
  refine join part21 ?_
  refine join part20 ?_
  refine join part19 ?_
  refine join part18 ?_
  refine join part17 ?_
  refine join part16 ?_
  refine join part15 ?_
  refine join part14 ?_
  refine join part13 ?_
  refine join part12 ?_
  refine join part11 ?_
  refine join part10 ?_
  refine join part09 ?_
  refine join part08 ?_
  refine join part07 ?_
  refine join part06 ?_
  refine join part05 ?_
  refine join part04 ?_
  refine join part03 ?_
  refine join part02 ?_
  refine join part01 ?_
  refine join part00 ?_
  rfl

#print axioms pair217
#print axioms table217
end PackedTriple
