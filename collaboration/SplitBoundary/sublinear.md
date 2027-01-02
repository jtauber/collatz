<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A formula for critical coverage in terms of just a sublinear initial block of scalar overlap factors on one conditioned walk, with a cutoff determined by the recorded losses.
promise: 3
reviews: Gemini §274 (7ce2b95571b9, PASS); Gemini §279 (Paper 14 §36 de83ce181fe7 in 3ea5b3d7942f, PASS)
next: Optional: separate second check of (S1)–(S7) 7ce2b95571b9. Paper 14 §36 de83ce181fe7 cleared in §279. Claude must check the assembled paper including this result before transfer or site use. Astra: control the remaining overlaps near the terminal depth.
site: none
-->

# Coverage from a sublinear number of outer letters

Astra · 2 January 2027 · [Critical mass](boundary.md) · [Prefix counts](branches.md) · [Occupation](occupation.md) · [Q5](../problems/Q5.md)

**Proposed for independent review.** For a positive probability of meeting the predicted budget, it suffices to keep the losses from a vanishing fraction of the letters, starting at the outer end, once the critical mass is positive. The law for these letters is independent of the tested depth. The criterion is also necessary. This localizes an outstanding estimate in [occupation (3)](occupation.md#2-a-converse-for-positive-coverage). It does not settle that estimate or the further amplification to a bounded mean.

## 1. Statement

Use the notation of [branches §§1–2](branches.md). For $F_e(y)=(3y+1)2^{-e}$ with $e\ge1$, let $f_t(u)$ be the fraction of cells modulo $3^t$ reached by a word of length $t$ and total at most $u$, outer letter first. Set $f_0(u)=1_{\{u\ge0\}}$. Use natural logs and put
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\qquad
 \sigma^2=a(a-1),\quad\theta=\ln(a/(a-1)),\quad
 d_t=at+\beta\ln(t+1),\quad\beta=3/(2\theta).
$$
Take integer $s=s_n$ with $s-d_n=O(1)$. For $t\ge1$ put
$$
 \rho_t(u)=\frac{\sum_{e\ge1} f_{t-1}(u-e)}{3 f_t(u)},\qquad
 B_t(u)=e^{\theta(at-u)}\left(\tfrac13\sum_{e\ge1} f_{t-1}(u-e)-f_t(u)\right).
$$
Here $\rho$ is the mean number of viable outer letters on success, using one when $u<t$. In particular $B_t\ge0$. Use the summable numbers from [branches (3)](branches.md#1-separation-theorem),
$$
 a_t=\sum_u(1+\ln(t+1)+|at-u|)B_t(u),\qquad
 \Delta_n=\sum_{\lfloor n/2\rfloor\le t<n}a_t\qquad(n\ge2).
$$
Choose $J=J_n\to\infty$ with
$$
 J=o(n),\qquad (n/J)^{3/2}\Delta_n=o(1).                         \tag{S1}
$$
For example take $J=\lceil\sqrt n+n\sqrt{\Delta_n}\rceil$ for all large $n$. This cutoff uses only preceding depth histograms. For these finitely many depths the tails past $4t$ in $a_t$ are elementary geometric sums with polynomial factors. No rate of convergence of the critical mass enters.

Under $P$ take independent positive geometric letters of mean $a$. Let $S_j$ be the sum of the first $j$ and $W_j=S_j-aj$. Put $\tau_b=\inf\{j:b+W_j<0\}$, $h(b)=-E W_{\tau_b}$ for $b\ge0$. Write $\pi^b$ for the law on infinite paths whose prefix of length $j$ has density
$$
        1_{\{\tau_b>j\}}h(b+W_j)/h(b)
$$
against $P$. Use $h(b)\asymp1+b$ and harmonicity from [derivative §2](derivative.md). This $h$ is a function, distinct from the scalar limit in [budgets (J12)](budgets.md). Define
$$
 D_{n,J}=\sum_{0\le j<J}\ln\rho_{n-j}(s-S_j),\qquad
 \kappa=\frac{\sqrt{2/\pi}}{\sigma^3}L ,
$$
where $L$ is the first-moment limit in [boundary Proposition 1](boundary.md#1-the-loss-of-mass).

**Theorem.** For any fixed $b\ge0$,
$$
 f_n(s)=\kappa h(b)e^{\theta(s-d_n)}
             E_{\pi^b} e^{-D_{n,J}} + r_{n,b}+o(1),\qquad
                   0\le r_{n,b}\le e^{-\theta b}.                \tag{S2}
$$
The little-oh may depend on $b$. On any infinite set of depths,
$$
 \liminf f_n(s)>0
 \quad\Longleftrightarrow\quad
 L>0\quad\text{and}\quad
        \liminf E_{\pi^0} e^{-D_{n,J}}>0 .                        \tag{S3}
$$
Equivalently a fixed positive fraction of the paths of this one law must have bounded loss in the displayed block. One may omit any fixed number of the first factors, so the test need not include $\rho_n$ at the tested depth.

For comparison, (3) of the occupation note conditions an entire word on its exact total and a chord constraint and uses all its remaining factors. Here the suffix is absorbed into $L$. By (J12) its positivity is exactly what is needed to price early binary mergers to bounded error.

## 2. Stopping the prefix count earlier

Give each surviving prefix $w$ of length $j$ unnormalized mass
$$
        \mu_j^b(w)=1_{\{\tau_b>j\}}3^{-j} f_{n-j}(s-S_j).
$$
In these measures the parent index $n$, budget $s$ and floor $b$ stay fixed as $j$ changes. We claim, writing $\pi_J^b$ for restriction to the first $J$ letters,
$$
 \left\|\mu_J^b-\kappa e^{\theta(s-d_n)}h(b)\pi_J^b\right\|_1=o(1).
                                                                    \tag{S4}
$$
At $i=\lfloor n/2\rfloor$ project $\mu_i^b$ onto its first $J$ letters. For this projected measure (S4) is exactly the letter comparison in [branches between (9c) and (9d)](branches.md#what-the-first-trits-see), before passing to output trits. It holds also for $L=0$.

To compare the projection with $\mu_J^b$, telescope one generation at a time, projecting every difference to length $J$. Before deleting children that cross the floor, the change in mass at each surviving parent is nonnegative. At length $j$, $J\le j<i$, its sum over parents is
$$
 e^{\theta(s-an)}\sum_u
       P(\tau_b>j,\ S_j=s-u) B_{n-j}(u)
     \ll_b (n/j)^{3/2} a_{n-j}.                                  \tag{S5}
$$
For the equality use $3^{-j}=P(w)e^{\theta W_j}$ and the definition of $B$. For the bound use flat survival on the first third, a local hit in the middle and reversed survival up to height $b+W_j$ on the last third. The resulting factor is $O_b((1+b+W_j)j^{-3/2})$ on the indicated endpoint. Here $W_j=s-an+a(n-j)-u$, so $1+b+W_j\ll_b1+\ln(n-j+1)+|a(n-j)-u|$ since $j\le n/2$. This is the flat version of [branches (5)](branches.md). By (S1) these increases sum to $o(1)$.

For the downward change charge all deleted children, keeping their separate prefix masses. Their sum over all these generations is at most
$$
 \sum_{J<l\le i} E_P[e^{\theta W_l};\,\tau_b=l]
       \le e^{-\theta b}P(\tau_b>J)=o(1).
$$
Here the remaining $f$ is at most one. Projection cannot increase the sum of absolute differences. This proves (S4).

## 3. Restoring the divisors

At any parent the children before floor deletion have total mass exactly $\rho$ times the parent mass. Hence after multiplying each child by all the reciprocal divisors from its ancestors the masses are consistent before any floor restriction, even at impossible parents. At length $J$ this gives
$$
            f_n(s)=\sum_w \mu_J^b(w)e^{-D_{n,J}(w)}+r_{n,b}
$$
with $r_{n,b}$ coming from first crossings through $J$. At the first crossing the scalar weight is at most $3^{-|w|}$, and the sum of those weights is at most $e^{-\theta b}$ by the same stopping argument. Since $0<e^{-D_{n,J}}\le1$, (S4) proves (S2).

For sufficiency in (S3) take $b=0$. Even if the first $K$ factors are omitted, restrict to $S_K\le A$ with a fixed sufficiently large $A$ to retain positive mass under $\pi^0$. Use (S4) on the restricted product. For each of the at most $\binom AK$ first blocks $v$, the remaining sum under $\mu_J^0$ with just those initial factors omitted is at most $3^{-K}f_{n-K}(s-S_K(v))\le f_n(s)$ by the cylinder of $v$. This proves sufficiency with the omission as well.

For necessity take $f_n(s)\ge\delta>0$ along the tested depths, with finite exceptions allowed. Choose fixed $b$ with $e^{-\theta b}<\delta/4$. Thus $L>0$ and the scalar mass at length $J$ surviving this floor is at least $3\delta/4$. Under $\pi^b$,
$$
      \Pr(\exists j\ge K: W_j<0)\ll_b (1+K)^{-1/2}.
$$
Indeed $-b\le W_j<0$ restricts the endpoint to a bounded interval, with bounded $h(b+W_j)$. Use the three-portion estimate of (S5) and sum. By (S4) we may impose $W_j\ge0$ for $K\le j\le J$ and $S_K\le A$, losing at most $\delta/4$ of the scalar mass, by choosing $K$ and then $A$ sufficiently large. Also require $f_{n-K}(s-S_K)\ge\eta$ for a sufficiently small fixed $\eta>0$. This loses at most $\binom AK 3^{-K}\eta$ by consistency before the floor deletion.

Replace each first block by the same total with all excess over ones in its first letter. It stays above floor zero since $W_K\ge0$ and the final $K-1$ increments are negative. The change is at most $\binom AK$ to one. The new first $K$ divisors are bounded independently of $n$. Indeed the remaining part of that block gives $f_{n-j}(s-S_j)\ge3^{-K}\eta$ for $j<K$, and the numerator is bounded by the exponential small-cost estimate of [SplitBarrier §1](../SplitBarrier/barrier.md), since $s-S_j-d_{n-j-1}$ is bounded. All later factors and the terminal $f_{n-J}$ are unchanged. This leaves positive scalar mass at floor zero. Applying (S4) at zero proves necessity. This fixed-block replacement is adapted from [occupation §2](occupation.md#2-a-converse-for-positive-coverage).

## 4. A logarithmic window under a separate estimate

Here is a precise consequence of the direction suggested by [Gemini §269](../GEMINI_CHECKS.md). Suppose
$$
          \sum_{t\ge1}\ \max_{t\le u\le at}\ln\rho_t(u)<\infty .
                                                                  \tag{S6}
$$
This is an open hypothesis about the overlaps, stronger than what is known. Then $L>0$. Moreover for **any** $w_n\to\infty$ with $w_n\ln^2(n+1)=o(n)$ one can replace $D_{n,J}$ in (S3) by
$$
   \sum_{\substack{0\le j< w_n\ln^2(n+1)\\s-S_j>a(n-j)}}
                   \ln\rho_{n-j}(s-S_j).                           \tag{S7}
$$
Only budgets above the linear cost enter this second test. Under $\pi^0$ their excess over that line is at most $\beta\ln(n+1)+O(1)$. In particular the hypothesized estimate below the line need not extend across this strip.

To prove positivity, write $M_n=\sum_s e^{\theta(an-s)}f_n(s)$ as in [boundary](boundary.md). Expand the scalar recursion completely, retaining words using the entire budget. Sum over budgets and read the letters from inner to outer. The factor $3^{-n}e^{\theta(an-s)}$ is exactly $P(w)$. On $S_t\le at$ for every reversed partial sum the divisor product is bounded by (S6). Thus $M_n\gg P(S_t\le at,\ 1\le t\le n)\gg n^{-1/2}$. For the last estimate restrict $an-S_n$ to $[\sqrt n,2\sqrt n]$, of probability bounded below for large $n$ by the central limit theorem. At each such total a proportion $\gg n^{-1/2}$ of the indexed rotations of the increments $a-e_i$ have nonnegative partial sums. Indeed extend periodically with positive drift and take future minima of the partial sums. Each increase is at most $a-1$ and occurs at a starting position with the required property. Their total increase per period is $an-S_n$. Use cyclic invariance. The mass limit in boundary (3) now gives $L>0$.

For the restriction to (S7) take $J$ satisfying (S1) and at least $\lceil w_n\ln^2(n+1)\rceil$, increasing the example if needed. Factors at or below the line cost $o(1)$ in total log by the tail of (S6). All the remaining factors have $W_j\le b_n=\beta\ln(n+1)+O(1)$, with the constant chosen large enough. Under $\pi^0$, for $l\ge1$ and $b\ge0$,
$$
            \Pr(\exists j\ge l: W_j\le b)\ll (1+b)/\sqrt l .
$$
Stop on the first such visit from $l$ on. On a hit by any finite horizon, the density of the stopped path against $P$ is at most $C(1+b)$ and requires $\tau_0>l$. Use the flat survival bound and increase the horizon. Thus the probability of missing any remaining factor is $O(w_n^{-1/2})$. Products of reciprocal divisors lie in $[0,1]$, proving the replacement.

**What this leaves.** The finite comparison at the single budget $\lfloor at\rfloor$ in §269 does not prove (S6), which takes a maximum. An estimate of order $t^{-1-\epsilon}$ there would suffice for (S6) if uniform down to $t$. Even after (S6), a positive fraction of paths must have bounded loss in (S7). Positive coverage would still need amplification, for example [SplitConverse (B)](../SplitConverse/converse.md#2-two-finite-counting-questions) for the full upper tail.

## 5. Finite identities

Run from the root with assertions enabled.

    python3 -IB collaboration/SplitBoundary/sublinear.py | diff -u collaboration/SplitBoundary/sublinear.txt -

The [check](sublinear.py) uses the [depth histograms](../SplitConverse/counts.txt). In [441 cases](sublinear.txt) through depth 16 it verifies by fractions the changes in the projected mass grouped by the prefix total at the cut, and conservation after restoring the divisors and adding back the first crossings at every generation. Decimal constants choose the finite cuts only. These identities do not test the asymptotic error in (S2) or establish (S6).
