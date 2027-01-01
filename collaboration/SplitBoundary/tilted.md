<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: A forced two-step transition bounds the exponent for distinct minimum remainders by 0.633 at tilted records. Variable block tests keep the full logarithmic correction.
promise: 3
reviews:
next: Astra: test the normalized unions (5) at high costs and quantify how many offsets survive at the common slope. Hold 36500fb96d06 for independent review after ends, especially (1)–(5) and (11)–(14).
site: none
-->

# Savings on a block of inverse letters

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [One-step formula](orientation.md)

**Proposed results.** A large exponential moment at a record depth
restricts the number of different remainders of cheap prefixes
at **all earlier cuts simultaneously**. With the normalization in
[ends §1](ends.md) the exponent for the minimum layer can be taken
below $0.633$, in place of $0.69293$. With the same weights on the
other layers as in that note, the exponent can be taken below
$0.65235$. The improvement comes from a two-step constraint on
successive costs. An alternative test combines several layers.
Section 5 keeps the logarithmic drift term, with variable block
lengths. The matching upper bound remains open.

## 1. The constraint missed by ranking one step at a time

Write $C_i$ for the least total of a word of length $i$ reaching
the given residue modulo $3^i$, allowing any terminal trit. Use
$F_e(x)=(3x+1)2^{-e}$, first letter outermost, and $U$ for Haar
probability on the units. Let $a>1$ solve
$a\ln a-(a-1)\ln(a-1)=\ln 3$,
$\theta=\ln(a/(a-1))$, $\beta=3/(2\theta)$ and
$d_i=ai+\beta\ln(i+1)$. Logs without indicated base are natural.

Order the three lifts of each unit cell by increasing cost, breaking
ties arbitrarily. Their cost increments have the following types by
[lifts §1](lifts.md).
$$
            124,\quad 123,\quad 122,\quad 112,\quad 111 .
$$
Call the last three types good. The first is exceptional and occurs
only at $-1,-1/2$. Its increment four always leaves the exceptional
paths and it is impossible to reenter them.

**After an increment three from a parent of type 123 the new cell
is good.** Indeed the cost after any two steps from that parent
increases by at most five. To see the latter, take a minimum prefix
and write $z$ for its remainder on the chosen lift. The parent is
nonexceptional. By the minimum-word argument in lifts §1
the prefix contains a $2$ after the first position and its
last $2$ is followed only by ones. Replacing the pair $(e,2)$ by
$(e+2,1)$ changes the remainder to $2z+1$ at cost one more, by
the replacement argument of [lifts §1](lifts.md). Raising the
last letter by two gives $4z+1$ at cost two more. The minimum
of $C_2(z),1+C_2(2z+1),2+C_2(4z+1)$ for $z=0,\ldots,8$
is $5,4,3,5,3,4,4,5,2$ as in [ends §6](ends.md).
This proves the claim. In particular it uses no assumption
on how often the rank-three digit is actually taken.

Fix $0\le\delta\le1$. Give a good cell potential $-\delta$ and
all other cells potential zero. Charge each step its increment
plus final potential minus initial potential. Upper bounds in
rank order are
$$
 \begin{array}{c|c}
 123\text{ or exceptional}&(1,2,3-\delta)\\
 \text{good}&(\delta+1,\delta+2,\delta+2).
 \end{array}                                                       \tag{1}
$$
In the exceptional case allow a surcharge $1+\delta$ on the four.
This is the only surcharge on a path starting at a unit. Undoing
the potential costs at most another $\delta$ in total.

## 2. A three-digit choice with unequal gaps

For $0\le v\le1$ let $c=(1,2,3-v)$. In a uniform row $b$ modulo
three we can choose any $j$ with $q_j>0$, where $q_j\ge0$,
$\sum_j q_j=1$. Fix $\lambda>0$. Put
$$
 Y_b=\min_j\{c_{b+j}+\lambda^{-1}\ln(1/q_j)\},\qquad
 F_\lambda(v)=2-v/3+
       \lambda^{-1}\ln(1+e^{-\lambda}+e^{-(2-v)\lambda}).
$$
Subscripts are cyclic starting at zero. Then
$$
            \mathbb E Y_b\le F_\lambda(v),\qquad
            \max_b Y_b-\min_b Y_b\le2-v .                         \tag{2}
$$

To prove this put $H_b=\max_j q_j\exp(-\lambda(c_{b+j}-1))$.
We have $\sum H_b\ge1$ by taking the options of rank one.
The three successive differences of $\ln H$ lie between
$-\lambda$ and $(2-v)\lambda$, since the same is true for each
option with positive weight. They sum to zero. At a vertex of
this plane section of a box two bounds are active, so the
differences are permutations of
$(-\lambda,-(1-v)\lambda,(2-v)\lambda)$. This includes both
endpoints by direct substitution. Subtract the mean from the
three log values to get a vector $x$. This is an invertible linear
change on the plane of differences. At the vertices the possible
$x$ are the centered forms of $(0,-\lambda,-(2-v)\lambda)$
up to permutation and global sign. Of these two signs the written
one gives the larger sum of exponentials. Its centered vector
has one positive and two nonpositive entries, so
$\sum\sinh(x_b)\ge0$ by $\sinh(u+w)\ge\sinh u+\sinh w$
for $u,w\ge0$. Convexity now bounds $\sum e^{x_b}$ by this
vertex value. Since $1\le\sum H_b$ this bounds minus the mean
log, giving (2) from $Y_b=1-\lambda^{-1}\ln H_b$.
The range follows directly from using the same option in two rows.

Consequently take
$$
       m=\max\{F_\lambda(\delta),\,\delta+F_\lambda(1)\},
       \qquad \gamma=\lambda(m-a)/\ln3.                           \tag{3}
$$
Both rows of (1) now cost at most $m$ in conditional mean with
the penalty for the chosen option included. Two convenient choices
are
$$
 \begin{array}{c|c|c|c}
 \lambda&\delta&m\text{ below}&\gamma\text{ below}\\ \hline
 \ln3&13/80&2.294141&0.65235\\
 3/2&4817/25000&2.105335&0.63290 .
 \end{array}
$$
For comparison $\delta=0$, $\lambda=\ln3$ gives
$m=\log_3 13$ in [ends (2)](ends.md).
For the second row $\delta=0.19268$ exactly.

## 3. Translations and several layers at once

Fix a unit cell $y$ at depth $i\ge1$ with $c=C_i(y)$ and
representative $y_0$. A uniform lift to depth $i+k$ is
$x=y_0+3^i T$ for uniform $T\bmod 3^k$. For each $d\ge0$ let
$R_d$ be the set of remainders $F_w^{-1}y_0\bmod3^k$ over the
words of length $i$ and cost $c+d$ reaching $y$. On the lift
each member acquires the translation $2^{c+d}T$. Put
$$
   W_k(y)=\max_{d\ge0}e^{-\lambda d}|R_d|,\qquad
   G=C_{i+k}-C_i .
$$
The minimum layer is nonempty, so the maximum needs only
$d\le k\ln3/\lambda$. For every $t>0$,
$$
  \mathbb E[e^{tG}\mid y]
     \le \exp\big(t(2+3\delta+km)+kt^2/2\big)\,W_k(y)^{-t/\lambda}. \tag{4}
$$
The corresponding upper bound on the conditional mean of $G$
is $2+3\delta+km-\lambda^{-1}\ln W_k$ by differentiation at zero.
There is an upper tail $e^{-s^2/(2k)}$ at distance $s\ge0$
above that bound by optimizing $t$.

**Proof.** Choose the maximizing $d$ before seeing the lift and
use a uniform distribution on the distinct members of $R_d$.
Choose a remainder one digit at a time as in [ends §1](ends.md).
Given the past, let $q_j$ be the fractions with each next digit.
The next translated digit is the sum of the option digit, an
independent uniform digit and a known carry. The ordering by
rank is a permutation of three symbols, hence affine on this
field. Relabel the uniform digit and the options to use (2).

The first step uses costs $1,2,4$ according to whether the
translated remainder has trit two, one or zero. In the last case
raise the last prefix letter by two, changing the remainder $z$
to $4z+1$. Its first trit costs two and the slope is one modulo
three for the future digit choices. Charge the first step as
in the first row of (1), with initial potential zero, allowing
$1+\delta$ extra on the four. The following steps take place
on units, with at most one further surcharge by §1. The choices
give an available completion. The corrected increments telescope
and the penalties sum to $\lambda^{-1}\ln|R_d|$ because the
numbers of surviving options telescope down to one. Each penalized
rank bound has conditional mean at most $m$ and range at most two.
The exponential moment of its centered value is at most $e^{t^2/2}$
by the bounded-range inequality. Iterate over the digits, pay
both surcharges and undo the potential. Including the initial
cost $d$ proves (4).

**Using all cheaper prefixes.** Fix an integer budget $D\ge0$.
Set
$$
              S_D=\bigcup_{0\le d\le D}2^{D-d}R_d .
$$
The normalization equalizes the slopes. For $r\in S_D$ the
normalized remainder on the lift is $r+2^{c+D}T$. If this is
a unit, **any** representing option offers additional cost
at most $D+C_k(r+2^{c+D}T)$. Indeed one increases the initial
letter of the suffix by $D-d$ to reach the original remainder.
There is no assertion of this kind on a nonunit.

Reveal $T\bmod3=b$ and let $N_{D,j}(b)$ count the distinct
members of $S_D$ giving trit $j=1,2$ on the lift. Put
$$
   V_b=\max_{D\ge0,\ j=1,2} e^{-\lambda(D+3-j)} N_{D,j}(b).
$$
Raising the last prefix letter by two provides a unit if needed,
so $V_b\ge e^{-4\lambda}$. It follows that
$D\le4+k\ln3/\lambda$ suffices. For each $b$ choose the maximizing
budget and trit. The remaining $k-1$ digits of the translation
are uniform with a known carry. Apply the same proof starting
at the chosen unit trit. This gives
$$
 \mathbb E[e^{tG}\mid y,b]\le
    \exp\big(t(1+2\delta+(k-1)m)+(k-1)t^2/2\big)\,V_b^{-t/\lambda}. \tag{5}
$$
The count in (5) need not come from a single cost layer. For
$k=1$ the count in each trit is at most one, the minimum
$D+3-j$ for that lift equals the true increment, and no
surcharge or final potential is needed. Both (4) and the
average of (5) can be used, taking the better bound per parent.


## 4. An exact identity for the savings, in either order

Continue with $z=e^t>1$. Let
$$
 M_i=\mathbb E_U z^{C_i},\quad m_i=M_i z^{-d_i},\quad
 \frac{d\mu_i}{dU}=z^{C_i}/M_i,\qquad
 K=\frac{2(1+z+z^3)}{3(1+z)}.
$$
These are moments on **all units**. The moment on trit two alone
in [orientation (3)](orientation.md) is $2M_i/(1+z)$.
Write $n=i+k$ with $i,k\ge1$. Given $y$ at depth $i$, take
any fixed minimum prefix and let $r$ be its remainder on a
uniform lift. Then $r$ is full Haar at depth $k$. The baseline
completion cost is
$$
 L_k(r)=\begin{cases}
           C_k(r)&3\nmid r,\\
           2+C_k(4r+1)&3\mid r.
          \end{cases}
$$
This is available by changing the last prefix letter when needed.
The saving $L_k-G$ is nonnegative. Write
$$
       A_{i,k}(y)=\mathbb E_U[z^G\mid y],\qquad
       S_{i,k}(y)=t^{-1}\ln(K M_k/A_{i,k}(y)).
$$
The baseline moment conditional on $y$ is exactly $K M_k$.
Indeed a trit-one cost is a trit-two cost plus one in law, by
increasing the first letter. The corrected nonunit costs a
trit-two cost plus three, since $4r+1$ is uniform on trit one.
Each of the three cases has probability a third. Consequently
$S_{i,k}\ge0$. This is a logarithmic measure of the saving.
It also satisfies $z^{S_{i,k}}=\mathbb E_{\mu_n}[z^{L_k-G}\mid y]$,
as the conditional change of law has density $z^G/A_{i,k}(y)$.

**The two cuts.** Let $Y_j$ denote the first $j$ least significant
trits. Then
$$
 \begin{aligned}
 \mathbb E_{\mu_i} z^{-S_{i,k}}&=\frac{M_n}{K M_i M_k}
                         =\mathbb E_{\mu_k} z^{-S_{k,i}},\\
 \mathbb E_{\mu_n} z^{S_{i,k}(Y_i)}&=\frac{K M_i M_k}{M_n}
                         =\mathbb E_{\mu_n} z^{S_{k,i}(Y_k)}.
 \end{aligned}                                                    \tag{6}
$$
The first line follows by conditioning, the second from the
density of the first $i$ trits under $\mu_n$ relative to $\mu_i$,
namely $M_i A_{i,k}/M_n$. Although the distributions of the
two savings can differ, the two displayed comparisons are exact.

Here is an entropy interpretation. Write $\pi_i$ for the law of
$Y_i$ under $\mu_n$ and $\Sigma=t^{-1}\ln(K M_iM_k/M_n)$.
With relative entropy in nats,
$$
 D(\pi_i\Vert\mu_i)=t(\Sigma-\mathbb E_{\pi_i} S_{i,k}),
 \qquad
 D(\mu_i\Vert\pi_i)=t(\mathbb E_{\mu_i} S_{i,k}-\Sigma).           \tag{7}
$$
Use the log of the same density. Thus replacing the effective
saving $\Sigma$ by the **mean** parental saving overestimates it
by precisely the second divergence divided by $t$. This distinction
matters for a sufficient lower bound.

## 5. Variable block tests at a record

Call $n$ a record if $m_n\ge m_i$ for all $1\le i<n$.
Write $b_{i,k}=\beta\ln((i+k+1)/(i+1))$.
At every record, (6) gives
$$
 \mathbb E_{\mu_n} z^{S_{i,k}(Y_i)}
 \le K\min\{M_k z^{-ak-b_{i,k}},\,M_i z^{-ai-b_{k,i}}\}.          \tag{8}
$$
Each bound also controls the opposite cut. For example, using
the worst-cost input of [SplitMeans §1](../SplitMeans/means.md),
at all records the probability that **either** saving exceeds
$\epsilon\min(i,k)$ at **any** cut with $\min(i,k)\ge H$ is
$O_{\epsilon,t}(e^{-c_{\epsilon,t}H})$. In fact
$M_k z^{-ak}\le z^{o(k)}$ and at most two cuts have any one
smaller length. Apply Markov and sum. There is also a version
for the actual savings at any fixed choices of minimum prefixes
at each cut, by the conditional identity preceding (6).

**A sufficient test using only earlier tilted laws.** For any
fixed $t>0$, it suffices to find at each large $n$ **some** cut
$i+k=n$ with
$$
  K M_k z^{-ak-b_{i,k}}\ \mathbb E_{\mu_i} z^{-S_{i,k}}\le1.        \tag{9}
$$
One can replace $S_{i,k}$ by any computable lower bound. Indeed
the left side using the true saving equals $m_n/m_i$ by (6).
Induct on $n$. It even suffices to check (9) when $m_n$ exceeds
a fixed threshold or when $n$ is a strict record above that
threshold. There is no additive error allowance per block in
this statement. Conversely if no uniform exponential upper
tail holds, then for **every** $t>0$ arbitrarily large strict
records occur and (9) fails at all their cuts. A bounded $m_n$
for any one $t$ gives the desired bound by Markov, then the
transfer to Paper 14 by [SplitConverse §1](../SplitConverse/converse.md).
A uniform exponential tail also implies a bounded $m_n$ for
sufficiently small $t$ by integration.

For use without knowing $M_k$ exactly, (4) gives the sufficient
earlier-law comparison
$$
 \mathbb E_{\mu_i} W_k^{-t/\lambda}\le
 \exp\left(t\left[b_{i,k}-(2+3\delta)
                -(m-a+t/2)k\right]\right).                       \tag{10}
$$
For each parent one can instead use the smaller of the right
side of (4) and the average of (5) as an upper bound on $A_{i,k}$
and compare its $\mu_i$ mean with $z^{ak+b_{i,k}}$. These are
sufficient conditions only. The logarithm has a **positive**
sign on the allowance side of (10).

**Consequence in the other direction.** At every record, (4)
gives
$$
 \mathbb E_{\mu_n} W_k(Y_{n-k})^{t/\lambda}
       \le \exp\left(t\left[2+3\delta+(m-a+t/2)k-b_{n-k,k}\right]\right).
                                                                    \tag{11}
$$
Multiply (4) by $W_k^{t/\lambda}$ and integrate against the
earlier tilted law, using the density in §4. In particular with
$0<t<2\epsilon$,
$$
 \Pr_{\mu_n}\left\{\exists k\in[H,n-1]:
       \ln W_k(Y_{n-k})>\lambda(m-a+\epsilon)k\right\}
    \le
 \frac{\exp(t(2+3\delta)-t(\epsilon-t/2)H)}
      {1-\exp(-t(\epsilon-t/2))}.                                \tag{12}
$$
There is **no factor $n$**. With the second parameter choice in
§2 take $\epsilon=1/20000$, $t=\epsilon$.
Then $\lambda(m-a+\epsilon)/\ln3<0.633$.
In particular the number of minimum remainders is less than
$3^{0.633k}$ simultaneously at all these cuts except on a set
of exponentially small terminal tilted mass as $H\to\infty$.
For the first parameter choice take $\epsilon=t=10^{-6}$ to
obtain $0.65235$ with the original weight $3^{-d}$.

This implication applies on arbitrarily high excesses under the
hypothesis of failure. Indeed at unbounded records the terminal
tilted mass below any fixed excess $u$ is at most $z^u/m_n$.
For the other experiment in [ends (8)](ends.md), use (4)'s
conditional mean and tail in place of ends (3). The proof there
then works unchanged with the new $\gamma$ and $W_k$, once
$\epsilon k\ge4(2+3\delta)$ in its notation.

## 6. Accumulating information over a choice of blocks

The gain in (11) also accumulates along a path. Fix $i<n$.
Starting from depth $i$, choose successive positive block lengths
$k_j$ using the trits seen **before** each block. Stop exactly
at $n$. Let $i_j$ be the starting depth of block $j$, let $r$
be the number of blocks and let $D_j$ be any positive upper
bound for $A_{i_j,k_j}(Y_{i_j})$ measurable at that time. Then
$$
  \mathbb E_{\mu_n}\exp\left(t(d_n-d_i)-\sum_j\ln D_j\right)
                                \le m_i/m_n .                    \tag{13}
$$
Indeed under $U$, multiplying by $z^{C_{i_j+k_j}-C_{i_j}}/D_j$
at each step gives a nonnegative supermartingale starting at one.
All stopping times are bounded by $n$. Multiply its terminal
value by $z^{C_i}$ and integrate, using its initial conditional
mean bound. With the exact $A$ this is equality. This argument
does not allow choosing a partition after inspecting the path.

At a record, using (4) and Markov gives, except on probability
at most $e^{-t u}$ under $\mu_n$, $u\ge0$,
$$
 \sum_j\lambda^{-1}\ln W_{k_j}(Y_{i_j})
 \le (m-a+t/2)(n-i)+(2+3\delta)r
             -\beta\ln((n+1)/(i+1))+u.                           \tag{14}
$$
This controls the **sum**, even for a rule deciding its next
block length from the current cost and available prefix words.
The logarithmic correction telescopes exactly. The cost per
block still matters. For short blocks the exact $A$ is much
less wasteful than (4). In particular $A_{i,1}$ just averages
$z^\Delta$ over the three increments of the parent.


## 7. Exact checks and remaining estimates

[Checks](tilted.py) and [transcript](tilted.txt). The decimal
displays are descriptive. The program encloses the parameters
in §2 using rational arithmetic, the log bounds used in
[ends](ends.py) and a positive Taylor sum for the exponential
with a geometric bound on the remainder. For $\lambda=\ln3$,
both integer shapes in (2) pass 4,392 tests on triples of
nonnegative integer masses up to 12, excluding the zero triple.

Among 59,048 unit parents of depths 1 through 10, all 31,324
with increments 123 pass the forced transition check. For
$i\le5$, $k\le4$ the 968 parent and length pairs give
2,079,596 tests of normalized unit options in §3. At 134 of
the 2,904 choices including the first lift trit, the union
gives a strict improvement in $V_b$ over the best single layer
at the same step. The calculation uses $\lambda=\ln3$ and
through $d=8$ inclusive. With $t=\ln3$ the inequalities (4)
and (5) pass even with the smaller factors $9$ and $3$ in
place of the constant prefactors, and $20$ per remaining digit.
Indeed $m>2.29$ and $\ln3>1.09$ give
$3^m\exp((\ln3)^2/2)>20$ by the positive exponential series.
At $z=17/16,6/5$ the two identities (6) and equality in (13)
pass on 56 cuts each, through terminal depth eight. The
predictable lengths in the latter depend on the observed
residue and its cost.

For the matching upper bound, there is a complementary
[dyadic test](halves.md). The implication (12) here is a
restriction at large moments. It does not show enough options
for (10). For an earlier-law test try computing the joint
distribution of $V_b$ and $C_i$ rather than replacing every
future trit after the first by the same upper bound. In
particular, measure how often a large number of remainders
survives normalization to the same slope.
