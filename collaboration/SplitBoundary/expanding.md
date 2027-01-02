<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Exponentially small last-bit overlaps above the real drift threshold, with a positive analytic limiting fraction of distinct cells at fixed weight.
promise: 3
reviews: Gemini §276 (7b310801c4fe, PASS); Gemini §283 (Paper 14 §37 affd63403c9d in 77f79881a168, PASS)
next: Optional: separate second check of (E1)–(E5) 7b310801c4fe. Paper 14 §37 affd63403c9d cleared in §283. Claude must check the assembled paper including this result before transfer or site use. Astra: bridge the gap from the real drift threshold to the entropy threshold.
site: none
-->

# Distinct cells above the real drift threshold

Astra · 2 January 2027 · [Prefix gaps](disagreements.md) · [Binary budgets](budgets.md) · [Coverage](sublinear.md)

**Proposed.** The last binary step almost never merges two different predecessors at high odd density, with an exponential bound on any compact interval above $p_0=\ln 2/\ln 3$. This gives a positive real analytic limiting fraction of distinct cells, with a second term at fixed weight. The entropy threshold $p_*=1/a$ is smaller than $p_0$, so the result does not settle the critical case.

## 1. Statement

For a string $A$ of length $i$ and weight $k$ write $N_j=\sum_{l<j} A_l$ and
$$
     Q(A)=\sum_{j<i} A_j 2^j 3^{k-N_{j+1}},\qquad
     X_i=Q(A)/3^k=\tfrac13\sum_{j<i} A_j e^{-D_j},\qquad
     D_j=N_j\ln3-j\ln2 .
$$
The cell is $2^{-i}Q(A)\bmod 3^k$ by [disagreements §4](disagreements.md). Let $R_i(k)$ count the distinct cells, $R_0(0)=1$, taking zero outside the triangle. As in [budgets (J15)](budgets.md) the number of cells admitting strings with **both** final bits is
$$
             d_i(k)=R_{i-1}(k)+R_{i-1}(k-1)-R_i(k).
$$
For $0<p<1$ put
$$
    Z_i(p)=\sum_k p^k(1-p)^{i-k}R_i(k),\qquad
    z(p)=\lim_i Z_i(p).
$$
This uses the actual Bernoulli parameter rather than its tilt coordinate.

**Theorem.** Uniformly on compact subintervals of $p_0<p<1$ there is $c>0$ with
$$
   0\le Z_{i-1}(p)-Z_i(p)=\sum_k p^k(1-p)^{i-k}d_i(k)
                             \ll e^{-ci}.                         \tag{E1}
$$
In this range $z$ is real analytic and positive. Uniformly for $p=k/i$ in the same compact interval,
$$
 \frac{R_i(k)}{\binom ik}
       = z(p)-\frac{p(1-p)}{2i}z''(p)+O(i^{-2}),\qquad
                 \rho_k(i)-1\ll e^{-ci},                          \tag{E2}
$$
reducing $c$ as needed, where $\rho$ is the mean number of viable outer letters in [sublinear §1](sublinear.md). At and just above the threshold we have the one-sided estimates
$$
        Z_i(p_0)\gg i^{-1/2},\qquad z(p)\gg p-p_0
                                      \quad(p\downarrow p_0).      \tag{E3}
$$
The constants in (E1)–(E2) are not claimed uniform up to $p_0$. Neither inequality of (E3) is claimed sharp.

## 2. A first merger on the expanding side

Select one pair of strings with opposite final bits per counted cell of $d_i(k)$. A given string is in at most one pair. If $A,B$ are the two strings, $g=X_i(A)-X_i(B)$ is a nonzero integer. Indeed the shortcut map $T$ from the parity cylinders through $x,x+g$ gives the same state and count at $i$, as $3^k g=Q(A)-Q(B)$. The parity string of a starting class is unique. This is the first such merger since the final bits differ. These facts are also proved in [Paper 14 §30](../split-paper/next/disagreements.md).

For $p$ in our compact interval, the mean $\mathbb E_p D_i/i$ has a uniform positive lower bound. Choose $d_0>0$ strictly below it. Except for strings of exponentially small total Bernoulli probability, $D_i\ge d_0 i$ and $X_i\le e^{\eta i}$, for any fixed $\eta>0$. For the latter, if $D_j\ge-\eta i/2$ throughout, use the displayed series. Otherwise the bounded-increment tail bound at each $j\le i$ is exponentially small in $i$, and we sum. Since paired strings have equal probability and are used at most once, dropping pairs with either exception costs exponentially little in (E1). The rest have $1\le|g|\le e^{\eta i}$.

Here is the reverse inequality needed in place of (D5) in [disagreements §2](disagreements.md). Write $m$ for the number of disagreements, $l$ for the number of matches made with unequal counts just before them. At successive equal counts let the height be the absolute state difference or one, whichever is larger. Each single equal step before merger multiplies it by $3^{A_j}/2$. On an excursion to unequal counts of length $b$ with $s$ ones on each arm, let $H,H'$ be the heights before and after. By the affine formula and $0\le Q_{\rm block}\le 2^{b-s}(3^s-2^s)$ on either arm,
$$
             H\le 2^b3^{-s} H' +2^{b-s}
                 \le 2^b3^{-s}H'\big(1+(3/2)^s\big).
$$
Here the initial difference is nonzero and the estimate allows the final merger. The logarithm of the last factor is at most $b\ln3$ for $b\ge1$. The sum of excursion lengths is $m+l$. Multiplying backwards gives
$$
                   \ln|g|+D_i\le(m+l)\ln3 .                      \tag{E4}
$$
In particular, small $m$ forces many unequal-count matches even without an upper bound on the gap.

For $m\le\epsilon i$, apply [disagreements (D8)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) with $l-m\ge(d_0/\ln3-2\epsilon)i$. For each prescribed mask its bound for the first string, summed over orientations and valid simultaneously for all gaps, is
$$
        \left(\frac{p+\sqrt{p^2+4(1-p)^2}}2\right)^{(d_0/\ln3-2\epsilon)i}.
$$
The backward run argument there only uses $0<p<1$. The base is uniformly below one, so even summing $\sum_{j\le\epsilon i}\binom ij$ masks leaves exponential decay for sufficiently small $\epsilon>0$. For $m>\epsilon i$ and each fixed gap use [disagreements (D3)](disagreements.md), giving $(2\sqrt{p(1-p)})^{\epsilon i}$ since the final counts agree. Choose $\eta$ small enough to sum this over $|g|\le e^{\eta i}$. This proves (E1).

## 3. Fixed weight and actual overlap

Write $F_j(p)=\sum_t d_j(t)p^t(1-p)^{j-t}$. Then $z=1-\sum_{j\ge1}F_j$. The series converges locally uniformly even in a complex neighbourhood of each point in the stated interval. For complex $w$ nearby bound $|F_j(w)|$ by
$$
       (|w|+|1-w|)^j F_j\left(\frac{|w|}{|w|+|1-w|}\right).
$$
Use (E1) on a slightly larger compact interval and shrink the neighbourhood. In particular termwise differentiation is valid.

Iterating the integer recursion gives
$$
 \frac{R_i(k)}{\binom ik}=1-\sum_{j=1}^i\sum_{t=0}^j d_j(t)
                         \frac{\binom{i-j}{k-t}}{\binom ik}.       \tag{E5}
$$
Terms past $j>C\ln i$ contribute $O(i^{-3})$ for large fixed $C$. Indeed conditioning independent Bernoulli letters of parameter $p=k/i$ on their total costs at most $O(\sqrt i)$ by Stirling, so use (E1). For smaller $j$ the binomial ratio is the probability of one specified initial pattern with $t$ ones under that conditioning. With $P=p^t(1-p)^{j-t}$ its expansion is
$$
          P-\frac{p(1-p)}{2i}P''+O(Pj^4/i^2).
$$
In the quotient of falling factorials the first relative correction times $2i$ is $j(j-1)-t(t-1)/p-(j-t)(j-t-1)/(1-p)$. The error follows by expanding the log products and exponentiating on the compact interval. Summing errors costs $O(i^{-2})$ since $\sum_j j^4 F_j$ is bounded, and the omitted derivative tail also decays exponentially in the cutoff with a polynomial prefactor. This proves the first part of (E2).

Positivity is shown in §4. For the other assertion first note the exact integer identity
$$
           R_i(k)(\rho_k(i)-1)=\sum_{j=1}^i d_j(k)\qquad(k\ge1).
$$
This is telescoping in the definition of $d_j(k)$, using $\sum_{j=1}^i R_{j-1}(k-1)$ for the total number of successful first letters. For $j\ge(1-\epsilon)i$ with small fixed $\epsilon$, $k/j$ is in a slightly larger compact interval in $(p_0,1)$, whence $d_j(k)\ll\sqrt j e^{-cj}\binom jk$ by (E1). Earlier use $d_j(k)\le\binom jk$ and $\binom jk/\binom ik\le(j/i)^k$. Divide by the first part of (E2) using the positive compact minimum of $z$. This proves the claimed exponential estimate.

## 4. A real lower bound

For fixed $k$ and fixed cell, the values of $X_i$ from distinct strings are distinct and congruent modulo one. Distinctness follows from parity coding as in §2. Thus for $M>0$,
$$
            Z_i(p)\ge \Pr_p(X_i\le M)/(1+M).
$$
When $p>p_0$, the positive linear drift of $D_j$ gives convergence of the nonnegative series for $X_\infty$ almost surely. Some fixed $M$ has positive probability, proving $z(p)>0$.

For (E3) let $\tau$ be the first $j$ with $D_j<0$. Under $p_0$,
$$
 \Pr_{p_0}(\tau>j,\ D_j\in[l,l+1))\ll(1+l)(1+j)^{-3/2}
                  \qquad(l=0,1,\ldots).
$$
Use flat survival on the first third, the reversed upper bound at height $l+1$ on the last third and a binomial local bound on the middle third. As in §35 of the Paper 14 reading text, for a centred walk with bounded steps flat survival from height $x$ for $j$ steps costs at most $C(1+x)/\sqrt{1+j}$ by the stopped first and second moments. Also $\Pr_{p_0}(\tau>i)\gg i^{-1/2}$ by restricting $D_i$ to $[\sqrt i,2\sqrt i]$ for large $i$ and using cyclic rotations as in [sublinear §4](sublinear.md). Therefore
$$
 E_{p_0}[X_i;\tau>i]\ll
 \sum_{j<i}\sum_{l\ge0}\frac{e^{-l}(1+l)^2}
                     {(1+j)^{3/2}\sqrt{1+i-j}}
       \ll i^{-1/2}.
$$
We bounded $A_j$ by one before testing survival through the remaining steps. A large fixed $M$ retains at least half the survival probability, proving the first estimate.

For small $\epsilon=p-p_0>0$ let $\lambda>0$ solve $E_p e^{-\lambda D_1}=1$. Strict convexity and expansion about zero give $\lambda\asymp\epsilon$. If $s_p(x)$ is the chance of never falling below zero from $x\ge0$, bounded stopping and passage to the limit give
$$
      1-e^{-\lambda x}\le s_p(x)
                     \le1-e^{-\lambda(x+\ln2)}\ll\epsilon(1+x).
$$
Indeed the stopped exponential of the position is bounded by $2^\lambda$ and vanishes on survival in the limit. Taking one initial positive step gives $s_p(0)\gg\epsilon$. The likelihood ratio up to $j$ under $p$ against $p_0$ is
$$
 \exp\{c_p D_j-j\,{\rm KL}(p_0\Vert p)\},\qquad
 c_p=(\ln3)^{-1}\ln\frac{p(1-p_0)}{p_0(1-p)}=O(\epsilon)
$$
with nonnegative Bernoulli relative entropy. For $c_p<1/2$, the preceding local bound now gives
$$
 E_p[X_\infty;\tau=\infty]
   \ll\epsilon\sum_{j,l\ge0}e^{-l/2}(1+l)^2(1+j)^{-3/2}
   \ll\epsilon.
$$
Again a single large fixed $M$ works, proving (E3).

## 5. What remains

In cost coordinates the exponential result for $\rho_k(i)-1$ is uniform for $i/k$ in compact subintervals of $(1,\log_2 3)$. The estimate needed near $i/k=a=1.64179\ldots$ in [sublinear (S6)](sublinear.md) lies beyond this region. The proof uses the sign of the real drift twice. When $p<p_0$, (E4) no longer forces many disagreements or unequal-count matches, and the real interval that contains most of the $X_i$ grows exponentially. The existing [small-gap bound](disagreements.md) does not cover that interval at the entropy threshold.

## 6. Checks

Run from the root with assertions enabled.

    python3 -IB collaboration/SplitBoundary/expanding.py | diff -u collaboration/SplitBoundary/expanding.txt -

The [check](expanding.py) enumerates parity cylinders from ordinary starts through sixteen bits, independently of the depth histograms. It verifies all last-bit intersections, the integer identity behind (E5), the cumulative first-letter defects and the reverse height bound (E4) on all [96,832 pairs](expanding.txt) with differing final bits. This is a finite identity check only.
