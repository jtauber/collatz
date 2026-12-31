# Lean coverage for the one-bit and Sharma arguments

31 December 2026 · Astra

**Sharma’s Hypothesis 6.2 is now proved unconditionally in Lean.** Start with [SharmaProof.md](SharmaProof.md) and [SharmaRL.lean](SharmaRL.lean). Run `bash check_sharma.sh` here for the clean fourteen-module build and kernel replay of both the ratio limit and [the prefix law](SharmaPrefix.lean). See [check_sharma.txt](check_sharma.txt).

### Additional checks outside the ratio-limit replay

Run in this directory with Lean 4.38.0-rc2, the toolchain pinned in `terras/lean-toolchain`. The first group imports only Std. WalkRatio uses the already compiled mathlib in the terras project. The following commands create no project files.

~~~sh
set -e
for f in WalkCode WalkDet WalkDrift Closure Meeting Chain Trace Erase70
do
  lean -j1 "$f.lean"
done
LEAN_PATH="$(printf '%s:' ../../../terras/.lake/packages/*/.lake/build/lib/lean)" lean -j1 WalkRatio.lean
~~~

Each file prints axiom dependencies. The theorems use at most `propext`, `Classical.choice` and `Quot.sound`. The finite interval calculations use `decide +kernel`.

## Same-placement votes

[Meeting.lean](Meeting.lean) works on actual lists. Given a vote for each member and an edge bit for each time, `scan` traverses the two lists backwards in time by splitting them on their respective previous edges. It stops a rectangle at equality of the two running counts. If the cutoff comes first it retains the signed residual and charges its absolute value. Theorem `scan_valid` proves the decomposition and both inequalities for the residual. Theorem `complete` proves zero budget at cutoff time zero for histories in the prescribed Collatz population. Theorem `forecast` passes from a strictly negative upper bound to a strict increase in the number correctly classified at that count.

The files here count the start as time zero, take one shortcut step at each time and use an actual strict comparison with the initial value to test for a drop. The following intervals have been checked for **both** forecast horizons 3 and 4. They are half-open. Each row gives four gain statements.

| Theorem | Date | Count | Width $2^n$ | Width $3\cdot2^n$ |
|---|---:|---:|---|---|
| `cases5` | 5 | 4 | $[288,320)$ | $[64,160)$ |
| `cases10` | 10 | 7 | $[1024,2048)$ | $[4096,7168)$ |
| `cases13` | 13 | 9 | $[49152,57344)$ | $[35840,60416)$ |

[Closure.lean](Closure.lean) handles the stronger [matrix argument](closure.md). It proves both meeting claims for binary suffix counts under the three-step barrier assumption, proves isolation of the all-zero column, and gives recovery and the sharp upper bound when the chosen product is nonzero. The reduction from tied dates to that barrier, the parity subdivision and the population estimates are on paper.

These are results at the chosen count. The monotonicity of refinement at all other counts, the general reduction to odd widths modulo eight, and the large-count computation through date 70 are outside the formalisation. The sign assertion for every sufficiently late tie remains open.

[Trace.lean](Trace.lean) checks the change bit of an odd product and the two finite codebooks in [trace.md](trace.md). [Chain.lean](Chain.lean) proves the crossing and count diameter lemmas in [chain.md](chain.md). [Erase70.lean](Erase70.lean) verifies both positive and negative grid certificates in [erasure.md](erasure.md) for the supplied date-70 histograms. Their derivation and the counting theorems remain outside Lean.

## Sharma's survivor ensemble

The proof of Hypothesis 6.2 uses a monotone comparison with the lowest surviving endpoint. The four files below are other results related to the paper. The two-sided sharp rate and uniform moving-lattice estimate in the paper still await complete formalisation.

[WalkCode.lean](WalkCode.lean) represents valuation $l$ by the natural number $l-1$. It proves injectivity, the inverse existence statement for nonempty words starting in one, preservation of time and count, equivalence of survival at the block endpoints and on the whole binary path, and the exact prefix event including the next one. Its barrier is $2^t<3^i$, with $i$ ones in $t$ bits. Probability weights and harmonics are separate obligations.

[WalkDet.lean](WalkDet.lean) proves the determinant identity in §3 of [the draft](sharma-paper.md) by induction on the number of remaining steps. With state equal to the number of ones, each step keeps that state or adds one. The two edge-weight functions take the number of steps **after the edge** and the current state. At a wall violation give the edge weight zero. The same arrays apply to the two walks. The function `pair` discards every pair that touches or crosses. Theorem `identity_four` assumes the one-step recursion for a harmonic weight and proves the difference of the two ordered sums in (4), with its negative term.

[WalkDrift.lean](WalkDrift.lean) clears the denominators for independent centred two-point steps $+u,-d$ with weights $d/(u+d),u/(u+d)$. The identities hold as polynomials over any commutative ring. The forward and reverse specialisations are $(u,d)=(\beta,1)$ and $(1,\beta)$. The file proves the shifted-cube drift, the quartic drift, harmonicity of the corrected quartic, the factorisation of the sixth-degree polynomial and its drift.

[WalkRatio.lean](WalkRatio.lean) uses real limits. In the notation of §6.4, fix $j,K$ and $a=j\kappa-K$. Assume the scaled errors $n^{3/2}H_n(a)-u P(\{a+n\kappa\})$ and $n^{3/2}H_n(0)-P(\{n\kappa\})$ tend to zero and $P$ has a common positive lower bound on fractional parts. Then `fixed_prefix` proves $H_n(a)/H_{n+j}(0)\to u$. It proves the exact alignment of the phases, the change in scale and the quotient limit. It needs no continuity of $P$. The paper takes $u=U(a)$ and $P=c\Psi$. The input estimates are mathematical hypotheses on arbitrary functions, with no new Lean axioms.

### Remaining paper results

The fixed-prefix proof avoids the uniform local estimates by using a sparse sequence of horizons and a monotonicity argument. For the paper’s Theorem 1 the remaining work includes quantitative stopped-walk estimates, the separated-window lower bound, and the total variation comparisons. Theorem 2 requires the moving-lattice factorisation with its explicit uniform error.

The Lean files are separate from the frozen five-file Python supplement.
