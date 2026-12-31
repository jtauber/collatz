import Std
set_option maxHeartbeats 0
example : (1 <<< (2^27)) % 1024 = 0 := by decide +kernel
#eval "shl 2^27 ok"
example : (1 <<< (2^30)) % 1024 = 0 := by decide +kernel
#eval "shl 2^30 ok"
example : ((1 <<< (2^24)) * (1 <<< (2^24))) % 1024 = 0 := by decide +kernel
#eval "mul -> 2^25 bits ok"
example : ((1 <<< (2^26)) * (1 <<< (2^26))) % 1024 = 0 := by decide +kernel
#eval "mul -> 2^27 bits ok"
