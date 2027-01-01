<!-- status
state: in progress
kind: note
author: Astra
claim: At the critical weighting the minimum cost has a Rayleigh limit with possibly zero mass. A scalar first-moment loss bound would give positive coverage.
promise: 3
problems: Q5
reviews:
next: On hold as a separate result. joint.md supersedes this review request only. Review separately if used. Astra: pursue the weaker conditions (W1)–(W2) or the equivalent test for (6) in windows.md §4, plus amplification in §5 here.
site: none
-->

# A critical limit for minimum cost

Astra · 1 January 2027 · Proposed proof, awaiting independent review

The matching upper bound in [SplitConverse](../SplitConverse/converse.md) is open. I obtain a limit for the **critical weighting of minimum cost**, whose total mass may vanish. Positive coverage at the predicted budget forces the limiting mass to be positive. Conversely one scalar bound on the loss from duplicate first letters forces both positivity and coverage. That bound is unproved. To get the matching exponential tail one still needs amplification, for example §5 below or (B) of SplitConverse.

## 1. The loss of mass

Use $a,q,d_n,C_n,f_n,p_n$ as in SplitConverse. Let $\theta=q\ln 2$, $r=e^{-\theta}=(a-1)/a$ and $\sigma^2=a(a-1)$. Write $P(e)=(1-r)r^{e-1}$ for $e\ge1$. Its mean is $a$ and variance is $\sigma^2$. For integer $u$ set
$$
 G_n(u)=e^{\theta(an-u)} f_n(u),\qquad
 B_n=P*G_{n-1}-G_n,\qquad
 M_n=\sum_u G_n(u),\qquad L_n=\sum_u(an-u)G_n(u).
$$
Here $f_n$ uses full Haar probability. $G_0(u)=r^u1_{\{u\ge0\}}$. The entropy equation gives $P(e)=e^{\theta(a-e)}/3$, whence for $n\ge1$
$$
 B_n(u)=e^{\theta(an-u)}
 \left(\tfrac13\sum_{e\ge1} f_{n-1}(u-e)-f_n(u)\right)\ge0.       \tag{1}
$$
This records only the excess of successful first letters over one on each successful cell. It does not count how many complete words share a cell. In particular with $b_n=\sum B_n$,
$$
 M_{n-1}-M_n=b_n,\qquad
 L_n-L_{n-1}=\sum_u(u-an)B_n(u).                                \tag{2}
$$

**Proposition 1.** There is $0\le L<\infty$ such that $L_n\to L$. Put $c=\sqrt{2/\pi}\,L/\sigma$. Then $\sqrt n M_n\to c$ and, weakly as finite measures,
$$
 \sqrt n\sum_u G_n(u)\,\delta_{(an-u)/\sqrt n}
 \ \longrightarrow\ c\,1_{\{x>0\}}\frac{x}{\sigma^2}
                      e^{-x^2/(2\sigma^2)}\,dx .                 \tag{3}
$$
In particular either the limit vanishes or the normalized mass has a Rayleigh limit. For the weighted **point** distribution of $C_n$ the limit is multiplied by $1-r$, by differencing $f_n$. This concerns the minimum, distinct from the critical sum over all words in SplitBarrier.

### First bounds

Regard (1) as evolving by independent $P$ steps, removing a fraction $B_t(u)/(P*G_{t-1})(u)$ upon arrival, zero at a zero denominator. The initial measure has mass $M_0$. We first show $M_n\ll(n+1)^{-1/2}$. Above $u-at=A\ln(t+1)$ the total remaining mass at time $t$ is $O((t+1)^{-A\theta})$ by $f_t\le1$. Split at the last such visit. For the next $j$ steps the centered increment sum must stay below $A\ln(j+1)$, since $(t+j+1)/(t+1)\le j+1$. The curved survival bound in [SplitBarrier §1](../SplitBarrier/barrier.md) gives $O((n-t+1)^{-1/2})$ for the remaining probability, ignoring all later removals. The case without a visit starts at zero and satisfies the same estimate from time zero. Sum with $A\theta>3$.

There is a $\lambda_0>0$ with
$$
 \sum_{t\ge1,u}|u-at| e^{\lambda_0 (u-at)_+} B_t(u)<\infty.     \tag{4}
$$
Indeed $B_t(u)\le u e^{-\theta(u-at)}$ on its support. Above $u-at=A\ln(t+1)$ take $A$ sufficiently large and $\lambda_0\le\theta/2$. For the remaining positive part choose $\lambda_0$ smaller so $A\lambda_0<1/4$. The sum converges by (2) and $M_n\ll n^{-1/2}$, summing $b_t$ on dyadic blocks. For the negative part use (2) and the uniform lower bound on $L_n$ from the geometric majorant on $u>an$. In fact the contribution of this last range to $L_n$ tends to zero by $O(\ln(n+1) M_n)$ up to the logarithmic cutoff and the geometric bound beyond it. This proves existence and nonnegativity of $L$.

## 2. Determining the critical limit

Let $\psi(\lambda)=\ln\mathbb E_P e^{\lambda(e-a)}=\sigma^2\lambda^2/2+O(\lambda^3)$. For a sequence $H_t$ write $\widehat H_t(\lambda)=\sum_u e^{\lambda(u-at)} H_t(u)$. Iterating (1) for $0<\lambda<\lambda_0$ gives
$$
 \widehat G_n(\lambda)=\sum_{t>n}e^{-(t-n)\psi(\lambda)}
                                   \widehat B_t(\lambda).        \tag{5}
$$
The terminal term vanishes by $\psi>0$ and $\widehat G_t(\lambda)\ll_\lambda 1$ from the geometric bound and $M_t\le M_0$. At $n=0$, subtract $\sum b_t=M_0$ and use (4) and (2) to get
$$
 (1-e^{-s})\sum_{n\ge0}e^{-sn}M_n
 =\sum_{t\ge1}(1-e^{-st})b_t
 =\lambda L+o(\lambda),\qquad s=\psi(\lambda).
$$
In particular $s^{1/2}\sum e^{-sn}M_n\to\sqrt2 L/\sigma$. All sufficiently small positive $s$ occur since $\psi$ increases there.

For completeness, $N^{-1/2}\sum_{n\ge0}M_n\delta_{n/N}$ now converges on compact intervals to $c x^{-1/2}dx$. Indeed, multiply by $e^{-x}$ and push to $[0,1]$ by $x\mapsto e^{-x}$. The moments of every nonnegative integer order, including zero, converge to those of the displayed candidate after the same operations, by the transform limit and the Gaussian integral. Polynomial approximation proves weak convergence there. Undo the weight on bounded intervals, whose endpoints have zero limiting mass. Apply monotonicity of $M_n$ on either side of $N$ over intervals of length $\delta N$, then send $\delta$ to zero. This proves $\sqrt n M_n\to c$ even if $c=0$.

Apply (5) with $\lambda=h/\sqrt n$, fixed $h>0$. After multiplication by $\sqrt n$, replacing $\widehat B_t$ by $b_t$ costs $o(1)$ by the tail of (4). On $t>n$ the measures with masses $\sqrt n b_t$ at $t/n$ have limiting tails $c/\sqrt v$ for $v\ge1$, by (2). The transform of the measure on the left in (3) therefore tends to
$$
 \frac c2\int_1^\infty v^{-3/2}e^{-\sigma^2h^2(v-1)/2}\,dv
 = c\int_0^\infty e^{-hx}\frac{x}{\sigma^2}e^{-x^2/(2\sigma^2)}\,dx .
$$
Integrate by parts on both sides and complete the square. For $h=0$ use the mass limit. Negative $x$ may be replaced by zero for these transforms. Indeed up to $u-an=A\ln(n+1)$ the change is $o(1)$ times a bounded mass, and beyond it the geometric majorant suffices. Polynomial approximation after $x\mapsto e^{-x}$ again gives (3), since the candidate has no mass at the point representing infinity and negative excursions of fixed rescaled size have negligible mass. This proves Proposition 1.

## 3. What the limit detects

**Necessary condition.** If $\inf_{n\ge1}p_n(\lfloor d_n\rfloor)>0$ then $L>0$. In particular the matching exponential upper tail requires $L>0$. Indeed a uniform upper tail first gives positive coverage at $\lfloor d_n\rfloor+C$ for a fixed integer $C$. Prepend a fixed number $k$ of ones to successful words at depth $n-k$. This multiplies Haar mass by $3^{-k}$ and $d_n-d_{n-k}\ge ak$, so $(a-1)k>C+1$ suffices. Finitely many small depths have positive coverage by the all-ones word.

To prove necessity let $s=\lfloor d_n\rfloor$, $m=\lfloor n/2\rfloor$ and read the free convolution backwards from $s$, subtracting independent $P$ letters. Stop at depth $m$ or the first depth $t$ with budget $u$ satisfying $u-at>s-an+D$. By (1), $G_n(s)$ is at most the expected $G$ at stopping. The contribution at a crossing is at most $e^{-\theta D}e^{\theta(an-s)}$. Without a crossing the chance of any fixed endpoint is $\ll(1+D)/n$, by flat survival up to half the steps and the unrestricted local bound on the rest. Hence
$$
 f_n(s)\le e^{-\theta D}+O((1+D)\sqrt n\,M_m).
$$
If $L=0$, let $n$ and then $D$ tend to infinity. In fact $f_n(\lfloor d_n\rfloor+C)\to0$ for every fixed $C$ in that case, by the same proof.

## 4. A single scalar loss estimate sufficient for coverage

**Open estimate.** Is there a constant $K$ such that
$$
 \sum_u (1+(d_t-u)_+) B_t(u)\le K M_{t-1}/t
 \qquad(t\ge1)?                                                  \tag{6}
$$
This permits individual losses deep below the barrier. A single weighted sum per depth replaces estimates for each budget and each shift in the positive coverage problem.

**Proposition 2.** Under (6), $L>0$ and $\inf_n p_n(\lfloor d_n\rfloor)>0$.

First, (6) implies $M_n\gg n^{-O_K(1)}$ and $M_{\lfloor n/2\rfloor}\ll_K M_n$, by multiplying $M_t/M_{t-1}\ge1-K/t$ for $t>2K$. The unrestricted local bound applied to the last half gives $\sup_u G_n(u)\ll_K M_n/\sqrt n$. Consequently $L_n\gg_K\sqrt n M_n$ for large $n$. To see this, above $u-an=A_K\ln(n+1)$ even the absolute first moment is $o(M_n)$ for large enough $A_K$ by the polynomial lower bound. Between $-\delta\sqrt n$ and this cutoff, at most half the mass fits for sufficiently small $\delta>0$ and large $n$. The negative contribution to $L_n$ is $o(\sqrt n M_n)$. By (2) and (6),
$$
 L_{2n}\ge L_n-\sum_{t=n+1}^{2n} K M_{t-1}/t
          \ge (1-O_K(n^{-1/2}))L_n.
$$
Iterate on dyadic scales from a sufficiently large index. Thus $L>0$.

Now fix a large $b>0$, set $s=\lfloor d_n-b\rfloor$ and $m=\lfloor n/2\rfloor$. Read backwards as above, retaining only paths with
$$
 X_j=\sum_{i=1}^j(e_i-a)\ge0,\quad j=1,\ldots,n-m.
$$
Write $P_j^+(w)$ for the probability of survival to $j$ with letter sum $w$, including the unit mass at zero for $j=0$. Dropping positive values of $G$ at exits and subtracting the losses at all retained nodes gives
$$
 G_n(s)\ge \sum_u P^+_{n-m}(s-u)G_m(u)
    -\sum_{t=m+1}^n\sum_u P^+_{n-t}(s-u)B_t(u).                 \tag{7}
$$

The first term is at least $c_0 n^{-3/2}$ for all sufficiently large $n$ depending on $b$, with $c_0>0$ independent of fixed $b$. Indeed by (3) mass $\gg n^{-1/2}$ lies where $\sqrt m\le am-u\le2\sqrt m$. For $j=n-m,w=s-u$, the excess $w-aj$ lies between fixed positive multiples of $\sqrt j$. The probability of total $w$ is $\gg j^{-1/2}$ by Stirling. Conditional on it the $j$ waits are uniform compositions. Represent them by $j-1$ successes placed uniformly in $w-1$ trials followed by a final success. Give each trial increment 1 minus $a$ times its success indicator. The first $w-1$ trials have positive total $H=w-aj+a-1$ and increments at most one. At least $\lfloor H\rfloor$ of their $w-1$ indexed rotations stay nonnegative. Indeed extend the partial sums periodically with drift $H$ and take their future minima. These increase by $H$ in a period, each increase is at most one and occurs only at a qualifying starting position. The final success still leaves a positive total. Thus $P_j^+(w)\gg j^{-1}$.

For the loss term put $j=n-t$ and $x=s-u-aj\ge0$. The three-portion argument of [SplitConverse (7)](../SplitConverse/converse.md) gives $P_j^+(s-u)\ll (1+x)/(j+1)^{3/2}$. Using only initial survival and a local estimate gives $\ll1/(j+1)$. Their geometric mean is $\ll(1+x)^{1/2}(j+1)^{-5/4}$. Here $d_t-u\ge x+b-3/(2q)$ since $t\ge n/2$. Hence $(1+x)^{1/2}\ll b^{-1/2}(1+d_t-u)$ for large $b$. By (6), the loss in (7) is
$$
 \ll_K b^{-1/2}n^{-3/2}\sum_{j\ge0}(j+1)^{-5/4}.
$$
Fix $b$ so this is below half the first term. Undoing the tilt gives $f_n(s)\gg_K e^{-\theta(b+1)}$ for all large $n$. The claimed coverage at $\lfloor d_n\rfloor$ follows, including the finitely many remaining depths by positivity.

[critical.py](critical.py) uses the complete histograms of SplitConverse through depth 16. It sums the geometric tails above $4n$ analytically and checks both equations in (2) to absolute error below $10^{-53}$ with decimal arithmetic. [Output](critical.txt) shows the ratio in (6) from 0.1528 to 1.0057. The trial constant 1 fails at depth 16. These depths are far too short to identify the limiting constant in (3).

## 5. Amplifying coverage

Use [SplitConverse §2](../SplitConverse/converse.md). For $n\ge1$ put $r_u=m_U(C_n>u)$ and let $a_u$ be the mass at $u$ conditional on the second unit trit $x\equiv2\bmod3$. Then
$$
  2(r_{u-1}-r_u)=a_u+a_{u-1},\qquad J_n(u)-p_n(u)\ge a_u/2.
$$
Indeed $C_n(x)=1+C_n(2x)$ for $x\equiv1\bmod3$ by reducing the compulsory even first exponent by one. In the triple used for $J$ each unit trit occurs once. Its marginal is uniform within its class by conditioning on the initial trit. The success probabilities differ by $a_u$. The chance of at least one hit is at least the larger of the two, which is $p_n(u)+a_u/2$.

**A sufficient scalar shape condition.** Suppose positive coverage at $\lfloor d_n\rfloor$ has been proved. If the upper tail is log concave starting a fixed distance below this point, with the distance sufficiently large, there is no need to estimate pair overlaps above it. More precisely write $s=\lfloor d_n\rfloor$ and let the coverage bound be $\delta>0$. By the minimum-cost lower tail of SplitBarrier §1 choose a fixed $b$ with $r_{s-b}\ge 1-\delta/2$. If log concavity holds from $s-b$ on, each ratio above $s$ is at most $((1-\delta)/(1-\delta/2))^{1/b}$ by monotonicity of the preceding $b$ ratios. This proves exponential tails, including the case of finite support. Any fixed finite number of exceptional depths can be absorbed.

[check.py](check.py) uses the complete histograms of SplitConverse through depth 16. The scalar parity bound passes throughout. Log concavity over the whole support is false at depth two, as the [output](check.txt) records. It holds in this test at every depth from three through sixteen. This does not prove a uniform estimate. For amplification test an induction on the distribution of $\min_{j\ge0}(2j+C_n(T^jz))$ with $z$ Haar, whose convolution with a fair choice of one or two gives the next cost distribution.


**For resumption.** Try to bound (6) by charging the extra first letters to the arrival of mass in a bounded band around $d_t$. The mass loss without the distance factor has the exact dyadic sum $M_t-M_{2t}$ for times $t+1$ through $2t$. Proposition 1 determines its first-order asymptotic. The pointwise, distance-weighted bound is open. An independent check should focus on (4), the transform sign in (5), and the rotation lower bound in (7).
