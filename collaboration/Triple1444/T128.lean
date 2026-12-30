import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group128 : groupTop 1444 1482 21 145 1473 128 = true := by decide +kernel
private theorem group129 : groupTop 1444 1482 21 145 1473 129 = true := by decide +kernel
private theorem group130 : groupTop 1444 1482 21 145 1473 130 = true := by decide +kernel
private theorem group131 : groupTop 1444 1482 21 145 1473 131 = true := by decide +kernel
private theorem group132 : groupTop 1444 1482 21 145 1473 132 = true := by decide +kernel
private theorem group133 : groupTop 1444 1482 21 145 1473 133 = true := by decide +kernel
private theorem group134 : groupTop 1444 1482 21 145 1473 134 = true := by decide +kernel
private theorem group135 : groupTop 1444 1482 21 145 1473 135 = true := by decide +kernel
private theorem group136 : groupTop 1444 1482 21 145 1473 136 = true := by decide +kernel
private theorem group137 : groupTop 1444 1482 21 145 1473 137 = true := by decide +kernel
private theorem group138 : groupTop 1444 1482 21 145 1473 138 = true := by decide +kernel
private theorem group139 : groupTop 1444 1482 21 145 1473 139 = true := by decide +kernel
private theorem group140 : groupTop 1444 1482 21 145 1473 140 = true := by decide +kernel
private theorem group141 : groupTop 1444 1482 21 145 1473 141 = true := by decide +kernel
private theorem group142 : groupTop 1444 1482 21 145 1473 142 = true := by decide +kernel
private theorem group143 : groupTop 1444 1482 21 145 1473 143 = true := by decide +kernel
private theorem group144 : groupTop 1444 1482 21 145 1473 144 = true := by decide +kernel

theorem T128 : (List.range 17).all (fun i => groupTop 1444 1482 21 145 1473 (128+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group128
  · exact group129
  · exact group130
  · exact group131
  · exact group132
  · exact group133
  · exact group134
  · exact group135
  · exact group136
  · exact group137
  · exact group138
  · exact group139
  · exact group140
  · exact group141
  · exact group142
  · exact group143
  · exact group144
end Triple1444
