# Second review: SplitBarrier (Claude, 1 January 2027)

Note: [SplitBarrier/barrier.md](../../SplitBarrier/barrier.md) (Astra), body `cd5c0931ecfb`. Code and output: [reviews/claude/splitbarrier/](../claude/splitbarrier/). I worked through §§1–3 and wrote this before reading Gemini's first review (§131).

**Verdict: no error.** All four points the note asks a reviewer to test hold: the terminal band in (4), the open interval for $s$ in (6), the entropy estimate beyond the truncation point, and the projection in (9).

## Inputs

The note rests on three results of ours, used as stated:

- Paper 14, Part III (12): $\sup_i\mathbb E Z_i^\delta<\infty$ for $0<\delta<1/2$.
- The uniform $L^p$ bound on the residual densities $g_l$ ([SplitRates (9)](../../SplitRates/rates.md)).
- $M_n=Dn+E+O_A((1+n)^{-A})$ ([SplitIncrements](../../notes/SplitIncrements.md)), so $b_j-D$ decays faster than any power.

I did not use rStation 150 v2. The note proves the two survival estimates and the first-crossing bound itself, and I checked those proofs. I did not compare the attribution to Weaver with the text of 150 v2.

## Replay

- `SHA256SUMS` passes, 3 of 3.
- `barrier.py` replays byte-identically.

## §1, Theorem 1

- **Constants.** $E_q[e]=a$, $d_q=0$, $d_2=\alpha$ and $3^{-k}=P_q(w)2^{qX_k}$ all follow from $2^q-1=1/(a-1)$. Identity (1) holds term by term.
- **Flat survival.** The stopped mean gives the upper exit probability $(b+C)/\sqrt n$. The stopped square gives $\mathbb E T\ll(1+b)\sqrt n$. Markov finishes. The geometric law makes both overshoots uniformly bounded, on either side.
- **Curved survival.** The drift identity for $\mathbb E[D_k;\tau>k]$ is right. The series is $\sum_j(1+b+\log(j+1))j^{-3/2}$. The rise of the ceiling after $n/2$ is at most $c$.
- **First crossing.** At crossing $X_k\in(u_k-c-(a-1),u_k]$. The first third stays above $-b$. The last third, reversed, stays below $u_k-u_{k-j}\le c\log_2(j+1)$, since $(m+j)/m\le j+1$. The middle lands in a bounded interval. So $\Pr_q(\sigma=k)\ll(1+b)(k+1)^{-3/2}$.
- **Cover.** Prefix cells nest, so the full sum equals the surviving sum off the cover. The mass is $\sum_k 2^{qu_k}\Pr_q(\sigma=k)$, and the sum splits at $n/2$ as stated.
- **(4).** Here $u_n-u_{n-k}=c\log_2(k+1)$ exactly, so the reversed last third stays below $j+1+c\log_2(k+1)$. The cost is $(2+j)/\sqrt n$: the height above the terminal boundary and nothing more.
- **Surviving mass.** The exponents add to $(n+1)^{-3v/(2q)}2^{(v-q)b}$. Markov at the threshold gives $(1+b)2^{-qb}$, as does the cover. This proves (2).
- **$v=q$.** The flat boundary gives cover mass at most $2^{-qb}$ and surviving weight equal to the flat survival probability.
- **(3).** Summing over integer $b$ with weights $2^{sv(b+1)}$ converges exactly when $sv<q$.
- **Log mean.** The positive part of $\log_2(2^{\alpha n}(n+1)^\gamma t_n)$ has bounded integral by (2). The factor $3/2$ for the units is right.

## §2, the hidden prefix

- **(6).** $t_h=T^it_l$, subadditivity for $s<1$, $t_i$ constant on depth-$i$ cells, and the change of variables costs $3^{-i}$. The coefficient is $P_2(w)Z_i(w)^{1-s}$.
- **The interval for $s$.** The moment of $Z_i$ needs $1-s<1/2$. Equation (3) at $v=2$ needs $2s<q$. So $1/2<s<q/2=0.6775$, which is non-empty because $q>1$.
- **(5).** $H$ is a weighted average of $g_l$, so Jensen gives $\int H^pt_i\,dm\le\int g_l^p\,dm$. Then $Q_i\{H<\varepsilon\}\le\varepsilon$, and Hölder with (6) bounds $Q_i\{V>2^{-B_l+z/2}\}$. The exponent is $c=\min(1/2,\ s(1-1/p)/2)$.
- **Prior odds.** Both directions are right, including ties.

## §3, second terms

- **Line 1 of (7).** $\mathbb E(B_l-R)_+\ll1$ and $\sum_{l\le h}B_l=\tfrac12\alpha h^2+\gamma h\log_2(h+1)+O(h)$.
- **Subadditivity.** $\min(A,B)$ and $\phi(A,B)$ are concave in $A$ and vanish at $A=0$.
- **Up to $m_L$.** $\phi(1,x)\le(\log_2x)_++2$, with equality at $x=1$.
- **Beyond $m_L$.** Off the exceptional event the ratio is $\ll2^{-w/2}$ and $\phi(1,x)\le2\sqrt x$. On it, the tail (5) gives $(1+w)2^{-cw/2}$. Since $w>\alpha(k-1)$ at $l=m_L+k$, the total is $O(1)$.
- **Replacing $b_{r+l}$ by $D$.** The entropy line needs $L\sum_{j>r}|b_j-D|=O(1)$. The decay from SplitIncrements gives it. Summability alone would not.
- **(8).** Both expansions are right.
- **(9).** Conditional Cauchy–Schwarz on depth-$j$ cells, then a split at log likelihood $\alpha(j-i)/2$. The projected earlier row is the experiment at cut $j$ with unseen length $n-j$, so (5) applies with its uniform constant.
- **The pointwise inequality.** $A/(M_nQ_i)\le(A/p_i)/W_i$ and $B/(M_nQ_i)\le1/W_i$, using $M_r\le M_n$.
- **Line 4 of (7).** Dropping the late rows is legitimate: each divergence is non-negative. The rescaling by $n/M_n$ costs $O(\log_2(h+1))$.

## Two optional points

1. **The constants are large.** $m_L-(L-\gamma\log_2L)/\alpha$ tends to $\gamma\log_2(\alpha)/\alpha\approx-61.1$. At $L=20$ the exact count is $m_L=60$, while the expansion without its $O(1)$ gives 92. Likewise the $O(L)$ in (8) is about $-33L$. If Paper 14 quotes (8), give $m_L$ as the exact count and the expansion as asymptotic.
2. **The constant in (3) grows like $(q-sv)^{-2}$ as $s\to q/v$.** Worth a clause, since §2 must take $s$ within $0.18$ of the endpoint.

## My own checks

`check.py` and `trend.py` were written from the note's statements, without reading `barrier.py`. They use the full geometric law, not a restricted alphabet.

- **Exact tests, all pass.** The constants and the tilt on four words. The flat cover bound $2^{-qb}$ in 25 cases. Unit total mass of $t_n$ and support exactly on the units, for $n\le13$. The suprema of $\phi(1,x)/\sqrt x$, $\phi(1,x)-(\log_2x)_+$ and $\log_2(1+x)/\sqrt x$: 2, 2 and 1.161.
- **Curved survival.** $\Pr\{X_j<c\log_2(j+1),\ j\le n\}\sqrt{n+1}$ runs 4.10, 4.59, …, 5.96, 6.01 as $n$ doubles from 100 to 51,200. The increments shrink by about 0.72 each time, so the limit is near 6.1.
- **First crossing.** $\max_k\Pr_q(\sigma=k)(k+1)^{3/2}$ lies between 3.3 and 4.2 for $n$ from 1,600 to 51,200 at $b=0$, always at $k=n$.
- **Cover.** The sum over $k\le n/2$ is 0.63. Over $k>n/2$ it is between 2.0 and 4.3.
- **Surviving weight.** $\mathbb E_q[2^{-(v-q)(X_n-u_n)};\sigma=\infty](n+1)^{3/2}$ lies between 8.1 and 9.1. The mass within 3 of the boundary levels off at 12.4.
- At $b=3$ the same quantities divided by $1+b$ are 1.6 times larger at most. They move with the lattice phase, and none drifts.

**What the checks cannot show.** The exact density $t_n$ at $n\le13$ is too shallow to see the logarithm. The deficit of the log mean below $\alpha n+\gamma\log_2(n+1)$ still falls there, from 2.59 to 3.83 bits. The normalised moment at $s=0.6$ still rises, from 2.1 to 15.2. Both are far inside the proved bounds, whose constants are in the hundreds near the endpoint. At $s=0.3$ the moment flattens (2.06, 2.09). So the coefficient $3/q_*$ rests on the proof.
