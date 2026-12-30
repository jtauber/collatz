import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group48 : groupTop 1444 1482 21 145 1473 48 = true := by decide +kernel
private theorem group49 : groupTop 1444 1482 21 145 1473 49 = true := by decide +kernel
private theorem group50 : groupTop 1444 1482 21 145 1473 50 = true := by decide +kernel
private theorem group51 : groupTop 1444 1482 21 145 1473 51 = true := by decide +kernel
private theorem group52 : groupTop 1444 1482 21 145 1473 52 = true := by decide +kernel

theorem T048 : (List.range 5).all (fun i => groupTop 1444 1482 21 145 1473 (48+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group48
  · exact group49
  · exact group50
  · exact group51
  · exact group52
end Triple1444
