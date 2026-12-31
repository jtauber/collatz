# Replaying Paper 3

The exact value of one more parity in a Collatz first-drop forecast

This supplement is self-contained. Run from this directory. The checker uses only the Python standard library (3.9 or later). Regenerating the data needs a C11 compiler available as `cc`, with 128-bit integers, arithmetic signed right shifts and the bit-count intrinsics in `odd.c`.

## Full replay

```sh
python3 -B odd.py --workers 2 rebuilt.txt
cmp rebuilt.txt sums.txt
python3 -B check.py > replay.txt
cmp replay.txt check.txt
```

A successful comparison prints nothing. The last line of the checker output should be `PASS`. The two output names above are scratch files. The scanner accepts one to four workers. It processes four disjoint ranges and writes them in a fixed order. Progress goes to standard error. The original sums and transcript should remain unchanged.

## What to check

- **Sections 4 and 7.** `odd.py` constructs the rationally weighted rotations and supplies them to `odd.c`. The C program evaluates (16) and writes the grouped weighted ceiling norms for (17). Check that its recurrence, branch indices, rounding and integer widths agree with the argument. Regeneration is essential because the text file alone does not certify its own provenance.
- **Sections 2 and 5.** `check.py` checks the barrier inequalities and stopping times for the small starts, constructs positive word counts, reads the 7,936 partial sums and enumerates fair continuations. It bounds all strict comparisons, skipping precisely the fair ties. No floating-point comparisons are used.
- **Section 6.** The backward calculation uses only the unmodified Fourier totals. Separately, small populations are checked by binning the shifted residues. For four zeros the ordering relative to the first zero is relaxed, which produces an upper bound.
- **Equation (3).** The proof counts offsets. The exhaustive test on smaller moduli in `check.py` is an additional check of endpoint conventions.

The comparison with the earlier split calculation reported in the manuscript is historical. None of those earlier files is needed here. These are computer-assisted checks, without a Lean formalisation.
