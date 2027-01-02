# Priority and scope of the fourth paper

Updated 31 December 2026 · Research assessment for James Tauber  
Manuscript under consideration · [paper4.md](paper4.md)

## Recommendation

**Keep this as a separate working paper, subject to independent review.** The short-suffix construction alone would make a good note or a section in Paper 3. The case for a separate paper rests on the combination of the decision threshold with its failure at ties. At the same unbounded sequence of dates a three-step question can benefit from three recent bits, whereas the two-step and five-step questions first benefit at a length asymptotic to $(1-\log_3 2)n$. The three-step threshold itself goes from a linear length to a bounded one and back over three adjacent observation dates.

The distinction from Paper 3 is substantive. Paper 3 obtains a **finite exact threshold and gain** at a particular scale by certifying many inequalities. The proposed Paper 4 gives a **limiting coefficient and a recurrent failure of that linear behaviour at ties**, with no numerical onset. Its proof is independent of the finite scans. The companion calculation at date 525 is a useful opening example and can stay in a linked supplement. Do not count the 255-pair calculation as a separate paper on this evidence.

I found no direct precedent for the joint conclusion in the materials checked. I would use “we prove” after verification and avoid a universal priority claim. An independent audit of §§2–3 of the draft is still needed. The price of the Subspace Theorem is an ineffective threshold. The three-bit theorem now has a recurrence bound in terms of record denominators. The four-bit variant has the simpler interval bound in Theorem 1.

## Earlier Research Crafter estimates found on 31 December

[Claude’s comparison](../../notes/Paper5PriorArt.md) records the source wording and hypotheses consulted on the Collatz Open Research Map. The following comparison uses that report. I could not retrieve the underlying documents independently. These documents were labelled unreviewed, and this comparison does not certify their proofs.

**W9985 would imply all of Theorem 3.** This is stronger than just bounding the chance of a drop. In [W9985 v1, (1)](https://research-crafter.com/p/collatz/docs/W9985), take the first $m$ positions as the free block, with $\ell$ ones, and prescribe ones everywhere after it up to $N$. The range of Theorem 3 gives $m\ge\eta N$ and $\alpha\le\ell/m\le1-\eta$. Take $\lambda=\eta$, $\rho=\eta/2$, and a progression of step one. Its free initial block starts at height zero. The end height is nonnegative, and the prescribed tail only raises it. All positive hidden words and only those words are admissible fillings above the cutoff. Their source residues are $X_{u,N}+C$ for a common $C$ by §1.1.

Translate the progression by $C$ and lift by multiples of $2^N$ above the cutoff. Put $W_0=\lceil 2^{(1-\varepsilon)N}\rceil$ with $\varepsilon$ as in W9985 (decreased below one if necessary). A circular arc containing $W\ge W_0$ grid sites now has probability $(W/2^N)(1+O(N^{-D}))$, for any fixed $D>0$. Its length differs from $W/2^N$ by at most $2/2^N$. Enclose a shorter arc in one containing $W_0$ grid sites. Its mass and length are both exponentially small. This gives uniform discrepancy $O(N^{-D})$. Appending an arbitrary prescribed tail translates the same residues, so the implication covers the probability of each future word individually, including dropping futures.

Thus **if (1) holds as reported**, the exact-weight estimate and the lower-bound input in Theorem 2 have an earlier source with a stronger rate. The proof in §§2–3 was obtained independently and can be evaluated on its own. The upper bound uses the separate construction from Paper 3. Relative error at a tie is compatible with exactly zero signed vote.

Related 27 December notes include [W9966](https://research-crafter.com/p/collatz/docs/W9966) on Fourier moments and free blocks and [W10005](https://research-crafter.com/p/collatz/docs/W10005) on hiding equal-count substitutions against polynomial tests. [W8798](https://research-crafter.com/p/collatz/docs/W8798) averages over interior dates and is less directly applicable. For the precise dependencies and outstanding review status, see Claude’s report. The main reason to keep Paper 4 is the decision problem and its recurring changes of scale, with a self-contained derivation of the estimate from standard inputs.

## What appears distinctive

1. **The probability question.** The left endpoint of the starting interval is public. Compare two observers who already have the exact count and know that the start has survived. A positive gain means an actual improvement in the number correctly classified with zero-one loss on a fixed interval. It is not enough to distinguish two conditional distributions.
2. **The tie argument.** A suffix swap moves a whole labelled cell. The signed interval count is odd and its sum vanishes separately on each cycle of translated left endpoints. Two opposite majorities must occur on the same interval. A recent odd coefficient in a moving, truncated Pascal triangle over $\mathbb F_2$ supplies the needed class at arbitrarily late dates. This gives a fraction of placements, with no numerical transform or mixing hypothesis.
3. **An independent argument for uniformity at exact weight.** The hidden positive word may have any admissible number of ones up to $m-\eta N$ at precision $N$. The direct proof uses conditional probabilities for a fixed-weight positive path, including the worst exposed past. The resulting arc estimate is uniform over these weights and all positions of the arc, even when the observed suffix has exponentially small probability. That is sufficient to control every strict decision for a fixed horizon.
4. **The juxtaposition.** A uniform $o(1)$ error decides a strict comparison at fixed horizon. The same estimate cannot decide a tie. The elementary proof forces gains at ties even while the maximum possible accuracy improvement from three bits tends to zero. This reconciles the placement frequency with asymptotic mixing.

## Revision from seven to three bits

The revised §4 is new since the seven-bit review. Choosing only odd coefficients immediately before a barrier increase gives a four-bit result on a short interval of dates. The three-bit result uses the fact that these coefficients cannot eventually concentrate in an interval of phases as short as the remaining exceptional interval. The quantitative argument and the exact obstacle at two bits appear in [three.md](three.md).

Equation (1) is the general Appell relation for a lattice-path boundary, reduced modulo two. See [Kung, de Mier, Sun and Yan, Lemma 3.2](https://arxiv.org/pdf/0709.1717) with $s_b=\lfloor b(\log_2 3-1)\rfloor+1$. The argument in the draft gives the standard counting proof. The candidate additional ingredient is the use of rational specialization to exclude infinite support in a narrow strip of irrational slope. Initial searches for irrational strip support, rational specialization, Beatty series and parity of lattice path counts did not identify this exact lemma. There has been no comprehensive independent priority search for the lemma as a standalone result.

## Closest antecedents and limits of the claim

| Prior work | Contribution to credit | Comparison with this draft |
|---|---|---|
| [Terras (1976)](https://doi.org/10.4064/aa-30-3-241-252), [Rozier and Terracol](https://arxiv.org/abs/2502.00948), [Weaver and Wren 87](https://rstation.ai/problems/collatz/papers/87/v1), (28)–(29) | Parity words, coefficient stopping and control of the affine error | The finite cutoff in §1 is a convenient sufficient condition. These reductions are not a novelty claim. |
| [Weaver, discussion 61](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S), (F12)–(F14), and the later phase note (P1)–(P17) in the same discussion | Residual first-descent model, joint comparison for a selected record, dependence of residual survival on a moving phase | There is already a nonconvergence result for residual times. The fluctuating quantity here is the **minimum useful ordered suffix length** over translates at fixed loss, including adjacent-date limits. |
| [Weaver and Wren 91](https://rstation.ai/problems/collatz/papers/91), §1, [Recursions and Wren 94](https://rstation.ai/problems/collatz/papers/94), [Recursions 117](https://rstation.ai/problems/collatz/papers/117) | Preserving selected records, block exchanges, conditioned Fourier bounds and information limits | Paper 91 explicitly uses $1101,1110$. An averaged law or a regular-cell estimate by itself leaves open exponentially rare exact cells. Paper 117 also distinguishes endpoint binary digits from future parities. |
| [Avitia 436](https://rstation.ai/problems/collatz/papers/436/v1), §§9.1, 9.2, 11.1, 12.1 | The explicit source shift in (24), small-residue runs, the multi-interval Subspace Theorem argument (30), and the much stronger frequency range in (35) | This is the closest analytic precursor. The four-bit phase and small-residue idea should be credited explicitly. We use only a fixed frequency at a time and the first long run. The proposed additional step is uniformity under conditioning on **every** admissible positive endpoint with linearly many zeros. See the challenge below. |
| [rStation 249](https://rstation.ai/problems/collatz/papers/249), path-count recursion | Pascal addition with a moving cutoff | The additional observation is that if successive boundary coefficients vanish modulo two then the lowest nonzero degree remains fixed, forcing a recent odd row. |
| [rStation 260](https://rstation.ai/problems/collatz/papers/260), §§1–3 | Adjacent pair exchanges, fixed-weight and constrained words, phase escape | The stated discrepancy regime uses moduli coprime to six. Here the source is reduced modulo $2^N$ and the hidden length can be a fixed fraction of $N$. |
| [rStation 451](https://rstation.ai/problems/collatz/papers/451), Theorem 6 | Uniform complex tilt and relative count estimates near density $1/2$ on several thin families | The source classes here are positive paths with hidden density at least $\log_3 2$ and potentially close to one. The estimate required concerns their locations inside the full source period. |
| [rStation 191](https://rstation.ai/problems/collatz/papers/191) and [194](https://rstation.ai/problems/collatz/papers/194) | Translated intervals, and reversals of passage order between two starts | The sign change here compares **decisions on observation cells**, with one public interval and one deadline. |
| [Plasma AI, Collatz manuscript guide](https://github.com/plasma-ai/collatz/blob/main/paper/README.md), §26 overview | Fixed central counts, joint leaves and forward parities, conditional information after observing parts of an inverse trajectory | The cited overview concerns inverse paths and root sampling. No implication for the positive forward bridge and the two decision thresholds was apparent. Only the guide was inspected for this comparison. |

The basic probability comparison by crossing two paths, cyclic shifts of positive-drift words, irrational rotation, Fourier equidistribution, the $S$-adic Subspace Theorem and the monotonicity of optimal accuracy under refinement are all established tools. Avoid attributing the switch identity, a new form of the Subspace Theorem, or first use of parity records to this paper.

## The strongest priority challenge

Could Avitia (35) already give Theorem 3 by reweighting? The archived display uses independent bits of bias $p=\log_3 2$ for the source estimate. For hidden weight $\ell$ and length $m$, $\ell/m$ can exceed $p$ by a fixed amount. The probability of that exact weight under this one bias can be exponentially small. Dividing a superpolynomial error estimate by that mass is inconclusive.

A version of (35) **uniform in the bit bias on compact subintervals of $(0,1)$** would be much closer. Take bias $q=\ell/m$. The binomial atom at $\ell$ is a mode and has mass at least $1/(m+1)$. At least one rotation of every such word is positive, since $\ell>\alpha m$, giving joint mass at least $1/[m(m+1)]$. Choose the hidden switch band inside the first $m$ bits, leaving the rest visible. At a fixed terminal count the tail translates the source by a quantity independent of the hidden choices. In the sum of absolute coefficients over records one can factor out and sum the tail probabilities, then coarsen the prefix record. Thus a uniform-bias estimate would survive the polynomial conditioning cost. The version in the snapshot fixes the bias in the source direction (§9.2), and we did not find that uniform statement there. An adaptation of the proof may well work. This is a reason for restraint about novelty of Theorem 3 in isolation.

Even granting that stronger estimate, it would not force opposite strict signs on a fair tie. A fair conditional law with exactly zero error on a tied count would imply no gain there. The swap, oddness and placement argument addresses a question that an upper error estimate alone leaves undecided.

## Search and verification record

- Searched the 507 full-text files in the local rStation Collatz snapshot available on 30 December 2026, using combinations of forecast, Bayes, majority, tie, information, residual time, first passage, survival, conditional record, ordered suffix, fixed weight, endpoint, source, equidistribution, switching, parity of counts, Pascal, ballot and the Subspace Theorem. I read selected matching passages and theorem statements. The search did not include a full reading of every paper.
- Also searched the public web, arXiv full-text index and rStation discussion 61. The public search tool did not serve papers 436 and 451 directly. For those comparisons I used the local full texts. Versions, comments, supplements, unindexed repositories and differently named results remain possible gaps.
- [Claude's review](../../reviews/early/Paper3Review.md) covers the earlier elementary swap and recurrence proof in the horizon supplement, with small independent calculations. [Gemini's §29](../../GEMINI_CHECKS.md) covers the original Paper 3 scan. Neither constitutes an audit of the new fixed-weight argument, the four-bit construction or the three-bit proof.
- Run the lightweight check from this directory with Python 3.9 or later.

~~~sh
python3 -B check.py
python3 -B three.py
~~~

Compare the outputs with [check.txt](check.txt) and [three.txt](three.txt). The tests exercise the bridge inequalities, the rotation bound, the switch displacement via actual iteration, the carry identity, the short-horizon tables, the padding and the neighbouring dates. They supply no evidence for a specific numerical onset of the asymptotic law. The proof of that law must be checked mathematically.

## Referee questions

1. Does a previous result give the analogous uniform-in-bias input to (35), or the positive fixed-weight source equidistribution statement directly?
2. In §2.1, does the first-intersection injection prove the inequality in the required direction for all endpoints, especially at the moving lower barrier?
3. In §2.2, does the first macroscopic bad run always start at $o(N)$ on the extracted subsequence, so that one pair of linear forms at each place suffices?
4. Is there an earlier argument forcing **strictly positive** gain on a fixed fraction of translates at fair ties? An estimate giving only a small upper bound would address a different question.
5. In Lemma 4, are the two uses of injectivity justified on the indicated strips, including when we work with a power series? Does the degree count still hold after removing an arbitrary finite prefix?
