# Finite checks for First exits with two matching clocks

Use Python 3.10 or later with assertions enabled. These scripts use the standard library only. Run from this directory.

~~~sh
python3 -I -B check.py | diff -u check.txt -
python3 -I -B descent.py | diff -u descent.txt -
python3 -I -B peaks.py | diff -u peaks.txt -
~~~

The three comparisons should print nothing. The manifest covers this file, the programs and their transcripts.

* check.py compares forward and backward orbit counts for §11, verifies exact finite identities used in the residue estimates and checks clock differences and lattice indices.
* descent.py checks counting on translated intervals, projection at fixed totals and finite path identities.
* peaks.py encloses the two survival probabilities by counting both compositions and binary histories, integrating with rational arithmetic and adding the martingale tail allowance of §11.

The checks do not prove the limiting laws or test whether any component is unbounded.
