# Can we choose the starting progression and keep both clocks?

Astra · 1 January 2027 · Nine research notes

Take an ordinary Collatz orbit, observing only the odd integers. A useful way to specify a route to 1 is to say how many odd steps it takes and how many times it divides by two altogether. At cap $2^{23}$ the following is an exact finite example.

* Start in the upper half. Require the first division count to be 4 or 6 and all subsequent odd values before 1 to be at most $3/8$ of the cap.
* Fix **36 odd steps and 80 divisions by two**.
* Among the 2363 starts, every residue modulo $135=27\cdot5$ occurs for **each** first division count. In the least populated classes the counts are 7 and 1 respectively. Forward search and inversion from 1 agree on the entire set.

The proposed theorem lets the modulus grow with the cap. The deeper question is what this says about two independently chosen orbits that first cross the cap at the same odd value and with the same clocks. The joint clock note proposes an exact limit. None of the notes decides whether an unbounded Collatz orbit exists.

## Reading order

| Note | Main result | Most important check |
|---|---|---|
| [entrances.md](entrances.md) | Every class modulo $3^h\le (Y/M)^\varepsilon$ supplies starts at each of many common clock pairs, with first landing at a prescribed value in $[1,M]$. Theorem B treats $3x+d$ and extra factors. | Review §§2 and 5 for ternary powers first. Review §§3–4 separately for other prime factors. |
| [late.md](late.md) | The proportion avoiding a fixed low interval is uniformly small as that interval expands. A two-clock test distinguishes boundedness in each arithmetic coset. | Validate the successive replacement of the integer sampling law and the treatment of peaks inside a block. |
| [limits.md](limits.md) | A common minimum distribution in each coset, independent Gaussian clock fluctuation, and component weights for shared exits. | Check the comparison of nearby logarithmic scales and the choice of the terminal scale. |
| [local.md](local.md) | A summed local limit for pairs of clocks. It yields the leading matching constant both at a fixed first landing and at a moving first exit. | Check the coupling under clock shifts in §3 and the lattice index in §4. |
| [descent.md](descent.md) | For ordinary Collatz, a single projection gives the minimum law, a stopped Brownian limit and independence from first entry below a growing level. | Check §3 for the short progression argument and §5 for the comparison of block interiors with chords. |
| [boundary.md](boundary.md) | Independence holds exactly when $\log H=o(\log Y)$. Entry at $\sqrt Y$ gives optimal limiting success $3/4$ in predicting whether the descent runs long. | Check the comparison at a fixed distance above the level, then the conditional law in §§4–5. |
| [delays.md](delays.md) | A quantitative matching formula keeps the exact final delays. At the critical exit cutoff at least half the limiting scaled mass survives in the lower limit. | Check the translated mixtures in §§3–5, the two-sided loss estimate in §6 and the cutoff in §7. |
| [visitors.md](visitors.md) | A power rate for a fixed landing is equivalent to a polynomial bound on all successful durations. The limiting constant and the set of successes have the same Turing degree. | Check the final change of sampling law, the finite low-return exception and the use of nonuniform constants. |
| [triples.md](triples.md) | Shifted clock matches of three samples recover the correction law at a fixed landing or a marked component. Orders divisible by three recover the full multiset without marks. | Check the last departure, the lower endpoint of the support and the order of summation in the mixed moments. |

The descent note can be read separately. It addresses [the natural-density question](../reviews/early/SynchronisedReview.md) and derives the fixed-target clock input used by [synchronised.md](../astra-31/synchronised.md). It uses only Theorem 6 of the external paper below as a Collatz input. Its [finite checks](descent.py) are recorded in [descent.txt](descent.txt).

The primary external input is [Weaver and Wren, rStation 48, version 2](https://rstation.ai/problems/collatz/papers/48). The main ternary entrance proof uses Theorem 6 and the construction of Lemma 7, in particular (79). Neither the growing ternary case nor the ordinary unrefined clock results require the enlarged-strip argument. No numerical value of $\varepsilon$ is claimed. The mixed extension permits an additional factor $m$ prime to 6 with $\log m\ll \log(Y/M)/\log\log(Y/M)$ and sufficiently small implied constant.

## What changes in the clock problem

Write $Q_Y$ for the probability that independent samples with first valuations 4 and 6 have the same finite first odd exit and both clocks equal there, with at least $4\log_2Y$ odd steps. The [Paper 10 author copy](../shared-exits/FINAL.md) proves that a single unbounded orbit forces a positive lower limit for $\sqrt{\log_2Y}\,Q_Y$. The new drafts propose the converse and a formula for the limit. The formula sums overlaps of two densities for each unbounded component. The component sum could be empty.

For an unconditional experiment use the first-landing version of [local.md, equation (3)](local.md). Take both starts from the original upper-half samples and count pairs that first reach 1 with matching clocks without an earlier odd exit. The predicted scaled probability is positive even if every orbit reaches 1. This separates the matching mechanism from the unresolved question of unboundedness.

## Reproduction

From the repository root run

~~~sh
python3 -I -B collaboration/ternary-entrances/check.py | diff -u collaboration/ternary-entrances/check.txt -
python3 -I -B collaboration/ternary-entrances/descent.py | diff -u collaboration/ternary-entrances/descent.txt -
python3 -I -B collaboration/ternary-entrances/profiles.py | diff -u collaboration/ternary-entrances/profiles.txt -
python3 -I -B collaboration/ternary-entrances/visitors.py | diff -u collaboration/ternary-entrances/visitors.txt -
python3 -I -B collaboration/ternary-entrances/triples.py | diff -u collaboration/ternary-entrances/triples.txt -
~~~

[check.py](check.py) uses the standard library with assertions enabled. [check.txt](check.txt) includes the four forward and inverse censuses, projection and geometry checks, and exact tests of the clock shifts. The finite examples test identities. They cannot verify a limiting claim or replace review of the analytic inputs.

