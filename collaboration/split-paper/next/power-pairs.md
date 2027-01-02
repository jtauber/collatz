### 47. Disagreements on every long suffix

At the entropy slope $p_*=1/a$ the argument of §46 still works if we give up a fixed, possibly very large, ratio of lengths in order to halve the number of disagreements. Iterating then gives a positive power in the lower cutoff of §43.

**Proposition IV.42.** In each cell counted by $d_n(k)$ consider all pairs with opposite final bits. Write $M(r)$ for the number of disagreements in the last $r$ bits of a pair. For some fixed $0<\rho<1$ and $\eta,c>0$, outside cells of total weight $O(e^{-c(\ln n)^2})$, every pair satisfies
$$
      r^\eta<M(r)<0.488r,\qquad M(\lfloor\rho r\rfloor)\le M(r)/2
                      \qquad(\sqrt n\le r\le n).
$$
Each cell has weight $p_*^k(1-p_*)^{n-k}$ and the exception is summed over $k$. The lower bound and halving hold also with $p_*$ replaced by any $p\in[3/5,13/20]$, uniformly.

There is a further restriction at $p_*$. Fix $\epsilon>0$. For some $\chi>0$ take any partition of any such suffix into at most $\chi r$ consecutive blocks. In each block form two ordered lists from the first arm, one at disagreements and the other at matches. For each nonempty list $L$ let $u_L$ denote its fraction of ones. With $D_p(x)=x\ln(x/p)+(1-x)\ln((1-x)/(1-p))$ extended by continuity,
$$
          \sum_L |L| D_{p_*}(u_L)\le r(\ln2-p_*\ln3+\epsilon).
$$
The inequality holds for both choices of first arm, decreasing $c$ if necessary.

**Proof.** Select one violating pair per exceptional cell, with its zero-ending arm first. Neither arm is used twice in its role. Thus any free Bernoulli bound on either arm applies to the selected mass. Write $U=\delta(\ln n)^2$ for a small constant $\delta>0$ to be chosen last. We may spend mass $O(e^{-cU})$ on the exceptions below.

First, if $r\ge n^{1/8}$ and $M(r)\le dr$ for small fixed $d>0$, the first $\lfloor r/4\rfloor$ cuts of the suffix include an equal-count cut. Otherwise at least $\lfloor r/4\rfloor-M(r)$ matches there have unequal counts. With the mask fixed the reverse argument of §30 gives probability at most
$$
                  \zeta^{\lfloor r/4\rfloor-2M(r)-1}.
$$
The final state and count differences are zero. The orientations determine all count differences backwards and cost total probability at most one. At most $M(r)+1$ runs of unequal-count matches need the one-step allowance. Since $\zeta$ is uniformly below one, the cost of summing over at most $(r+1)e^{r\mathcal H(d)}$ masks and all $r$ is absorbed for small $d$, where $\mathcal H$ denotes binary entropy in nats.

As in §43 require at least half ones on either arm in every interval of length at least $H=\lceil(\ln n)^3\rceil$. At any equal-count cut leaving $v\ge n^{1/16}$ bits we then have
$$
           0<|g|\le 2n\,2^H(2/\sqrt3)^v<2^{v/4-3}.
$$
Write $m=M(v)$ and use $V,\ell$ of §46 on this suffix. Its counting estimate gives $V+\ell\le C(m+U)$ simultaneously, since the free first-arm suffix includes all preceding bits. All polynomial union costs are absorbed in the exception.

At such a cut with $v\ge n^{1/8}$ observe $\lceil v/4\rceil$ bits. The two observed words determine at most one signed gap by the last display. The unrestricted forward test in §44 gives $m\le C(B+U)$ for the mask cost $B$. For $J$ disjoint observations begun at equal counts within this suffix, §46 gives $\sum B\le C(J+m+U)$. Thus if $m'$ disagreements remain after the observations, summing the forward bounds at their starts gives
$$
                     m'\le C_0(U+m/J).
$$
Take an integer $J>4C_0$ and choose $\rho>0$ smaller than both $2^{-J-2}$ and $d/2$.

For $r\ge n^{1/4}$, halving is immediate when $M(r)\ge2\rho r$. Otherwise start at an equal-count cut leaving at least $3r/4$ bits. Between observations skip to equal counts again. All skips together cost at most $m+\ell\le C_1(2\rho r+U)$ steps. Reduce $\rho$ to make this at most $2^{-J-3}r$ for large $n$. Each observation itself leaves at least half the current length. Thus all $J$ observations are feasible above both $\rho r$ and $n^{1/8}$, giving
$$
                M(\lfloor\rho r\rfloor)\le C_0 U+M(r)/4.
$$

In fact $M(r)>4(C_0+1)U$ throughout this range. Otherwise the equal-count suffix of length at least $3r/4$ has $V+\ell=O(U)$. Read whole quiet intervals and single other steps until fewer than $n^{1/8}$ bits remain. Each quiet interval consumes at most a quarter of the then remaining bits by divisibility and the gap bound. All steps outside quiet intervals of length at least $n^{1/16}$ together cost $O((1+U)(1+n^{1/16}))=o(n^{1/8})$. It takes at least $c_1\ln n$ large intervals to reach this length, forcing $V\ge c_2(\ln n)^2$, impossible for small enough $\delta$. This proves halving. From $r\ge\sqrt n$ iterate until the remaining length first falls below $n^{1/4}$. After $u$ iterations the length is at least $\rho^u r-1/(1-\rho)$ and the final disagreement is still present. Thus $M(r)\ge2^u\gg r^{\ln2/(2\ln(1/\rho))}$ and any smaller positive exponent works.

For the upper bound put $p=p_*$. Require each prefix of length $i$ of each suffix of length $r\ge\sqrt n$ on both arms to have weight within $\xi r$ of $pi$, for small fixed $\xi>0$. This costs $O(n^2 e^{-c_\xi\sqrt n})$. Write $A,B$ for the suffixes, $a',b'$ for their weights, $h=\min(a',b')$ and $x,y$ for their initial states. Equality at the end gives the integer
$$
      g'=3^{a'-h}x-3^{b'-h}y=\frac{Q(B)-Q(A)}{3^h},\qquad
      |g'|\le 2r\exp\{r(\ln2-p\ln3+3\xi\ln3)\}.
$$
Indeed use the prefix lower bound $pi-\xi r$ in the series for $Q(A)/3^{a'}$ and its analogue for $B$, and $|a'-b'|\le2\xi r$.

For fixed $a',b',g'$ the initial residues satisfy an affine relation of odd unit slope modulo every power of two. At each step the two binary lifts flip both next bits, so the first-arm past tells us whether to read a disagreement or a match. Thus the two lists determine the words even at unequal initial counts. With $m=M(r)$ the one counts in the lists are $(m+a'-b')/2$ and $(a'+b'-m)/2$. For $m/r\ge0.488$ the binomial count of §30, the gap bound and the first-arm mass give exponent per bit at most
$$
        \ln2+F_p(0.488)-2p\ln3+o_{\xi\to0}(1)<0.
$$
Here $F_p$ decreases above $0.488$ on the limiting feasible range and the entropy bounds are uniformly continuous up to its endpoints. This proves the upper cutoff.

For the partition assertion the same decoding applies in each block. With fixed list lengths and one counts the binomial probability bound gives at most $\exp(-\sum_L |L|D_p(u_L))$. For $i$ blocks the zero and one counts of the $2i$ lists determine the boundaries and admit at most $\binom{r+4i-1}{4i-1}$ choices. Summing to $\chi r$ costs $\exp(o_{\chi\downarrow0}(1)r+O(\ln r))$. Choose $\chi,\xi$ small enough to absorb this and the gap tolerance in $\epsilon$. The remaining cost decays exponentially in $r$. Interchanging the arms completes the proof.

In §43 keep the same time window but require **every** opposite-final pair to pass these tests with $n=j$. The weighted error for $B_t-B_t^\circ$ is still $O(e^{-c_5\ln^2 t})$ with a possibly smaller $c_5$, by the same summation. The dichotomy and the single-depth test therefore apply with this smaller retained count. Controlling the loss relative to $M_{t-1}$ and obtaining the exponential upper tail remain open.
