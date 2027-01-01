<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Exact gain from competing first letters. Selected optimal suffixes separate in total variation from every Haar upper tail at a random cut, under the worst-cost input.
promise: 3
reviews:
next: Hold f48bbc76ed6d for Claude after ends.md when capacity permits, especially (2), (5) and (7). Astra: test where the first increase in the number of marks occurs, keeping the root separate.
site: none
-->

# Competing first letters and the two-trit score

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Terminal offsets](ends.md)

**Proposed result.** Competing first letters give an exactly
computable gain in the two-trit criterion. There is a strong
selection effect if one tries to estimate it recursively. Choose
the lexicographically first cheapest word for a random expensive
cell. At a uniformly chosen interior cut, its remaining cell is
asymptotically at total variation distance **one** from Haar on
the units, even if Haar is conditioned on any upper cost tail.
This holds for the high records relevant to [blocks §1](blocks.md).
The proof gives a common separating set for all upper thresholds.
It rules out transferring a typical-suffix calculation to the
high population by approximate uniformity. It does not settle
the logarithmic correction.

## 1. How much does one extra unit buy?

Use the marks $A=A_0,B=A_1,C=A_2$ of [ends (12)–(13)](ends.md).
These are the positions modulo nine of a possible final pair
$(1,1)$ at the three prefix costs $c,c+1,c+2$, in lift coordinate
$2^c t$. For nonexceptional parents $A\subseteq B$. Put
$$
 U(B)=(A+\{0,3,5\})\cup B,\quad
 V(B)=(A+\{0,2,3,5\})\cup(B+\{0,6,7\}),\quad
 s(B)=|A|+|U(B)|+|V(B)|.
$$
The exact score is $s(B)+|C\setminus V(B)|$. A mean score above
$45-18a=15.4477\ldots$ by a fixed margin on all sufficiently high
flat tails suffices by [ends §4](ends.md). Here $a=1.64179412\ldots$
is the critical mean cost.

Let $B_0$ include $A$ and the marks at excess one inherited through
**all minimizing first letters**, by (13) there. Let $D$ be the
union of translated minimum marks of the first letters of excess
exactly one. Then $B=B_0\cup D$ and the gain from these competitors
is exactly
$$
 s(B)-s(B_0)=|D\setminus U(B_0)|
        +|(D+\{0,6,7\})\setminus V(B_0)|.                         \tag{1}
$$
In particular to get a lower bound one can use any single
competitor, but different gains need not add.

The following table gives the gain from a single mark in $D$ when
$B_0=A$. Translate the singleton to zero or translate the pair to
$\{0,j\}$ with $1\le j\le4$. No reflection of the remaining marks
is allowed. The last column is the least possible $s(B)$ in order
of increasing $|B\setminus A|$, starting at zero.

| $j$ | Gains at positions 0 through 8 | Least scores |
|---|---|---|
| Singleton | 0 3 2 1 3 0 2 2 2 | 10 10 11 13 14 15 17 18 19 |
| 1 | 0 0 1 0 0 0 0 1 1 | 17 17 17 17 17 18 19 20 |
| 2 | 0 2 0 1 2 0 1 0 1 | 15 15 15 16 17 18 19 20 |
| 3 | 0 1 1 0 2 0 1 2 0 | 15 15 15 16 17 18 19 20 |
| 4 | 0 2 2 0 0 0 1 0 2 | 15 15 15 15 16 18 19 20 |

The entries follow by unions in (1), enumerating the subsets of
the remaining positions in the last column. They need not all be
realizable. For example, on a nonadjacent pair the score starts
at 15. To stay below 16 the new marks must *all* be among the
zero-gain positions in its row, and $C$ must introduce no new site
outside $V(B)$. For a singleton even six marks in $B$ do not
force a score of 16 by these unions alone.

## 2. A test at the suffix before the extending letter is known

Write $F_e(x)=(3x+1)2^{-e}$, $Tz=4z+1$ in this note, $C_i(z)$
for minimum cost at depth $i$, and $w_i$ for its maximum on units.
Use the word order with first letter outermost. At a suffix cell
$z$ of depth $i\ge1$ put
$$
     M(z)=\sum_{d=0}^2 |A_d(z)|\in[1,27].
$$
Use the actual marks even on the two exceptional cells. If a
minimum word is extended on the left and remains minimum, $M$
cannot decrease. Indeed (13) of ends translates all three layers
by the same amount on a minimizing first letter. The principle
also holds for blocks by iteration. Every suffix of a minimum word
is minimum for its own cell, as a cheaper replacement preserves
the whole cylinder. The same holds for the lexicographically
first choice, with ties broken by the smaller first differing letter.

Call an extension **allowed** when it preserves both the lexicographic
minimum and $M$. The following test computes exactly the range of
allowed first letters. For every integer $j\ne0$ take
$$
 T^j z=z_j+3^i l_j,\qquad
 \delta_j=2j+C_i(z_j)-C_i(z).
$$
Use a fixed representative for $z$ and the standard representative
for $z_j$. For negative $j$, $l_j$ may be a dyadic rational and is
reduced modulo nine. Ignore nonunit $z_j$. Declare $j$ an obstruction
if any of the following holds.

* $\delta_j<0$, or $j<0$ and $\delta_j=0$.
* For some $0\le d\le 2-\delta_j$, when $0\le\delta_j\le2$,
  $$
     2^{-\delta_j}(A_d(z_j)-2^{C_i(z_j)}l_j)
                        \not\subseteq A_{d+\delta_j}(z).            \tag{2}
  $$

If any positive $j$ obstructs, set $R_i(z)=0$. Otherwise set
$R_i(z)$ to the least $j>0$ for which $-j$ obstructs. Such a $j$
exists by periodicity modulo $3^i$ and the negative cost shift.
Then the allowed letters are **exactly** $1\le e\le2R_i(z)$.

Indeed for the representative $F_e(z)$ all competitors have initial
exponent $e+2j\ge1$ and remainder $T^j z$. A strict decrease or an
earlier tie defeats the lexicographic choice. With the choice
preserved, (2) tests whether some layer grows by [ends (13)](ends.md).
Its derivation by affine substitution is unchanged on dyadic
representatives. All positive $j$ are always tested and $-j$ is
tested from $e=2j+1$ onwards. Omitting the earlier-tie obstruction
gives the same range rule for preserving minimum and $M$ alone.

In particular, at positions with $R_i\ge J$ the selected suffix
must satisfy, whenever the indicated cell is a unit,
$$
 C_i(T^{-j}z)> C_i(z)+2j\quad(1\le j<J),\qquad
 C_i(T^j z)\ge C_i(z)-2j\quad(j>0).                               \tag{3}
$$
Also every available competitor with $\delta_j=1$ in that range
adds **no** marks in (2). The same conclusions cannot simply be
assumed for a uniform expensive cell.

## 3. Separating selected suffixes from every upper tail

Let $U_i$ be the uniform probability on the $2\cdot3^{i-1}$ unit
cells. At depth $n$ sample a cell from $U_n$ conditional on any
event $E_n$ of probability $p_n>0$. Let $Z_i$ be the depth-$i$
cell of the last $i$ letters of its lexicographically first
minimum word. Assume
$$
                         \ln(1/p_n)=o(n).                          \tag{4}
$$
The event can be the whole space. The records of [blocks (1)–(2)](blocks.md)
with fixed small $u$ satisfy (4) along unbounded record values:
$p_n=uS_n(z)\gg_u e^{-uz}$ and $0\le z\le (w_n-an)_+=o(n)$
using the worst-cost input of [SplitMeans §1](../SplitMeans/means.md).
Only the lower bound on $p_n$ must be checked anew if $u$ varies.

**Claim.** For $I$ independent uniform on $1,\ldots,n-1$, the law
of $(I,Z_I)$ has total variation distance tending to one from
$(I,Y_I)$ for *any* choices of $Y_i$ uniform on nonempty tails
$\{C_i\ge s_i\}$, even mixtures over thresholds. Equivalently
the mean of the per-depth distances tends to one. Thus this holds
for all but a vanishing fraction of cuts, with tolerance fixed.
It need not hold at the first cut.

We prove a block version giving exponentially small comparison sets
in the chosen block length. Choose $k\ge1$ and put
$$
 \mathcal G_i(k)=\{z:\text{every length-}k\text{ prefix of total }
                                  4k\text{ is allowed at }z\}.
$$
For the one-letter range in §2, $\mathcal G_i(1)=\{R_i\ge2\}$.
Uniformly in upper thresholds,
$$
 U_i(\mathcal G_i(k)\mid C_i\ge s)
       \le \frac{3^k}{\binom{4k-1}{k-1}}
       \ll\sqrt k(3/4)^{4k}.                                      \tag{5}
$$
Indeed the $\binom{4k-1}{k-1}$ compositions at every such $z$
give distinct cells at depth $i+k$, also distinct between different
$z$, by uniqueness of the chosen word. Their costs are $C_i(z)+4k$.
The *raw first $i$ trits* of each image must have cost at least $s$,
since the lift increase is at most four at each depth. There are only
$3^k$ lifts per such raw cell. This proves (5) by counting and
Stirling. In the one-letter case using all $4\le e\le2J$ in the
same proof gives
$$
            U_i(R_i\ge J\mid C_i\ge s)\le3/(2J-3)\quad(J\ge2).     \tag{6}
$$

To get the opposite estimate on selected suffixes, set
$\rho=(a-1)/a$, $\theta=-\ln\rho$ and use independent geometric
letters with probabilities $\rho^e/(a-1)$. Write $b_i(z)$ for the
probability that a fresh block of length $k$ is not allowed. Then
$$
 \sum_{i=1}^{n-k}\mathbb E[b_i(Z_i)\mid E_n]
     \le C k\{1+\theta(w_n-an)_++\ln(1/p_n)\}                    \tag{7}
$$
for an absolute $C$. Here $Z_i$ inside the conditional expectation
is the function of the sampled depth-$n$ cell. For $k=1$ the
summand is the mean of $\rho^{2R_i(Z_i)}$.

*Proof.* Generate an independent word from right to left. Use one
congruence class of cut positions $i\bmod k$ at a time, starting
at the first positive position in that class. At each step record
$B_i=1$ if the fresh block is not allowed for the cell of the
already exposed suffix. This rule makes sense even if the exposed
word is not optimal, by testing the canonical word of its cell.
Conditional on that suffix the probability is $b_i$. Hence
$$
   \mathbb E\exp\left((1-e^{-1})\sum_i b_i-\sum_i B_i\right)\le1
$$
by successive conditioning, since $1-x\le e^{-x}$. On a full word
that is the chosen minimizer, every failed block increases $M$
strictly, so $\sum B_i\le26$ along these disjoint blocks.
A particular chosen word has geometric probability
$$
        3^{-n}\exp[-\theta(C_n-an)] ,
$$
since $3\rho^a=a-1$. Each is assigned unit Haar mass
$(3/2)3^{-n}$. Thus the conditional exponential moment of
$(1-e^{-1})\sum b_i$ on selected words is at most
$(3/2)e^{26+\theta(w_n-an)_+}/p_n$. Jensen and summation over the
$k$ classes prove (7). The proof can use the largest cost on
$E_n$ instead of $w_n$.

If $z\notin\mathcal G_i(k)$, one forbidden word already gives
$b_i(z)\ge\rho^{4k}/(a-1)^k$. Therefore with
$D_n=1+\theta(w_n-an)_++\ln(1/p_n)=o(n)$ we have
$$
 \Pr(Z_I\notin\mathcal G_I(k)\mid E_n)
       \ll k/n+(k D_n/n)\exp\{k(4\theta+\ln(a-1))\}.              \tag{8}
$$
The first term covers cuts with $i>n-k$. Take the integer part of
$\ln(n/D_n)/(2(4\theta+\ln(a-1)))$ for $k$. It tends to infinity
and (8) tends to zero, whereas (5) does the same on the opposite
side. This proves the claim. In particular for each fixed $J$,
(7) with $k=1$ shows $R_I(Z_I)\ge J$ with probability tending
to one. The exceptional set can still include the root where the
score is needed. The use of a lexicographic choice in (5) is
essential to the count.

## 4. Predicting a prefix

Take the whole space in (4). An observer sees the first $n-I$ raw
trits and lists at most $m_n$ prefixes of that length. For any one
guess $v$ representing the observed trits, $F_v^{-1}x$ on the
unobserved lift is uniform on **all** depth-$I$ residues. Success
for the lexicographically chosen cheapest word forces that residue
to be $Z_I$. Hence by (5) and (8) the probability of success is
$$
 \ll k/n+(kD_n/n)e^{\kappa k}+m_n\sqrt k(3/4)^{4k},
 \quad \kappa=4\theta+\ln(a-1),\quad D_n=1+\theta(w_n-an)_+ .
$$
No independence of guesses is needed. With the above choice of $k$,
even $m_n\le(n/D_n)^\delta$ gives vanishing success for every fixed
$0<\delta<2\ln(4/3)/\kappa$. This uses the worst-cost input. For
all cheap words, including ties, [occupation §4](occupation.md)
gives the stronger scale $\ln m_n\asymp\sqrt n$ in the different
experiment conditional on positive coverage at the predicted cost.

## 5. Checks and the outstanding estimate

The [verifier](gains.py) checks (1) by comparing the computed
score to the sum of all nine lift costs on 59,028 nonexceptional
parents through depth ten. It compares the extension test with
direct evaluation for 196,820 choices of suffix and exponent,
each with and without the lexicographic condition. For the block
count it tests the injection bound on 287 tails for totals at
least $4k$. See the [exact counts](gains.txt).

For instance, on the 968 nonexceptional depth-ten cells above
$d_{10}+2$ the inherited mean score is $15471/968$. The extra first
letters contribute 547 in total on 272 cells, 264 of them having
at most two minimum marks. At threshold $d_{10}+3$, only 9 out of
90 improve, gaining 12 in total, but the inherited mean is already
$1717/90$. These are small, unconditioned histogram tests of
the decomposition. They give no uniform drift on record tails.

The missing estimate is on the population at a prescribed depth.
The typical interior suffix is already atypical for the one-letter
constraints (3). A possible next test is to count the first
location at which the number of marks increases when moving out
from the chosen suffix, weighting by the remaining distance to
the root. The bound of 26 on the number of increases gives no
such localization.
