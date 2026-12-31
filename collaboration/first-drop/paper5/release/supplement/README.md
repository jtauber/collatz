# Integer checks for the two-bit theorem

This supplement accompanies *Two recent parities improve Collatz first-descent prediction at every sufficiently late tie*. Extract all the files into one directory. Run the following in that directory with Python 3.9 or later. These checks use only the standard library, need no network access and leave the inputs unchanged.

```sh
python3 -B verify.py
```

The driver checks the file digests, runs the four commands below and compares their output to the supplied transcripts, allowing for platform line endings. A nonzero exit means a failed check. The mathematical checkers do not read the transcripts.

| Command | Expected output | Purpose |
|---|---|---|
| `python3 -B universal.py` | `quick.txt` | Verify every finite obligation in the main proof. |
| `python3 -B universal.py --examples` | `universal.txt` | Also build and walk one full example for each of the nine ending classes. |
| `python3 -B illustrations.py` | `illustrations.txt` | Reproduce the first example and the six first meetings by direct iteration. |
| `python3 -B widths.py` | `widths.txt` | Check the sharp thresholds and exhibit opposing votes for each smaller odd width. |

## How to inspect the proof

- **Sections 2–3.** `fair_counts` enumerates short fair continuations. `signs` and `refute` build the vote updates, omit stage 13, and propagate lower bounds on both sides of the integer split for three phases and four odd shifts. The final pairs are a class modulo four and a strictly positive sum, contradicting the zero sum in that class.
- **Section 4.** `fourteen.hex` is one hexadecimal integer, read as the base of the 1,573 starts. `prefix` checks the fourteen positive paths and the eight output rows. `blocks.txt` begins with sixteen decimal inputs for 187-step returns, one per line. `blocks` checks each of their eight paths and verifies the rational bridge and the eight-step permutation.
- **Section 5.** The nine remaining lines of `blocks.txt` are decimal triples giving the terminal length, target weight and base parameter in order of residue class. `endings` checks the terminal differences and suffix inequalities. `onset` checks the integer comparisons used for the uniform onset.
- **Sections 6–7.** The distinctness argument, extension to arbitrary repetition counts and date-density calculation are in the manuscript. The example runs choose odd counts with all four suffix populations even. The column `log2-wins` is the exponent of the guaranteed lower bound, not an enumeration of all winning intervals.
- **Section 8.** `widths.py` enumerates minority sets from states, then tests all four powers of three modulo 16 and both powers modulo 8, for all starting residues and lengths through two periods. At dates 81 and 82 it constructs the two positive histories in the proof. It prints an actual left endpoint above the cutoff and the two votes (drops minus survivors) at each smaller positive odd width. These are votes for complete histories, not two-bit cells.
- **Section 9.** The separate script `illustrations.py` imports no code from the main checker. Its direct integer walk also verifies that all 1,559 other starts fail the coefficient test by step 43.

The certificate verifies the construction found by search. Repeating the discovery search is unnecessary. The scripts do not prove the conditional converse in Section 7 or formalise the argument in Lean. The accompanying software is under the MIT licence in `LICENSE`.
