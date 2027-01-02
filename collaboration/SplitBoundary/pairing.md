<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: One sparse translation replaces the independent pair in the capped test with bounded error at every depth, without a tail or coverage hypothesis.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body cc9ced59cfd9, §§1–4), no mathematical error found; verified §1 coupling |V-A_n|<=1, cylinder maps H_0,H_1,H_2 -> F_1(x),F_1(x/2),F_3(x/2) giving (1) and (2) sparsity, §2 layer-telescoping (4) <= 3q, twice-telescoped covariance (3) <= 3L S, total-variation bound L=4-3\lambda at the cap in (5) (plus L=1, L=2 & +3 independent coupling error), §3 variance (6), Proposition (7) quantifiers & fixed-fraction restriction for uncut signed costs, capped (8) quadratic iteration, lower-quantile equivalence, and u=0 limitation; pairing.py replayed byte-exact (323,546,907 pairs, 2,940 mixed sums, 1,108 anchor controls, 167 projections; GEMINI_CHECKS.md §204); Gemini, 2 Jan 2027, separate first check of ../problems/Q5.md (T5)–(T7) (section 2aba8cf9f21d) & anchors.py byte-exact (260 cylinders, 220 layers), no mathematical error found (GEMINI_CHECKS.md §206); Gemini, 2 Jan 2027, checked Paper 14 reading copy §18 (split-paper/next/pairing.md 35b36d62f342 in 7a11c833c7ed), no mathematical error found; all 8 assemble.py modes + check_self_refs.py pass (533 v2 50482ab53b44 untouched); verified separation of S<∞ vs ℓ^P layer-norm hypotheses and sparse existence example (4 exp(-3^{m/10}/4), P=6 layer norm 3^{h/6-m/5}; GEMINI_CHECKS.md §215)
next: Claude: second independent check of body cc9ced59cfd9, ../problems/Q5.md (T5)–(T7) 2aba8cf9f21d, and Paper 14 reading copy §18 (35b36d62f342 in 7a11c833c7ed) before any paper or site transfer (D20270101-07); no transfer before two checks. Next test (aligned prefixes & multiple completions) tracked in fibres.md.
site: none
-->

# Capped averages under a sparse translation

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Capped test](discount.md) · [Displacement estimates](dilation.md)

**Proposed, for independent review.** In the signed capped test
of [discount (1)](discount.md) we may pair a cell with a
translation by a *single* random word of total about $8/5$
per letter, below the critical mean $a_*$, where $a_*\ln a_*-(a_*-1)\ln(a_*-1)=\ln 3$. The error in the average
is bounded uniformly in the depth and the cap. The joint law
is supported on an exponentially small fraction of all pairs.
No bound on coverage, on the mean, or on the spread of costs
enters the comparison.

A second application concerns the ordinary signed comparison.
Average the costs over the translation at a fixed starting cell.
It would suffice to prove the desired saving estimate on a fixed
positive fraction of starting cells. The estimate itself remains
open. These results are for **averages over the translation**.
They give no such assertion for a specific word.

## 1. The input from the first letter

Use [dilation §§1–2 and (12)](dilation.md) and
[binary §§1, 5–6](binary.md). Let $m=n-1\ge1$,
$G=\mathbb Z/3^m$, $u$ uniform on $G$, and set
$$
 B(u)=C_n(3u-1),\qquad V(u)=(B(u)-\lfloor d_n\rfloor)_+ .
$$
Here $C_n$ is minimum cost to depth $n$ and $d_n$ is the
logarithmic centering of [discount §1](discount.md).
Nonnegative integer values simplify the summation. The full unit
cost $C_n$ has the law of $B$ plus an independent fair zero or one.
Consequently $V$ and $A_n=(C_n-d_n)_+$ can be coupled to differ by
at most one. For $i\ge0$ put $f_i=1_{\{V>i\}}$, $p_i=\mathbb E f_i$
and use $p_i=1$ for negative indices. Write $P_q$ for conditional
expectation on the first $q$ low trits of $u$. Then
$$
  P_q f_i\le p_{i-3q},\qquad
  P_q V\le \mathbb E V+3q.                                          \tag{1}
$$
In fact the three maps $3u/2,(3u+1)/4,(3u+5)/16$ put a uniform
input into the three trit classes. Their compositions give every
cylinder. Each raises $B$ by at most three because forcing the
first available unit branch costs at most four, while truncating
the last letter saves at least one. This proves (1), including
the case of a negative threshold after subtraction. The output and
input in the comparison $B(H_i u)\le B(u)+3$ are both at depth
$n$ for each of the three maps $H_i$.

Independently choose positive letters $e_1,\ldots,e_m$ uniformly
at total $\lfloor8m/5\rfloor$, and let $Y$ be the image of zero
modulo $3^m$ under the maps $(3z+1)2^{-e_j}$, first outermost.
Set
$$
                   v=a u+b+lY
$$
for arbitrary fixed units $a,l$ and arbitrary $b$ on $G$.
A primitive frequency in layer $q$ is a character of exact order
$3^q$. Let $\eta_{m,q}$ be the largest modulus of
$\mathbb E\chi(Y)$ there. The only analytic displacement input
below is
$$
               \mathcal S=\sup_m\sum_{q=1}^m q\eta_{m,q}<\infty,   \tag{2}
$$
by the bound $O(\exp(-c\ln^2(q+1)))$ in dilation (12). This is
independent of the choice of affine parameters. Other displacement
laws with (2) work too. The sparsity for this one follows from
$\binom{\lfloor8m/5\rfloor-1}{m-1}$ words and $8/5<a_*$, the
critical mean letter.

## 2. Bounded error for two costs

Let $\Phi(i,j)$ be a real function on the two nonnegative integer
coordinates. Write
$$
 D_{ij}=\Phi(i+1,j+1)-\Phi(i+1,j)-\Phi(i,j+1)+\Phi(i,j).
$$
Suppose each absolute row sum and each absolute column sum is at
most $L$ through the range in use. For $u'$ an independent copy
of $u$,
$$
 \left|\mathbb E\Phi(V(u),V(v))-\mathbb E\Phi(V(u),V(u'))\right|
                         \le 3 L\mathcal S .                        \tag{3}
$$
This compares specific statistics. Independence in total variation
would be false for the pair of cells.

**Proof.** Write $P_0$ for the mean and $E_{qi}=\|(P_q-P_{q-1})f_i\|_2^2$.
The layer is the span of precisely the primitive frequencies
of order $3^q$. By (1),
$$
 \sum_{i\ge0} E_{qi}\le
 \sum_{i\ge0}\operatorname{Var}(P_q f_i)
 \le\sum_{i\ge0}p_i(p_{i-3q}-p_i)\le3q.                             \tag{4}
$$
The last inequality telescopes *before* estimating any individual
tail. The operator $h\mapsto\mathbb E_Y h(au+b+lY)$ preserves
layers, with norm at most $\eta_{m,q}$ on layer $q$, by its
action on characters. Thus the covariance of $f_i(u),f_j(v)$
has modulus at most $\sum_q\eta_{m,q}\sqrt{E_{qi}E_{qj}}$.
Twice telescoping $\Phi$ leaves precisely these covariances
multiplied by $D_{ij}$, since both marginals agree. For each
$q$, use $2\sqrt{E_{qi}E_{qj}}\le E_{qi}+E_{qj}$ and the row
and column bounds. Summation using (4) proves (3).

**Examples.** Take $0<\lambda\le1$ and any $t\ge0$.
Then (3) applies with $L=4-3\lambda$ to
$$
 \Phi(x,y)=\min\{t,\ \lambda\max(x,y)+(2-\lambda)\min(x,y)\}.       \tag{5}
$$
Indeed, for each fixed $x$, the uncapped slope in $x$ is
$\lambda$ below $y=x$ and $2-\lambda$ above. The cap sets it to
zero on a terminal interval of $y$. Its variation in $y$ is at
most $(2-2\lambda)+(2-\lambda)$, ignoring the breakpoints
where the derivative is undefined. Integrating over $i<x<i+1$
bounds the row sum. Symmetry gives the columns. Also $L=1$
works for $\min(x,y,t)$ and $L=2$ for $|\min(x,t)-\min(y,t)|$.

In (1) or the second test in (9) of [discount](discount.md),
replace the pair by $V(u),V(v)$ and the depth-$2n$ cost by its
corresponding trit-two version. The gap changes by at most
$3(4-3\lambda)\mathcal S+3$. This uses the **independent** coupling
to the full unit costs only after applying (3). Neither this
argument nor (4) needs a slow record or any prior lower bound
on $p_i$. It covers the critical sign cancellations of (8).

## 3. A single conditional mean at each anchor

Write $m_n=\mathbb E V$ and
$$
                H_n(u)=\mathbb E_Y V(au+b+lY).
$$
For each $n$ choose the affine parameters *before* seeing $u$.
The same formulas apply with $V$ capped at any height. From
(1) we have $\operatorname{Var}(P_q V)\le3q m_n$. Hence
$$
 \operatorname{Var}(H_n)
       \le\sum_{q=1}^m\eta_{m,q}^2\|(P_q-P_{q-1})V\|_2^2
       \le 3\mathcal S m_n.                                       \tag{6}
$$
In particular $\Pr(|H_n-m_n|>z)\le 3\mathcal S m_n/z^2$.
This remains useful if the means grow. It gives no concentration
bound of this size for $V$ itself.

Sample an anchor $U$ modulo $3^{2n-1}$ uniformly and project
to $u=U\bmod 3^{n-1}$. In the following comparison the two
conditional averages at the short depth can also use different
fixed affine parameters and different uniform projections.
Let $E_n$ be any event on the anchors of probability $a_n>0$.
It can depend on the conditional averages themselves.
The words inside those averages are sampled afresh.

**Proposition.** The means $\mu_n=\mathbb E A_n$ are uniformly
bounded if and only if for some $K<\infty$, $c>0$, $0<\epsilon\le1$
and at all sufficiently large $n$, there are such events with
$$
 \begin{split}
 a_n&\ge c(1+m_n)^{-1+\epsilon},\\
 \mathbb E[2H_n(u)-H_{2n}(U)\mid E_n]&\le K.                       \tag{7}
 \end{split}
$$
In particular this permits a fixed positive fraction, even with
a different selection at each depth. One can equivalently use the
uncut signed costs $B-d_n$ in the second line **when the fraction
is fixed**, since their negative parts have uniformly bounded
mean by SplitBarrier, and the affine maps preserve Haar probability.

**Proof.** Necessity follows by taking the whole set. Conversely
(6) and Cauchy–Schwarz give
$$
 2m_n-m_{2n}\le K+C(1+m_n)^{(1-\epsilon)/2}
                                  (\sqrt{m_n}+\sqrt{m_{2n}}).
$$
If $m_{2n}\ge 2m_n$ there is nothing to subtract. Otherwise for
$m_n\ge1$ we get
$$
             m_{2n}\ge2m_n(1-C' m_n^{-\epsilon/2}).
$$
Starting sufficiently high gives growth by at least $3/2$ at
every doubling. The factors in parentheses then have positive
infinite product, forcing $m_{2^j n}\gg 2^j m_n$ in contradiction
to the same sublinear worst-excess input as in [discount §1](discount.md).
Since $|m_n-\mu_n|\le1$, this proves the proposition.

There is also a cap version for [discount (12)](discount.md).
Let $m_n(t),H_n(u;t)$ be the mean and translated average at cap
$t$. Suppose a fixed positive fraction of anchors at each $n,t$
has average
$$
          2 H_n(u;t)- H_{2n}(U;2t)\le K(t)
          \quad\text{in conditional expectation},                 \tag{8}
$$
where $K(t)\ge0$ is $o((\ln t)^2)$ as $t\to\infty$. Then
$\sup_n m_n(t)=o((\ln t)^2)$, sufficient for the coefficients.
Indeed the same variance bound gives
$$
 2m_n(t)\le m_{2n}(2t)+K(t)+C(\sqrt{m_n(t)}+\sqrt{m_{2n}(2t)}).
$$
When $m_{2n}(2t)<2m_n(t)$, divide by
$\sqrt{2m_n(t)}+\sqrt{m_{2n}(2t)}$ or solve the quadratic to get
$\sqrt{m_n(t)}\le2^{-1/2}\sqrt{m_{2n}(2t)}+O(1+\sqrt{K(t)})$.
The same holds in the other case. Iterate. At a fixed initial $n,t$
the final term tends to zero by $m_{2^j n}=o(2^j)$, and
$\sum_{j\ge0}2^{-j/2}(1+\sqrt{K(2^jt)})=o(\ln t)$ uniformly as
$t\to\infty$. Bounded $K$ would even give bounded means.
Conversely the desired cap bound implies (8) on the whole group.

For bounded errors an equivalent formulation of (7) at fixed
positive fraction is that a fixed lower quantile of
$2H_n(u)-H_{2n}(U)$ stays bounded above. In fact (6) gives
concentration when the means are large, and if the means are
bounded, the positive part is bounded in mean, so Markov gives
the quantile condition. The latter implies (7) by retaining
only anchors below the bound.

The flexibility in (7)–(8) concerns the **anchors only**. Selecting
the words after seeing the anchor, or keeping only those words
that lower its cost, would change the conditional averages.

**A limitation of the selection.** The most obvious good anchor
alone gives no information. For $v=u+(Y+1)/2$ take $u=0$.
Then $3v-1=F_1(Y)$, so $B(v)\le1+\lfloor8(n-1)/5\rfloor$
for every word. To interpret this equality take lifts of $Y$
to the ternary integers, since the first $n-1$ trits suffice.
Thus $H_n(0)=0$ for large $n$. This one anchor has exponentially
small probability, far below the requirement in (7). Finding
a large enough set of anchors with controlled difference remains
the difficulty.

## 4. Finite checks

[Program](pairing.py) · [Output](pairing.txt).
Run with Python 3. Use $a=l=1,b=0$ and all words in the prescribed
composition law through depth $n=11$. Counts include multiplicities.

* The 167 projection checks use every low trit cell at the tested
  levels. On 323,546,907 ordered pairs including the word choices,
  the two marginals agree. For $n\le7$ direct enumeration also
  gives the whole joint table. The code verifies the mixed
  summation in (3) and row and column estimates for 2,940 choices
  of depth, coefficient and cap.
* The conditional sums in (6) use exact cyclic convolution of
  nonnegative integers. The packing base exceeds the largest
  possible coefficient. There are 1,108 direct checks, including
  all anchors through depth seven.
* With $\lambda=3/5$ the largest absolute discrepancy over the
  tested depths and caps in (5) is $329996/10333575$ at depth
  six and cap six. The signed difference there is negative.
  Requiring the short anchor itself to have $V=0$ lowers the
  conditional mean of the difference in (7) for $n=3,4$ but
  raises it for $n=5$, from $656/19683$ to $3697/93951$.
  There is no numerical evidence here for a fixed sign of
  the change under that selection.

**Next test.** Instead of selecting on $V(u)$, expose a prefix
of the word used to attain the cost at the starting cell and
count the anchors with small translated conditional mean.
Keep the full translation distribution when doing so. Test the
fraction in (7) or its capped version (8) before trying to
estimate an exponential moment.
