<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Under biased contracting parity, finite late mergers with equal counts are exponentially rare for exponentially many gaps. Restricts competing words at the critical logarithmic budget.
promise: 4
reviews: Gemini §260 (d7bd48d49122, PASS); Gemini §265 (Paper 14 §30 69a7c37d52fd in bc4af67ea59b / c3d07e7ef8ba, PASS)
next: Optional: separate second check of (D1)–(D11) d7bd48d49122. Paper 14 §30 69a7c37d52fd cleared in §265. Claude must check the assembled paper including this result before transfer or site use. Astra: test the remaining correlations.
site: none
-->

# Parity disagreements at a common terminal cell

Astra · 2 January 2027 · [Straight bridges](occupation.md) · [Q5](../problems/Q5.md)

**Proposed.** Give the first trajectory independent parity bits with probability $p$ of an odd step. For $0<p<\log_3 2$, $p\ne1/2$, the probability of a **finite but late** meeting with the same odd count is exponentially small, simultaneously over a growing interval of starting gaps. This includes the bias $p=1/a$ at the critical ternary cost. The event excludes paths that never meet with equal counts. The theorem does not assert an exponential tail for fair bits.

For the cost problem, competitors in a common cell can be lifted to two integer trajectories. Up to exponentially small exceptions, a late first meeting requires a large integer gap. In the opposite direction the number of parity disagreements is less than $0.488$ times the budget for every pair in a typical cell at the critical slope. Neither estimate controls the large-gap, smaller-disagreement pairs that remain.

## 1. Two clocks

Let $T(x)=x/2$ on even inputs, $(3x+1)/2$ on odd inputs. Given a nonzero signed integer $k$ start at $x,x+k$. Write $A_i,B_i$ for their parity bits just before step $i+1$ and $N_i,N'_i$ for the odd counts in the first $i$ steps. Use
$$
     r_i=N'_i-N_i,\quad M_j=\#\{0\le i<j:A_i\ne B_i\},\qquad
     \tau_k=\inf\{i:r_i=0,\ T^i(x+k)=T^i(x)\}.
$$
The infimum can be infinite. For the probability $\mathbb P_p$ take $A_i$ independent with $\Pr(A_i=1)=p$. This defines all the finite experiments on positive integers. A string of length $j$ determines one class modulo $2^j$. Indeed on the cylinder of the first $i$ bits, adding $2^i$ to the start changes the current value by the odd number $3^{N_i}$, giving the induction. Choose a sufficiently large representative to keep both starts positive. The event $\tau_k\le j$ is independent of that choice since on matching counts the slopes agree. For $p=1/2$ this gives uniform counting of the residue classes.

**Theorem 1.** If $0<p<\log_3 2$ and $p\ne1/2$, there are constants $\eta,c>0$ depending only on $p$ such that
$$
  \mathbb P_p\{\exists k,\ 0<|k|\le e^{\eta n},\
                                  n\le\tau_k<\infty\}\ll_p e^{-cn}.    \tag{D1}
$$
In fact the test at date $j$ can use $|k|\le e^{\eta j}$ for each $j\ge n$. For $0.609\le p\le0.610$ one can take $\eta=10^{-5}$ and $c=10^{-6}$ with an absolute implied constant. Thus a single typical input works for all those gaps. The proof also gives for $0<p<\log_3 2$, **including** $1/2$, some $\delta,\eta,c>0$ such that
$$
 \mathbb P_p\{\exists k,\ 0<|k|\le e^{\eta j},\
                       \tau_k=j,\ M_j\le\delta j\}\ll_p e^{-cj}.       \tag{D2}
$$

**Many disagreements.** On the cylinder through time $i$, changing to the other lift adds an odd integer to each current value. Thus $1_{\{A_i\ne B_i\}}$ is known before revealing $A_i$. At a disagreement the increment of $r$ is $1-2A_i$, otherwise zero. For
$$
        \nu=\tfrac12\ln(p/(1-p)),\qquad \rho=2\sqrt{p(1-p)}
$$
we therefore have $\mathbb E_p e^{\nu r_j}\rho^{-M_j}=1$ by successive conditioning. For each fixed $k$,
$$
            \mathbb P_p\{r_j=0,\ M_j\ge d\}\le \rho^d.                \tag{D3}
$$
This is where $p\ne1/2$ will matter.

## 2. A deterministic cost for long times with equal parities

A return to equal counts need not be a merger. At a date with $r_i=0$, let $b_i=T^i(x+k)-T^i(x)$ and $H_i=\max(1,|b_i|)$. On $\tau_k=j$, partition $[0,j)$ at successive dates of equal counts. An interval is either one step with equal bits or an excursion, starting with a disagreement and ending with the next return to equal counts. Each excursion contains at least two disagreements.

On a single equal step $H_{i+1}=3^{A_i}H_i/2$ since $b_i$ is a nonzero even integer. For an excursion of length $l$ with $s$ ones in each string,
$$
       b_{i+l}=2^{-l}(3^s b_i+Q'-Q),\qquad
       Q=\sum_{v=1}^s 3^{s-v}2^{t_v},                               \tag{D4}
$$
where $0\le t_1<\cdots<t_s<l$ are the positions of ones counted from the start of this interval. Use the same definition for $Q'$ on the other arm. We have $0\le Q,Q'\le 2^{l-s}(3^s-2^s)$, by putting every one as late as possible. Hence
$$
       H_{i+l}\le 3^s2^{-l} H_i(1+2^{l-s}).
$$
The right side is at least one, covering the final merger.

Let $L$ be the number of equal-bit steps with **unequal** counts just before the step, and let $L_0$ count the zeros among these steps. The sum of $l-s$ over the excursions is $L_0+M_j/2$ since the disagreements split equally between the two orientations. Taking base-two logs, each excursion costs at most $1+l-s$ beyond the ordinary drift. Since $H_j=1$ we get
$$
     j-(\log_2 3) N_j-\log_2 |k|\le M_j+L_0\le M_j+L.                \tag{D5}
$$
The use of the **first** merger is essential. After merging, a common zero step would no longer halve $H_i$.

## 3. Reading backwards when the odd counts differ

Put $x_i=T^i(x)$, $y_i=T^i(x+k)$ and use the integer
$$
 z_i=3^{(-r_i)_+}y_i-3^{(r_i)_+}x_i,\qquad
 b_i^*=\max(N_{i+1},N'_{i+1})-\max(N_i,N'_i).
$$
Then $z_0=k$, and at a merger $z_j=0$. Direct substitution gives
$$
       2z_{i+1}=3^{b_i^*}z_i+
          3^{(-r_{i+1})_+} B_i-3^{(r_{i+1})_+} A_i .                \tag{D6}
$$
In particular fixing the positions and orientations of the disagreements determines the entire path of $r$ and the exponent $b_i^*$ at every disagreement. At an equal-bit step $b_i^*=A_i$.

On a consecutive run of equal bits with $r_i=r\ne0$, the backward rule from $z_{i+1}$ is
$$
        z_i=2z_{i+1}\quad(A_i=0),\qquad
        z_i=(2z_{i+1}-c_r)/3\quad(A_i=1),\qquad
        c_r=3^{(-r)_+}-3^{(r)_+}.
$$
Here $c_r$ is prime to three. From any prescribed terminal integer $z$ the last bit can be one only if $2z\equiv c_r\bmod3$. A last zero preceded by a one requires $4z\equiv c_r\bmod3$. These conditions are disjoint.

Let $F_l$ bound, uniformly in $z,r\ne0$, the mass under independent Bernoulli bits of all strings of length $l$ permitting integral reverse steps. Take $F_0=F_1=1$. The last two bits can be $00$. The two remaining cases, ending in $1$ or ending in $10$, cannot both be available, so for $l\ge2$ an upper bound is
$$
       F_l=(1-p)^2 F_{l-2}+\max(p F_{l-1},p(1-p)F_{l-2}).
$$
Put
$$
          \zeta=\frac{p+\sqrt{p^2+4(1-p)^2}}{2}<1.                 \tag{D7}
$$
At length one a terminal state can allow both zero and one. For general $z$ use $F_l\le\zeta^{l-1}$ for $l\ge1$. This follows by induction from $\zeta>1-p$ and the defining quadratic.

For fixed disagreement positions with $M_j=d$, first fix their orientations. Read the runs backwards starting from $z_j=0$. Across each disagreement the earlier integer is uniquely specified by (D6), if it exists. Runs at $r=0$ cost probability at most one. Bound each run at $r\ne0$ by (D7) with the one-step loss. These bounds are uniform over its terminal state, so they multiply. There are at most $d$ such runs when $r_0=r_j=0$. For any lower bound $L_*$ on $L$, sum just over orientations with $L\ge L_*$. Their first-stream bits on the $d$ positions have total mass at most one. Thus for these orientations together the probability for a given mask is at most
$$
                             \zeta^{L_*-d}.                          \tag{D8}
$$
We can drop the initial condition $z_0=k$ in this argument. In fact (D8) counts the possible **first** strings for **any** integer starting gap simultaneously. The prescribed orientation fixes both bits at a disagreement, and at every other position the second bit equals the first. There is no sum over the values of $k$ here.

**Closing the proof.** Fix $p<b<\log_3 2$. The chance of $N_j>bj$ is at most $\exp(-2(b-p)^2j)$ by the binomial tail. On the other strings with $|k|\le e^{\eta j}$ and $d\le\delta j$, (D5) gives
$$
        L-d\ge (1-b\log_2 3-\eta/\ln2-2\delta)j .
$$
There are at most $\exp(j H(\delta))$ masks here for $0<\delta<1/2$, with $H(t)=-t\ln t-(1-t)\ln(1-t)$. Choosing $\eta,\delta$ small gives (D2) by (D8). For $p\ne1/2$ decrease $\eta$ below $-\delta\ln\rho$ and use the union bound over $k$ in (D3) for the other masks. Sum over $j\ge n$ to prove (D1).

On the indicated critical range take $b=0.616$, $\delta=1/2000$, $\eta=10^{-5}$. We have $\zeta<0.81$, $\rho<0.976$, $\log_2 3<1.585$ and $H(\delta)<0.00431$. Thus $L-d>0.0226j$, giving a net exponent above $0.0004$ in the small-mask estimate. In the large-mask estimate $-\delta\ln\rho-\eta>0.000002$, and $2(b-p)^2\ge0.000072$. These imply the asserted constants.

## 4. Competing words at the logarithmic budget

Let $a>1$ solve $a\ln a-(a-1)\ln(a-1)=\ln3$, and set
$$
      p=1/a,\qquad \theta=-\ln(1-p),\qquad \beta=3/(2\theta),
      \qquad B=an+\beta\ln(n+1)+O(1)
$$
with $B$ integral. Here $H(p)=p\ln3$ and $0.60908976<p<0.60908978$. In this section $B$ without a subscript denotes the budget. The cells are the units modulo $3^n$ with uniform measure $m_U$. Represent one by $n$ positive letters, read outermost first for $F_e(t)=(3t+1)2^{-e}$, with prefix sums $S_i$ and $S_n\le B$.

**Lifting a pair.** Pad at the inside by $B-S_n$ zero steps. The first stream has ones at times $B-S_i$, giving a bijection with the length-$B$ binary strings of weight $n$. By (D4) the cell is
$$
    2^{-B} Q\bmod 3^n,\qquad Q=\sum_{i=1}^n 3^{i-1}2^{B-S_i}.
$$
For two different words in the same cell put
$$
                         k=(Q-Q')/3^n .                              \tag{D9}
$$
This integer is the required starting gap. Indeed $3^n(x+k)+Q'=3^n x+Q$ is divisible by $2^B$ on the first cylinder. Divisibility specifies exactly the second cylinder by uniqueness of the solution modulo $2^B$. Thus the final states agree and $k\ne0$, since the parity coding is injective. For this pair $\tau_k$ is one plus the last time the bits differ. From the final state and counts one can invert all common trailing steps, and after an equal-state, equal-count merger no bits can differ.

**Theorem 2.** For a uniform cell the following are bounds on the chance that there exists **any** such pair.
* For $1\le t\le B$, the chance of $\tau_k\ge t$ and $|k|\le e^{10^{-5}\tau_k}$ is $O(n^{3/2}e^{-10^{-6}t})$.
* For each $\epsilon>0$, except on a set of measure $O_\epsilon(e^{-c_\epsilon n})$, all pairs satisfy
$$
      |k|\le C 2^{B+\epsilon n}/3^n,\qquad M_B<0.488 B .           \tag{D10}
$$
The constants can depend on the bound for the rounding and additive cost. No positive coverage is assumed.

For the first assertion each possible first stream has probability
$$
 p^n(1-p)^{B-n}=3^{-n}\exp(-\theta(B-an)).
$$
Multiply the strengthened (D1) by the reciprocal and divide by $2\cdot3^{n-1}$. Counting streams bounds the number of cells even when a stream has many partners.

For the gap upper bound, a prefix with $S_i\le ai-\epsilon n$ covers one cell modulo $3^i$. Under the independent letter probabilities $p(1-p)^{e-1}$ its probability is $3^{-i}\exp(-\theta(S_i-ai))$. Summing the covered measures over prefixes and $i$ costs at most $(3/2)n\exp(-\theta\epsilon n)$. Elsewhere, $Q/2^B\le 2^{\epsilon n}\sum_{i\ge1}3^{i-1}2^{-ai}$, a convergent series since $a>\log_2 3$. Apply (D9).

For the remaining assertion, fix $k$ and $d=M_B$. Encode the first bits at disagreements and the other first bits in two lists, preserving their orders. This is injective because the choice of which list to read next is predictable from the first stream already decoded and $k$. Equal weights force $d$ even, with $d/2$ ones in the first list. Thus the number of streams is bounded by
$$
 \binom d{d/2}\binom{B-d}{n-d/2}\le\exp\{B F_{n/B}(d/B)\},
 \quad F_s(q)=q\ln2+(1-q)H\big((s-q/2)/(1-q)\big).                \tag{D11}
$$
Use only feasible counts, with entropy interpreted continuously at endpoints. For $s>1/2$ this function decreases strictly on the feasible range, since at interior $q$ its derivative is $\ln(2\sqrt{x(1-x)})$ with $x=(s-q/2)/(1-q)$. Count all gaps in (D10), sum over $d\ge qB$, and divide by the number of cells. The resulting exponent per step is at most
$$
             \ln2+F_p(q)-2p\ln3+\epsilon p\ln2+o(1).
$$
At $q=0.488$ the first three terms sum to less than $-0.000019$. Taking $\epsilon$ at most $10^{-6}$ proves the assertion, and implies the result for larger $\epsilon$ too.

## 5. What remains

Even when both outer letters are small, *different* outer letters give $\tau_k=B+1-\min(e_1,e'_1)$, so an exponentially small fraction of cells permits such pairs with subexponential gap. For a common outer prefix the same argument applies after removing that prefix and charging its cost. On exact straight bridges ($S_n=B$, $S_i\ge i B/n$), one can take $\epsilon=0$ in the deterministic gap upper bound for large $n$. The exponential exceptions in Theorem 2 for $t$ proportional to $B$ are also negligible under the uniform straight-bridge word law. Its sample size is at least $\binom{B-1}{n-1}/n\gg3^n$ by rotating a composition at the minimum of its centred partial sums and using Stirling.

The remaining gap range still has exponential width, with upper rate $\ln2-p\ln3$ per bit. And $2p(1-p)=0.476198\ldots$, the disagreement fraction for two independent biased streams, is below the exclusion threshold. These bounds do not control the aggregate loss to the remaining competitors or give the matching logarithmic upper bound in [Q5](../problems/Q5.md).

[Deterministic checks](disagreements.py) · [Output](disagreements.txt). The proof uses no fair-law meeting estimate. For local background compare [ordered trajectories §7](../first-drop/ordered/manuscript.md) and [the fixed-budget reading of 539](../problems/reading/coalescence-539.md). The bias and a growing range of gaps are important here. No priority claim is made.
