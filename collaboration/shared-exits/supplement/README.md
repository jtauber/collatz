# Large first-exit trees in two prescribed Collatz classes

## Reproduction

Use Python 3.10 or later with the standard library. From the extracted supplement directory, run

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -I -B transfer.py > transfer.replay
diff -u transfer.txt transfer.replay
~~~

On systems with GNU coreutils, use `sha256sum -c SHA256SUMS`. Keep assertions enabled. Success ends in PASS with no differences. The program needs one core, no network and no input data.

## Finite parts of the proof

* Section 2 uses `cover` to enumerate all choices of internal dates, filter by the gain inequalities and check equality of the residue sets. The date shown for each row is the maximum of the minimum last dates for its residues.
* Section 3 uses `strip_certificate` to check the bounds on the exponential and cosine calculation with rational arithmetic and integer powers. It does not evaluate a floating-point trigonometric function.
* Section 4.1 uses `high_words` to count parity words compatible with the height restriction through the last odd position. `by_last_one` counts them by that position, checking the band with bit lengths. The comparisons are exact. Each long count is the sum over the 22 octaves, and the short count is a bound for one specified exit. Divide the sum of those two numbers by the number of odd starts. The code checks the displayed powers of two before printing them.

## Additional controls

`pad_edges` follows the prefixes by shortcut iteration at the smallest allowed cap and around the changes of depth or total. `strip_examples` compares the recurrence with exhaustive enumeration to 13 bits. `parity` checks the weaker binomial count at the last odd position for four different allowances. `lifts` exercises large constructed climbs, the conversion of multiples of three and the changes in both clocks. `census` walks all odd starts at six small caps, stopping on exit or repetition. These checks do not test an asymptotic statement, the external passage and landing estimates or the existence of an unbounded orbit.
