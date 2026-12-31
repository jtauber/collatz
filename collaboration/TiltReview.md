# Review of first-drop/onebit/tilt.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 f55e40438f9bcdf4.

The copy is `reviews/claude/tilt/tilt_copy.md.txt`, full SHA-256 `f55e40438f9bcdf4ef5412165d5219fc031cdcbe23046871dfaf73398febb25a`. The live note had the same hash when this review ended.

## Verdict

**No error found. No gap needs a new argument.** The scope is the whole note: the setup, both theorems, both proofs and the remarks.

The note proves, at every tied n ≥ 5 and positive odd w:

- **§1.** Draw the start from the exact interval [x, x+W) with weight proportional to t^i. For every positive rational t ≠ 1, and every positive t that is not an algebraic unit, at least eight endpoints per period give a strict gain at count k and threshold 1/2. Oddness of w is not used, as the note says.
- **§2.** Shift the announced endpoint by a hidden geometric J with ratio 0 < z < 1/3, then draw uniformly. The same holds for base endpoints.

Both are proofs; no computation is reported. The note assumes the audited setting of onebit.md §1. It leaves open t = 1 (the uniform law), the size of the gain as t → 1, and z ≥ 1/3, and says so.

## Re-derivation

**Setup.** Adding B adds 3^k to T^n, so g_b is Q-periodic with zero period sum. Both cells are nonempty (onebit §3), so every window meets both. Members are 3 mod 4, and y, y+W share a history.

**§1.** Under weights t^i, the drop mass minus the no-drop mass of cell b is F_b(x,t)/Σt^i. So the gain is strict exactly when F_0F_1 < 0. F_b(x,·) is a nonzero polynomial with coefficients in {−1,0,1}. After removing the lowest power of t, its end coefficients are ±1. A positive rational root is therefore 1, and any root t has t and 1/t algebraic integers, so t is a unit. Summing over x mod Q gives zero, so each F_b takes both strict signs. The update is exact. F_b can change sign at x → x+1 only when x is in cell b. Hence one colour changes per step, always at x ≡ 3 mod 4. The product changes sign at least four times, and each negative stretch is a union of blocks {4m, …, 4m+3}. Also (1+W^−2)^(W−1) < e^((W−1)/W²) < e^(1/W).

**§2.** The cell-b vote is (1−z)Σz^jD_b(x+j)/W. At a departure with state s, D_b changes by ℓ(s+w3^k) − ℓ(s). This is nonzero for some lift, since w3^k is odd and ℓ has least period 8. So D_b is not constant, and with mean zero it takes both signs. Increments are at most 2, so |E_b − D_b| ≤ (1−z)Σ2jz^j = 2z/(1−z) < 1 exactly when z < 1/3. By E_b(x) = (1−z)D_b(x) + zE_b(x+1), E_b(x) has the sign of the first nonzero D_b at or after x. So E_b changes sign only at departures, and the §1 count applies. J mod Q gives the same votes by periodicity.

## Checks

All exact (integers and Fractions). Scripts and outputs are in `reviews/claude/tilt/`.

`tilt_check.py` (3 minutes):

- **Setting.** Tables from iterating T on every residue match the lift law (n = 5, 10, 13) and actual integers above the cutoff 49 (n = 5, 10).
- **Changes of law.** At n = 5, I computed both Bayes accuracies directly from actual integers. Under §1's law (6 widths, 8 ratios, every endpoint: 12,288 cases) the mass difference equals the scaled F_b, and the gain is strict exactly when F_0F_1 < 0. Under §2's law (4 widths, 6 values of z: 6,144 cases) the same holds for E_b.
- **§1 signs.** Every endpoint, 219 cases: n = 5, 10, 13; widths 1–8 and 16; t from 1/4 to 6, including 101/100, 100/101, 1001/1000 and 1 ± W^−2. No vote vanished, every sign change was at a departure (3 mod 4) of one cell, and every case had at least 128 wins in aligned stretches of length at least 4.
- **Dominance.** Members are at least 4 apart. So for t⁴ ≥ 2 the sign of F_b is the label of the window's last cell-b member, and for t⁴ ≤ 1/2 the first. This matched the exact signs at n = 5 and 10. At n = 18 (Q = 2^21) it gave at least 1,060,048 wins for five widths.
- **§2 signs.** 62 cases, n = 5, 10, 13, z from 1/1000 to 3333/10000. No zeros. The bound held at every endpoint; its worst ratio is 0.999 at z = 1/1000, so it is nearly sharp. Every uniform-law win was kept.

`units_explore.py` (outside the note): with t⁴ = φ, 1/φ, the plastic number or its inverse, no vote vanished at n = 5, 10, 13. So the tests do not show the unit exclusion is needed. Beyond z = 1/3 the §2 proof steps held up to z = 1/2 and first failed at z = 3/4, but every case still had at least eight wins.

## Errors and gaps

**Errors.** None.

**Gaps.** Two one-line steps are unstated:

1. §1 does not say why F_b(x,·) is not the zero polynomial. The setup sentence that every window meets each cell gives it.
2. §2 does not say that E_b takes both signs. It does, since E_b has the sign of D_b wherever D_b ≠ 0.

## Presentation

1. §2 says the new votes change sign "only where the corresponding original vote changes". Say "only at a departure from that cell". E_b can change sign where D_b goes from nonzero to zero.
2. State that both observers know t (in §2, z).
3. For t⁴ ≥ 2 or t⁴ ≤ 1/2 one member dominates, so §1 is elementary there. The new content is t near 1. One sentence could say so.

## Cited inputs

- onebit.md §1 (audited): setting, labels, cutoff, and the criterion D_0D_1 < 0, here applied to weighted votes.
- onebit.md §3 (audited): both cells exist, a departure changes a vote for some lift, and the two cells change at disjoint steps. The note uses these without citing §3.
- Paper 6 (site numbering) §2.1, `first-drop/paper5/release/manuscript.md` (audited), via onebit §1: survival equals positivity above H_s, and the lift law.
- Standard algebra: the rational root theorem, and units as roots of integer polynomials with end coefficients ±1.

No unaudited note or outside source is used.

## Comparison with Gemini §73

Read after writing the verdict. Gemini also finds no error and notes the even-w extension. Its §2 check uses 40-digit decimals, not exact arithmetic. Mine adds direct Bayes checks on actual integers for both changes of law, and larger dates. Gemini lists no gaps; my two are minor.
