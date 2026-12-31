# Checks for The slope of ternary Syracuse collision energy and the law of the common prefix

From this extracted directory run

    python3 -I -B verify.py

Python 3.10 or later suffices. No third-party packages, network access, stored arithmetic tables or external source files are used. The runner compares both outputs against expected.txt, allowing CRLF line endings. A failed identity exits with an error even in optimised Python. All proof checks here are exact rational equalities and inequalities on finite examples. Floating point is used only to print nine-place decimals. The manuscript contains the arguments for arbitrary depths.

## Energy and splitting

energy.py computes the full finite marginal using the geometric one-letter recurrence around the cycle of powers of two on the units. The initial value follows from the geometric sum around one complete turn. It checks projection and mass, then subtracts the contribution of every path that crosses multiplier one by the horizon. An independent expansion by the time of the largest multiplier, with its shorter capped suffixes, must reproduce that removed contribution at every residue. The comparison is repeated with the initial letter fixed for every initial exponent that can start a record and for the next one above that range. Both trees are finite because the best possible gain per remaining step is 3/2. The signed difference expansion in §4 is checked separately, as are orthogonality and increasing normalised moments of orders 3, 4 and 5.

Through depth five the first letter is also summed directly over its exponent classes modulo the order of two. This yields the branch probabilities without truncation. For the diagonal the geometric denominator is 4^period − 1. Squaring the already grouped masses would wrongly count distinct exponents in the same class as identical. The checker requires this incorrect calculation to fail. The off-diagonal probability gives the zero-length split, and agreeing on one letter reduces the remaining depth by one. The resulting probabilities are compared to every atom and tail in (20).

## Common prefixes

records.py builds all record words through depth 11 by prepending letters to a word whose every nonempty suffix has gain above one. The first calculation of the inner product in (16) transports test functions of one additional ternary digit and pairs their arrays at the finer depth. The second keeps just suffix pairs with empty common prefix. It decodes the three children of the finer cylinder by removing one affine map at a time, then weights by independent rational walk probabilities computed by dynamic programming.

There are 78 length pairs including zero. The test uses constant functions and two signed pairs, one with both means zero. Two intentionally wrong expansions replace the allowed prefixes by records only or omit the empty shorter suffix. Each must fail on some cases. For the constant pair the first error changes 44 of 78 answers. All record counts and tilted masses are checked against the separate walk calculation.

## Scope

These calculations can reveal transcription, normalisation, indexing and boundary errors. They certify no rate, decimal value of the limiting slope, literature priority, or general theorem. The analytic proofs require no computer enumeration.
