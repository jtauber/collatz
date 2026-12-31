import Std
set_option maxHeartbeats 0
example : (3^(2^25)) % 4 = 1 := by decide +kernel
#eval "3^(2^25) (5.3e7 bits) ok"
example : (2^(2^26)) % 4 = 0 := by decide +kernel
#eval "2^(2^26) ok"
example : (2^(2^27)) % 4 = 0 := by decide +kernel
#eval "2^(2^27) ok"
example : (1 <<< (2^29)) % 1024 = 0 := by decide +kernel
#eval "shl 2^29 ok"
example : (1 <<< (2^31)) % 1024 = 0 := by decide +kernel
#eval "shl 2^31 ok"
