import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group113 : groupTop 1444 1482 21 145 1473 113 = true := by decide +kernel
private theorem group114 : groupTop 1444 1482 21 145 1473 114 = true := by decide +kernel
private theorem group115 : groupTop 1444 1482 21 145 1473 115 = true := by decide +kernel
private theorem group116 : groupTop 1444 1482 21 145 1473 116 = true := by decide +kernel
private theorem group117 : groupTop 1444 1482 21 145 1473 117 = true := by decide +kernel
private theorem group118 : groupTop 1444 1482 21 145 1473 118 = true := by decide +kernel
private theorem group119 : groupTop 1444 1482 21 145 1473 119 = true := by decide +kernel
private theorem group120 : groupTop 1444 1482 21 145 1473 120 = true := by decide +kernel
private theorem group121 : groupTop 1444 1482 21 145 1473 121 = true := by decide +kernel
private theorem group122 : groupTop 1444 1482 21 145 1473 122 = true := by decide +kernel
private theorem group123 : groupTop 1444 1482 21 145 1473 123 = true := by decide +kernel
private theorem group124 : groupTop 1444 1482 21 145 1473 124 = true := by decide +kernel
private theorem group125 : groupTop 1444 1482 21 145 1473 125 = true := by decide +kernel
private theorem group126 : groupTop 1444 1482 21 145 1473 126 = true := by decide +kernel
private theorem group127 : groupTop 1444 1482 21 145 1473 127 = true := by decide +kernel

theorem T113 : (List.range 15).all (fun i => groupTop 1444 1482 21 145 1473 (113+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group113
  · exact group114
  · exact group115
  · exact group116
  · exact group117
  · exact group118
  · exact group119
  · exact group120
  · exact group121
  · exact group122
  · exact group123
  · exact group124
  · exact group125
  · exact group126
  · exact group127
end Triple1444
