import Top2pCap
import Pair905
import Triple905.P000
import Triple905.P003
import Triple905.P006
import Triple905.P009
import Triple905.P012
import Triple905.P016
import Triple905.P020
import Triple905.P024
import Triple905.P028
import Triple905.P033
import Triple905.P038
import Triple905.P043
import Triple905.P048
import Triple905.P054
import Triple905.P060
import Triple905.P067
import Triple905.P075
import Triple905.P086

/- The first odd length belongs to exactly one of 101 intervals.
Reassemble contiguous certificates checked in separate modules. -/
namespace Triple905
open Top2p

theorem groups : (List.range 101).all (groupTop 905 935 16 101 920) = true := by
  refine all_range_add (a:=86) (b:=15) ?_ P086
  refine all_range_add (a:=75) (b:=11) ?_ P075
  refine all_range_add (a:=67) (b:=8) ?_ P067
  refine all_range_add (a:=60) (b:=7) ?_ P060
  refine all_range_add (a:=54) (b:=6) ?_ P054
  refine all_range_add (a:=48) (b:=6) ?_ P048
  refine all_range_add (a:=43) (b:=5) ?_ P043
  refine all_range_add (a:=38) (b:=5) ?_ P038
  refine all_range_add (a:=33) (b:=5) ?_ P033
  refine all_range_add (a:=28) (b:=5) ?_ P028
  refine all_range_add (a:=24) (b:=4) ?_ P024
  refine all_range_add (a:=20) (b:=4) ?_ P020
  refine all_range_add (a:=16) (b:=4) ?_ P016
  refine all_range_add (a:=12) (b:=4) ?_ P012
  refine all_range_add (a:=9) (b:=3) ?_ P009
  refine all_range_add (a:=6) (b:=3) ?_ P006
  refine all_range_add (a:=3) (b:=3) ?_ P003
  exact P000

theorem upper : RunBridge.Cap 3 905 934 :=
  certify_cap3 (by decide : 0 < 101) pair groups

#print axioms upper
end Triple905
