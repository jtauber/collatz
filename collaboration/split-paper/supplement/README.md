# Finite checks for Locating the split of two Syracuse histories

Run in this directory with Python 3.11 or later and the standard library. The programs in Parts II–IV import routines from split_recovery.py. Keep the six scripts together. No data downloads or writing to the source directory are needed.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B split_recovery.py | diff -u split_recovery.txt -
python3 -B split_increments.py | diff -u split_increments.txt -
python3 -B split_exponent.py | diff -u split_exponent.txt -
python3 -B ranks.py | diff -u ranks.txt -
python3 -B crest.py | diff -u crest.txt -
python3 -B split_information.py | diff -u split_information.txt -
~~~

| Part | What the program checks |
|---|---|
| I | Exact forward and cyclic transfers through depth five. Integer enclosures for success probabilities through depth ten. |
| II | Projected rows, deletion of a first letter and terminal list cancellation. Integer enclosures for 650 scores through depth eleven. |
| III, rows | Exact projections, rotation counts, word contributions and interval bounds through depth five. |
| III, ranks | Occupation counts and the revealed-word comparison through depth twenty, plus a direct check on 21,844 restricted words. |
| III, separation | Rational checks of the numerical lower base, fixed-total families and simultaneous bounds on the collision rows. |
| IV | The extra indistinguishable date, pointwise likelihood domination and the binary decision for every cut through depth five. Direct enumeration of class-word pairs through depth three. |

The rational comparisons in crest.py certify the decimal inequalities in Part III §4. Other checks illustrate finite calculations and guard against errors. Entropies, divergences and decimal illustrations of exponential bases use floating point. The rational and integer checks do not use rounded logs. The outputs provide no error bounds on the limiting constants.
