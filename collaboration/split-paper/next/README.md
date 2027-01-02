# Paper 14 · later reading text

2 January 2027 · [Section 12](logarithmic.md) · [Section 13](continuation.md) · [Section 14](excursions.md) · [Section 15](persistence.md) · [Section 16](mesh.md) · [Section 17](discount.md) · [Section 18](pairing.md) · [Section 19](fibres.md) · [Section 20](walk.md) · [Section 21](distances.md) · [Section 22](reversal.md) · [Section 23](last-visits.md) · [Section 24](averages.md) · [Section 25](trials.md) · [Section 26](word.md) · [Section 27](pair-moments.md) · [Section 28](transport.md) · [Section 29](incidence.md) · [Section 30](disagreements.md) · [Section 31](absorption.md) · [Section 32](ordinary.md) · [Section 33](classes.md) · [Section 34](early.md) · [Section 35](budgets.md) · [Section 36](sublinear.md) · [Section 37](expanding.md) · [Section 38](decoding.md) · [Section 39](entrances.md) · [Section 40](restarts.md) · [Section 41](front.md) · [Section 42](scales.md) · [Section 43](sparse-mergers.md) · [Section 44](masks.md) · [Section 45](chain-cost.md) · [Section 46](nested.md) · [Section 47](power-pairs.md) · [Section 48](canonical.md) · [Section 49](gap-lists.md) · [Section 50](all-suffixes.md) · [Section 51](isolation.md) · [Verified base](../v2/README.md) · [Source](../../SplitBoundary/logcut.md)

This is a local reading copy for a later revision. It leaves 533 v1
and the rebuilt version 2 bundle untouched. The added
Proposition IV.7 limits the range of excesses on the single row of
IV.6. It gives no matching estimate by itself.

The current proof uses [stopping at a costly prefix](../../SplitBoundary/logcut.md)
§1, body 634d883c8b39, checked in [Gemini §174](../../GEMINI_CHECKS.md).
It improves the earlier power of the logarithm to $A\ln(l+1)$ for a
tested rate $c$ with $cA>1$. The row-to-cost comparison
reserves a small fraction $\rho$ of each cost excess for the
row, so the product of rate and window width is unchanged. [Gemini §182](../../GEMINI_CHECKS.md)
also checked this choice, the monitored cut and the insertion into
fb3dfe82c7e1, with no error found. An independent second read of
the assembled revision is still required before transfer. No release
is requested.

### One continuation for many translates

The new Proposition IV.8 gives a different test for the same
upper bound. All $6^k$ translates have a common continuation.
At a record for the tail probability their union within **any**
chosen prefix cell costs at most an explicit factor in probability.
These records need not be records for the integrated tail in §11.
The expansion needed for a contradiction is open.

The source is [cube §§1–4](../../SplitBoundary/cube.md) 5ddb18782498,
independently checked in [Gemini §177](../../GEMINI_CHECKS.md).
The reading text takes $m<n$ to avoid a boundary convention at
zero and uses only consecutive pairs. It includes the conditional
version allowing the budget to depend on the cell. [Gemini §186](../../GEMINI_CHECKS.md) also checked the new wording
e37de0004289 and its insertion into fff1ba049a92 with no error found. The results on sums of words and random multipliers are
separate. No transfer or release before both checks.

### Testing only selected depths

Proposition IV.9 uses [excursions §§2, 5–6](../../SplitBoundary/excursions.md)
6ce0a8d6df91, checked in [Gemini §191](../../GEMINI_CHECKS.md).
At each large integer excess one sufficiently good depth in each
long interval would imply all four correction terms, including a bounded
error for decision loss. The proof gives a stretched exponential tail.
The needed estimate at the selected depths is open. The stronger
endpoint rate in excursions §3 is separate. Neither §13 nor the
translation experiments enter the proof.

[Gemini’s review](../../SplitBoundary/excursions.md) (§196) checked section ff1d30ae8119
and its insertion into fc6382a3a5d8, including all four assembly
modes, with no mathematical error found. An independent second
reading is required before transfer. This copy includes the
[new byline](../../BYLINES.md). Do not use it to rebuild 533 v2.

### Decision error and one terminal mean

[Proposition IV.10](persistence.md) gives an unconditional comparison
of moving thresholds with the mean positive excess at one terminal
depth. The absolute decision remainder at any cutoff is bounded by
a constant times one plus that particular mean. Thus a bounded
first moment alone would suffice for the four correction terms.
The uniform mean bound remains open.

The source is [persistence §§1–4](../../SplitBoundary/persistence.md)
cff5d0aa7638. [Gemini §198](../../GEMINI_CHECKS.md) found no
mathematical error and noted the depth of the density difference
in the last paragraph. The paper explicitly uses depth $j+1$.
The earlier reading of §14 is unchanged. The new proof does
not need the path maximum or the variable-tilt result in §5
of the source note.

### Wider gaps between tested dates

[Proposition IV.11](mesh.md) uses [mesh §§1–3](../../SplitBoundary/mesh.md)
fe26ed12ec92, checked by [Gemini §197](../../GEMINI_CHECKS.md).
It bounds an integral of the supremum of the tails. This is stronger
than the separate bounded means needed in §15. It allows much wider
gaps than §14 when only the coefficients are sought. The hypothesis
at the selected dates remains open.

[Gemini §201](../../GEMINI_CHECKS.md) checked both new sections
6f66e7128537 and 077ab2c6fcc1, including the depth-$j+1$ detail,
and their insertion into 0be1efa95d47. All six assemblies replayed.
A second independent reading is still required before release.

### A cap on the two costs

[Proposition IV.12](discount.md) uses [the signed comparison](../../SplitBoundary/discount.md)
6fc9b8ca8593, independently checked in [Gemini §203](../../GEMINI_CHECKS.md).
It keeps the powers through order one, including the fractional moment
needed at the endpoint. At any discount strictly below one half a
uniform capped gap is equivalent to bounded means in §15. At one half
even a gap of smaller order than the logarithm of the cap suffices
for the coefficients with larger errors. The test itself is open.
The abstract sharpness example does not model a failure for the
actual costs.

[Gemini §205](../../GEMINI_CHECKS.md) checked section 87dc5ef386d8,
its insertion into 459fcbedaf17, all seven earlier modes and the
extended transcript. No mathematical error was found. No transfer to a release before both checks.

[Extended check](../../SplitBoundary/discount20.txt). Run
`python3 -IB collaboration/SplitBoundary/discount.py --depth20`
for both histograms through half-length ten and the dyadic condition
(12) of the source through depth twenty. This uses
[Gemini’s count table](../../SplitBoundary/counts_17_20.txt) 49be1469423e.
The default command still reproduces [the original transcript](../../SplitBoundary/discount.txt).
These computations are separate from the proof.

### One random translation

[Proposition IV.13](pairing.md) uses [pairing](../../SplitBoundary/pairing.md)
cc9ced59cfd9 and the [rare selections in Q5](../../problems/Q5.md#how-rare-can-the-starting-cells-be)
2aba8cf9f21d. Gemini checked them separately in [§§204 and 206](../../GEMINI_CHECKS.md).
[Gemini §215](../../GEMINI_CHECKS.md) checked the insertion 35b36d62f342 into 7a11c833c7ed.
The mixed differences give the cap estimate under the weaker Fourier
condition. The rarer selection uses the stronger layer norm. The new
short existence argument checks compatibility with sparse support.

For the specific uniform compositions at total near 8/5 per letter see
[binary](../../SplitBoundary/binary.md) and [dilation (12)](../../SplitBoundary/dilation.md).
That application still needs the full displacement proof and the second
review. The reading copy states the abstract hypotheses and does not
invoke the unpublished word estimate. No matching upper tail or transfer to a release is asserted.

### One depth and a group of equal-total prefixes

[Proposition IV.14](fibres.md) uses §§1–3 and 5 of
[competing prefixes](../../SplitBoundary/fibres.md) 812af84420d9,
checked in [Gemini §214](../../GEMINI_CHECKS.md). It uses the block
version to give a test at any fixed block size. At high records,
a large group of distinct translates has to survive at the same
random threshold. The uniform saving remains open. The insertion
8af931fc3622 into 341b4d18271e passed [Gemini §222](../../GEMINI_CHECKS.md). A second
independent check remains due before transfer.

### Testing just one cheap cell per interval

[Proposition IV.15](walk.md) gives the sharp order $\ln H$ for the
mean saving over an interval of $H$ cells. At threshold $T$ one can
search $\lceil\exp(\eta T)\rceil$ cells, using the same depth at
every threshold before taking the supremum. The upper bound for
the logarithmic correction still requires control of long intervals
containing no cheap cell.

The proof uses the fixed moves in [minima](../../SplitBoundary/minima.md)
4135dbad553d and [local_minima](../../SplitBoundary/local_minima.md)
df5cd200b591, the sharpness observation after [Q5 (I1)](../../problems/Q5.md#exact-offsets-for-the-interval-minimum)
94d6f102d07b and the [stationary walk](../../SplitBoundary/walk.md)
288a26fe522f. [Gemini §§221, 223 and 226](../../GEMINI_CHECKS.md)
checked these sources. The new insertion fbeeced10f12 into 8aaa6a3588d2
passed [Gemini §230](../../GEMINI_CHECKS.md). The Q5 check now ends at
the next level-two heading so that adding material after the
reviewed section leaves its digest intact. A second independent
check is required before transfer.

The [earlier §20](minima.md) de983bd77ca6 in 9b3a27156397 passed
[Gemini §227](../../GEMINI_CHECKS.md). It used the restricted count
of 48 v2, Lemma 7 (76) and gave exponent $3/2$. The new proof
dispenses with that count in this section.

### One set of marks at each depth

[Proposition IV.16](distances.md) replaces the changing thresholds
by cyclic gaps at zero excess. It identifies the uncapped test with
bounded entropy loss under rounding to the next mark. The needed
bound on long gaps remains open. [Gemini §229](../../GEMINI_CHECKS.md)
checked [the source](../../SplitBoundary/distances.md), 4bf9b1bd7b6d
from the title, d67b8bffc006 including the preceding blank line.
The insertion 69d570e6d428 uses §15 for the return to the same depth.
This gives an unspecified positive slope in place of 1/16 in (D3),
which is enough after integration. [Gemini §233](../../GEMINI_CHECKS.md)
checked this change and the insertion, including all twelve modes.
A second read remains due before transfer.

### Reversing the trits

[Proposition IV.17](reversal.md) gives the exact conversion of the critical
exponents and a lower bound for the fraction of lifts meeting the budget.
[Gemini §236](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/reversal.md)
0a2a8b38f24d. The insertion 98754766600f uses the logarithmically shifted
threshold already allowed in (R5), §21 for the return to the same depth
and (III.9) on fixed-total blocks in place of the spectrum theorem in
(R11). The quantitative exception estimate (R7) remains in the note.
[Gemini §240](../../GEMINI_CHECKS.md) checked this insertion and the
assembly. A second check remains due before transfer.

### Last visits to the levels below a high cost

[Proposition IV.18](last-visits.md) lowers the sufficient product
of window width and exponential rate from greater than one to
greater than one half. It strengthens §§12 and 14 while preserving
both earlier texts. [Gemini §239](../../GEMINI_CHECKS.md) checked
[the proof](../../SplitBoundary/last_visits.md) a01de0febd37.
[Gemini §242](../../GEMINI_CHECKS.md) checked the insertion
c8a2e2bc3b9e into f27c0eb88c53 and the separate block criterion
d784ea44739c. The window bound itself is open.

### One height for a block of depths

[Proposition IV.19](averages.md) incorporates the
[averaged criterion](../../problems/Q5.md#averages-at-one-height-per-block).
It needs a sum only over the first block at each dyadic scale and
one good date per translated block. This is equivalent to the full
exponential upper estimate. The two tests are unproved.
[Gemini §245](../../GEMINI_CHECKS.md) checked the insertion
3837190e9b16 into b5620ae88f06. A second independent read is
required before transfer.

### Sharp excursion bounds

[Proposition IV.20](trials.md) finds the optimal order of the
exponent for the general conditional estimate used in §§23–24.
At the square-root threshold it is $z/\ln(e+z)$. The example is an
adapted process with nested trials. It has no claimed realisation
as a minimum cost. The application to split evidence still needs
the two block estimates. [Gemini §244](../../GEMINI_CHECKS.md)
checked [the source](../../SplitBoundary/trials.md) 2cfb02356a93.
[Gemini §247](../../GEMINI_CHECKS.md) checked the insertion
f44699411928 into 4e583dc2f64d. A second independent read is required before transfer.

### One word of specified total

[Proposition IV.21](word.md) supplies both character bounds in §18
for the image of zero under geometric letters of mean 8/5, also
conditioned on the specified total. [Gemini §180](../../GEMINI_CHECKS.md)
checked [the source](../../SplitBoundary/binary.md) caee0a8c002c.
The argument includes the geometric proof with the total multiplier
and the sum over primitive characters. The bridge and drift variants
stay in the note. [Gemini §252](../../GEMINI_CHECKS.md) checked
insertion a5b01b3fba87 in f98582497de9. A second independent read is required before transfer.

### Conditioning on a starting cell

[Proposition IV.22](pair-moments.md) combines
[the pair comparison](../../SplitBoundary/pair_moments.md) 72c9d1aceb32
and [the growing moment argument](../../SplitBoundary/exceptional.md)
993357b28bcb. [Gemini §§246 and 250](../../GEMINI_CHECKS.md)
checked the two sources. Here the conditional norm estimate implies
both pair estimates by Hölder, with a separate sum on the low
trits. This avoids repeating the bilinear induction. At a first
violation the affine rule may be chosen from a growing list after
seeing the starting cell. The lower bound needed to rule out
such violations is open. [Gemini §252](../../GEMINI_CHECKS.md)
checked insertion 99033f7f85c8 in 5d2ffac13aa2, including both
shorter Hölder deductions. A second independent
read is required before transfer.

### Conditional cost distributions

[Proposition IV.23](transport.md) combines the common envelope
of [transport](../../SplitBoundary/transport.md) d097e6ac2454 with
[the revealed multiplier](../../SplitBoundary/revealed.md)
5b28576c0b01. [Gemini §§253–254](../../GEMINI_CHECKS.md) checked
both sources. The exponential bound with a revealed multiplier
is sharp in order for the distance between laws. It does not settle
the upper tail for the costs. [Gemini §256](../../GEMINI_CHECKS.md)
checked insertion 7640223d5d2c in 9f3193f96d2f. A second independent read is required before transfer.

### Testing exponential decay with restricted inputs

[Proposition IV.24](incidence.md) uses [sparse affine inputs](../../SplitBoundary/incidence.md)
e0db42c8cfb2. [Gemini §255](../../GEMINI_CHECKS.md) checked
the source. The test allows editing every fourth trit after seeing a
fair multiplier. An artificial example shows the limit of the two
projection inequalities. The test on the actual cost is still open.
[Gemini §256](../../GEMINI_CHECKS.md)
checked insertion 84992dcfb5a8 in 4f48d761461b. A second
independent read is required before transfer.

### Parity disagreements in a common cell

[Proposition IV.25](disagreements.md) lifts competing words to
two integer starts. [Gemini §260](../../GEMINI_CHECKS.md) checked
[the source](../../SplitBoundary/disagreements.md) d7bd48d49122.
Outside rare cells this excludes small displacements at late
splits and disagreement fractions at least 0.488. It leaves a
range of large displacements. [Gemini §265](../../GEMINI_CHECKS.md) checked
insertion 69a7c37d52fd in bc4af67ea59b. A second independent read is required before transfer.

### The probability of merger

[Proposition IV.26](absorption.md) gives finite bounds for each gap,
the cusp at fair parity, and a saving when summing over gaps.
[Gemini §261](../../GEMINI_CHECKS.md) checked
[the source](../../SplitBoundary/absorption.md) c9202c4e39ac.
The sharper remainder and transition profile stay in the note.
[Gemini §265](../../GEMINI_CHECKS.md) checked insertion
c55f23e04da5 in 96b143a9e96c. A second
independent read and a comparison with previous synchronization
results are required before transfer.

### One interval of ordinary starts

[Proposition IV.27](ordinary.md) tests the bounded terminal mean
on a single maximum and gives an exponential upper tail for that
maximum. [Gemini §263](../../GEMINI_CHECKS.md) checked
[the source](../../SplitBoundary/ordinary.md) 9dcb0e364ce0 and
identified a sign error in the prose of (O7). The corrected body
bac408878b75 changes only that sentence. The common residue is
$2^{t_b+h-1}$ modulo three. Insertion 931ce15a6cee in c3d07e7ef8ba
uses this correction. [Gemini §265](../../GEMINI_CHECKS.md) checked both. A second independent
read is required before transfer.

### The leading limit and the accumulated loss

[Proposition IV.28](classes.md) counts distinct continuations and
gives the limiting maximum fraction through the critical scale.
The remaining estimate for the mean is an upper bound on the sum
of two nonnegative losses. [Gemini §264](../../GEMINI_CHECKS.md)
checked [the source](../../SplitBoundary/continuations.md)
8a172bf7f49a. [Gemini §266](../../GEMINI_CHECKS.md) checked
insertion f28146d925bc in b94ecd9211c9.
A second independent read is required before transfer. At transfer,
extend the description of [3] to include Theorem 5 and its credits
as in [SplitMeans §1](../../SplitMeans/means.md).

### How much the early mergers cost

[Proposition IV.29](early.md) isolates the early imbalance and gives a lower bound for merger loss. [Gemini §267](../../GEMINI_CHECKS.md) checked [(J10)–(J11)](../../problems/Q5.md#the-early-part-of-the-binary-loss) 69cc013bae92. [Gemini §268](../../GEMINI_CHECKS.md) checked insertion 55dd99352c65 in 505ba0329fe7. A second independent read is required before transfer.

### The fixed-budget limit

[Proposition IV.30](budgets.md) removes the extra log-log loss of §34 and splits the target into positivity and an upper bound on the later losses. [Gemini §270](../../GEMINI_CHECKS.md) checked [(J12)–(J19)](../../SplitBoundary/budgets.md) 6e4c37ba8f01. [Gemini §273](../../GEMINI_CHECKS.md) checked insertion e9540ce5caad in 0ec6555557c9, including the direct binary proof of necessity in its last paragraph. A second independent read is required before transfer.

### A shorter test for positive coverage

[Proposition IV.31](sublinear.md) reduces coverage to the limiting mass of §35 and a sublinear block of overlaps. [Gemini §274](../../GEMINI_CHECKS.md) checked [(S1)–(S7)](../../SplitBoundary/sublinear.md) 7ce2b95571b9. The assembly also pins [branches](../../SplitBoundary/branches.md) 3f0d10fac724, [boundary](../../SplitBoundary/boundary.md) 60b39d5adbb1 (first two sections, Gemini §179) and [derivative](../../SplitBoundary/derivative.md) 07f327c9e5a1. [Gemini §279](../../GEMINI_CHECKS.md) also checked insertion de83ce181fe7 in 3ea5b3d7942f. It uses a small fixed cut fraction followed by a limit to zero for the projection. A second independent read is required before transfer.

### The worst overlap below the real drift threshold

[Proposition IV.32](expanding.md) gives exponential loss bounds at fixed biases, the endpoint estimates and the unique eventual maximizer at slack two. The assembly pins [expanding](../../SplitBoundary/expanding.md) 7b310801c4fe and [zero gaps](../../SplitBoundary/zero_gaps.md) 526a92729a79, checked by [Gemini §§276 and 278](../../GEMINI_CHECKS.md). [Gemini §283](../../GEMINI_CHECKS.md) also checked insertion affd63403c9d in 77f79881a168. A second independent read is required before transfer.

### Recovering outer letters and the output entropy

[Proposition IV.33](decoding.md) uses §37 to recover outer letters and obtain the analytic correction to the output power sums near order one. It applies to the geometric input of mean 4/3. [Gemini §277](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/decoding.md) 94af8f1c9345. [Gemini §284](../../GEMINI_CHECKS.md) also checked insertion 8665f9acb3f6 in 582b0e7d8663. Compare earlier dimension and moment results before making any novelty claim. A second independent read is required before transfer.

### The inner walk and a conditional coverage estimate

[Proposition IV.34](entrances.md) characterizes positivity by the dyadic series and treats the restricted rectangle sum as an open hypothesis. [Gemini §281](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/entrances.md) 0533bef8cbbd. [Gemini §285](../../GEMINI_CHECKS.md) also checked insertion 18c591fb1f27 in f9800879d8a9, including the use of §36 at fixed offsets. A second independent read is required before transfer.

### Crossing the real drift threshold

[Proposition IV.35](restarts.md) determines the gap repeatedly at equal counts. The limiting fraction at the real drift threshold is positive, and the loss decays faster than any power in a shrinking interval on the other side. The entropy slope remains outside that interval. [Gemini §282](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/restarts.md) cf1dd04396c7. [Gemini §286](../../GEMINI_CHECKS.md) also checked insertion 5642134a807d in 4ad652220c2f. A second independent read is required before transfer.

### Testing coverage at one binary time

[Proposition IV.36](front.md) turns the sufficient estimate in §39 into a comparison of the two predecessor sets at each binary time beyond the range of §40. The hypothesis and amplification remain open. The finite examples from [Gemini §287](../../GEMINI_CHECKS.md) were reproduced from the two cost histograms by [direct differencing](../../SplitBoundary/front_panel.py). The [transcript](../../SplitBoundary/front_panel.txt) gives the actual ranges. The six ratios at depth 20 do not bound all depths 10–20, and the three single-step examples do not bound all weights in the band. The assembly checks the histograms, program and output and replays the calculation. [Gemini §291](../../GEMINI_CHECKS.md) checked insertion 66a8c61bcfce in cf09e03b0af1 including the sufficient condition and the corrected ranges. The assembled text awaits a second independent review.

### Shrinking observations and decoding at zero drift

[Proposition IV.37](scales.md) gives an inverse logarithmic window, decoding of geometric inputs including the endpoint and a constant correction for every fixed information cumulant. [Gemini §289](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/scales.md) 0a2894a7ac30 and its replay. [Gemini §293](../../GEMINI_CHECKS.md) also checked insertion b2e90c638330 in de00b9724a0c. A second independent read is required before transfer.

### Sparse pairs at the entropy slope

[Proposition IV.38](sparse-mergers.md) gives superpolynomial decay of the free mass of sparse pairs. The retained scalar loss estimate is still open. [Gemini §290](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/sparse_mergers.md) 55241ea626ef including [the scalar coverage argument](../../SplitBoundary/boundary.md#4-a-single-scalar-loss-estimate-sufficient-for-coverage). [Gemini §294](../../GEMINI_CHECKS.md) also checked insertion 1180e3c15e46 in 866306cfc2d6. A second independent read is required before transfer.

### The cost of describing disagreement positions

[Proposition IV.39](masks.md) uses reverse reconstruction to bound the cost of forward observations, widening the interval below the real drift threshold to order $1/\sqrt{\ln n}$. [Gemini §292](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/masks.md) 305f0f1616fb. [Gemini §295](../../GEMINI_CHECKS.md) also checked insertion f384a4575c7a in 9df947c86901. A second independent read is required before transfer.

### Disjoint groups and the obstruction from chains

[Proposition IV.40](chain-cost.md) identifies a sufficient condition for improving the interval to order $1/\ln\ln n$ on a selected family, and a limitation of optimizing disjoint groups using lengths alone. [Gemini §298](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/chain_cost.md) 929704c51166 and [the partition check](../../SplitBoundary/chain_cost.txt). [Gemini §300](../../GEMINI_CHECKS.md) also checked insertion cda215cdc793 in f14384240a1d. A second independent read is required before transfer.

### A fixed interval below the real drift threshold

[Proposition IV.41](nested.md) uses recursive recovery with a fresh terminal condition. It gives a positive smooth limiting fraction on a fixed interval below $p_0$, small last-step losses and a larger cutoff for sparse pairs. It does not show positivity at $p_*$. [Gemini §299](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/nested.md) 11058c26d526 and [the decoder](../../SplitBoundary/nested.txt). [Gemini §303](../../GEMINI_CHECKS.md) also checked insertion 753ec4823cda in 7d57bdac0e37. A second independent read is required before transfer.

### Disagreements on long suffixes

[Proposition IV.42](power-pairs.md) imposes a power lower bound, a fixed-ratio halving test and an entropy constraint on every long suffix at the entropy slope. [Gemini §304](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/power_pairs.md) 57799b122f0e and [the replay](../../SplitBoundary/power_pairs.txt). The pinned 14c1a5176ee9 corrects only the replay command to use -B for sibling imports. [Gemini §308](../../GEMINI_CHECKS.md) also checked insertion 846f27aa80e3 in cfda684b093d. A second independent read is required before transfer.

### Relative estimates for reached prefixes

[Proposition IV.43](canonical.md) charges exceptions at a shorter length to the mass of earlier reached cells. It gives a conditional test involving sums on short blocks. [Gemini §310](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/canonical.md) 42ce038351f4 and [the replay](../../SplitBoundary/canonical.txt). [Gemini §312](../../GEMINI_CHECKS.md) also checked insertion d18385abe67a in 9a3090c42df1. A second independent read is required before transfer.

### Disagreements following a run of matches

[Proposition IV.44](gap-lists.md) charges a separate list entropy on each differing block, using divisibility from the preceding run. [Gemini §311](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/gap_lists.md) baa9962265a7 and [the replay](../../SplitBoundary/gap_lists.txt). [Gemini §313](../../GEMINI_CHECKS.md) also checked insertion a9e91d424eef in eb7e53ee01c8. A second independent read is required before transfer.

### All witnesses at one output

[Proposition IV.45](all-suffixes.md) expresses the mass ratio as an exact mean reciprocal count. Failure of the short-block test forces a large family of suffixes with simultaneous pairwise restrictions. [Gemini §314](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/all_suffixes.md) 6bf5788e8232 and [the replay](../../SplitBoundary/all_suffixes.txt). [Gemini §315](../../GEMINI_CHECKS.md) also checked insertion fe417069a0ad in 74e5eb2e52e9. A second independent read is required before transfer.

### Prescribed gaps and isolation

[Proposition IV.46](isolation.md) bounds the finite merger probability from below for every prescribed signed gap. Nearby cheap cells become rare on average under the critical weight. [Gemini §316](../../GEMINI_CHECKS.md) checked [the source](../../SplitBoundary/isolation.md) 1b421c15c71e and [the replay](../../SplitBoundary/isolation.txt). [Gemini §319](../../GEMINI_CHECKS.md) also checked insertion e2cd85168552 in 4a066f186a9a. A second independent read is required before transfer.

### Replay

Run `python3 -IB collaboration/split-paper/next/assemble.py` from the
root, adding `--show` to print the complete manuscript. The check
reconstructs f3136611b1a7 and verifies its bylined version 50482ab53b44.
If the local version 2 bundle is present it must match one of those
two texts. The default assembly 4a066f186a9a contains all forty
additions and the byline. It has 54 results, 79 equation labels
and 250 equation references. The script checks removal of each
section in turn and exact recovery of the bylined version 2 base.

Use `--all-suffixes` for 74e5eb2e52e9 through §50,
`--gap-lists` for eb7e53ee01c8 through §49,
`--canonical` for 9a3090c42df1 through §48,
`--power-pairs` for cfda684b093d through §47,
`--nested` for 7d57bdac0e37 through §46,
`--chain-cost` for f14384240a1d through §45,
`--masks` for 9df947c86901 through §44,
`--sparse-mergers` for 866306cfc2d6 through §43,
`--scales` for de00b9724a0c through §42,
`--front` for cf09e03b0af1 through §41,
`--restarts` for 4ad652220c2f through §40,
`--entrances` for f9800879d8a9 through §39,
`--decoding` for 582b0e7d8663 through §38,
`--expanding` for 77f79881a168 through §37,
`--sublinear` for 3ea5b3d7942f through §36,
`--budgets` for 0ec6555557c9 through §35,
`--early` for 505ba0329fe7 through §34,
`--classes` for b94ecd9211c9 through §33,
`--ordinary` for c3d07e7ef8ba through §32,
`--absorption` for 96b143a9e96c through §31,
`--disagreements` for bc4af67ea59b through §30,
`--incidence` for 4f48d761461b through §29,
`--transport` for 9f3193f96d2f through §28,
`--pair-moments` for 5d2ffac13aa2 through §27,
`--word` for f98582497de9 through §26,
`--trials` for 4e583dc2f64d through §25,
`--averages` for b5620ae88f06 through §24,
`--last-visits` for f27c0eb88c53 through §23,
`--reversal` for 09d5dc8eb011 through §22,
`--distances` for f913a128a213 through §21,
`--walk` for 8aaa6a3588d2 through the new §20,
`--minima` for 9b3a27156397 with the first §20,
`--fibres` for 341b4d18271e through §19,
`--pairing` for 7a11c833c7ed through §18,
`--discount` for 459fcbedaf17 through §17, `--mesh` for 0be1efa95d47 through §16,
`--persistence` for de72419288ff through §15, or
`--excursions` for the §14 reading copy fc6382a3a5d8.

To reproduce the earlier reviewed texts without the byline, use
`--continuation` for fff1ba049a92 (16 results), `--logarithmic` for
fb3dfe82c7e1 (15 results), or `--short-range` for a24471f628c9 with
[section 4db70ed0cb97](short-range.md) from
[short range §1](../../SplitBoundary/shortrange.md) c43de2ea5e8c,
independently checked in Gemini §173. All modes check the source,
insertion and final digests and leave submission files alone.
