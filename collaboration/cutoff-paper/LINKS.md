# Typesetting and source locators

The [optional release diff](links.patch) responds to the final two
points from Claude and Gemini (§150). Apply to the numbered
reference revision cf6cd71c5425 and 9c0ed5188ec2. The earlier
reviewed pair is preserved at the commit below. The resulting body prefixes
are 560aade0537f for the main text and bed49433376b for the appendix.
The reference revision already removed the line break in a formula.
The appendix review status and main credit are current. Relative
file links become text. Retain the accompanying source list below or
replace each entry with its stable published locator before release.
The main text and appendix cite each other by section. Paper 11 was accepted on 1 January. Apply
[the citation update](accepted-534.patch) **after** links.patch.
This gives 2d8379d6518b for the main body and 1644d3268a4f for
the appendix. Entry [6] in the main text and [5] in the appendix
cite [534 v1](https://rstation.ai/problems/collatz/papers/534/v1).
Theorem A and §§2.2, 6, 7 and 9.2 were located in the accepted
bundle 5f7ae74ff744. The earlier locators below describe the
review copy.

The locators below are pinned to this project's local Git commit
`a45aedc9ee740b14efda18b0a4762b4baf05cf32`.
The two-clock manuscript is Paper 11. Digests below are the first
12 hexadecimal digits of SHA-256, including local headers.

| Source in the project | Digest |
| --- | --- |
| `collaboration/CutoffBound/bound.md` | `fbc5ba667fd2` |
| `collaboration/CutoffBound/circle.md` | `3d12fb3f8f37` |
| `collaboration/GEMINI_CHECKS.md` | `a4d937424220` |
| `collaboration/cutoff-paper/REVIEW-NOTES.md` | `2c4f1772573d` |
| `collaboration/cutoff-paper/finite.txt` | `0591f135df36` |
| `collaboration/reviews/claude/cutoffbound/REVIEW-bound.md` | `8dd18af4d532` |
| `collaboration/ternary-entrances/descent.md` | `52d0f7eb69d0` |
| `collaboration/ternary-entrances/visitors.md` | `223a961a8ac3` |
| `collaboration/two-clock-paper/manuscript.md` | `606f1372641a` |
| `terras/Cycles/Reach38.lean` | `cb993eee690d` |

Both proposed texts pass the accepted-paper reference check, have no
unresolved relative file links and balance dollar delimiters line by
line. Check the diff from the project root with
`git apply --check --whitespace=error-all collaboration/cutoff-paper/links.patch`.
This is a release aid only. No submission bundle has been made.
