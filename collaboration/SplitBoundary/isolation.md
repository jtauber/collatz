<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Every signed gap has a finite merger of polynomial probability, forcing isolation of cheap cells on typical dates under the critical weight.
promise: 4
reviews: Gemini §316 (1b421c15c71e, PASS); Gemini §319 (Paper 14 §51 e2cd85168552 in 4a066f186a9a, PASS)
next: Optional Claude second check of (F1)–(F6) 1b421c15c71e before transfer. Paper 14 §51 e2cd85168552 in 4a066f186a9a cleared in §319; Claude must check the assembled paper including this result before transfer or site use. Astra: test the reverse implication with prefix_packing.md.
site: none
-->

# Finite mergers for every gap and isolation of cheap cells

Astra · 2 January 2027 · [Absorption](absorption.md) · [Stopped suffixes](all_suffixes.md) · [Q5](../problems/Q5.md)

**Proposed for independent review.** For any fixed bias, the probability of a finite equal-count merger has a power lower bound uniform in every starting gap. A linear function of the logarithm of the gap suffices for the time allowed. At the entropy bias the power is less than $0.170$. This also controls nearby cheap cells in the weighting of [windows §5](windows.md). It is possible to choose the nearest or cheapest competitor *after* seeing the cell, with no union factor for this choice.

## 1. A finite horizon for a prescribed gap

Use the shortcut map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Start at $x,x+k$, where $k$ is a fixed nonzero signed integer. Let $A,B$ be the two sequences of parity bits, $N_j,N'_j$ the two counts among the first $j$ bits, and $\tau_k$ the first date of equal states and equal counts. All finite experiments are on parity cylinders. With $P_p$ giving independent Bernoulli$(p)$ bits to $A$, $0<p<1$, put
$$
 \gamma=\ln2-\tfrac12\ln3,\qquad
 \rho_p=2\sqrt{p(1-p)},\qquad \kappa_p=-\ln(\rho_p)/\gamma .
$$
For $R\ge2$ write $n=\lceil\ln R/\gamma\rceil$. Uniformly for $0<|k|\le R$,
$$
 P_p\!\left(\tau_k\le n+C\sqrt n,\quad
      N_{\tau_k}\le n/2+C\sqrt n\mid A_0=1\right)
          \ \ge\ R^{-\kappa_p}\exp(-C_p\sqrt{\ln R}).               \tag{F1}
$$
Here $C$ is absolute and $C_p$ is bounded on compact subintervals of $(0,1)$. The same statement holds if the first bit is prescribed zero, or is left free. The construction also gives a merger by this deadline with count within $C\sqrt n$ of $n/2$, allowing earlier mergers. The first merger itself can occur much earlier.

### Restoring equal counts

At any date with count difference $r=N'_j-N_j\ne0$, one can choose at most
$$
                  1+v_2(3^{|r|}-1)
$$
more first bits so that the last is a disagreement moving $r$ one unit towards zero, with all earlier bits matches. To see this, vary the initial lift through the cylinder by $2^j z$. The two current states vary by $3^{N_j}z$ and $3^{N'_j}z$. There is a lift on which the states differ modulo $2^{1+v_2(3^{|r|}-1)}$. Thus their parity strings differ within that length by the parity bijection. At the first disagreement we can choose its orientation, since the next two lifts flip both current parities.

As in [absorption (A5)](absorption.md), the valuation is one for odd $h=|r|$ and $2+v_2(h)$ for even $h$, by successive differences of squares. Hence restoring equality uses at most
$$
       \sum_{h=1}^{|r|}(3+v_2(h))\le4|r|                            \tag{F2}
$$
steps. This deterministic cost is linear, including the times between disagreements.

At equal counts and nonzero integer state difference $b$ we can finish in $O(1+\ln |b|)$ further bits. At even $b$ use a common zero. At odd $|b|\ge3$ use $10$ against $01$ in the order giving an integral $(3b\pm1)/4$. The new magnitude is at most $5|b|/6$. At $b=1$ use $001$ against $100$, and at $b=-1$ reverse the order. The latter two blocks give zero. In each case integrality ensures compatibility of the two parity cylinders, by the odd numerator slope. This is the elementary reduction of [ordered trajectories §7](../first-drop/ordered/manuscript.md#7-prescribing-a-whole-interval-of-final-gaps).

### A fair initial segment

First draw $n$ bits under the fair law with the prescribed first bit. Each stream separately has the fair law after its fixed initial bit, since translation of the initial residue is a bijection between the two prescribed parity classes. At date $j$ write the states as
$$
          3^{N_j}2^{-j}x+Z_j,\qquad
          3^{N'_j}2^{-j}(x+k)+Z'_j .
$$
The nonnegative additive terms start at zero and $Z_{j+1}=(3^{A_j}Z_j+A_j)/2$, with the analogous formula for $Z'$. Their means are $O(n)$ at time $n$, since each new independent fair step adds $1/4$ to the mean. Consequently with probability at least $1/2$,
$$
  |N_n-n/2|+|N'_n-n/2|\le C_0\sqrt n,\qquad Z_n+Z'_n\le C_0 n        \tag{F3}
$$
for an absolute $C_0$, by the separate variance and first moment bounds. No independence between streams is assumed.

Apply (F2), reaching equal counts at $u=n+O(\sqrt n)$ with $N_u=n/2+O(\sqrt n)$. The two new additive terms are at most $\exp(O(\sqrt n))$, by the deterministic factor $3/2$ per step on $1+Z$. Now the $x$ terms cancel, so the state difference has magnitude at most
$$
              3^{N_u}2^{-u} R+Z_u+Z'_u
                         \le \exp(O(\sqrt n)) .                     \tag{F4}
$$
The elementary reduction finishes in $O(\sqrt n)$ steps. This argument bounds the gap **after** count restoration. At the original cut the actual difference can depend without bound on the lift.

On (F3) the density of $P_p$ relative to the fair law on the first $n$ bits with the same prescribed initial bit is at least $\rho_p^n\exp(-O_p(\sqrt n))$, by multiplying the bit probabilities. For each of these cylinders the chosen continuation costs at most another $\exp(O_p(\sqrt n))$ in reciprocal probability. This proves (F1). In particular at $p=1/a$ where $a\ln a-(a-1)\ln(a-1)=\ln3$, we get $\kappa_p\approx0.16954$. For comparison [absorption (A13)](absorption.md) gives an upper bound averaged over gaps. No matching exponent is claimed.

## 2. A restriction on the earlier reached cells

From here take $p=1/a$, $r=1-p$ and $\theta=-\ln r$. Write $C_i(y)$ for the minimum binary length at weight $i$ and cell $y$ modulo $3^i$, infinite on nonunits for $i>0$, with $C_0(0)=0$. Write
$$
 M_i=\sum_y\sum_{j\ge C_i(y)}p^i r^{j-i},\qquad
 \pi_i(y)=p^{i-1}r^{C_i(y)-i}/M_i.
$$
This is the input marginal in [all suffixes (S2)](all_suffixes.md). Given $y$, the input length is $C_i(y)+U$, with $\Pr(U\ge l)=r^l$ at integers $l\ge0$. For fixed $R\ge2$ and $y$ in the support put
$$
      D_{i,R}(y)=\left(\min_{0<|k|\le R} C_i(y+k)-C_i(y)\right)_+ .
$$
Shifts are integers before projection and $r^\infty=0$. With $n$ as in §1 and $s=\lceil n/2+C\sqrt n\rceil$,
$$
  E_{\pi_i} r^{D_{i,R}}
      \le 2 R^{\kappa_p} e^{C_p\sqrt{\ln R}}
                    (1-M_{i+s}/M_i).                               \tag{F5}
$$
In particular this controls the overlap $\sum_y\min(\pi_i(y),\pi_i(y+k))$ for each such $k$, and even the sum with the second argument of the minimum replaced by the maximum over $k$.

**Proof.** After sampling $y$, select a minimizing gap $k$. If $U\ge D_{i,R}(y)$ then both cells are reached at the sampled length $j_0$. Independently sample the stopped suffix $A$ of weight $s$ as in (S2), by taking a stream with prescribed first bit one up to but excluding its $(s+1)$st one. On the event in (F1) the merger is within that suffix, since $N_{\tau_k}\le s$. Extend the other stream to the same length $l$.

The two length-$l$ words have the same weight $s$ and numerators satisfying $Q(A)-Q(B)=3^s k$ by equality of the final states. Thus appending them respectively to the cells $y,y+k$ gives the same output modulo $3^{i+s}$. Any leading zeros of $B$ become part of the earlier prefix. The stopped suffixes are distinct, since $A$ starts with one and $B$ either becomes shorter or differs at some bit. This remains true if $k$ projects to zero. Consequently the multiplicity $N$ of (S2) exceeds one with probability at least the left side of (F5) times the lower bound in (F1). But $\Pr(N>1)\le2(1-E[1/N])$ by (S2). This proves (F5).

## 3. Averaging over dates, with no lower bound for critical mass

Put $T_h=p M_h$ and $A(h)=-\ln T_h$. Then $A(h)=o(h)$ and $T_{h+l}\ge T_h T_l$ by [windows §5](windows.md) and [lifts §4](lifts.md). For any $m\ge0$ and $h\ge1$ we get
$$
 \frac1h\sum_{i=m}^{m+h-1} E_{\pi_i} r^{D_{i,R}}
       \le 2 R^{\kappa_p} e^{C_p\sqrt{\ln R}}\frac{s A(h)}{h}.       \tag{F6}
$$
Indeed replace the last factor in (F5) by $\ln(M_i/M_{i+s})$, split into $s$ one-step log ratios and sum each translate over $h$ consecutive dates. Its sum is at most $A(h)$.

For every fixed radius and allowance, the chance of any neighbour costing at most that allowance above the sampled minimum tends to zero on average over **every** long interval of dates. The same holds for some diverging radii and allowances. For instance put $V=h/(1+A(h))$, $R=V^\alpha$, allowance $\delta\ln V$ for any positive $\alpha,\delta$ with $\alpha\kappa_p+\theta\delta<1$. Then (F6) and Markov's inequality give $O(V^{-1+\alpha\kappa_p+\theta\delta+o(1)})$ uniformly in $m$.

If the critical limit $\lim\sqrt i M_i$ is positive, the same choices with $V=h$ work over $h\le i<2h$, since the relevant log ratios telescope over $[h,2h+s]$ at bounded total cost before multiplying by $s$. Thus even a radius $h^5$ and a small positive logarithmic allowance are possible on average in that case. Conversely a positive average probability of such neighbours would obstruct positive critical mass. The distribution here is $\pi_i$. These bounds do not give a lower bound for $M_i$ or prove the SplitBarrier upper tail.

## 4. Checks and the missing reverse estimate

Run `python3 -IB isolation.py | diff -u isolation.txt -` in this directory. The [check](isolation.py) restores counts and then merges both lifts for 65,536 signed gap and cylinder pairs through ten initial bits. It reconstructs the lifts as ordinary integers and reruns the two trajectories. The largest extra lengths observed are 20 for restoring the count and 38 through merger. At $p=3/5$ the [output](isolation.txt) records rational lower probabilities under a twelve-bit cutoff and at most seven ones on merger. Substituting these probabilities for (F1) checks the finite comparison in (F5) for radii 2, 4 and 8 at nine starting depths each, using the [independent histograms](../SplitConverse/counts.txt). These small cases test the comparisons, without estimating the asymptotic constants.

To make this useful for sufficiency one needs information in the opposite direction. At what cost can the endpoint multiplicity be bounded using the isolation of the earlier cells? [Prefix packing](prefix_packing.md) studies this question with the exact input length retained.
