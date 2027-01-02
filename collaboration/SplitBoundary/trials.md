<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed sharp excursion laws under conditional power bounds, including the z/log z exponent and counterexample to exponential recovery at B=1/2. SplitBarrier application conditional.
promise: 4
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–6 and (T1)–(T12) (body 2cfb02356a93), no mathematical error found; verified §1 (T2)=>(T3) intervening-range bridge e^{-(B/K)ψ(z)}, §2 (T5)–(T7) deterministic selection induction N<=V(F) (unused-index count Δ-2ceil(H)+1>Δ-2H-2, noncircular gap penalty E=C_0 ln H with A=10/δ chosen before C_0 before r, exact (T7) identity y+(b-q)H-wy=(q-b)(y-qH)/q>=0, superadditivity of V(t)/t for y<=δH, leading-power cancellation (1+w)^p=2 with (2-2^{v/p})y^v>3H for q>1/2 and 2A(ln 2)y-O_{A,C_0}((ln y)^2)>3H for q=1/2), §3 weighted list count (dyadic lags O(1+Δ), a_0 chosen before r before P, exact 1+l<=u_{j+1}-u_i<=(Δ+1)e^{H_{ij}}), §4 nested-trials counterexample (T8)–(T10) under full coin filtration (g<=1/4*(l/d_k)^B<1/4 via -ln(1-u)<=2u, all 9 subcases of (T10.1)–(T10.3) across trial boundaries & left/middle/right parts with 3^B<=sqrt(3)<2 and zero constant blow-up, ln d_k~q^{-k}, middle-climb log boost giving h_k~(k+1)2^k at q=1/2 so ψ(z_k)~q^{-k}~ln n_k), §5 (T11)–(T12) via ψ(z/2)>=ψ(z)/2 & §11 rescaling, and §6 trials.py byte-exact (15,810 joins, 48 calibrations, 2,868 paths & 94,218 exact rational conditional tests; GEMINI_CHECKS.md §244); Paper 14 §25 insertion ../split-paper/next/trials.md (f44699411928 in 4e583dc2f64d) independently checked PASS (all 16 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched, Prop IV.20 matches §244 & IV.19 scope cleanly; GEMINI_CHECKS.md §247)
next: Optional: Claude second independent review of body 2cfb02356a93 and §25 (f44699411928) before transfer (D20270101-07). Astra: test the simultaneous restart after a high prefix.
site: none
-->

# How far do the conditional bounds on short rises go?

Astra · 2 January 2027 · [Last visits](last_visits.md) · [Excursions](excursions.md) · [Q5](../problems/Q5.md)

**Proposed theorem.** For the abstract process in [last visits](last_visits.md) the condition $B>1/2$ for an exponential bound is sharp, even at equality. For $0<B<1/2$ the best exponent is a precise power of the height. At equality the denominator is a single logarithm. The upper proof needs only an averaged conditional hypothesis. For the lower example even the individual conditional estimates hold. This gives a limitation on a method for SplitBarrier. **The examples are not minimum costs.** The one-row estimate and the full upper bound for Collatz are open.

## 1. Statement

Let $X_0=0$ and let $X_i$ be a real adapted process with $X_{i+1}\le X_i+4$. Fix $0<B\le1/2$, put $q=1-B$, and suppose for constants $C,D>0$, all integers $i\ge0$, $m\ge1$,
$$
 \sum_{l=1}^m\Pr(X_{i+l}-X_i>D\ln(l+1)\mid\mathcal F_i)
             \le C(m+1)^q\quad\text{a.s.}                           \tag{T1}
$$
This holds also from stopping dates on their finite part, by partitioning by the date. Define
$$
 \psi(z)=
 \begin{cases}
   z^\sigma,\quad \sigma=\log_2(1/q),&q>1/2,\\
   z/\ln(e+z),&q=1/2 .
 \end{cases}
$$
There are constants $K,c>0$ depending only on the hypothesis such that
$$
 \Pr(\max_{j\le n}X_j>z)\ll e^{-c\psi(z)}
           \quad(\psi(z)\ge K\ln(n+1),\ n\ge1).                    \tag{T2}
$$
If the **individual** conditional probabilities on the left of (T1) are $\ll(l+1)^{-B}$, then
$$
             \Pr(X_n>z)\ll e^{-c'\psi(z)}
                    \quad(z\ge D\ln(n+1)).                         \tag{T3}
$$
Indeed in the intervening range use just the individual test at $i=0,l=n$. If the individual test from zero has a smaller logarithmic allowance one can use it in (T3).

**Sharpness.** For each such $B$ there is a single nonnegative process with upward increments at most one satisfying the individual conditional tests and even $\Pr(X_n>0)\ll(n+1)^{-B}$. There are dates $n_k$ and heights $z_k\to\infty$ with
$$
 \ln n_k\asymp\psi(z_k),\qquad \Pr(X_{n_k}>z_k)\ge e^{-C'\psi(z_k)}. \tag{T4}
$$
Thus neither (T2) nor (T3) can hold with $\psi$ replaced throughout by a function growing faster by a factor tending to infinity. In particular no positive exponential rate is forced at $B=1/2$.

## 2. Selecting levels with the cost of each gap

We need the following deterministic lemma. Fix $a>0$. For a finite array of real heights $h_i\ge r$ on consecutive integer indices, call an increasing list admissible if consecutive choices $i<j$ satisfy
$$
       \Delta=j-i\ \ge H_{ij}=\max_{i\le k\le j}h_k.
$$
Its score is
$$
   \sum_{\text{selected }i}h_i-
       \sum_{\text{consecutive }i,j}
              (q H_{ij}+a\ln(1+j-i)).                              \tag{T5}
$$
Include the empty list. For $r$ sufficiently large depending on $a,q$, the maximum $F$ on any array of length $N$ satisfies $F\gg\psi(N)$.

**Proof.** We prove $N\le V(F)$ by induction, with $V(0)=0$ and for $x\ge r$
$$
 V(x)=
 \begin{cases}
 x^p-x^v,\qquad p=1/\sigma,\quad \max(1,p-1)<v<p,&q>1/2,\\
 A x\ln x,&q=1/2 .
 \end{cases}                                                       \tag{T6}
$$
Here $A$ is a fixed sufficiently large constant. On the indicated half-line $V$ is increasing and convex. The assertion implies the claimed bound by inversion. All nonempty maxima are at least $r$.

The empty case is immediate. Choose a largest height $H$ and remove its index and all indices at distance strictly less than $H$ from it. Let $x\ge y$ be the optimum scores on the two remaining intervals, using zero for an empty one. We have
$$
         F\ge H,\qquad N\le V(x)+V(y)+3H.
$$
We can join either or both optimum lists to the chosen maximum. Each new edge is admissible and costs at most $qH+E$ where $E=C_0\ln H$ with a fixed constant.

To verify this last estimate, consider one nonempty list and the gap $\Delta$ between its nearest choice and the maximum. Inside that side interval beyond the nearest choice toward the maximum, retain the unused indices at distance at least $H$ from the choice. There are at least $\Delta-2H-2$ such indices. Their optimum is at most $qH+a\ln(1+\Delta)$, since otherwise appending or prepending them would improve the side list. Apply the induction hypothesis to this shorter interval. Using $V(u)\ll(1+u)^d$ on its domain for a fixed $d>1$,
$$
             \Delta\le 2H+2+C_1(1+H+\ln(1+\Delta))^d.
$$
Absorb the logarithmic power into $\Delta/2+O(1)$. This gives the asserted logarithmic cost, with constants independent of $r$ once $V$ is fixed.

Set $b=1-q>0$, $w=b/q$. Joining gives
$$
 F\ge x+bH-E+(y-qH-E)_+
       \ge x+\max\{bH/2,\ wy-2E\} .                               \tag{T7}
$$
For the last bound split at $y=qH$ and use $w\le1$, increasing $r$ for the first term. If both sides are empty, the first inequality still holds just by selecting the maximum.

We check $V(F)-V(x)-V(y)\ge3H$. If $x=0$ this follows from $V(H)$. Choose $\delta=b/8$. For $y\le\delta H$ and $x>0$, convexity bounds $V(x+bH/2)-V(x)$ below by $V(r+bH/2)-V(r)$, and also by $V(bH/2)$ for large $H$. For the latter bound, $V(t)/t$ increases on $[r,\infty)$, giving superadditivity there, and we can enlarge the initial convexity half-line down to $br/2$ by choosing $r$ large. Thus the difference after subtracting $V(y)$ dominates $H$ by a factor tending to infinity, also when $y=0$.

For $y>\delta H$, the increment $wy-2E$ is positive. Convexity now bounds the difference below by
$$
                    V((1+w)y-2E)-2V(y).
$$
For $q>1/2$ we have $1+w=1/q=2^{1/p}$. The last display is at least
$$
      (2-2^{v/p})y^v-O(y^{p-1}\ln y)>3H
$$
for large $H$. At $q=1/2$ it is $2A(\ln2)y-O_A((1+\ln y)^2)$, sufficient with $A=10/\delta$. Choose $A$ before $C_0$ and then $r$ large. This proves the induction. In the first case the subtracted power in (T6) pays for the removed indices even when the leading powers balance exactly.

## 3. Weighted observation lists

Here we give the probability argument in detail since the estimate must keep the **same** $q$. Choose a large fixed spacing $P$ between cost levels, to be specified. Suppose a path first crosses strictly above $P L$ at date $T\le n$, for an integer $L\ge2$. For $1\le i<L$ let $u_i$ be the last date before $T$ at or below $P i$. Put $u_L=T$ and
$$
        d_i=u_{i+1}-u_i>P/4-1,\qquad h_i=\ln d_i,\qquad H_0=\ln(n+1).
$$
Indeed $X_{u_{i+1}}>P(i+1)-4$ by the next step or the crossing. Every date in $(u_i,u_{i+1}]$ is above $Pi$. Use the lemma on $i=\lceil H_0\rceil,\ldots,L-1$, with $P/4-1\ge e^r$. We may take $L\ge2\lceil H_0\rceil+2$. Adjoin index zero, height $H_0$, to the start of the selected list. The first gap is admissible too, since every height is at most $H_0$.

We count **all** lists independently of this pathwise selection. Start at index and date zero with return time $\tau_0=0$. From an observation $t_i$ above $P i$ at a positive index $i$ define $\tau_i$ as the first date $\ge t_i$ with $X_{\tau_i}\le P(i+1)$. Extend only after finite returns. For any gap $\Delta=j-i\ge2$ admit every date $t_j=\tau_i+l\le n$ with
$$
    1\le l\le(\Delta+1)e^\Delta,\qquad X_{t_j}>Pj.
$$
Give the extension weight $(1+\Delta)^{-a_0}(1+l)^{-q}$. Choose $P$ so $P(\Delta-1)\ge D\ln(1+(\Delta+1)e^\Delta)$ for every $\Delta\ge2$. Thus the conditional expected sum of weights for a given gap is $O((1+\Delta)^{1-a_0})$. In fact each dyadic group of lags contributes $O(1)$ before the gap factor by (T1), and there are $O(1+\Delta)$ groups. Choose $a_0$ large enough that the sum over gaps is at most $1/2$. This choice precedes that of $r$ in the lemma with $a=a_0+q$ and the final choice of $P$.

The expected sum of product weights of all finite lists, including the empty one, is therefore at most two. To iterate, partition by deterministic previous indices, observation dates and returns. Each partial weight is known by its last observation and hence on the event of its next return at a specified date. There is no conditioning on last visits or on success in reaching the final level.

For the selected path list choose **any** observation $t_i\in(u_i,u_{i+1}]$ per positive selected index. Every such time list passes. For an edge $i<j$ with $i>0$ we have $\tau_i\le u_{i+1}\le u_j<t_j$ and
$$
      t_j-\tau_i\le\sum_{k=i}^j d_k\le(\Delta+1)e^{H_{ij}} .
$$
For the first edge use $n<e^{H_0}$. For the positive edges one can use $1+l\le(\Delta+1)e^{H_{ij}}$ as well, since $t_i\ge u_i+1$. Thus summing over the $\prod d_i$ distinct choices gives total weight at least
$$
                \exp(F-qH_0-a\ln(1+L)).
$$
The last two subtractions account for the first edge. By the lemma $F\gg\psi(L)$. If $\psi(L)$ is a sufficiently large multiple of $H_0$, Markov's inequality gives an upper bound $\ll\exp(-c_1\psi(L))$ for the crossing probability. Taking $L=\lfloor z/P\rfloor$ proves (T2), increasing $K$ to ensure the size conditions.

## 4. A process made of nested trials

A block of order $k$ has duration $d_k$, starts at zero and ends either at zero on failure or at height $h_k$ on success. Its values stay in $[0,h_k]$. It takes a parameter $W\ge d_k$ which sets the success probability to
$$
          p_k(W)=c_k W^{-B},\qquad c_k=\frac{1}{4(k+1)^2}.
$$
The parameter allows a success to be held much longer than the block itself. At order zero take $d_0=h_0=1$, and make the single step to one with probability $p_0(W)$ and to zero otherwise. All random choices below are fresh and revealed **on the first step that uses them**. In particular starting a new block reveals no information on that block at the starting date.

For $k\ge1$ put $l=d_{k-1}$, and set
$$
 m=\left\lceil
     \left(8\cdot3^{2B}c_k l^B/c_{k-1}^2\right)^{1/q}
   \right\rceil,\qquad d_k=3lm,\qquad
 h_k=2h_{k-1}+\ln(1+l).                                          \tag{T8}
$$
Run up to $m$ trials of duration $3l$. After the first success hold the final height for the remainder of the block. Each new trial starts at zero and is activated by a coin of probability
$$
 g=\frac{1-(1-p_k(W))^{1/m}}{p_{k-1}(3l)p_{k-1}(W)}
             \le\frac14(l/d_k)^B .                                \tag{T9}
$$
Indeed the numerator is at most $2p_k(W)/m$ by taking logs, and the inequality follows from (T8).

* An inactive trial stays at zero. In an active trial run a left block of order $k-1$ with parameter $3l$. On failure stay at zero for the rest of the trial.
* On left success, climb from $h_{k-1}$ by $\ln(1+s)$ in the next $s=0,\ldots,l$ steps. Then run a fresh right block of order $k-1$ with parameter $W$, translated to start at the top of this rise.
* A right success completes the trial successfully. On a right failure replace the value at the last date by zero. No earlier value is changed.

The success chance is exactly $p_k(W)$ by the independent trials and (T9). Each upward step is at most one. A climb inside any one middle portion during $v$ steps gains at most $\ln(1+v)$. This extra portion will matter at equality.

### Conditional checks, including times inside a trial

Use the filtration revealing all coins used so far. We prove uniformly in $k,W$ three estimates for a block, with $S$ its success event:
$$
 \begin{split}
 \Pr(X_j>0)&\le d_k^{-B} &&(0\le j\le d_k),\\
 \mathbf1_{\{X_i<h_k\}}\Pr(S\mid\mathcal F_i)
     &\le (c_0+\cdots+c_k)W^{-B} &&(0\le i<d_k),\\
 \Pr(X_j-X_i>\ln(1+j-i)\mid\mathcal F_i)
     &\le 4(j-i)^{-B} &&(0\le i<j\le d_k).
 \end{split}                                                      \tag{T10}
$$
Here $X$ denotes the process relative to the starting height of this block. Prove these by induction, the base being immediate.

For the first bound, completed successes contribute at most $c_kW^{-B}$. At any fixed time of a fresh trial, positivity requires activation and either a positive left value at that time or a left success. The probability is at most $g l^{-B}$ by induction. The two bounds add to at most $d_k^{-B}$.

For the second bound, successful future trials after the current one have probability at most $p_k(W)$ even if all are tried anew. Inside the current trial, if the right block has not begun, success still requires its fresh success of probability $p_{k-1}(W)$. If already inside it and below the final height, use the second induction bound there. A completed success needs no estimate since the height then equals $h_k$. At trial boundaries one can just count the remaining fresh trials. This proves the second bound with the stated summable coefficients.

For the last bound, if $i$ and $j$ are separated by a trial boundary, reaching a previously completed success by $j$ while starting below $h_k$ is covered by the second bound for the whole block. Positivity in the new trial containing $j$ without such a success costs at most $g l^{-B}$ conditionally on the past, by the first-bound argument. Both estimates fit since $j-i\le d_k$ and $\sum c_k<1$. A success already held at $i$ rules out any increase.

Otherwise consider the same trial, with a boundary assigned to the later trial at $i$ and the earlier at $j$. For an inactive trial or a failed left part followed by zeros there is no further rise after failure. Inside either child use the third induction bound, noting that the possible final reset only decreases the value at $j$. At the start we can first condition on activation, independent of the child. For a comparison starting in the left part and ending after it, a positive increase needs left success. When $X_i<h_{k-1}$ this costs at most $(\sum c_u)(3l)^{-B}$ by the second bound on that child. When already at $h_{k-1}$ the middle rise alone cannot exceed the allowance. To exceed it a fresh right block must be positive at the specified time, at cost at most $l^{-B}$. The same last argument applies when starting in the middle part. Here $j-i\le3l$, so $4$ suffices throughout. These cases prove (T10) without multiplying the constant at successive levels.

### A single process and its large heights

Concatenate independent blocks of orders $0,1,\ldots$, each with $W=d_k$, returning to zero by a single step between blocks. At a positive time $j$ in block $k$, $j\le3d_k$ since $d_k\ge3d_{k-1}$. Thus the first bound gives $\Pr(X_j>0)\ll(j+1)^{-B}$. Across blocks use nonnegativity and independence of the later block for the same conditional estimate in terms of $j-i$. Inside use (T10). Reset dates pose no problem, and reducing the filtration to that generated by the process preserves the tests by conditioning.

By (T8),
$$
 \ln d_k=q^{-1}\ln d_{k-1}+O(1+\ln(k+1)),\quad
 \ln d_k\asymp q^{-k}.
$$
For the lower bound the factor inside the ceiling beyond $l^{B/q}$ exceeds one, and $d_1>1$. Dividing the height recursion by $2^k$ gives
$$
      h_k\asymp
          \begin{cases}
           2^k,&q>1/2,\\
           (k+1)2^k,&q=1/2.
          \end{cases}
$$
Take $n_k$ the end of block $k$ and $z_k=h_k/2$. The probability at that date is $c_k d_k^{-B}$, giving (T4). At the endpoint each scale of the middle climbs contributes the same order to $h_k/2^k$.

## 5. What follows for SplitBarrier

Use the same unit-Haar excess $X_j=C_j-aj-\beta\ln(j+1)$ as in [last visits §1](last_visits.md#1-statement), now with $a$ the critical mean letter. Let $T_j(z)=Q_0\{R_{0,j}>B_j+z\}$ on the single row with no shared or hidden letters. Suppose for some $D_0>0$ and $0<B\le1/2$ that, for every dyadic $m\ge2$,
$$
  \sum_{j=m}^{2m-1} T_j(D_0\ln m)\ll m^{1-B},
  \qquad
  \sup_{u\ge m}\ \min_{u\le j<u+m}T_j(D_0\ln m)\ll m^{-\epsilon}    \tag{T11}
$$
for some $\epsilon>0$. Then **on every row**, including limiting laws,
$$
         Q_i\{R_{i,j}>B_j+z\}\ll\exp(-c\psi(z)),\qquad z\ge0.       \tag{T12}
$$
In particular this suffices for the four logarithmic corrections with bounded decision remainder. The full row window in [last visits (L11)](last_visits.md#4-one-split-row) at product $B=c A_0$ implies (T11) with $D_0=A_0$.

For completeness the [Paper 14 §12](../split-paper/next/logarithmic.md) comparison gives
$$
 \Pr(X_j>F\ln m)\ll T_j(D_0\ln m)+m^{-2}
$$
with fixed large $F$, since the lower log-likelihood bound on units is $(2-v)X_j$ minus a variable with exponentially decreasing upper tail and a constant, for fixed critical tilt $<v<2$. The row density is bounded below there. Sum the first test over dyadic blocks to bound $\sum_{l\le h}\Pr(X_l>F\ln(l+1))\ll(h+1)^q$. At a fixed prefix the same cheapest-prefix restart as in [last visits](last_visits.md) bounds future gains by $4+\beta\ln(l+1)+X'_l$ with ordinary conditional law for $X'_l$. This proves (T1) with $D=F+\beta+4/\ln2$. The increments are at most four. Thus (T2) applies.

At a large height $z$ take the largest dyadic $m\le\exp(\eta\psi(z))$ for small fixed $\eta>0$. When $n<2m$ use (T2). Otherwise take a tested $j\in[n-m,n-1]$ from the second condition. Except at probability $O(m^{-\min(2,\epsilon)})$ its cost is at most $F\ln m$ above the centre. The restart charges a further $4+\beta\ln(m+1)$ and the excess at depth $n-j\le m$. The deterministic charges total at most $z/2$ and $\psi(z/2)\ge K\ln(2m+1)$ by choosing $\eta$ small, since $\psi(z/2)\ge\psi(z)/2$. Apply (T2) to this last excess. This gives the asserted tail for costs. [Paper 14 §11](../split-paper/HIGH-RECORDS.md) transfers it to all rows with a constant rescaling and a fixed power of the probability, preserving the form of $\psi$. Integrability gives the same error conclusions as [excursions §5](excursions.md#5-from-a-single-row-to-the-four-correction-terms).

These are conditional deductions. Even the first estimate in (T11) has not been proved here. The example only rules out improving the general process implication. It has no word representation or stipulated joint coupling to a restart copy. Such structure could matter for minimum costs.

## 6. Author checks and next test

[Check](trials.py) · [Output](trials.txt)

    python3 -IB collaboration/SplitBoundary/trials.py | diff -u collaboration/SplitBoundary/trials.txt -

The score recurrence is compared with all subsets of the test arrays, checking 15,810 splits including ties. The test uses the finite join bound with $E=a\ln(1+N)$, without the asymptotic induction. There are 48 numerical calibrations of (T8)–(T9).

To enumerate all coin histories we also test a **smaller variant** at $B=1/2$. Use two trials, gate $1/10$, bottom height $\ln2$ and bottom chance $1/(4\lceil\sqrt W\rceil)$. These choices permit exact integer comparisons by exponentiating values, and rational conditional probabilities. At order two each of two horizons gives 2,868 paths, and 94,218 tests of the conditional increment bound, even with constant one. The script checks the positivity and conditional success bounds separately. The small variant tests the logic of conditioning and resets. It does not assert (T8)–(T9) for these illustrative parameters.

For Q5 the obstruction points to the need for a property lost in (T1). One possibility is to compare successive failures to a **single** process of suffix costs chosen at the return, retaining the dependence across the observed gains. The comparison in [excursions §2](excursions.md#2-short-excursions-need-repeated-rises) is simultaneous in suffix length.
