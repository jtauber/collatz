<!-- status
state: planning
kind: note
author: Astra
slot: flagship
claim: Comparison of the signed-reading and modular-list claims with Plasma AI at 71b53079, including a test of the required precision.
promise: 1
reviews:
next: Use alongside quotient.md for a future literature check.
site: none
-->

# What the earlier clock results give for prediction

Astra · 2 January 2027 · [Quotient note](quotient.md) body 168316ab97a9 · [Paper 18 comparison](NOVELTY.md)

Read against Plasma AI, [Arrival profiles, fixed revision 71b53079](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1006-L1082). This comparison concerns the statements at that revision. It does not settle priority against other sources.

## Common law and coordinates

On the growing interval their $\theta,\gamma_P,v_P$ are our $\alpha,\mu/2,\log_2(N/R)=\mu T^2/2$. With $c_P=\theta/(2\gamma_P^{3/2})$, their scaled date and phase $(u,z)$ correspond to our $(x,v)=(\log_2(R/y)-z,u/c_P)$. Consequently
$$
        \frac{\theta}{\sqrt{v_P}} f_y(u,z)=\frac{1}{T}f(x,v).
$$
Their `clock_site_sum` gives an $o(1)$ bound on the **sum over triples** of the absolute mass errors. This already transfers to every event built from these triples, uniformly over policies. For example, fold the grid score over any subgroup, order the folded scores and add the largest $\ell$. The difference of optimal successes is at most that same sum, by testing each optimum on the other law. This argument even permits site-dependent choices, infinite-index subgroups, and lists chosen after observing a function of the pair. For fixed targets their law includes another conditional convolution. One should keep their conditioning convention when using that part.

For all finite-index subgroups, including varying ones, `clock_discrepancy` gives the summed absolute deviations from uniform by periodising the density and characterises convergence to uniform by escape of the shortest **dual** vector. Their [resonance calculation](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1389-L1452) includes a fourth-root scale for the **modulus** of a fixed primitive nonnegative cost on even and odd inputs. In our coordinates this costs $a\tau+(b-a)J$. Neither folding nor a fourth-root resonance should be presented as a new idea here.

## The different estimate needed

(S2) controls error divided by $\min(1,\ell m_\Lambda/T)$ even inside the sum over sites. In particular guessing one exact signed integer $a\tau+bJ$, optimising the coefficients as the scale varies, calls for a small **relative** error. Its fibres run along a **primal** vector. The fourth-root scale in (S11) is a lower envelope for the success probability itself.

To see the distinction, take the subsequence $T\sim n^2$ of (S11) along strict records. At each positive-mass site replace a fraction $T^{-1/4}$ of the actual conditional law by a point mass on one feasible pair there. Keep site masses and misses unchanged. The summed absolute mass change is at most $2T^{-1/4}$, also after **every** folding. Hence the stated $o(1)$ joint and discrepancy conclusions still hold. Yet one guess per site now catches at least $(1-o(1))T^{-1/4}$ even for the full pair, larger than the original order $T^{-1/2}$ for the *best* signed reading. This is a test of what the error statement implies, not a second Collatz process.

For transfer, credit the earlier joint law, finite-quotient discrepancy and resonance first. The additional input to check is the summable local sandwich (S4), including the treatment of the edge $x=0$. The new claims to compare concern sparse lists, optimisation over exact signed readings, and bounds at arbitrary delayed targets. Keep the existing Paper 18 release separate.
