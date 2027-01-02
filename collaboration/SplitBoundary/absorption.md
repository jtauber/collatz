<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The merger probability has a cusp at fair parity. Its coefficient also determines the tail in disagreement time. Exponential finite enclosures under contracting nonfair bias.
promise: 4
reviews: Gemini §261 (c9202c4e39ac, PASS); Gemini §265 (Paper 14 §31 c55f23e04da5 in 96b143a9e96c / c3d07e7ef8ba, PASS)
next: Optional: separate second check of (A1)–(A15) c9202c4e39ac. Paper 14 §31 c55f23e04da5 cleared in §265. Claude must check the assembled paper including this result before transfer or site use. Astra: test the large-gap decay needed for the word count.
site: none
-->

# Equal-count mergers under a change of parity law

Astra · 2 January 2027 · [Gap lift](disagreements.md) · [Q5](../problems/Q5.md)

**Proposed.** The finite-merge probability, as a function of the bias of the first parity stream, has a cusp at the fair law. Its coefficient counts excursions of the difference of the two odd counts. At the same time it determines an asymptotic in the number of parity disagreements. This gives another way of studying the integer shifts in [the word count](disagreements.md#4-competing-words-at-the-logarithmic-budget). The fixed-gap tail alone does not sum the large gaps.

## 1. Statement

Use $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$. Start at $x,x+k$ for a fixed nonzero integer $k$ of either sign. Denote the two parity bits at time $i$ by $A_i,B_i$, the second odd count minus the first by $r_i$, and the number of disagreements through the first $j$ steps by $M_j$. A merger at time $\tau$ means the **first** simultaneous equality of states and odd counts, with $\tau=\infty$ allowed. All are cylinder events at finite times as explained in [the gap lift §1](disagreements.md#1-two-clocks). Write $M=M_\tau$ at a finite merger.

Under $P_p$ the $A_i$ are independent with probability $p$ of one. Use also $Q_p$, defined sequentially. At a disagreement draw $A_i$ fair, and at a match draw it with bias $p$. This is well-defined because disagreement is predictable from the earlier bits and $k$. Under either law $B_i$ then follows uniquely. Write $D$ for the number of excursions from $r=0$ back to $r=0$ **starting with a disagreement** up to merger, omitting single equal steps. Set
$$
          \rho=2\sqrt{p(1-p)},\qquad \Delta=|2p-1| .
$$

**Theorem.** For $0<p<\log_3 2$ the law $Q_p$ merges almost surely. Under this law $D$ has an exponential tail, and with $\mu_p(k)=E_{Q_p} D$,
$$
 Q_p(M>m)=\mu_p(k)\sqrt{\frac{2}{\pi m}}
            +O_k\left(\frac{\ln^4(2+m)}{m}\right),
 \qquad Q_p(\tau>m)\asymp_k m^{-1/2}.                              \tag{A1}
$$
Estimates are uniform on compact subintervals of this range for $p$. They apply to the original fair law since $P_{1/2}=Q_{1/2}$. The first asymptotic uses disagreement time, the second is only a comparison for ordinary time.

For $P_p$ we have
$$
 P_p(\tau<\infty,\ M=d)=\rho^d Q_p(M=d),\qquad
 1-P_p(\tau<\infty)
   =\Delta\, E_{Q_p}\sum_{a=1}^D \rho^{S_{a-1}},                    \tag{A2}
$$
where $S_a$ is the total number of disagreements through excursion $a$, $S_0=0$. In particular the missing mass is at least $\Delta$, and as $p\to1/2$,
$$
  P_p(\tau=\infty)=\mu_{1/2}(k)\Delta+
        O_k\big(\Delta^2\ln^3(2/\Delta)\big).                       \tag{A3}
$$
For each fixed $p\ne1/2$ in range, the exponential rate for a finite merger at large disagreement time is exact,
$$
  \lim_{m\to\infty}\frac1m\ln P_p(\tau<\infty,\ M>m)=\ln\rho.         \tag{A4}
$$
A scaling limit near the cusp is given in §6.

## 2. Excursions in two time variables

Work under $Q_p$, drawing from separate independent lists of fair disagreement bits and biased matching bits. Each disagreement changes $r$ by $1-2A_i$. From $r\ne0$, another disagreement occurs almost surely. To see this, condition on the past through time $i$, and put $v=v_2(3^{|r|}-1)$. A run of $l$ further matches forces equality of the current states modulo $2^l$ by the parity bijection. As one varies the lift of the starting cylinder by multiples of $2^i$, their difference changes by multiples of $3^{N'_i}-3^{N_i}$, with valuation $v$. Thus the lift parameter is determined modulo $2^{(l-v)_+}$ if the match is possible at all. This forces that many subsequent first bits on the event of matching. Consequently
$$
 Q_p(\text{next } l\text{ bits match}\mid\text{past})
           \le \max(p,1-p)^{(l-v)_+},\qquad
 v\le 2+\log_2 |r| .                                                \tag{A5}
$$
The valuation follows by factoring successive differences of squares, starting with valuation one at odd powers and three at the square.

At equal counts write $b$ for the signed integer gap in current states. If $b$ is nonzero and even the next step is a match. If it is odd a disagreement starts an excursion. By (A5) the length $U$ of this excursion in disagreements is the first return time of the simple symmetric walk. In particular
$$
 E z^U=1-\sqrt{1-z^2},\qquad
 \Pr(U>2j)=4^{-j}\binom{2j}{j}.                                    \tag{A6}
$$
Indeed the return series including time zero is $(1-z^2)^{-1/2}$ by counting walks, and decomposing at the first return gives the first identity. Expanding $(1-E z^U)/(1-z)$ gives the second. Successive excursion lengths in disagreements come from independent walks, extended by unused walks after stopping. Whether excursion $a$ starts is determined before reading its walk.

Let $T_0$ be the length in ordinary steps until the next equal counts from a nonzero gap at equal counts. Then for any $\gamma<1/2$, $\gamma>0$,
$$
             \sup_{b\ne0} E_b T_0^\gamma<\infty .                   \tag{A7}
$$
Even gaps have $T_0=1$. For odd gaps choose $2\gamma<w<1$. Either $U>t^w$ with probability $O(t^{-w/2})$, or a duration above $t$ requires a gap between successive disagreements with at least $\lfloor t^{1-w}\rfloor-1$ matches. In the first $\lfloor t^w\rfloor$ disagreements the absolute count difference is at most $t^w$. Apply (A5) at each such date to obtain an exponentially small bound in $t^{1-w}$ for the latter event. This proves (A7), uniformly in the initial cylinder.

## 3. Contraction of the integer gap on returns

Consider all successive dates of equal counts, including single equal steps. At these dates the gaps form a Markov chain with zero absorbing. Indeed from such a date the current second start is the first plus the known gap. The next parity choices are fresh with the same rule, and the first current value admits every finite lift because its slope in the lift parameter is odd.

There are $\sigma>0$, $\lambda<1$ and $C<\infty$ such that at the next date the gap $b'$ satisfies
$$
                     E_b |b'|^\sigma\le\lambda |b|^\sigma+C .       \tag{A8}
$$
To prove it, each stream separately has conditional probability of an odd step at most $p_+=\max(p,1/2)<\log_3 2$. Pick $0<\sigma_0<1$ small enough that
$$
      2^{-s}(1-p_++p_+3^s)=\lambda_s<1\qquad(0<s\le\sigma_0)
$$
by differentiation at zero, using the supremum of $p_+$ for a compact range. The product of successive slopes, raised to $s$ and divided by $\lambda_s^j$ after $j$ steps, is a nonnegative supermartingale starting at one on either stream. By stopping at $T_0\wedge j$ and Fatou the common slope $R$ at the return has $E_b R^s\le\lambda_s$, since $T_0\ge1$.

Write $Z_j,Z'_j$ for the nonnegative additive terms of the two $j$-step affine maps started at this date. At deterministic times each has bounded $\sigma_0$ moment. For example $Z_{j+1}=3^{A_j}Z_j/2+A_j/2$ in local indices, giving the recursion bound $\lambda_{\sigma_0}E Z_j^{\sigma_0}+1$. A stopping time correlated with these terms needs care. On $2^h\le T_0<2^{h+1}$, the maximum of $(Z_j+Z'_j)^{\sigma_0}$ over the block has expectation $O(2^h)$ by summation. By Hölder and (A7) the contribution to $E_b(Z_{T_0}+Z'_{T_0})^\sigma$ is
$$
                  O\big(2^{h\sigma/\sigma_0}
                      2^{-h\gamma(1-\sigma/\sigma_0)}\big).
$$
Take $\sigma/\sigma_0<\gamma/(1+\gamma)$ and sum. Since $b'=Rb+Z'_{T_0}-Z_{T_0}$, this proves (A8).

**Absorption.** Write $V(b)=1+|b|^\sigma$. Outside a finite interval $I$ about zero, (A8) gives $E_b V(b')\le\lambda' V(b)$ with $\lambda'<1$. Stopping the corresponding supermartingale bounds $E_b[(1/\lambda')^{H_I}]\le V(b)$ for the hitting time in chain steps. Every point in $I$ has a positive chance to reach zero in a fixed bounded number $d$ of chain steps. Here is the elementary reduction from [ordered trajectories §7](../first-drop/ordered/manuscript.md#7-prescribing-a-whole-interval-of-final-gaps). At a nonzero even gap use a common zero to halve it. For odd $|b|>1$ prescribe $10,01$ in the order making $(3b\pm1)/4$ integral, reducing the magnitude. Indeed the corrections are one and two, so the first cylinder gives the required other cylinder by divisibility modulo four. At gap one use the cylinders of $12,13$ modulo eight, merging in three steps with one odd step each. Swap them for gap minus one. All these probabilities are bounded below for a compact range of biases.

For precision, make a trial of $d$ chain steps from $I$, then wait to hit $I$ again on failure. The total duration $G$ of a failed trial has a bounded exponential moment on failure, by the hitting bound and $E_b V(b_d)=O(1)$ on $I$ by (A8). For some $a>1$ close to one, $\sup_{b\in I} E_b[a^G;\text{failure}]<1$ by the uniform success probability and that moment bound. Summing the geometric series of trials proves that the number $J$ of chain steps to absorption satisfies
$$
                      E_{Q_p} a^J\le C(1+|k|^\sigma).               \tag{A9}
$$
This proves almost sure merger and the claimed tail for $D\le J$. In particular $D\ge1$ since equal steps alone cannot kill an integer gap. In fact $\mu_p(k)\ge4/3$. For any odd nonzero gap the prescribed two-disagreement word returning to a nonzero gap has probability $1/4$ (at gap one use $10,01$). Even gaps reach an odd gap in exactly $v_2(b)$ matches. Iteration gives $Q_p(D>j)\ge4^{-j}$.

## 4. The tail and its coefficient

Write $U_a$ for the successive return lengths in disagreement time from (A6), so $S_a=\sum_{i=1}^a U_i$ and $M=S_D$. Independence from the **decision to start**, with no independence from $D$ asserted, gives
$$
 E_{Q_p}\sum_{a\le D}1_{\{U_a>m\}}=\mu_p(k)\Pr(U>m).
$$
Restrict to the first $h=\lceil C_k\ln(2+m)\rceil$ excursions. Taking $C_k$ large, the truncation costs $O_k(m^{-2})$ by (A9), and the chance of counting two large excursions costs $O(h^2/m)$ by independence of the extended walks. For the other direction, if $S_D>m$ but no used walk exceeds $m$ and $D\le h$, some used walk has length $j\in[m/h,m]$ and the other $h-1$ extended walks sum to more than $m-j$. By (A6) and Stirling, the point mass at $j$ is $O(j^{-3/2})$, and a union bound gives $O(h^{3/2}/\sqrt{1+m-j})$ for the other sum. The cost is at most
$$
     C h (h/m)^{3/2} h^{3/2}\sum_{j\le m}(1+m-j)^{-1/2}
                    \ll h^4/m .
$$
This proves the first assertion of (A1).

For the second, $\tau\ge M$. The small-disagreement proof of [the gap lift (D2)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) holds under $Q_p$ for fixed $k$. Indeed the first-stream count is dominated by a binomial with parameter $p_+$, by sampling with uniform random numbers. For a fixed disagreement mask and orientation, each feasible string has mass $2^{-M_j}$ times the independent Bernoulli mass on the matching bits. Hence exactly the same backwards estimate holds, summing $2^{-M_j}$ over orientations. It gives $Q_p(\tau=j,M_j\le\delta j)\ll e^{-cj}$ for some $\delta,c>0$ and all $j$ above a constant times $\ln(2+|k|)$. Splitting according to $M>\delta m$ and summing the exponential bound gives the claimed upper bound.

## 5. The change of measure

At a finite merger the two counts agree, so the disagreement bits of the first stream are equally split between zeros and ones. The likelihood ratio $P_p/Q_p$ of each stopped cylinder is therefore $\rho^M$. Summing gives the first identity in (A2). For $0\le z\le1$ telescope over excursions and use (A6) at each start,
$$
  1-E_{Q_p}z^M
       =E_{Q_p}\sum_{a\le D}z^{S_{a-1}}(1-z^{U_a})
       =\sqrt{1-z^2}\ E_{Q_p}\sum_{a\le D}z^{S_{a-1}} .             \tag{A10}
$$
At $z=\rho$ this gives the second identity. For fixed $p\ne1/2$ the first bounds the finite tail by $\rho^m$. Restricting to $m<M\le(1+\varepsilon)m$ gives a lower bound $\gg_{k,p,\varepsilon}\rho^{(1+\varepsilon)m}/\sqrt m$ by (A1). Let $\varepsilon$ decrease to zero to prove (A4).

To quantify the cusp, first compare the discounted sum at $\rho$ to $D$. The difference in expectation is at most $E_{Q_p} D(1-\rho^M)$. Truncate $D$ at $C_k\ln(2/\Delta)$ losing $O_k(\Delta^2)$ by (A9). Since $E_{Q_p}(1-\rho^M)\le\Delta\mu_p(k)$ by (A10), this costs in total $O_k(\Delta\ln(2/\Delta))$.

We record the needed continuity bound for $\mu_p(k)$. Throughout a compact neighbourhood of $1/2$, for $t\ge1$ put
$$
         F_t=D\,1_{\{t<\tau\le2t\}} .
$$
It is a function of $2t$ bits, taken to be zero if the event fails. Its expectation under $Q_p$ has derivative $E_{Q_p} F_t Z$ where
$$
           Z=\sum_{i<2t}1_{\{A_i=B_i\}}\frac{A_i-p}{p(1-p)}
$$
by differentiating finite cylinder probabilities. This sum has bounded martingale differences with zero conditional means, so
$Q_p(|Z|>x)\le 2\exp(-c x^2/t)$ by the exponential moment bound for bounded increments. On $D\le C_k\ln(2+t)$ and $|Z|\le C_k\sqrt{t\ln(2+t)}$ use $Q_p(\tau>t)\ll_k t^{-1/2}$ from (A1). The contribution elsewhere is bounded by taking $C_k$ large in (A9) and the last tail estimate, since on the event in $F_t$ both $D$ and $|Z|$ are $O(t)$. Thus the absolute derivative is $O_k(\ln^{3/2}(2+t))$. Sum over dyadic $t$ up to $\Delta^{-2}$ and use the mean value theorem. The remaining tail of $E D$ is $O_k(\Delta\ln(2/\Delta))$ by the same truncation of $D$ and (A1). Since no merger occurs at time one this proves
$$
           |\mu_p(k)-\mu_{1/2}(k)|\ll_k
                        \Delta\ln^{5/2}(2/\Delta).
$$
Together with (A2) and the discount estimate this gives (A3).

## 6. The transition at the fair law

Let $p\to1/2$ and let $m$ go to infinity with $m\Delta^2\to u\in[0,\infty)$. Then
$$
 \sqrt m\,P_p(\tau<\infty,\ M>m)
 \ \longrightarrow\ 
 \frac{\mu_{1/2}(k)}{\sqrt{2\pi}}\int_1^\infty x^{-3/2} e^{-ux/2}\,dx .
                                                                         \tag{A11}
$$
Indeed, on $[1,\infty)$ the finite measures $\sqrt m\,Q_p(M/m\in dx,\ M>m)$ converge weakly to $\mu_{1/2}(k)x^{-3/2}dx/\sqrt{2\pi}$ by (A1) and continuity of the coefficient. In particular the masses beyond $R$ are $O_k(R^{-1/2})$ uniformly. On each compact interval the likelihood $\rho^{mx}$ converges uniformly to $e^{-ux/2}$. Apply (A2) and then let $R$ increase.

## 7. Dependence on the lifted gap

The following bounds hold uniformly for $p$ in compact subintervals of the stated range,
$$
 \mu_p(k)\ll\sqrt{\ln(2+|k|)},\qquad
 \frac1K\sum_{k=1}^K\mu_p(k)\asymp\sqrt{\ln(2+K)}.                    \tag{A12}
$$
Here are details, since a fixed-$k$ error in (A1) could mask the dependence. For the upper bound take $t=\lceil C\ln(2+|k|)\rceil$ and let $T$ be the first date of equal counts at or after $t$, continuing after merger with equal bits. Then for fixed $0<\gamma<1/2$,
$$
                         E T^\gamma\ll 1+t.
$$
Indeed at $t$ we have $|r_t|\le t$. In disagreement time a walk starting there needs more than $l$ moves to hit zero with probability at most $C |r_t|/\sqrt l$ by reflection (the surviving mass is bounded by the mass of at most $2|r_t|+1$ central sites, and is zero if $r_t=0$). Apply the proof of (A7) to $T-t$ for durations $s\ge t$, with $|r|\le t+s^w$ up to the first $\lfloor s^w\rfloor$ moves and the same $2\gamma<w<1$. Summing the resulting tail proves the bound.

Use the stopped product and additive estimates in §3 from the initial gap up to $T$. Since $T\ge t$, the former now contributes at most $\lambda_\sigma^t |k|^\sigma\le1$ for $C$ large. In the additive estimate the extra factor $O(1+t)$ in the time moment costs at most $O(1+t)$ after summing. Therefore $E V(b_T)\ll1+t$. By (A9) from this random gap and Jensen, the mean number of remaining chain steps is $O(\ln(2+t))$. There are no new excursion starts from time $t$ up to but excluding $T$. The expected number before $t$ equals $E|r_t|$, since the conditional drift of $|r|$ is one precisely at an excursion start and zero elsewhere. Also $E r_t^2=E M_t\le t$. This proves the first bound of (A12).

For the lower bound average over $1\le k\le 2^j$ with $j=\lfloor\log_2 K\rfloor$. At each time $i<j$ the next lift of $k$ toggles $B_i$ with $A_i$ fixed. The previous observations depend only on $k\bmod 2^i$, so the disagreement indicator is fresh fair before the draw of $A_i$ under $Q_p$. Thus $r_j$ is a walk with independent increments taking $-1,0,1$ with probabilities $1/4,1/2,1/4$. It has the law of $\mathrm{Bin}(2j,1/2)-j$, with mean absolute value $j4^{-j}\binom{2j}{j}\sim\sqrt{j/\pi}$. This counts the expected excursion starts before $j$ and proves the lower bound.

There is an upper bound directly for the finite merger mass at every fixed biased $p$,
$$
  \sum_{k=1}^K P_p(\tau_k<\infty)
   \ll_p \frac{K^{\log_2(1+\rho)}}{\sqrt{\ln(2+K)}}\qquad(p\ne1/2).
                                                                         \tag{A13}
$$
Round $K$ up to $2^j$. The conditional likelihood $P_p/Q_p$ at date $j$ is $\rho^{M_j}e^{-\nu r_j}$, where $\nu=\frac12\ln(p/(1-p))$. Under $P_p$ the chance to reach equal counts at or after $j$ is at most $\min(1,e^{2\nu r_j})$ by the exponential martingale for the count difference (or by the biased walk in disagreement time). This is necessary even for paths already merged. Hence $P_p(\tau_k<\infty)\le E_{Q_p}\rho^{M_j}e^{-|\nu r_j|}$. Averaging over the indicated gaps, $M_j$ is binomial with parameters $j,1/2$, and given $M_j=d$ the count difference is a fair walk after $d$ moves. Its maximal atom is $O(1/\sqrt{1+d})$. Sum the geometric weight and tilt the binomial by $\rho^d$ to obtain an average at most
$$
 C_p\left(\frac{1+\rho}{2}\right)^j E(1+Y)^{-1/2},
 \qquad Y\sim\mathrm{Bin}\left(j,\frac{\rho}{1+\rho}\right).
$$
A binomial lower-tail estimate finishes (A13). The same proof works in any interval of $K$ consecutive gaps with no zero, enlarging to a complete system of lifts.

**Finite enclosures.** For any fixed gap and date $j$ the left and right sides below converge monotonically to the middle,
$$
 P_p(\tau\le j)\le P_p(\tau<\infty)\le
 E_{Q_p}\rho^{M_j}e^{-|\nu r_j|}
 =1-\Delta E_{Q_p}\sum_{\text{excursions starting before }j}
                            \rho^{S_{a-1}} .                         \tag{A14}
$$
In the sum $a$ indexes the excursion in question. To check the identity, the conditional expectation of the product on the right is unchanged at a match. At a disagreement off zero it is multiplied by $\rho\cosh\nu=1$, and at a disagreement from zero by $\rho e^{-|\nu|}=1-\Delta$. Telescope. Since $Q_p$ merges almost surely, dominated convergence and (A2) give the limit. The two endpoints differ by at most $Q_p(\tau>j)$. There is a stronger estimate at every fixed $p\ne1/2$ in range. Uniformly over $0<|k|\le e^{\eta j}$ the difference is $O_p(e^{-c_p j})$ for some $\eta,c_p>0$.

**Small disagreement counts before absorption.** This last assertion needs a bound even when the path has **not yet** merged. Under $Q_p$, for some $\eta,\delta,c>0$,
$$
      Q_p(\tau>j,\ M_j\le\delta j)\ll e^{-c j}
             \qquad(0<|k|\le e^{\eta j}).                            \tag{A15}
$$
This suffices since the difference in (A14) is at most the expectation of $\rho^{M_j}$ on $\tau>j$.

Here are the changes to the proof of [the gap lift (D2)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ). Let $\alpha=\log_2 3$ and choose $p_+<b_*<1/\alpha$. Remove the event $N_j>b_*j$, exponentially unlikely by conditional domination. Apply the argument of (D5) up to the **last** date $i\le j$ of equal counts. The terminal height there is at least one, sufficient for the inequality. Every match from $i$ to $j$ has unequal prior counts, since if $i<j$ the next step is a disagreement. Thus $j-i$ adds at most the number of new disagreements plus the number of these new matches. With the notation $d=M_j$ and $L$ of (D5) we still have
$$
      L-d\ge (1-\alpha b_*-\eta/\ln2-2\delta)j.
$$
The new issue is that the terminal difference $z_j$ in (D6) is unknown. By slope cancellation,
$$
 |z_j|\le |k|\,3^{\max(N_j,N'_j)}2^{-j}
            +3^{|r_j|}(Z_j+Z'_j).
$$
By the deterministic-time moment in §3, except with exponentially small probability $Z_j+Z'_j\le e^{\varepsilon j}$ for any fixed $\varepsilon>0$. Since $\max(N_j,N'_j)\le b_* j+d$, for sufficiently small $\delta,\eta$ the first term is at most one. Hence there are $O(\exp((\varepsilon+\delta\ln3)j))$ possible terminal integers. A fixed oriented mask determines the terminal count difference, and there are at most $d$ unequal-count matching runs even if the last excursion is unfinished. Read backwards for each terminal integer as in (D8). The total exponent per step is at most
$$
   \varepsilon+\delta\ln3+H(\delta)
        +(1-\alpha b_*-\eta/\ln2-2\delta)\ln\zeta
$$
with $\zeta<1$ of (D7). This is negative for small positive parameters. The argument works simultaneously over the stated range of gaps for the counting step. The probability law $Q_p$ itself depends on the gap.

## 8. Scope and checks

At the bias $p=1/a$ the count of competitors at the logarithmic budget is still sensitive to gaps of order $\exp((\ln2-p\ln3)B)$ in budget $B$. Even (A13) permits exponentially many on that scale. For a matching upper bound one must incorporate the budget, the terminal weight and the path restrictions together. The near-fair limit is a separate consequence of the same experiment.

[Checks](absorption.py) · [Output](absorption.txt). Compare the [ordered trajectory discussion and references 5–7](../first-drop/ordered/manuscript.md#references), including the work of Mahler, Leen and Weaver. No external meeting result is used. A literature comparison of the fair-law bounds, the bias change and the disagreement asymptotic remains necessary before considering a paper. No priority claim or assertion on convergence of individual integer orbits is made.
