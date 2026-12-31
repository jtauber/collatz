import Std
set_option maxHeartbeats 0
example : (2^(2^24)) % 1024 = 0 := by decide +kernel
#eval "pow 2^24 ok"
example : (2^(2^24+1)) % 1024 = 0 := by decide +kernel
#eval "pow 2^24+1 ok"
example : (1 <<< (2^25+1)) % 1024 = 0 := by decide +kernel
#eval "shiftLeft 2^25+1 ok"
example : (3^(2^25+1)) % 4 = 3 := by decide +kernel
#eval "pow 3^(2^25+1) ok"
