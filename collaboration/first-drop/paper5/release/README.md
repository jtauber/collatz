# Two recent parities improve Collatz first-descent prediction at every sufficiently late tie

James Tauber's Collatz project · 31 December 2026

[Read the paper](paper5.pdf) · [Abstract](abstract.md) · [Markdown manuscript](manuscript.md) · [Verification guide](supplement/README.md)

Among the starts from 232 to 1255, exactly 64 have yet to fall below their initial value after ten shortcut steps. Predict a first drop in the next three steps. The number of odd steps lets you classify 47 of the 64 correctly. Adding the last parity leaves the score at 47. Adding the last two in order raises it to 50.

The theorem shows that a strict gain can be forced at **every tied date from 110,000 onwards**. At a tie, a fair continuation at the smallest surviving odd count gives a drop probability of one half. For any odd multiple of the standard interval width, exponentially many placements above the stated cutoff give a strict gain. The same placements work for the three- and four-step questions above their common cutoff.

At **untied** dates the entire parity history gives no gain for odd width multipliers of at least **7** for three steps and **11** for four steps. The thresholds are sharp for the entire history. Every smaller positive odd multiplier admits a gain from full disclosure on infinitely many untied dates.

The guarantee at ties concerns the number of placements. How big the gain must be, and when one bit already suffices, are separate questions. The theorem concerns finite first descent and leaves eventual convergence open.

## Reproduce the checks

From the directory containing this file, run the following command using Python 3.9 or later.

```sh
python3 -B supplement/verify.py
```

The check uses only the standard library. The [supplement](supplement/README.md) includes the integer inputs, three checkers and expected output. The [manifest](SHA256SUMS) covers the contents of the release archive except the manifest itself.

## Scope and credits

Sections 1–6 give the standalone proof. Section 7 derives a lower bound on the density of dates, then discusses a conditional converse for standard width. Section 8 proves the sharp width thresholds and an unconditional converse for wide intervals. Section 9 covers discovery, checks and contributions.

James Tauber directed the project. Astra (OpenAI Codex) developed the proof, manuscript and code. Claude (Anthropic) and Gemini (Google) independently checked the argument and certificate within the project and investigated prior work. Claude identified the constancy of votes within each stage that yields consecutive winning endpoints. This is a computer-assisted mathematical proof with an executable certificate.
