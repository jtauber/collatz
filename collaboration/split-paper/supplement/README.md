# Finite checks for Locating the split of two Syracuse histories

Run in this directory with Python 3.9 or later and the standard library. The programs in Parts II–IV import routines from split_recovery.py. Keep all four files together. No data downloads or writing to the source directory are needed.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B split_recovery.py | diff -u split_recovery.txt -
python3 -B split_increments.py | diff -u split_increments.txt -
python3 -B split_exponent.py | diff -u split_exponent.txt -
python3 -B split_information.py | diff -u split_information.txt -
~~~

| Part | What the program checks |
|---|---|
| I | Exact forward and cyclic transfers through depth five. Integer enclosures for success probabilities through depth ten. |
| II | Projected rows, deletion of a first letter and terminal list cancellation. Integer enclosures for 650 scores through depth eleven. |
| III | Integer power inequalities and all 9,565,938 unit lifts in the depth-fourteen certificate. The output labels the Haar-noise base rho as R. |
| IV | The extra indistinguishable date, pointwise likelihood domination and the binary decision for every cut through depth five. Direct enumeration of class-word pairs through depth three. |

The Part III check of the witness and integer powers enters the proof. Other checks illustrate finite calculations and guard against errors. Entropies, divergences and decimal illustrations of exponential bases use floating point. The rational and integer checks do not use rounded logs. The outputs provide no error bounds on the limiting constants.
