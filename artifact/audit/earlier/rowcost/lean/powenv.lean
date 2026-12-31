import Std
set_option maxHeartbeats 0
example : (2^(2^24+1)) % 1024 = 0 := by decide +kernel
#eval "pow 2^24+1 ok"
example : (3^(2^26)) % 4 = 1 := by decide +kernel
#eval "pow 3^(2^26) ok"
