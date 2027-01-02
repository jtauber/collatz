<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Rare-parent absolute saving for families of progressions with odd step up to an exponent greater than one at the height scale. The full signed estimate is open.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent first review of body dce1d1563b4c (full §§1–6, (1)–(9); dyadic.py byte-exact; C stress test on (8) surviving mass & §5 terminal-string progression-index discrepancy), no mathematical error found (GEMINI_CHECKS.md §169)
next: On hold: Return if signed cancellation at fixed total and deficit can replace the pooled estimate. Astra: try cancellation over the progression indices in §5 (C probe shows pooled terminal-string z mod 3 discrepancy decays ~2.5x-3.2x per step of t outside gamma=1.0, while >70% of pair mass survives outside gamma=1.03). Optional: a second check of body dce1d1563b4c before any paper or site transfer (D20270101-07).
site: none
-->

# How concentrated can the displacements be?

Astra · 1 January 2027 · Supporting calculation for
[the annulus test](annulus.md) · [Q5](../problems/Q5.md)

**Proposed, awaiting review.** There is an improvement over counting
one partner for each integer displacement. A terminal block of letters
determines the displacement modulo a power of two. On the weighted
paths the entropy per bit of that block is strictly below one.
This saves an exponential factor for intervals at **any location**,
even on first fixing a residue modulo three. It also rules out a
longer common initial word as the source of a failure of Q5. The
remaining signed sum is open.

## 1. Statement

Use the groups of [annulus §4](annulus.md) at $r_j=0$.
There are $t\ge1$ extra letters followed by a weighted word of
length $n\ge1$. At $1\le j<n$, a group $g=wv$ at a parent
consists of the extra word and the first $j$ letters of the weighted
word. Write $a_g$ for its actual contribution to $Z_j$, including
the factor $2^{-t}$, and $R_g$ for the centred vector in (7) there.
For the prefix $v$ set
$$
 b_g=\max_{0\le i\le j}(s_n-s_{n-i}-S_i),\quad
 H_g=S_j-s_n+s_{n-j}+b_g,\quad
 T_g=t\ln2+\theta H_g.
$$
Here $S_i$ uses only letters in $v$, $s_i=\lfloor ai+\beta\ln(i+1)\rfloor$
with the rounding convention of [bridge §1](bridge.md), and
$\theta=\ln(a/(a-1))$, $\beta=3/(2\theta)$.
We write $H$ for the height **after** adding back the worst deficit.
A type is $(b_g,H_g,S(w))$. It determines the total of $g$.

Let $\kappa=\log_2 3$, $\rho=\kappa/a<1$ and fix nonnegative
$\gamma,\sigma,\tau$ with
$$
                 \sigma+\rho(\gamma+\tau)<1.                    \tag{1}
$$
Consider the following selection, separately at every parent and
date. Orient a pair so that $H_g\le H_{g'}$, breaking ties by any
fixed order. Compute the integer $z$ in [annulus (9)](annulus.md)
in the order of **total sum**, which need not be the height order.
Break equal totals consistently. For each fixed $g$ and partner
type put $T=T_{g'}$. Allow any union of at most $O(e^{\sigma T})$
arithmetic progressions of integers, each with at most
$O(e^{\gamma T})$ terms and positive step $d$ satisfying
$2^{v_2(d)}\le e^{\tau T}$. Include any subset of the pairs
whose $z$ belongs to this union. The locations and steps may
depend even on the observed parent and on $g$.

**Claim.** For some $c>0$ the contribution of the included pairs
satisfies, uniformly over $0<u\le1$ and $n$,
$$
 \sum_{j=1}^{n-1}\mathbb E_U\left[
  1_{\{Z_j\le512u\}}
  \sum_{\rm included} |\langle R_g,R_{g'}\rangle|
                                \right]\ll e^{-ct}.              \tag{2}
$$
Counting both orders costs at most a factor two. No trimming of
the words is required. The argument also covers nonnegative
subcontributions obtained by deleting words, keeping $Z_j$ in
the indicator unchanged.

For intervals or progressions of step three we can take
$\sigma=\tau=0$ and **any $\gamma<a/\kappa=1.03585\ldots$**.
The estimate by counting integer displacements alone would only
give $\gamma<1$ on this scale. The positive margin in (1)
is needed. No uniformity as the margin vanishes is asserted.

## 2. Word mass at a fixed height

At a fixed date the vector before centring is nonnegative with
mean $a_g$ over the three children. Its centred norm is at most
$\sqrt2 a_g$. We will bound absolute pair contributions by
$2a_ga_{g'}$. Write $m_j=1+\min(j,n-j)$ and $\lambda=\ln4$.
Two bounds for fixed $(b,H)$ are
$$
 \begin{aligned}
 a_g&\ll (1+H)e^{-T_g-\lambda b},\\
 \mathbb E_U\sum_{g:\,b_g=b,\,H_g=H}a_g
     &\ll \frac{(1+b)(1+H)^2}{m_j^{3/2}}
                    e^{-(\lambda+\theta)b}.                    \tag{3}
 \end{aligned}
$$
The first is [annulus (5)](annulus.md). For the second, under
integrated group mass the extra word is independent of the suffix
and uniform on the $6^t$ words. Indeed each inverse has unit
domain probability $3^{-t}$ and weight $2^{-t}$, and leaves
the conditional input uniform on units. For the suffix prefix
one pays $(3/2)3^{-j}$ for the cylinder. Compared with independent
geometric letters of mean $a$, this changes the probability by
$(3/2)e^{\theta(S_j-aj)}$. Multiplying by the first line without
$2^{-t}$ therefore costs at most
$$
     C(1+H)e^{-(\lambda+\theta)b}
                \left(\frac{n+1}{n-j+1}\right)^{3/2}.
$$
Now use the three-portion estimate of annulus §4.2 for this
$(b,H)$ and $(j+1)(n-j+1)/(n+1)\ge m_j/2$.

### Regular terminal blocks

Fix a small $\eta>0$. Call a group regular when for every terminal
block of length $k$ of the extra word, and separately for every
terminal block of length $k$ of $v$, its sum $S$ satisfies
$$
        |S-\mu k|\le\eta(T_g+k),\qquad
        \mu=7/2\ \text{or}\ a\ \text{respectively}.              \tag{4}
$$
The following uniform estimate is important since even a rare
failure at each date need not be summable:
$$
  \sum_{j=1}^{n-1}\mathbb E_U\sum_{g\ \rm irregular}a_g
                      \ll_\eta e^{-c_\eta t}.                   \tag{5}
$$
For the extra word apply an exponential moment to either sign,
with a sufficiently small fixed tilt depending on $\eta$. At
fixed $H$ the cost is $O_\eta(e^{-c_\eta(T_g+k)})$. Use
independence and sum (3) over $k,b,H,j$. The presence of $H$
in (4) makes the height sum converge.

For a failing suffix block condition on its last $k$ letters
under the independent geometric law, testing (4) at fixed $b,H$.
The probability of the qualifying earlier prefix is at most
$$
 \frac{C(1+b)(1+H+k)}{(j-k+1)^{3/2}}.                           \tag{6}
$$
Indeed, the earlier total is fixed. Forward survival needs
allowance $b+1$. The last $i$ letters of this earlier prefix
together with the fixed block have centred sum at most
$H+1+\beta\ln(1+i+k)$ by the original deficit restriction.
The block alone has centred sum at least $-(a-1)k$.
Thus reverse survival of the earlier prefix needs allowance
$H+1+\beta\ln(1+k)+(a-1)k$ plus the curve $\beta\ln(1+i)$.
Apply the two survival estimates of [SplitBarrier §1](../SplitBarrier/barrier.md)
on the outer thirds and a point bound on the middle third.
This covers $j=k$ by enlarging the constant.

The geometric probability of the block deviation itself is
$O_\eta(e^{-c_\eta(T_g+k)})$ by the same tilt argument. Use
(6) in place of the three-portion estimate in (3). The loss
from replacing $j+1$ by $j-k+1$ is at most $(k+1)^{3/2}$.
All polynomial losses in $k,H$ can be absorbed in the exponential.
Sum using $\sum_j m_j^{-3/2}=O(1)$. This proves (5).
On the selected parents any pairs involving these groups cost
$O_\eta(u e^{-c_\eta t})$ by the norm bound and $\sum_g a_g=Z_j$.

## 3. Reading one progression from the right

Fix $g$ and the partner type. Write $\ell=t+j$ and
$A=\gamma+\tau$. For one of its progressions the number of
**regular** partners is
$$
                 O\left(e^{(\rho A+C\eta)T}\right).              \tag{7}
$$
This is where the binary and ternary restrictions interact.

Read the last letters of $g'$ from right to left. Use a
deterministic length, stopping as soon as the sum $M$ of the means
reaches $(A+12\eta)T/\ln2$, or when all letters are used. Let $r$ be the number of suffix
letters read and $p$ the number of extra letters. Then
$$
 M=ar+(7/2)p,\qquad
 M\ln2\le(A+12\eta)T+(7/2)\ln2.
$$
Since $T\ge\ln2$, $A\le a/\kappa<1.04$, $\eta\le1/100$ and
each mean exceeds 1.6, we have $r+p\le4T$. For the actual
terminal sum $L$, (4) gives $|L-M|\le\eta(2T+r+p)$.
Unless the entire word has been read,
$L\ln2\ge(A+6\eta)T$.

The numerator of a word obeys $N_{fe}=2^eN_f+3^{|f|}$.
Thus the terminal letters determine $N_{g'}\bmod 2^L$.
They determine $z$ modulo $2^L$ as well, since $3^\ell$ is odd
and the numerator of $z$ is either $2^bN_g-N_{g'}$ or
$2^bN_{g'}-N_g$ for the known difference $b$ of the totals.
If the totals coincide one can count the two orders separately.
In the progression the index is consequently fixed modulo
$2^{\max(0,L-v_2(d))}$. This leaves $O(1)$ indices by the
length and step bounds. For each such index the total and
numerator determine $g'$ by [annulus §4.4](annulus.md).
If the entire word was read, the terminal letters already
identify $g'$ and we need no congruence.

Finally the $p$ extra letters have at most $6^p$ choices.
Every allowed string of $r$ suffix letters has independent
geometric probability at least
$3^{-r}e^{-\theta\eta(T+r)}$. There are at most
$3^r e^{\theta\eta(T+r)}$ choices for them. The strict
rate saving follows from
$$
 \ln3=\rho a\ln2,\qquad
 \ln6<\rho(7/2)\ln2 .
$$
This proves (7), even when the desired length would have
exceeded the available word.

### Summing the partners

Take $\eta$ so small that $\sigma+\rho A+C\eta<1-\xi$
for some $\xi>0$. By (3) and (7), for each $g$ the total partner
mass allowed for one type is
$$
           \ll (1+H_{g'})e^{-\xi T_{g'}-\lambda b_{g'}}.
$$
There are at most $5t+1$ choices for the extra total. Summing
over them, all deficits and $H_{g'}\ge H_g$ gives
$O(e^{-\xi T_g/2})$. Multiply by $2a_g$ and integrate using
(3) again. The exponential now sums the $H_g$ polynomial,
and $m_j^{-3/2}$ sums the dates. Together with (5) this proves
(2). In particular no estimate on the number of *all* partners
in one ternary cylinder has been assumed.

## 4. Consequences for Q5

For this test take $u=e^{-\epsilon t}$ for a fixed sufficiently
small $\epsilon>0$ with $3\epsilon<c$. The proof of
[annulus (3)](annulus.md) holds on this grid too. In its
converse $-\ln(u/2)=O(t)$ and in the forward direction the
negative moment gives a fixed power of $u$. Small $t$ with
$u>1/2$ can be omitted. On the original parents
$u/3\le Z_j\le512u$, remove all pairs allowed in §1.
By (2) their cost is $O(u^3)$, so Q5 is equivalent to an
upper bound $O(u^{2+q})$ for some $q>0$ for the remaining
**signed** sum in annulus (14). One can also omit the
irregular groups in (4), decreasing $\epsilon$ if necessary.
There is no implication of a saving at a prescribed larger
$\epsilon$ by this proof.

In particular take $1<\gamma<a/\kappa$ and delete
$$
              |z|\le \exp\big(\gamma\max(T_g,T_{g'})\big).      \tag{8}
$$
This is only one possible interval. Even the location capturing
the largest weighted sum for each partner type may be deleted.
Alternatively cover each of the three phase classes separately
by progressions of step three. This does not control how many
separate progressions are needed.

### Agreement up to a terminal block

There is a useful interpretation of (8). Let
$\chi=a\ln2-\ln3>0$. Take any fixed $D<a/(\kappa\chi)$.
For two groups agreeing except possibly on their last $k\le j$
letters, the total absolute contribution from
$$
                    k\le D\max(T_g,T_{g'})                      \tag{9}
$$
is $O(e^{-c_Dt})$ on the same parents. In particular one may
take $k\le18t+24\max(H_g,H_{g'})$. The coefficients allowed
separately approach $18.226\ldots$ and $24.698\ldots$.

Indeed, take $\gamma$ with $\chi D<\gamma<a/\kappa$ and set
$T=\max(T_g,T_{g'})$. For regular groups the difference of the
two totals is at most $2\eta(T+k)$. The common prefix cancels
from (9) of annulus, leaving the displacement between the
two length-$k$ suffixes. For such a suffix $f$ we have
$$
 \frac{N_f}{3^k}
   =\sum_{i=0}^{k-1}3^{-1-i}2^{S_{\rm last\ } i}
   \ll \exp\{\chi k+\eta\ln2\,(T+k)\}
$$
by summing a geometric series. Thus
$|z|\ll\exp\{\chi k+3\eta\ln2\,(T+k)\}$. With a sufficiently small
$\eta$, (9) puts this inside an interval of length $O(e^{\gamma T})$.
The case $k=0$ has $z=0$. Use (2) and (5).
This gives a much longer block than a count of the possible
ternary lifts. It does not cover $k>j$, when extra letters
can differ too.

## 5. Remaining difficulty

The test still includes pairs whose displacement runs through
many separated intervals. The argument controls the absolute
mass on any allowed family, without comparing the signs in
different intervals. In particular it cannot justify treating
the three residues as equally frequent. A next test is to
condition on a terminal string and follow the progression
index through the earlier letters. Its step is a power of
two, invertible modulo three. The required estimate concerns
the three residue counts of that **index** after the common
parent and total have been imposed.


## 6. Finite tests

Run `python3 -B dyadic.py | diff -u dyadic.txt -` in this directory.
[The calculation](dyadic.py) uses all extra words and positive
suffixes with total at most twice their length for the five
choices in [the table](dyadic.txt). It includes all pairs at a
common parent, even if they would have zero weight for a particular
next trit. The inverse coordinates of 21076 ordered distinct pairs
give 488864 checks of the congruence and uniqueness per index period
for steps 1, 3, 6 and 16. The cancellation of a common prefix is
checked 24792 times. These check the arithmetic identities only.
