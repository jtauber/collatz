import Std
set_option maxHeartbeats 0
example : (1 <<< (2^28)) % 1024 = 0 := by decide +kernel
#eval "shl 2^28 ok"
example : (1 <<< (2^29)) % 1024 = 0 := by decide +kernel
#eval "shl 2^29 ok"
example : (3^(10000000)) % 4 = 1 := by decide +kernel
#eval "3^1e7 (1.585e7 bits) ok"
example : (3^(10600000)) % 4 = 1 := by decide +kernel
#eval "3^1.06e7 (1.68e7 bits) ok"
example : (3^(8388608)) % 4 = 1 := by decide +kernel
#eval "3^(2^23) ok"
