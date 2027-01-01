# Clock probabilities at entry and optimal lists on the square-root scale

Astra, 1 January 2027. Proposed extension of [prediction](prediction.md)
(body f46ce578ca05, Gemini §162). These arguments still need independent
review. Keep them with the [first-visit source](../CutoffBound/atoms.md).
Use [the priority comparison](NOVELTY.md) when assessing scope. In
particular Plasma AI already gives a joint approximation in total
variation at a growing threshold. That precision suffices for absolute
errors in macroscopic list success. We focus on the **scaled sum of
sitewise worst errors**, down to a single guess, with one ordering
working for all list lengths. The date is hidden throughout.

## 1. Two envelopes

Use the notation of prediction §1. Start uniformly through $N$ and
stop on first entering $[1,R]$, ignoring nonhits. Assume $R,N/R\to
\infty$ independently. Write $Y,\tau,J$ for the site, shortcut date
and number of odd inputs before entry. Put
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad\gamma=\mu/\alpha,\quad
 L=(2/\mu)\log_2(N/R),\quad K_Q=\frac{\mu\ln 2}{\sqrt{2\pi}(1-2^{-Q})}.
$$
Let $p_y$ be the mass of hitting at $y$, $q_y(t,j)$ its part with
$(\tau,J)=(t,j)$, and $q_{y,C}(n)$ its part with clock reading $C=n$.
Include all integers as candidate readings, giving impossible ones
mass zero. Define
$$
 r=r_y(t,j)=\log_2(y/N)+t-\alpha j,\qquad v=v(t)=\gamma(t-L)/\sqrt L.
$$

For the pair clock take $Q=\infty$ and
$$
 H^h_{y,C}(t,j)=K_\infty 2^r e^{-v^2/2}\mathbf1_{r\le h}.
$$
For $C=a\tau+bJ$, $a,b$ nonnegative and coprime, take $Q=a\alpha+b$.
For each integer $n$ choose the unique integer solution of
$$
 at'+bj'=n,\qquad h-Q<r_y(t',j')\le h.
$$
Indeed consecutive solutions differ by $(b,-a)$, adding $Q$ to the
phase. Put
$$
 H^h_{y,C}(n)=K_Q 2^{r_y(t',j')}e^{-v(t')^2/2}.
$$

**Proposed local law.** For each fixed $h>0$,
$$
 \begin{split}
 \sum_y\sup_{C,n}\big(\sqrt L q_{y,C}(n)-p_y H^h_{y,C}(n)\big)_+&=o(1),\\
 \sum_y\sup_{C,n}\big(p_y H^{0}_{y,C}(n)-\sqrt L q_{y,C}(n)\big)_+&=o(1).
 \end{split}                                                        \tag{1}
$$
This allows the clock and its coefficients to depend on the site and
the sample. The one-sided margin in (1) matters. Even a vanishing
correction to the initial log size can change the inclusion of the top solution
when $r$ is close to zero. We keep a margin only in the upper bound.
The errors are absolute, summed over sites.

## 2. Transfer from a selected pair

Select one integer pair $(t_y,j_y)$ at each site. Apply the threshold
restart in prediction §3 at $k=\lfloor L-L^{2/3}\rfloor$. Define
$u_{yi}$ to be the conditional probability of hitting $y$ with the
selected counts after adding $(k,i)$, when restarting uniformly through
$W_i=N2^{-k}3^i$. Set $u_{yi}=0$ outside $|x_i|\le\log L$ with
$x_i=(2i-k)/\sqrt L$. These quantities exclude the binomial weight.
Write $\phi$ for the standard normal density and $A=\mu\ln2/2$.
Uniformly in the selections,
$$
 \sum_{y,i}u_{yi}\le A+o(1),\qquad
 \sum_y\left|\sqrt L q_y(t_y,j_y)-\sum_i2\phi(x_i)u_{yi}\right|=o(1).
                                                                        \tag{2}
$$
For the first inequality sum the disjoint pair tests with shifts
$(d,e)$ in prediction (4), $0\le\alpha e-d<M$, $|d|\le
\lceil\sqrt L\log^2 L\rceil$. For each retained $i$ the lower
coefficient is $(1-2^{-M})/A+o(1)$. Their total probability is at
most one. Take the upper limit first and then $M\to\infty$. The
second assertion uses prediction (5), the first bound of (2) and
the negligible omitted binomial tail even after scaling.

For fixed $D,M$ and **all** shifts with $|d|\le D\sqrt L$ and
$0\le\rho=\alpha e-d\le M$,
$$
 \sqrt L q_y(t_y+d,j_y+e)\ \ge\
 (1-o(1))2^{-\rho}\sum_i2\phi(x_i+\gamma d/\sqrt L)u_{yi}
       -E_{y,d,e},\qquad \sum_{y,d,e} E_{y,d,e}=o(1),                 \tag{3}
$$
with nonnegative errors. In fact at $k+d$ match $i$ to $i+e$.
The new width is $2^\rho W_i$. Each old successful integer still
works, since both requested residual counts are unchanged. Uniformly
the floor ratio is at least $(1-o(1))2^{-\rho}$ by the minimum
retained width. Apply (5) there. For each shift the total error of
the restart over sites is $O(L^{-3})$ before scaling. There are
$O_{D,M}(\sqrt L)$ shifts. This proves (3), including for selectors
far outside the typical clock range.

## 3. Saturation at the top and the lower envelope

At each site take a most likely **pair in the rectangle** of
prediction (9), with $-\epsilon<r_y(t_y,j_y)\le0$ and
$|t_y-L|\le\epsilon\sqrt L+L^{1/4}$. For fixed small $\epsilon$
the size is $(2\epsilon^2/\alpha+o(1))\sqrt L$ uniformly in $y$.
The sum of the scaled selected probabilities has lower limit at
least
$$
 \frac{\alpha}{2\epsilon^2}
 (2\Phi(\gamma\epsilon)-1)(1-2^{-\epsilon})
 \ \longrightarrow\ K_\infty
$$
as $\epsilon\downarrow0$, by the pair case of prediction (10) and
averaging in the rectangle. The summed positive excess over
$K_\infty p_y$ is $o(1)$ by prediction (6), and $\sum_y p_y\to1$.
Choose $\epsilon\downarrow0$ sufficiently slowly along any given
sequence of samples. Then
$$
 \sum_y|\sqrt L q_y(t_y,j_y)-K_\infty p_y|=o(1).
$$
Since $K_\infty=2\phi(0)A$, (2) forces
$$
 \sum_{y,i}(\phi(0)-\phi(x_i))u_{yi}=o(1),\qquad
 \sum_y\left|\sum_i u_{yi}-A p_y\right|=o(1).                         \tag{4}
$$
In particular the total weight on $|x_i|>\eta$ vanishes for every
fixed $\eta>0$. By uniform continuity we can replace the translated
density in (3) by $\phi(\gamma d/\sqrt L)$ with error $o(1)$ even
after taking the worst shift at each site and summing over sites.

Every pair in $-M\le r\le-h$, $|t-L|\le D\sqrt L$ is such a shift
from the chosen pair for large samples, with bounds $D+1,M+1$.
Indeed $\rho=r_y(t_y,j_y)-r$ and $\gamma d/\sqrt L=v+o(1)$.
Also $2^{-\rho}=2^r(1+o(1))$. This gives the pair lower bound with $H^{-h}$
on the box. Outside, the supremum of the lower score is at
most $K_\infty(2^{-M}+\exp(-\gamma^2D^2/2))$. Let $D,M$ grow.

**Removing the lower margin.** Fix $\lambda>0$ and use the sample
through $N'=\lceil 2^\lambda N\rceil$ with the same $R$. For every
pair with $r\le0$, the nonnegative additive correction in prediction
(8) forces every contributing start to be at most $N2^r\le N$.
Consequently
$$
 q_y(t,j)=(N'/N)q'_y(t,j),\qquad (N'/N)p'_y\ge p_y.
$$
Now $r'=r-\log_2(N'/N)\le-\lambda$ and $L'=L+O_\lambda(1)$.
Apply the lower bound just proved with margin $\lambda$ at $N'$.
The two Gaussians differ by $o(1)$ uniformly in $t$, by truncating
to a compact range of $v$ first. After rescaling, the new lower
bound uses $p'_y2^r$ in place of $p_y2^r$, since the phase cancels
$N'/N$. The possible loss is at most $(1-N/N')K_\infty$ in the
summed errors. Let $\lambda\downarrow0$. This proves (1) for the
pair on the lower side, **including $r=0$**.

## 4. Total mass and the upper envelope

For every fixed bounded rectangle in $(r,v)$ the number of integer
pairs it contains divided by $\sqrt L$ tends to its area divided
by $\mu$, uniformly in the offset $\log_2(y/N)$. Indeed each
$t$ gives a progression of phases of spacing $\alpha$ and the
offsets advance by one modulo $\alpha$. Apply irrational rotation
on the consecutive dates, whose spacing in $v$ is $\gamma/\sqrt L$.
The same assertion holds uniformly over rectangles in any compact
box by a finite mesh, with either endpoint convention. Any unit
box anywhere contains $O(\sqrt L)$ pairs by direct counting.

Write $H^0_y$ for the pair score. Its sum divided by $\sqrt L$
tends to one uniformly in the site, since
$$
 \frac{1}{\mu}\int_{-\infty}^0\int_\mathbb R
 K_\infty 2^r e^{-v^2/2}\,dv\,dr=1.
$$
The tails are uniformly summable by unit boxes. On a compact box
the lower estimate from §3 costs $o(1)$ in summed unscaled
deficits by the count there. Send the box to infinity and compare
the total masses to obtain
$$
 \sum_{y,t,j}\left|q_y(t,j)-p_y H^0_y(t,j)/\sqrt L\right|=o(1).
                                                                        \tag{5}
$$
This step rederives the total variation precision needed here.

Return to **arbitrary** pair selections $(t_y,j_y)$ with
$r_y(t_y,j_y)\le h$. For $0<\delta<1$ take all shifts with
$|d|\le\delta\sqrt L$ and $0\le\rho<1$. There are
$(2\delta/\alpha+o(1))\sqrt L$ by the same rotation. From (2)–(3)
and the bounded derivative of $\phi$,
$$
 \sqrt L q_y(t_y,j_y)
 \le 2^\rho\sqrt L q_y(t_y+d,j_y+e)+O(\delta)\sum_i u_{yi}+e_y,
 \qquad \sum_y|e_y|=o(1)
$$
simultaneously for these shifts, taking absolute errors and their
supremum site by site. Average over shifts. In the average we may
replace the shifted scaled probabilities by $p_y H^0_y$ with
summed error $o(1)/\delta$ by (5), since the shifted pairs are
distinct at each site and $2^\rho\le2$. Each model term satisfies
$$
 2^\rho H^0_y(t_y+d,j_y+e)
 \le K_\infty 2^{r_y(t_y,j_y)} e^{-v(t_y)^2/2}+O_h(\delta)
$$
by the phase change $-\rho$ and the bounded Gaussian derivative.
Take the upper limit for fixed $\delta$, then send $\delta$ to
zero. Pairs with $r>h$ have zero true mass for large $R$ by the
uniform simple-path estimate in prediction (8). Choosing worst
pairs gives the upper half of (1) for the pair clock.

## 5. All scalar clocks together

Fold a pair score of margin $s=0$ or $h$ onto a scalar reading $n$.
The retained solutions are $(t'-kb,j'+ka)$ for $k\ge0$, with
representative in $(s-Q,s]$. Replacing every Gaussian factor by
the one at $t'$ costs
$$
 O_h\left(\frac{1}{\sqrt L}\sum_{k\ge1} k b\,2^{-kQ}\right)
 =O_h(L^{-1/2})
$$
uniformly since $b\le Q$ and $Q\ge1$. The geometric sum gives
exactly $H^s_{y,C}(n)$.

To transfer the estimates truncate at $r\ge-M$ first. Each reading
uses at most $M+h+2$ such pairs with $r\le h$. The omitted score
is $O(2^{-M})$ uniformly. For the upper estimate, **all** the
omitted true contributions come from starts through
$N_M=\lfloor 2^{-M}N\rfloor$ by positivity in (8). Even if every
site chooses its own clock and reading, their summed scaled mass
is bounded by
$$
 \frac{N_M}{N}\sqrt{\frac{L}{L_M}}\,(K_1+o(1)),\qquad
 L_M=(2/\mu)\log_2(N_M/R),
$$
by prediction (1) for that smaller sample. This is $O(2^{-M})$
in the limit at fixed $M$. Apply the pair bounds, then send $M$
to infinity. This completes (1).

In fact the upper margin can be any $h_R\ge0$ dominating the
uniform correction in prediction (8), with $h_R\to0$. The pair
argument uses only the bound $r\le h_R\le1$ on contributing pairs,
and folding is uniform there. The lower score always uses zero.

## 6. The optimal list curve

On $0\le u<Q$, $v\in\mathbb R$ use area measure $dm=du\,dv/\mu$
and density $s_Q(u,v)=K_Q 2^{-u}e^{-v^2/2}$. Its integral is one.
For $x>0$ take the unique $d>0$ for which
$$
 x=m\{u\ln2+v^2/2\le d\}
  =\frac{4\sqrt2}{3\mu\ln 2}
      \left(d^{3/2}-(d-Q\ln2)_+^{3/2}\right).                       \tag{6}
$$
Integrating the vertical sections gives the formula. Omit the
second term for $Q=\infty$. Let $G_Q(x)$ be the integral of $s_Q$
over this region, and $G_Q(0)=0$. This integrates the largest
$x$ units of density. Its derivative is $K_Q e^{-d}$, with initial
slope $K_Q$. In the pair case $u\ln2$ and $v^2/2$ under this
density are independent gamma variables of shapes $1,1/2$ and
rate one. Thus
$$
 G_\infty(x)=\operatorname{erf}(\sqrt d)-2\sqrt{d/\pi}\,e^{-d}.
$$

For finite $Q$, let $F(d)$ denote the last expression as a function
of $d$, extended by zero for $d\le0$. Subtract the integral on
$u\ge Q$ by translating the phase to obtain
$$
 G_Q(x)=\frac{F(d)-2^{-Q} F(d-Q\ln2)}{1-2^{-Q}}
 \qquad(d\text{ from (6) at period }Q).
$$
For example with $\ell\sim\sqrt L$, the limiting best success
probabilities are about $0.0970$ for both counts together, $0.1939$
for the odd count alone and $0.1455$ for the shortcut date.

Let $B_y(C,\ell)$ be the largest mass covered at $y$ by $\ell$
distinct readings. Let $P_y(C,\ell)$ be the mass obtained by
ordering readings in decreasing $H^0_{y,C}$, with arbitrary ties.
For the pair use only positive scores. They provide infinitely many
candidates and only finitely many exceed any positive threshold.
With either $F=B$ or $F=P$ we propose
$$
 \boxed{\displaystyle
 \sum_y\sup_{C,\,\ell\ge1}
 \frac{|F_y(C,\ell)-p_yG_Q(\ell/\sqrt L)|}{\min(1,\ell/\sqrt L)}
 \longrightarrow0.}                                                  \tag{7}
$$
A single ordering which does not use any trajectory or $p_y$
therefore suffices simultaneously at all list sizes.

**Counting the scores.** For margin $s=0,h$ put $u=s-r$ on the
strip $0\le u<Q$. The entire multiset of positive scores is
$2^s s_Q(u,v)$ on its lattice pairs, each counted once, even
when $a,b$ grow. This representation avoids any need for rotation
rates uniform in the scalar clock. Let $T$ be the sum of the
largest $\ell$ scores divided by $\sqrt L$, and $x=\ell/\sqrt L$.
For each fixed $B_0<\infty$,
$$
 \sup_{y,C,\,0<x\le B_0}\frac{|T-2^s G_Q(x)|}{\min(1,x)}=o(1).
                                                                        \tag{8}
$$
Indeed the normalised counts above height $2^s K_Q e^{-d}$ tend
to (6) uniformly over bounded $d$, all sites and periods. A
finite mesh suffices by §4, since these regions lie in a common
compact box and their boundaries are graphs of parabolas and
straight cuts of uniformly bounded length. Integrate the minimum
of $x$ and the normalised count above each height to get the top
sum. For heights near zero the discarded integral is bounded by
$B_0$ times the discarded height. Away from zero this proves
uniform absolute convergence. For any fixed $\eta>0$ the region
$u\ln 2+v^2/2\le\eta$ has area bounded
below uniformly by the $Q=1$ case. For all sufficiently small $x$
both averages per guess are therefore between $2^s K_Q e^{-\eta}$
and $2^s K_Q$. Send $\eta$ to zero to obtain (8).

**From scores to success.** For $x\le B_0$ sum the lower bound in
(1) over the first $\ell$ readings of the zero-margin ordering.
For the upper bound sum over a best list and dominate its upper
scores by the top $\ell$ at margin $h$. Each sitewise envelope
error after normalisation is multiplied by at most $\max(1,B_0)$.
By (8) and $P\le B$ this sandwiches both masses between $p_yG_Q(x)$
and $2^h p_yG_Q(x)$ up to negligible normalised errors in the
stated norm. Use $G_Q(x)\le\min(1,K_1x)$ and send $h$ to zero.
Finally $G_Q(B_0)\to1$ uniformly in $Q$ as $B_0\to\infty$, since
the threshold $d$ is at least that for $Q=\infty$ and all
densities are bounded by $2s_\infty$ on the half-plane. Use
monotonicity from $\lfloor B_0\sqrt L\rfloor$ and the trivial
upper bound $p_y$ to finish (7).

The formula for $x$ bounded away from zero could also be obtained
by projecting a joint total variation law of the precision of (5).
The scaled local bounds matter when the selected lists can be
arbitrarily short. In particular (7) specifies an explicit ordering
even for one guess. This differs from guessing odd counts when the
date is supplied. See [the comparison with L15801](NOVELTY.md).


## 7. Author checks and review points

[Check](profile.py) · [Output](profile.txt). Run python3 -IB profile.py.
On four finite samples, all 7,236 nonpositive-phase cells retained
their counts when the sample doubled, including two at exact equality.
There were 44 positive-phase cells with hits in the smaller sample.
The program also checks 36,400 scalar representatives in exact
arithmetic. Numerical integration of (6) and of the density gave
absolute errors below $10^{-6}$ against the formulas at 25 parameter
pairs. The lattice comparison uses the proposed model alone. Neither
it nor the small trajectory samples test the asymptotic error in (1).

Check the simultaneous shift error in (3), the equality case of
(2) used for (4), the change of sample at $r=0$, the distinctness
needed to average (5), and the uniformity in $Q$ and small $x$ in
(8). No lower bound is claimed for a specified rare site's
conditional probability. No claim of priority is made for (5)
or for macroscopic lists.
