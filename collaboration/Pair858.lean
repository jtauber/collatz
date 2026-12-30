import FiveCutBridge

/- A small companion to the 852-bit four-run proof. The first two
rises can be short. Bound the other two by the full-modulus test,
using the existing checker and 39 independent intervals of length 22. -/
namespace Pair858
open FullModulus

set_option Elab.async false
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

private def test (i : ℕ) : Bool :=
  let k := i+1
  let D := 868-k+2*858
  let u := inverse (3^k) D (D.log2+1)
  (List.range (2*858)).all fun j => checkShift 858 868 k u (j+1)

private def interval (lo : ℕ) := (List.range' lo 22).all test

private theorem covers {lo : ℕ} (h : interval lo = true)
    (i : ℕ) (a : lo ≤ i) (b : i < lo+22) : test i = true := by
  rw [interval, List.all_eq_true] at h
  exact h i (List.mem_range'_1.mpr ⟨a,b⟩)

private theorem pass0 : interval 0 = true := by decide +kernel
private theorem pass1 : interval 22 = true := by decide +kernel
private theorem pass2 : interval 44 = true := by decide +kernel
private theorem pass3 : interval 66 = true := by decide +kernel
private theorem pass4 : interval 88 = true := by decide +kernel
private theorem pass5 : interval 110 = true := by decide +kernel
private theorem pass6 : interval 132 = true := by decide +kernel
private theorem pass7 : interval 154 = true := by decide +kernel
private theorem pass8 : interval 176 = true := by decide +kernel
private theorem pass9 : interval 198 = true := by decide +kernel
private theorem pass10 : interval 220 = true := by decide +kernel
private theorem pass11 : interval 242 = true := by decide +kernel
private theorem pass12 : interval 264 = true := by decide +kernel
private theorem pass13 : interval 286 = true := by decide +kernel
private theorem pass14 : interval 308 = true := by decide +kernel
private theorem pass15 : interval 330 = true := by decide +kernel
private theorem pass16 : interval 352 = true := by decide +kernel
private theorem pass17 : interval 374 = true := by decide +kernel
private theorem pass18 : interval 396 = true := by decide +kernel
private theorem pass19 : interval 418 = true := by decide +kernel
private theorem pass20 : interval 440 = true := by decide +kernel
private theorem pass21 : interval 462 = true := by decide +kernel
private theorem pass22 : interval 484 = true := by decide +kernel
private theorem pass23 : interval 506 = true := by decide +kernel
private theorem pass24 : interval 528 = true := by decide +kernel
private theorem pass25 : interval 550 = true := by decide +kernel
private theorem pass26 : interval 572 = true := by decide +kernel
private theorem pass27 : interval 594 = true := by decide +kernel
private theorem pass28 : interval 616 = true := by decide +kernel
private theorem pass29 : interval 638 = true := by decide +kernel
private theorem pass30 : interval 660 = true := by decide +kernel
private theorem pass31 : interval 682 = true := by decide +kernel
private theorem pass32 : interval 704 = true := by decide +kernel
private theorem pass33 : interval 726 = true := by decide +kernel
private theorem pass34 : interval 748 = true := by decide +kernel
private theorem pass35 : interval 770 = true := by decide +kernel
private theorem pass36 : interval 792 = true := by decide +kernel
private theorem pass37 : interval 814 = true := by decide +kernel
private theorem pass38 : interval 836 = true := by decide +kernel

theorem check : FullModulus.checkPair 858 868 = true := by
  change (decide (858 < 868) && (List.range 858).all test) = true
  rw [Bool.and_eq_true, List.all_eq_true]
  refine ⟨by decide, ?_⟩
  intro i hi
  rw [List.mem_range] at hi
  by_cases h0 : i < 22
  · exact covers pass0 i (by omega) h0
  by_cases h1 : i < 44
  · exact covers pass1 i (by omega) h1
  by_cases h2 : i < 66
  · exact covers pass2 i (by omega) h2
  by_cases h3 : i < 88
  · exact covers pass3 i (by omega) h3
  by_cases h4 : i < 110
  · exact covers pass4 i (by omega) h4
  by_cases h5 : i < 132
  · exact covers pass5 i (by omega) h5
  by_cases h6 : i < 154
  · exact covers pass6 i (by omega) h6
  by_cases h7 : i < 176
  · exact covers pass7 i (by omega) h7
  by_cases h8 : i < 198
  · exact covers pass8 i (by omega) h8
  by_cases h9 : i < 220
  · exact covers pass9 i (by omega) h9
  by_cases h10 : i < 242
  · exact covers pass10 i (by omega) h10
  by_cases h11 : i < 264
  · exact covers pass11 i (by omega) h11
  by_cases h12 : i < 286
  · exact covers pass12 i (by omega) h12
  by_cases h13 : i < 308
  · exact covers pass13 i (by omega) h13
  by_cases h14 : i < 330
  · exact covers pass14 i (by omega) h14
  by_cases h15 : i < 352
  · exact covers pass15 i (by omega) h15
  by_cases h16 : i < 374
  · exact covers pass16 i (by omega) h16
  by_cases h17 : i < 396
  · exact covers pass17 i (by omega) h17
  by_cases h18 : i < 418
  · exact covers pass18 i (by omega) h18
  by_cases h19 : i < 440
  · exact covers pass19 i (by omega) h19
  by_cases h20 : i < 462
  · exact covers pass20 i (by omega) h20
  by_cases h21 : i < 484
  · exact covers pass21 i (by omega) h21
  by_cases h22 : i < 506
  · exact covers pass22 i (by omega) h22
  by_cases h23 : i < 528
  · exact covers pass23 i (by omega) h23
  by_cases h24 : i < 550
  · exact covers pass24 i (by omega) h24
  by_cases h25 : i < 572
  · exact covers pass25 i (by omega) h25
  by_cases h26 : i < 594
  · exact covers pass26 i (by omega) h26
  by_cases h27 : i < 616
  · exact covers pass27 i (by omega) h27
  by_cases h28 : i < 638
  · exact covers pass28 i (by omega) h28
  by_cases h29 : i < 660
  · exact covers pass29 i (by omega) h29
  by_cases h30 : i < 682
  · exact covers pass30 i (by omega) h30
  by_cases h31 : i < 704
  · exact covers pass31 i (by omega) h31
  by_cases h32 : i < 726
  · exact covers pass32 i (by omega) h32
  by_cases h33 : i < 748
  · exact covers pass33 i (by omega) h33
  by_cases h34 : i < 770
  · exact covers pass34 i (by omega) h34
  by_cases h35 : i < 792
  · exact covers pass35 i (by omega) h35
  by_cases h36 : i < 814
  · exact covers pass36 i (by omega) h36
  by_cases h37 : i < 836
  · exact covers pass37 i (by omega) h37
  exact covers pass38 i (by omega) hi

theorem upper : RunBridge.Cap 2 858 867 := FiveTile.cap2_of_checkPair check

#print axioms upper
end Pair858
