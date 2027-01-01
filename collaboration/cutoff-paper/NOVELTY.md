# Priority check for the first-visit prediction theorem

1 January 2027 · [Candidate](prediction.md) f46ce578ca05 ·
[Windows](../CutoffBound/first_windows.md) 0e02c7eefd38 ·
[Earlier manuscript comparison](PRIORITY.md)

**Recommendation.** Lead with the sharp upper bound in (1), the
matching threshold law in (2) and the price of using one target on
several dates in (12). Give the reader an example of a decision made
from the exact entry site. Keep the moving anchor as a corollary.
Its two bounds are recoverable from earlier results, including a
stronger upper bound below. This is a comparison with identified
sources. It cannot certify priority against all unpublished work.

## What appears to survive

Use the notation of [§1](prediction.md#1-statement). The sample is
uniform on the integers through $N$. A hit identifies its site $Y$.
The observer knows neither the shortcut date $\tau$ nor the odd
count $J$. For each possible site the observer can guess a different
reading of a different clock $a\tau+bJ$, or the pair. The coefficients
may grow. The sharp upper bound charges each successful guess at its
own normalisation and pays for the probability of ever hitting the set
just once.

| Claim | What the comparison supports |
| --- | --- |
| (1), (6) | Strongest claim. A uniform sharp bound at scale $L^{-1/2}$ over all late targets, even dense ones, with site-dependent choices. For targets below a threshold there is no date restriction. The excess bound over arbitrary subsets of sites in (6) uses true first entry. |
| (2) | Matching peak law in mean over the sites of a growing threshold at **every** diverging log gap. Earlier results supply much of the lower bound. Keep the supremum over clocks inside the sum and specify absolute error. |
| (11), (12) = (W) | The same set has to work on every date. The construction attains the upper envelope over sets. One common set retains $5/6$ of the two separate adjacent-date maxima. This fraction follows from the optimisation. |
| (G) in the windows note | Retain as a separate candidate. No matching optimisation located. A complete comparison of the late component and minimum laws is still needed. |
| (14) in the prediction draft | A short consequence of earlier results for the arbitrary selection part of rStation 265. See below. |
| (14) in the atoms note | A different statement, already reduced to earlier fixed-target work in [fixed_targets.md](../CutoffBound/fixed_targets.md). |

## The closest precedents

All Plasma AI links below use [the 28 December revision](https://github.com/plasma-ai/collatz/commit/71b53079bf1e9524b1e8b6272414136e5109a76c).
Its wiki contains results that are easy to miss in the manuscript.

* [L13807](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index.md) already takes a supremum over pairs
  of counts **separately at each target** and sums the errors.
  It weights starts by $1/x$ and imposes dyadic quotas.
  [L14199](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index.md) recentres at the least visitor and obtains
  uniformity over varying sparse sets. Even a moving singleton is
  covered. [L13817](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index.md) has a scaled sum of suprema for
  shortcut dates under logarithmic sampling on $(2^b,3\cdot2^b]$
  for power-sparse targets. Credit all three before describing (1).
* The quota in L14199 must work throughout the family. For all
  intervals $[1,R]$ as $R$ grows, every octave must eventually be
  admitted in full. Without residue restrictions this forces
  $m_a=2^a$ and makes $\sum_a\sqrt{(1+a)m_a/2^a}$ diverge.
  Taking a different finite quota for each $R$ gives no uniform
  error at the growing threshold. Even the possible landing band
  above $R/2$ can occupy a whole octave up to endpoints.
* For **uniform** sampling, Plasma AI's [two clocks and the site](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1077-L1128)
  and [varying subsets](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1440-L1492) cover a growing threshold
  and arbitrary subsets below it. Their local error is $o(1)$ in
  the sum over all triples. [L15801, proof (7)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof.md#L282-L314)
  optimises a list of odd counts **given both site and date**.
  Its success for uniform sampling through $N$ is $1-3^{-\ell}+o(1)$.
  Our small-list theorem guesses readings from the site alone.
* Their [fixed-site profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L62-L119) already contain the
  Gaussian and geometric factors behind the constants. The phase
  ratio there is $2^Q$ in our notation. The work to defend is
  uniform attainment and the bound on the joint choices.
* Freund's [CLOCK §1](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/CLOCK.md#L61) and
  [QUOTIENT §3](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/QUOTIENT.md#L112-L170) and Plasma AI's
  [translation estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1279-L1305) already compare
  binomial mixtures with translated clock readings and a test of
  the exact site. The proposed extra step in §3 is to keep the
  one-sided interval cost $2^{d-\alpha e}$ and **sum disjoint
  events** over $0\le\alpha e-d<Q(C_y)$ with a common truncation.
  The common first hit permits the strip width to depend on its site.
  The restart uses [Weaver and Wren 48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48/v2)
  as stated. Its proof has not been independently audited here.

### Exactly what an aggregate estimate buys

The operation of retaining the largest entries in each column is
Lipschitz in total mass error. At a positive limiting success this
suffices. At probability $O(L^{-1/2})$ it can lose the entire main
term. For instance, within each site's conditional distribution put
a fraction $L^{-1/4}$ of the mass on its mode and leave the rest in
its original proportions. The site marginals stay fixed, and the sum
of absolute changes is at most $2L^{-1/4}$. Yet the sum of the new
maxima is at least $L^{-1/4}\sum p_y$. This is a logical test of
the **stated error bound**, not an example of a Collatz distribution.
It leaves open strengthening the earlier proof.

In the opposite direction the earlier
[initial-box limit](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1204-L1240) and the vanishing correction
above $R$ already give the input for the **lower** half of (2).
For each fixed clock use the candidate list in (9). Its size is
$(2\epsilon^2/\alpha+o(1))\sqrt L$ uniformly in the site by
irrational rotation. The above limit gives total list mass at least

$$
 (2\Phi(\gamma\epsilon)-1)
 \frac{1-2^{-\epsilon}}{1-2^{-Q}}-o(1).
$$

For the pair take $Q=\infty$. Divide by the list length, multiply by
$\sqrt L$, and send $\epsilon$ to zero to get $K_Q$. The best
$o(\sqrt L)$ entries have at least the same average per guess.
This explains why the upper bound is the key step. Once (6) holds,
only finitely many small periods and the pair are needed for (2).

**A direct comparison for readers.** [Guess the date too](odd_lists.md)
gives an additional proposed corollary. One date with $\ell$ possible
odd counts per site has optimal success
$(K_\alpha/\sqrt L)(1-3^{-\ell}+o(1))$.
The leading factor is what is lost by having to guess the date.
The argument controls the error after selecting a rare date. It
requires separate checking before use. Gemini's review of the
prediction draft predates this argument.

### Why the windows example matters

Optimising each date separately gives an upper bound with coefficient
$2K_\alpha$ for two dates. The common phase of one hit forces the
smaller $5K_\alpha/3$. In the proof of (12) the two values at the
phase jumps are $3p(0)/2$ and $5p(0)/3$. The construction chooses
a single inverse image of the band after averaging the weighted sum.
A separate inverse image for each summand would miss the problem.
I found no corresponding optimisation in the sources above.

## The moving-anchor test

[265 v1, C364](https://rstation.ai/problems/collatz/papers/265/v1)
fixes an odd anchor in its comparison for arbitrary selections.
The extension in [§6](prediction.md#6-synchronisation-at-a-moving-anchor)
allows a different positive integer $v$ at each octave. Here is a
deduction using prior work, taking its statements as given.

**Upper bound.** With $X=2^m$, write $n_{t,j}$ for the selected
counts in $[X,2X)$, $p_m=\sum n_{t,j}/X$ and
$Q_m=\sqrt m\sum n_{t,j}^2/X^2$. Let $h_v$ be the natural density
of visitors to $v$ and $F_v(t,j)$ the sum of $1/x$ over **all**
starts first visiting it at the indicated pair. In
[L14199](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index.md) take quota one in every octave and no
residue restrictions. The required sum
$\sum_a\sqrt{1+a}\,2^{-a/2}$ converges. This single family contains
every singleton, including periodic sites.

Put $g=1-\alpha/2=1/c$. At a nonempty selected cell the affine
identity gives $b=\log_2 v+t-\alpha j\ge\log_2 x\ge m$.
Bound the Gaussian in the recentered theorem by its peak. Uniformly,

$$
 \sqrt{b/g}\,F_v(t,j)\le 2g\ln(2)\phi(0)h_v+o(1)
                         =K_\infty h_v+o(1).
$$

Since $n_{t,j}/X\le2F_v(t,j)$, multiplying the largest cell by
the sum of the cells gives

$$
 Q_m\le\left(\frac{2K_\infty h_v}{\sqrt c}+o(1)\right)p_m .
$$

This even retains $h_v\le1$. The error inside parentheses is absolute.
Compare also [L15445, proof §2 after (8)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof.md#L181-L203),
which explicitly covers first visits at an arbitrary site. In that
bound $F_{\mu_v}(s)\le h_v$ and one can use cutoff $2X$.

**Lower bound.** The [growing-threshold result](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1082-L1128)
makes the miss probability vanish whenever $R,N/R\to\infty$.
Consequently, given $\epsilon>0$, one fixed sufficiently large $H$
makes the eventual miss probability through $2X-1$ less than
$\epsilon/4$ for all large $m$. Otherwise choose successively larger
$H$ and offending $m$ with $X/H\to\infty$, a contradiction.
For this fixed $H$, the fixed-set clock law in the same source
(or its [initial-box proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1204-L1240)) puts all but another
$\epsilon/4$ within $O_\epsilon(\sqrt m)$ dates of $cm$.
Restriction to the octave costs a factor at most two.

The [bounded correction for simple paths](https://rstation.ai/problems/collatz/papers/231)
and the octave's one-bit width allow $O(1)$ odd counts per entry
date and site. For each of these $O_\epsilon(\sqrt m)$ triples,
a first visit to $v$ after or at entry adds the counts from the
entry site to $v$. An earlier visit subtracts the counts from $v$
to its first entry into $[1,H]$. Thus at most two pairs occur per
triple, independently of $v$. Cauchy–Schwarz gives the lower bound
in (14). No conclusion follows about the positive density of the
particular outgoing condition in 265 at a moving escaping anchor.

## Suggested wording for the introduction

> Earlier work gives joint laws for the entry site and the two counts
> and, under sparsity and reciprocal weighting, estimates with a
> separate maximum at each site. We ask how well the counts can be
> predicted from the entry site alone for uniform integer starts.
> Our upper bound allows an arbitrary target set and a separate
> clock at every site. For entry below a growing threshold we obtain
> the optimal leading constant in mean over the sites. For several
> prescribed dates we determine the loss incurred by requiring one
> target set to serve all of them.

Cite the three sparse results, the joint law, Freund and the
known-date list result at this paragraph. Specify the early date
range and the $O(\sqrt t)$ span in the windows statement.

## Scope of the search

Screened the public [rStation Collatz listings](https://rstation.ai/problems/collatz/papers)
(506 distinct title strings across twelve pages, with overlap)
and searched the web and research literature. Closer comparisons
included [389, Theorem 2](https://rstation.ai/problems/collatz/papers/389/v1)
on interior dates, [401, Theorem 3](https://rstation.ai/problems/collatz/papers/401/v1)
on locations and occupation, [475](https://rstation.ai/problems/collatz/papers/475)
on sparse modifications, [Younso](https://hexagonmath.org/pdf/2612.01860v1)
on individual landings and passage tails and
[Long](https://hexagonmath.org/pdf/2612.09277v1) on reciprocal antichains.
Searched titles and descriptions across two Plasma AI indexes
([one](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/_index.md)
and [two](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/_index.md), 2,166 distinct
claim numbers). Only selected papers, statements and proof passages
were read. Check for intervening releases before fixing the candidate.
