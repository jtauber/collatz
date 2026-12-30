import Top2pCheck

namespace Triple905
open Top2p
set_option maxHeartbeats 260000000
set_option maxRecDepth 30000

theorem P020 : (List.range 4).all (fun i => groupTop 905 935 16 101 920 (20+i)) = true := by decide +kernel
end Triple905
