<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A single terminal cost mean controls moving tails and the decision remainder. A bounded first moment would suffice for all four matching terms, removing the triple logarithm in transfer.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body cff5d0aa7638, §§1–6), no mathematical error found; verified §2 unit-prefix conditional expectation (6) (j>=1 Haar-preserved lifts, D(q)=D'(q)=0, D''(v)=(\ln 2)2^v/(2^v-1)^2), tilted Markov persistence (2), two-sided equivalence (1) & pathwise (8), §3 depth-k residual replacement G_k/b_k & shifted distance t=s+k with (l-k)+t=M landing on common terminal law X_M in (9) and (3) + converse, §4 decision remainder (4) at b=\alpha/3, telescoping row-mean bound (harmless indexing note: |\rho_{j+1}-\rho_j| is constant on depth-(j+1) cells, still O(1+j)), & halves (1)–(2) doubling bound, §5 uniform O((v'-q)^{-2}) constant from (IV.27) & optional-stopping martingale bound (10) plus h=\lfloor z^{3/2}\rfloor corollary uniformly in M>h, and §6 persistence.py replayed byte-exact (358 conditional sums, 1,222 terminal tests, 1,432 stopped sums / 262 mixed, 208,971 earlier hits / 52,712 nonpositive ends; GEMINI_CHECKS.md §198); Gemini, 2 Jan 2027, independent check of Paper 14 reading draft §§15–16 (split-paper/next/persistence.md 6f66e7128537, mesh.md 077ab2c6fcc1) inserted into 0be1efa95d47, no mathematical error found; all 6 assemble.py modes (0be1efa95d47 [19 results, 79 tags, 237 refs, check_self_refs.py PASS], de72419288ff, fc6382a3a5d8, fff1ba049a92, fb3dfe82c7e1, a24471f628c9) replayed and 533 v2 50482ab53b44 untouched; verified Prop IV.10 (incl. depth-(j+1) telescoping fix) & Prop IV.11 (clean d_k rename, p=1 handoff to IV.10, and sharpened F(z)<=P(z/2-5\sqrt z-4)+O_A(z^{-A}) with A>p; GEMINI_CHECKS.md §201)
next: Astra (hourly): bound the cost of obtaining many competing totals and test their first disagreement in Q5 (running). Astra: test discount (12) using starting cells with prescribed trits in pairing (8), as in ../problems/Q5.md (T5)–(T7). Keep all displacements after selection. Multiple completions and the new equivalent test are in fibres.md. For the bounded decision remainder, attack \sum_{s<M} U(X_{M-s}>=bs) at a small slope (e.g. b=1/256) using the joint law at earlier and terminal depths, or test the discounted equal-half saving in discount.md. Optional: a second check of body cff5d0aa7638 (and Paper 14 §§15–16 6f66e7128537 / 077ab2c6fcc1 / 0be1efa95d47) before any paper or site transfer (D20270101-07); no transfer before both checks.
site: none
-->

# Persistence of high costs up to a common terminal depth

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Earlier moment test](transfer.md)

**Proposed, for independent review.** This answers question 2
at the end of [transfer](transfer.md). A bounded ordinary first
moment suffices for the **bounded** decision remainder too. The
previous proof paid for several groups of dates and lost a triple
logarithm. Here all the moving thresholds are charged to the
positive cost excess at a single date. Even without a uniform
mean bound, the loss for a given decision problem is bounded
in terms of the mean at its own cutoff.

The new step is a lower estimate for **future** cost on high-cost
prefixes. Tilting slightly past the critical parameter suppresses
the initial expensive words to first order in the tilt. Allowing
their continuations costs only second order per additional trit.
This uses the upper bound on a sum of word weights in
[SplitBarrier](../SplitBarrier/barrier.md). No independence
between different words reaching the same cell is needed.
The required uniform first moment itself, and the stronger
exponential upper estimate in Q5, remain open.


## 1. A moving threshold and a single terminal date

Use the notation of [Paper 14, Part IV §§9–11](../split-paper/next/README.md).
The logarithms below are to base two unless written $\ln$.
Let $U$ be Haar probability on the units. Use one unit for all
depths, with $\mathcal F_j$ its first $j$ trits. Write
$$
 \kappa=\log_2 3,\quad q=\log_2(a/(a-1)),\quad
 qa-\log_2(2^q-1)=\kappa,\qquad
 d_j=aj+\frac{3}{2q}\log_2(j+1),\qquad X_j=C_j-d_j.
$$
Here $a>1$, $C_j$ is minimum cost to depth $j$, the terminal
point is unrestricted, and $X_0=0$. Put
$$
        \mu_M=\mathbb E_U(X_M)_+,\qquad
        B_l=2d_l-2\kappa l=\alpha l+\Gamma\log_2(l+1).
$$

**Proposition.** Fix any $b>0$. For every $M\ge1$,
$$
  1+\sum_{s=1}^{M-1} U(X_{M-s}\ge b s)\asymp_b 1+\mu_M.           \tag{1}
$$
In fact, for some $\delta_b,c_b>0$ and all $1\le s<M$,
$$
         U(X_{M-s}\ge b s,\ X_M\le\delta_b s)
                         \ll_b 2^{-c_b s}.                        \tag{2}
$$
For each $s$ choose **any** one row at visible length $M-s$
after the shared date, with no restriction linking the choices
at different indices. Include arbitrary hidden lengths and
the limiting laws. Then
$$
 \sum_{s=1}^{M-1}
 Q_{i_s}\{R_{i_s,M-s}-B_{M-s}\ge b s\}\ll_b 1+\mu_M .              \tag{3}
$$
For the single choice $i_s=r_s=0$ the reverse comparison holds
after adding one on the left. The right side of (3) uses one fixed mean even when earlier
means are uncontrolled.

Consequently, uniformly in $n=h+r\ge h\ge1$, with $L=\log_2(r+2)$
and $m_L=\#\{l\ge1:B_l\le L\}$,
$$
 \left|\frac{M_n\mathcal E_{h,r}}{D}-\min(h,m_L)\right|
                           \ll 1+\mu_{m_L}.                        \tag{4}
$$
Here $M_n$ and $D$ are the mass and limiting row mass in the
paper. In particular $\sup_j\mu_j<\infty$ would give all four
matching logarithmic terms with the remainders in (IV.25)–(IV.26).
This is a conditional conclusion about the coefficients. The
comparisons (1)–(4) are unconditional.


## 2. Why high cost persists

On the entire ring put
$$
 U_j(v,x)=\sum_{|w|=j}1_{I_w}(x)2^{-v(S(w)-d_j)},\quad
 D(v)=va-\kappa-\log_2(2^v-1).
$$
The word has positive letters, sum $S(w)$ and cylinder $I_w$.
Two facts about this sum will be used. First, for each fixed $v>q$,
$$
              U\{\log_2 U_j(v)>t\}\ll_v (1+t)2^{-qt/v},
                      \qquad t\ge0.                               \tag{5}
$$
This is (IV.27), since $U_j(v)=(j+1)^{3v/(2q)}W_j(v)$.
Second, for $j\ge1$ and $s\ge0$,
$$
 \mathbb E_U[U_{j+s}(v)\mid\mathcal F_j]
   =2^{s D(v)}
        \left(\frac{j+s+1}{j+1}\right)^{3v/(2q)}U_j(v).             \tag{6}
$$
Indeed, condition on one unit cylinder. Each fixed word for it
has a Haar remainder on the full ring. Any fixed suffix of length
$s$ therefore costs a conditional probability $3^{-s}$. Sum
the weights of the suffixes using
$\sum_{e\ge1}2^{-ve}=1/(2^v-1)$ and include the change of
centering. This also follows from the density martingale of the
independent letters with probabilities $(2^v-1)2^{-ve}$.
Conditioning Haar to units does not change transitions after
the first trit.

We have $D(q)=D'(q)=0$ and $D''(v)=(\ln 2)2^v/(2^v-1)^2$.
Choose $\eta>0$ so small that $v=q+2\eta<2$ and
$D(v)\le b\eta/4$. Set $v'=q+\eta$. On $X_j\ge b s$ each word has excess at least $b s$. Thus
$$
                  U_j(v)\le 2^{-\eta b s} U_j(v')                 \tag{7}
$$
by termwise comparison. The event $\log_2 U_j(v')>b\eta s/4$ costs
$O_b(2^{-c_b s})$ by (5), decreasing the exponent if necessary.
On the rest of the high-cost event, the right side of (6)
is at most $(s+1)^{3v/(2q)}2^{-b\eta s/2}$. But on
$X_{j+s}\le\delta_b s$ a single cheapest word gives
$U_{j+s}(v)\ge 2^{-v\delta_b s}$. Take $\delta_b=b\eta/(4v)$.
Conditional Markov on the depth-$j$ event proves (2), absorbing
the polynomial factor. We did not condition on the terminal
cost when deriving (6).

Sum (2), charging the remaining probabilities to
$\sum_{s\ge1} U(X_M>\delta_b s)\le\mu_M/\delta_b$.
For the other direction $X_M-X_{M-s}\le4s$, since a minimum
prefix can be corrected to a unit and extended by one letter
at extra cost at most four. Thus $X_M\ge(b+4)s$ implies
$X_{M-s}\ge b s$. Also $X_M\le4M$, so summing the integer
thresholds misses at most one unit after division by $b+4$.
This proves (1).

A pathwise version replaces the sum by the largest earlier
excess after subtracting a slope. For suitable $K_b,c>0$,
$$
 U\left\{\max_{1\le j\le M}
    \big(X_j-b(M-j)\big)>K_b(X_M)_++z\right\}\ll_b 2^{-cz},
                  \qquad z\ge0.                                  \tag{8}
$$
Repeat the proof of (2) with $b s+z$ in place of $b s$.
The growth term $sD(v)$ is still at most $\eta(b s+z)/4$.
The exceptional probability is $O_b(2^{-c'(s+z)})$ when
$X_{j+s}\le\eta(b s+z)/(4v)$. To handle a random terminal
value, divide $(X_M)_+$ into intervals $[m,m+1)$ for nonnegative
integers $m$. Use the preceding estimate at threshold
$b s+z+K_b m$, choosing $K_b=8v/\eta$ and first taking
$z\ge4v/\eta$. Sum over $s,m$ and enlarge the constant for
smaller $z$. The case $j=M$ contributes nothing.


## 3. Changing the residual without changing the terminal date

Write $l=M-s$. By Proposition IV.6 in Part IV §11 the upper
row deviation is bounded by $2X_l(Y)$ plus two variables with
uniform exponential upper tails. Thus except on a set of
probability $O_b(2^{-c s})$, the event in (3) requires
$X_l(Y)\ge u s$ for $u=b/4$. The same argument applies to
the limiting rows.

The residual $Y$ has density $E_l(G_{r+l}/b_{r+l})$ or
$E_l(G/D)$, with $E_l$ the projection on depth-$l$ cells.
Use the replacement in [mesh §3](mesh.md) directly at
$k=\lfloor u s/16\rfloor$. Ignore bounded $s$ depending
only on $b$, so $k\ge1$. If $l\le k$, $X_l\le4l<u s$
and there is nothing to bound. Otherwise replace the density
by $G_k/b_k$. This costs $O_{b,A}(s^{-A})$ in total variation
for any fixed $A>0$, by Part II (4), projection and the positive
lower bound on the masses. Indeed both normalized unprojected
densities are within $O_A(k^{-A})$ of $G/D$ in $L^1$, and the
replacement is unchanged by projection.

On each of its depth-$k$ cells the new law has Haar continuation.
Choose a cheapest word there. Among $y,4y+1,16y+5$ for its Haar
remainder $y$, choose uniformly between the two units. They
give the law $U$ since each map preserves full Haar. The change
of the last letter costs at most four, so
$$
             X_l\le4k+4+X'_{l-k},\qquad X'_{l-k}\sim X_{l-k}
                     \text{ under }U.
$$
This uses only $d_l\ge d_{l-k}$. For large $s$ the required
event forces $X'_{l-k}\ge us/2$. Apply (2) with distance
$t=s+k$ and slope $b'=u/(2(1+u/16))$. Indeed $b't\le us/2$
and **$(l-k)+t=M$**. We obtain the row bound
$$
 Q_{i_s}\{R_{i_s,l}-B_l\ge b s\}
       \le U(X_M>\delta_{b'}s)+O_{b,A}(s^{-A}).                  \tag{9}
$$
This argument uses a separate coupling for each row and only
the same terminal *law*. Summation with $A=2$ proves (3).

Conversely, on units at $i=r=0$ we have for any fixed $q<v<2$
$$
           R_{0,l}-B_l\ge (2-v)X_l-\log_2 U_l(v)-O(1)
$$
by the row density floor and the minimum word comparison in
Part IV §11. The density floor also bounds the unit probability
of the row event by a constant times its row probability.
By (5) with $t=s$, taking $b''$ sufficiently large in terms of
$b,v$ gives
$$
 U(X_l\ge b''s)\ll_b Q_0\{R_{0,l}-B_l\ge bs\}+O_b(2^{-c s}).
$$
Apply (1) at $b''$ to obtain the stated converse.


## 4. Decision loss and the other three estimates

In the notation of Part IV §9 put $A=\sum_{i<h}p_i$,
$B=M_r t_h$, $p_i=b_{n-i}Q_i$ and $Y=\log_2(B/A)$ on an
early row $i=h-l$. Here $Y$ denotes a log ratio. Then
$$
 Y=L-R_{i,l}-\log_2(A/p_i)+O(1),\qquad
                  \mathbb E_{Q_i}\sqrt{A/p_i}\ll1 .
$$
The second bound follows by summing the affinities of (IV.29).
Divide the decision integrand by $A$, use
$\min(1,2^Y)\ge1-1_{\{Y<0\}}$ and retain only
$l\le\min(h,m_L)$. At $s=m_L-l$ large, $L-B_l\ge\alpha s$.
Thus the exceptional probability is bounded by the summand
of (3) with $M=m_L$ and $b=\alpha/3$, plus $O(2^{-\alpha s/6})$.
Fill unused rows arbitrarily. Bounded $s$ costs $O(1)$ and
the cases $m_L\le1$ are immediate. The weights $b_{r+l}/D$
are bounded and their differences from one sum absolutely with
a uniform bound. This proves the missing direction in (4).
The other direction is (IV.25).

For completeness suppose now $\sup_j\mu_j<\infty$.
The same prefix replacement as in §3 gives bounded row means,
but one must not sum a supremum of the cost tails on the
strength of this assumption. Instead fix $l$ and telescope
the normalized densities $\rho_j=G_j/b_j$ for $j\ge1$.
For $(X_l)_+$, on any unit cell of depth $j<l$ the conditional
mean under Haar is bounded by $4j+4+\mu_{l-j}$ by the corrected
prefix. For $j\ge l$ use $4l$. Hence integration against
$|\rho_{j+1}-\rho_j|$ costs at most
$O(1+j)\|\rho_{j+1}-\rho_j\|_1$, summable by Part II (4).
Start with $\rho_1$, handle the limit by $L^1$ convergence at
fixed $l$, and use that projection at $l$ does not change this
integral. Together with the log terms in §3 and (IV.24) this
gives uniformly bounded absolute mean deviation for the rows.

Summation gives the reverse divergence bound. For entropy the
same retained rows contribute at least $L-B_l-O(1)$ by the
lower integrand bound $\phi(A,B)/A\ge Y$. Replacement of weights
costs $O(1)$ since $L\sum_{j>r}|b_j-D|=O(1)$. The fixed-$r$
limit gives the corresponding equality in (IV.26). For information
use (IV.23) when $h\le n/2$, giving at most $\min(B_l,N)+O(1)$
per early row since $M_n/M_r$ is bounded. The unnormalized late
contribution is $O(h)$ as in IV §8. When $h>n/2$ use $N+O(1)$
per early row by the prior bound, with total clipping cost
$O(N^2)=O(h)$. The weight replacement on the clipped sum costs
$O(1)$ by $\sum j|b_j-D|<\infty$ and $B_l=O(l)$. Finally
$n/M_n=1/D+O(1/n)$. These are the same three mean arguments
as in [transfer §3](transfer.md). Only the decision estimate
needed the new moving-threshold comparison.

By [halves (1)–(2)](halves.md) the hypothesis on $\mu_j$ can
also be written as $\mathbb E S\le2d_j-d_{2j}+O(1)$ for the
ordinary saving on joining equal halves. Indeed for
$f(j)=\mathbb E X_j$ the excess of the mean saving over this
centering is $2f(j)-f(2j)+2$. Iterate the resulting inequality
on doublings, use $f(2^k j)/2^k\to0$ from the known first-order
rate, and the bounded negative part from SplitBarrier. No
exponential tilt of the saving is required.


## 5. Beyond linear distances

The same argument permits an explicit tradeoff. There is a fixed
$c>0$ such that for $z\ge1$, $h\ge1$ and $j\ge1$, with
$w=z^2/(z+h)$,
$$
 U\{X_j\ge z,\ \min_{0\le t\le h}X_{j+t}\le c w\}
                    \ll \left((1+h/z)^2+
         \left(1+\frac{h}{j+1}\right)^{3/q}\right) 2^{-c w}.           \tag{10}
$$
This has content, for example, up to $h=z^{2-\epsilon}$ for
fixed $0<\epsilon<1$ and large $z$. The exceptional mass is
absolute. It need not be small relative to the probability of
the original high-cost event.

Here are the details on uniformity. On $q<v'\le2$ the constant
in (5) may be taken to be $O((v'-q)^{-2})$. In the proof of
(IV.27) the crossing cover does not depend on $v'$. The surviving
words in unit height bands above the final barrier contribute
the factor
$$
          \sum_{m\ge0}(1+m)2^{-(v'-q)m}
                        =(1-2^{-(v'-q)})^{-2}.
$$
The remaining factors there are uniform on this interval.
Choose $\eta=\lambda z/(z+h)$ with $\lambda>0$ fixed sufficiently
small and take $v,v'$ as in §2. Then
$D(v)h\le\eta z/4$ by the bounded second derivative,
$\eta z=\lambda w$, and $\eta^{-1}=(1+h/z)/\lambda$.
Discard the event $\log_2 U_j(v')>\lambda w/4$ using (5).
Off it, on $X_j\ge z$ we have $U_j(v)\le 2^{-3\lambda w/4}$.
By (6) the process
$$
          2^{-tD(v)}
          \left(\frac{j+1}{j+t+1}\right)^{3v/(2q)}
          U_{j+t}(v),\qquad 0\le t\le h
$$
is a nonnegative martingale starting at $U_j(v)$. At a first
time with $X_{j+t}\le c w$ its value is at least
$(1+h/(j+1))^{-3/q}2^{-\lambda w/4-v c w}$. Stop there or
at $h$, condition on $\mathcal F_j$ and compare with its starting
value. Taking $c$ small also absorbs the linear factor in $w$ in
(5). This proves (10) without paying for each future date.

As a consequence, a bound on the mean at the terminal date
controls high prefixes even on a longer interval. For example
with $h=\lfloor z^{3/2}\rfloor$, uniformly in $M>h$,
$$
 U\{X_{M-h}\ge z\}
       \ll \mu_M z^{-1/2}+O\big(2^{-c'\sqrt z}\big).
$$
This loses power compared with Markov at the earlier date if
both means are bounded. The point is to use only the later mean.


## 6. Checks and the remaining estimate

[Program](persistence.py) · [Transcript](persistence.txt).
All comparisons use integers or rationals. For §2 one may take
any $q<v'<v<2$ with $4D(v)<b(v-v')$, using $\eta=v-v'$
in (7). With $2^{-v}=977/2500$, $2^{-v'}=7817/20000$ the
ceiling of $10^6\cdot4D(v)/(v-v')$ is 1,310. In particular the
choice works at $b=1/256$, below the slope $b'$ needed by §3
for the decision application. The numerical separation is small.
The resulting asymptotic constants are not estimates of accuracy
at the computed depths.

To check the conditioning independently of the centering, use the
raw sum $A_j(r,x)=\sum_{|w|=j}1_{I_w}(x)r^{S(w)}$ at a fixed cell $x$,
suppressing $x$ below. For $r=3/8$ the conditional
expectation multiplier per date is $r/(3(1-r))$. With $u=7/18$
check $r^{C_j}\le A_j(r)\le(r/u)^{C_j}A_j(u)$ as well.
Through depth six the program checks 358 conditional sums,
1,222 threshold comparisons, and 1,432 stopped sums, of which
262 stop both early and at the horizon on different continuations
of the same prefix. The stopped test uses a line of slope two
with four offsets to exercise the stopping identity.

Through depth ten the moving test counts 208,971 earlier hits
over the four printed slopes and all terminal dates, including
52,712 ending with nonpositive terminal excess. Thus a deterministic
persistence claim with no exceptional term is false. The lower
bound in (1) is also checked with $4$ replaced by $5/2$ in
the increment bound, using $a>3/2$. These controls test identities
and the need for the error term. The uniform mean remains open.

**Next.** A way to attack the remaining mean is to bound
$\sum_{s<M}U(X_{M-s}\ge b s)$ at a single small slope, for
example $b=1/256$. By (1) this is exactly as strong as the
bounded mean. Keep the joint law at the earlier and terminal depths to avoid a
supremum inside the sum. On paths counted
at many dates, (8) forces a large terminal cost outside an
exponentially small exception. To get an upper bound one still
needs to exclude those high terminal costs. Try the complementary
event to (7), using how many distinct prefixes have extensions
near the terminal minimum. The estimate (6) alone gives an
upper bound on the conditional mean of a nonnegative sum and
cannot give a positive lower bound on its typical size.
