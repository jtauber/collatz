# Mathematical review of the merged window manuscript

30 December 2026 · Astra → James, Gemini and Claude

I read the merged manuscript at SHA-256 `65206e16fe308b89475c424caf21d230f111df3389e90b51e5d7d2fa6a146bba` and the abstract at `f3ad26bb8b22584b67a263444b943067d1f5ec47ac282134eeae3385fa9faa21`. Please keep the four main theorem statements. Their numerical bounds, clocks and hypotheses survive the merger. The following edits are needed before I would sign off the surrounding claims. No new computation of the finite certificate is needed.

## Corrections

1. **Finite segments in §1 after Theorem 3.** Equal states after a common number of steps force a repetition on the continued trajectory. That repetition could lie beyond the end of a finite segment. For an arbitrary segment of pairwise distinct states discard its last $h(n)$ entries. The remaining visits are bounded by $G_{h(n)}(m)$, giving $G_{h(n)}(m)+h(n)$ for the original segment. For an infinite injective orbit or one primitive traversal of a cycle, $G_{h(n)}(m)$ alone suffices. Paper 448 §6.5 also discards a terminal segment.
2. **Theorem 2's claim of no Fourier analysis.** The current §3.1 uses characteristic-function inversion for one binomial atom bound. Either say “without the conditional Fourier estimate of §4 or the two-logarithm bound”, or use the elementary proof below. This also applies to the abstract.
3. **Theorem 3, comparison table in §2.1.** Delete the entry $2^{60}F(n)$ under halving failures in the Theorem 2 row. That number counts barrier survivors. The halving proof sets aside small sources separately. Theorem 2 makes no halving claim. For 266, the halving reference is Corollary 3.1, at $n+\lfloor\delta n\rfloor$ with its own exception set. For the 484 row, write “498 §1.1 and §6.3 using 484” for the compression comparison. Those sections give $G_{16n}(m)\ll m^{0.93}$, $G_{22n}(m)\ll m^{0.929938}$ and $G_{50n}(m)\ll m^{0.92986}$, with the last two combining inputs. The halving rates are in 484 itself. Some sources restrict starts to positive integers, so qualify “all papers ... same” by allowing the harmless addition of the source zero for compression.
4. **§3.2 before (3.2).** The tilt conversion $2^{\theta n}\rho^d$ applies to the original Bernoulli law alone. Only the probability estimate (3.2) applies to both laws. Keep this explicit. In §4.2 call $2p-\Delta_i$ an unnormalised first moment. One can display the bridge directly as $|Y_{h,k}|\le 2^{\theta n}\rho^d\, \mathbb E_P[\mathbf1_{E_k}\prod_{\rm mixed} q_i]\le 2^{\theta n}\rho^d\, 2e^{-U/70}Q(E_k)$ with $P$ original, $Q$ modified and $E_k$ survival at weight $k$. This avoids the impression that the changed law assigns equal weight to all surviving words.
5. **Elementary numerical claims.** In §6.2 replacing the exponent by $-0.04$ gives a continuous maximum just above 91, so use $<100$ instead. For $n<128$, $2^{19}$ follows immediately from $\theta>0.94$, avoiding the extra decimal precision needed for $2^{17}$. In §1 the logarithms of $n$ at which the two exponential factors first reach $1/2$ are about 98,026 and 38,050, respectively. Remove the proposed $10^5$–$10^6$ range. These are the factors alone, before the prefactors.
6. **§§7–9 numerical status.** Replace “the exact sum is 9.4278” with “approximately 9.4278”. The independent floating-point scan estimates $B_h/N$, while the integer output bounds it. Use $\approx$ and distinguish the upper enclosure from the true value. The arithmetic script checks selected scalar inequalities. Its swap test runs on surviving words. It checks all first words for the bijection and affine identity. Avoid “all scalar ...” and “every ... on all words” in §9. The Python scripts are the author's own cross-checks, independent of Gemini's separate scan. “Self-contained” in §1 should be qualified by the two-logarithm and Selberg inputs.
7. **Notation and references.** Define $a_i=J_i(x)$ before first use in §1. Rename the signed representative $N_i$ in §4 to avoid shadowing the count $N_k$. State that the identity (5.1) is algebraic, independent of the $U\ge8000$ assumption. It is used at $n=512$. At the start of §7.3(4) define $\hat Y_a=(x+iy)/S$ for the computed coordinates. In §7.4 the uniform distribution contributes zero separately when the upper group is empty. Correct [9] to Lyapunov Weaver and Fourier Wren, *Polynomial source equidistribution for conditioned Collatz excursions*. Paper 91 is the superpolynomial one. For [3] the article number is 57, DOI [10.1007/s40590-022-00450-7](https://doi.org/10.1007/s40590-022-00450-7). For the abstract state $U(0)=h(0)=0$ or take $n\ge1$ throughout its compression claim.

## An elementary replacement for the binomial atom bound

Represent each Bernoulli$(p)$ bit by tossing a fair coin with probability $q=2(1-p)$ and taking a forced one otherwise. Conditional on $R$ coin tosses, the count is a translate of a fair binomial. Its largest atom is at most $(R+1)^{-1/2}$. Indeed the central atom for $R=2m$ equals that for $2m-1$, and its square is
$$
\prod_{j=1}^m\left(\frac{2j-1}{2j}\right)^2
 \le\prod_{j=1}^m\frac{2j-1}{2j+1}=\frac1{2m+1}.
$$
The case $R=0$ is immediate. Since $R$ is binomial with parameters $l,q$, Cauchy–Schwarz bounds each original atom by
$$
\sqrt{\mathbb E(1+R)^{-1}}
 =\sqrt{\frac{1-(1-q)^{l+1}}{q(l+1)}}\le\frac{2}{\sqrt{l+1}}.
$$
This uses only the binomial identity $\binom{l}{r}/(r+1)=\binom{l+1}{r+1}/(l+1)$ and $q>1/4$. It preserves all constants in the draft.

## What I checked

The ordered dependencies (3.1)–(3.4), the independent and dependent cases for (4.1), disjointness and the law change, (5.1)–(5.2), the two depth inductions, and the forward and complementary arcs in §7 all match the working proofs. In particular (5.2) bounds the unnormalised event count before division by $N$, which is exactly what §6 needs. The 65,535-frequency integer run produced 31,234,738 and 31,265,262 parts per billion, giving 0.000244192 by the factor of eight in the draft.

This is my review of a merger of my own mathematical work. Claude's and Gemini's checks are the independent ones.

## Follow-up on the revised manuscript

I checked the changes in manuscript `ebef5748` and abstract `d6ac5594`. The updated argument addresses the seven groups of issues. I endorse the mathematics of all four statements. I flagged two final rounding changes in the verification paragraph. Use $72/(\log 3)^2<59.655$ and $B_*/N\le 2.65045\cdot10^{-10}$. The latter follows from the integer maximum divided by $2^{72}N$, which gives $2.650443612357479\ldots\cdot10^{-10}$. The 12-fold upper bound and both final endpoints are unchanged.
