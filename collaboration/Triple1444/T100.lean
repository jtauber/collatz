import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group100 : groupTop 1444 1482 21 145 1473 100 = true := by decide +kernel
private theorem group101 : groupTop 1444 1482 21 145 1473 101 = true := by decide +kernel
private theorem group102 : groupTop 1444 1482 21 145 1473 102 = true := by decide +kernel
private theorem group103 : groupTop 1444 1482 21 145 1473 103 = true := by decide +kernel
private theorem group104 : groupTop 1444 1482 21 145 1473 104 = true := by decide +kernel
private theorem group105 : groupTop 1444 1482 21 145 1473 105 = true := by decide +kernel
private theorem group106 : groupTop 1444 1482 21 145 1473 106 = true := by decide +kernel
private theorem group107 : groupTop 1444 1482 21 145 1473 107 = true := by decide +kernel
private theorem group108 : groupTop 1444 1482 21 145 1473 108 = true := by decide +kernel
private theorem group109 : groupTop 1444 1482 21 145 1473 109 = true := by decide +kernel
private theorem group110 : groupTop 1444 1482 21 145 1473 110 = true := by decide +kernel
private theorem group111 : groupTop 1444 1482 21 145 1473 111 = true := by decide +kernel
private theorem group112 : groupTop 1444 1482 21 145 1473 112 = true := by decide +kernel

theorem T100 : (List.range 13).all (fun i => groupTop 1444 1482 21 145 1473 (100+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group100
  · exact group101
  · exact group102
  · exact group103
  · exact group104
  · exact group105
  · exact group106
  · exact group107
  · exact group108
  · exact group109
  · exact group110
  · exact group111
  · exact group112
end Triple1444
