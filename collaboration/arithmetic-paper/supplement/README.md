# Finite checks for prescribed entrances and sharp depth bounds

Run in this directory with Python 3.10 or later, the standard library, and assertions enabled.

~~~sh
python3 -I -B check.py | diff -u check.txt -
python3 -I -B depth_five.py | diff -u depth_five.txt -
python3 -I -B floor.py | diff -u floor.txt -
~~~

Part A uses the two block covers and the gap comparisons. Part B uses the finite date enumeration, with the passage to later levels proved in the manuscript. The inverse traversal in Part B checks specific examples independently of the date formula. Part C uses the four residue covers. Its finite examples do not test any claim about convergence.

SHA256SUMS covers this file, the programs and all three transcripts. On macOS run shasum -a 256 -c SHA256SUMS from the same directory.
