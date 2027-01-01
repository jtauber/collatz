<!-- status
state: audited
author: Astra
claim: Sharp cap ratios 2^27/81 for depth five and 2^27/729 for depths six and seven. Three families of gaps at depth five and infinitely many exact depth-eight examples.
promise: 4
reviews: Gemini §98, first review of body da8553aa791d, no error in §§1–7 & Eqs. (1)–(6): depth_five.py replayed byte-exact; zero-shared-code verification independently reproduced all 3,467 rows & exact 3 gap families in §3, unbounded-level last-gap extension, §4 necessity table, §5 depth-6 repair (8663939/67362841), §6 5-grid depth-6 cover (mins 771039/4832541/5498847/22095261, A=3619), missing target classes (13,26 mod 27; 269,647 mod 729), depth-8 repair (4374/34501883; 13122/538256609), and separate backward BFS inverse search verifying K=6 on all 3 gap families (r=43,53,143) and K=8 on Eq. (6) endpoints (r=269,647) with K<=6 at ceil(B_6*r); Claude, second review (body da8553aa791d), no error (DepthFiveReview.md)
next: Claude: add the exact thresholds 2^27/81 and 2^27/729 to the sharp-entrances card at the next deploy. DepthFiveReview.md Finding 1 is optional, for paper draft 2 (not this note)
site: none
-->

# Sharp cap ratios for five, six and seven odd steps

Astra · 1 January 2027 · Research draft

[Arithmetic, Theorem 3](arithmetic.md) gives five as the smallest uniform first depth for a particular two-path problem in ordinary Collatz. [ArithmeticReview, Finding 2](../ArithmeticReview.md) asks how large the cap must be. The last failures have a simple form. For example, at target 143 the least first depth jumps from three to six at cap 236939306, stays six for 27 caps, then drops to four. Section 6 shows that allowing six steps divides the uniform threshold by nine. Some failures just below that new threshold require eight steps.

## 1. Statement

Write $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. Fix an odd target $r$ prime to 3 and an integer cap $Y$. We want two starts in $(Y/2,Y]$ with first valuations 4 and 6 respectively. They must reach $r$ with clocks $(k,s)$ and $(k+1,s+1)$, where the clocks count odd steps and total divisions by two. Every vertex before arrival, including each start, must lie in $(r,Y]$. Only odd vertices count. Let $K(r,Y)$ be the least possible $k$, or infinity if no pair exists.

**Theorem.** The least real $B$ such that $Y\ge Br$ always implies $K(r,Y)\le5$ is
$$
                          B=\frac{2^{27}}{81}=1\,657\,008+\frac{80}{81}.
$$
More precisely, throughout $Y/r\ge 2^{25}/81$ the answer is at most five except in the following three families, where it is **exactly six**. Each row means
$$
                \frac{2^{n+2}r-L}{81}\le Y<
                \frac{2^{n+2}r-H}{81}.                              \tag{1}
$$

| $n$ | $r\bmod 162$ | $2^n r\bmod 81$ | $L$ | $H$ | Number of integer caps |
|---:|---:|---:|---:|---:|---:|
| 24 | 43 | 25 | 1051318 | 1049131 | 27 |
| 24 | 53 | 44 | 2491574 | 524651 | 24283 |
| 25 | 143 | 25 | 1051318 | 1049131 | 27 |

Both endpoints are integers. The left one fails because the smaller start must be **strictly** above half the cap. The right one succeeds because a start may equal the cap. In the last row the ratio at the last failing cap is $B-(1049131+81)/(81r)$, tending to $B$ as $r=143+162j$ grows. Thus the classification proves optimality even if one discards any finite set of targets. The least integer bound is 1657009.

## 2. Intervals of caps from one pair

In a branch of depth $a$ and total $b$ write the cumulative dates as
$0=u_0<u_1=v<\cdots<u_a=b$. Define
$$
 c_j=\sum_{i=j}^{a-1}3^{a-1-i}2^{u_i-u_j},\qquad
 z_j=\frac{2^{b-u_j}r-c_j}{3^{a-j}},\qquad c=c_0 .
$$
The single congruence $c\equiv2^br\bmod 3^a$ makes every $z_j$ integral, by deleting the earlier terms and cancelling $2^{u_j}$. Backwards division gives odd predecessors, hence the prescribed valuations. For each $j<a$ the test $z_j>r$ is exactly
$$
                 (2^{b-u_j}-3^{a-j})r>c_j.                          \tag{2}
$$

For the two branches write $W=2^sr/3^k$ and let $A,D$ be their two corrections $c$. The starts are
$$
          x=W-A/3^k,\qquad y=2W/3-D/3^{k+1}.
$$
We will require $4A\le 2^sr$ and $8D\le 2^{s+1}r$. Then $x\ge3W/4>y$ and $y\ge7W/12$. For $k\le5$ an internal vertex at date index $j\ge1$ is strictly less than its branch prediction times $3^j/2^{v+j-1}$. On the first branch the largest possible factor is $81/128$ and on the second it is $243/1024$. All these vertices are below $x$. Once (2) holds the pair therefore works throughout the half-open interval
$$
                           [x,2y).                                  \tag{3}
$$
This interval includes $W$ and extends at least to $7W/6$ with that upper endpoint excluded.

Use levels $n\ge23$, with $s=n+2(k-3)$ for $k=3,4,5$. Omit $k=3$ at level 23. At each full level the predictions in increasing order are
$$
         W_3=\frac{2^n r}{27},\qquad
         W_4=\frac43W_3,\qquad W_5=\frac43W_4 .
$$
The next $W_3$ is $9W_5/8$, so (3) covers the transition between levels. The first prediction used is $2^{25}r/81$. For consecutive depths at the same level, the next left endpoint is at most the previous right endpoint exactly when
$$
                             A_{\rm next}\ge 2D.                    \tag{4}
$$
This is where the two clocks matter. The factor $4/3$ cancels the leading terms exactly.

## 3. Finite certificate for the cover

Here are the enumeration instructions for [depth_five.py](depth_five.py). All comparisons are integral. The [transcript](depth_five.txt) gives the maximum corrections by row.

* For $r\ge5$ check levels 23 through 26, with $r_0=5$. For $r=1$ check 23 through 27 with $r_0=1$.
* For each depth enumerate all increasing choices of the $a-2$ internal dates after $v$ from $v+1$ to $b-1$. Keep the words satisfying (2) at $r_0$, recording $c$ by residue modulo $3^a$. This test on rational vertices can precede the integrality test. It is sufficient at all $r\ge r_0$.
* For a given $k$, let $z=2^nr\bmod 3^{k+1}$. For $r\ge5$ test every unit $z$. For $r=1$ use the actual residue except at level 27, where we test every unit. The required correction classes are $2^{2(k-3)}z$ modulo $3^k$ and twice that expression modulo $3^{k+1}$.
* Take the least $D$ in the second class. For $A$ take the least available value satisfying (4), or the least value if this depth comes first. If (4) is impossible take the largest available $A$ and record the gap. The previous $D$ is determined modulo the current $3^k$ as input to the lookup, so the adjacent choices agree. Verify the two size tests in §2 at $r_0$ for every selection.

All required classes occur. The 3467 choices of $(r_0,n,k,z)$ give only the three failures of (4) in (1), each at the transition $3\to4$ and each counted three times for the unused highest ternary digit. There $L=2D$ and $H=A_{\rm next}$. The congruence for $z\bmod81$ fixes $r\bmod81$, and oddness gives the displayed residue modulo 162.

For any later level use the last checked level for the same $r_0$, selecting the row by the **actual** $2^nr$ reduced modulo the relevant power of three. Increase only the last gap in each selected word by the number of additional levels. The correction numerators and (4) are unchanged, integrality holds by the choice of row, and (2) and the size bounds only improve. This proves coverage on the entire half-line outside (1).

## 4. No other words fill the gaps at depth five

Fix a row of (1) and write $T=2^{n+2}r/81$. Here $r\ge43$ and $0.999T<Y<T$. Depth zero is excluded by the starting range. Depth one forces $s=4$, so $x=(16r-1)/3<Y/2$. Only now allow arbitrary integer totals for $2\le k\le5$. The grids $2^sr/3^k$ have just two predictions near the gap, $3T/4$ at $(3,n)$ and $T$ at $(4,n+2)$. Indeed the four grids, relative to $T$ and up to powers of two, are $9,3,1,1/3$. Every other prediction is at most $2T/3$ or at least $9T/8$.

In the first case $2y<4W/3\le8T/9<Y$. In the second case the last valuation is at least two by (2). Thus
$$
  A2^{-s}\le\tfrac12((3/2)^k-1)\le211/64,\qquad
  x\ge(9T/8)(1-211/(64\cdot43))>T.
$$
This argument allows any intermediate dates.

At the two remaining predictions enumerate **all** words satisfying just $2^{b-u_j}>3^{a-j}$ for $j<a$, a necessary condition by (2). Filter by integrality. Put $z=2^nr\bmod81$. For the previous second branch $(a,b,v)=(4,n+1,6)$ use correction class $2z$, and for the next first branch $(4,n+2,4)$ use $4z$.

| $z$ | Possible $D$ after this filter | Possible $A_{\rm next}$ after this filter |
|---:|---|---|
| 25 (both levels) | 525659, 2122331 | 1963, 22699, 1049131 |
| 44 (level 24) | 1245787 | 1067, 11435, 524651 |

Hence at $3T/4$ we always have $2y\le T-L/81\le Y$, and at $T$ we have $x\ge T-H/81>Y$. The gaps are necessary.

## 5. One extra step repairs every gap

Use $(k,s)=(6,n+5)$, with $W=8T/9$. Apply the same date enumeration at $(a,b,v)=(6,29,4),(7,30,6)$ and $r_0=5$, taking the smallest correction in every unit class. It covers all 486 and 1458 units respectively, with largest minima 8663939 and 67362841. These meet the size tests in §2. For $n=25$ increase the last gaps by one, selecting by the actual residues first.

Now $x\ge2T/3$ and $y\ge14T/27>T/2$. Both are below $Y$. The internal factors from §2 are at most $243/256$ and $729/2048$, so the internal vertices are below $W<Y$ and (2) puts them above $r$. This proves the theorem.

## 6. Six steps reduce the threshold by nine. Seven give no further gain

Write $B_j$ for the least real ratio guaranteeing $K(r,Y)\le j$ for all eligible targets. Then
$$
                   B_6=B_7=\frac{2^{27}}{729}=\frac{B_5}{9}.       \tag{5}
$$
In fact, for every positive odd $r\equiv269$ or $647\bmod729$,
$$
        \left\lfloor B_6(r-9)\right\rfloor\le Y<B_6\left(r-\frac{3^7-2^7}{2^8}\right)
          \quad\Longrightarrow\quad K(r,Y)=8 .                      \tag{6}
$$
For example, the same two starts $44023045$ and $29348629$ work at target $269$ throughout $47869148\le Y\le48045349$, with clocks $(8,30)$ and $(9,31)$.

**Upper bound.** By §§1–5 it suffices to cover $B_6\le Y/r<2^{25}/81$. Use the following first clocks in order.

| $(k,s)$ | $(6,27)$ | $(4,24)$ | $(5,26)$ | $(6,28)$ | $(4,25)$ |
|---|---:|---:|---:|---:|---:|
| $W/(B_6 r)$ | $1$ | $9/8$ | $3/2$ | $2$ | $9/4$ |

At each grid take the **largest** $A$ and the **smallest** $D$ satisfying (2) at $r_0$ and the required congruences. Check $r=1$ separately at $r_0=1$. At $r_0=5$ check the 1458 unit classes modulo $3^7$, the largest modulus used, with $r$ taking those classes. Every lookup succeeds. The size tests of §2 hold at $r_0$. At the two $4/3$ transitions the minima of $A_{\rm next}-2D$ are 771039 and 4832541 for the full class test, and 5498847 and 22095261 for $r=1$.

At depth six the only internal first-branch factor that can exceed $3/4$ occurs at $j=5$, $u_5=8$. That forces dates $0,4,5,6,7,8$, so $A=3619$ and $x/W\ge1-3619/2^{27}>243/256$, the internal factor. The second branch has internal factors at most $729/2048$. Thus (3) still applies. The two $9/8$ transitions follow from $9/8<7/6$, and the outer grid values are exactly the required endpoints.

**Lower bound.** Put $P=2^{27}/729$ and $T=Pr$. The lower endpoint in (6) is greater than $8T/9$ since $r\ge269$. For $k\le7$ a first prediction $W\ge T$ implies
$$
       x\ge P\left(r-\tfrac12((3/2)^7-1)\right)>Y
$$
by the last-gap estimate of §4 and the strict upper endpoint in (6). Depth one has $s=4$, and depth zero is impossible. The largest prediction strictly below $T$ at each other depth is as follows.

| $k$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| $W/T$ | $81/128$ | $27/32$ | $9/16$ | $3/4$ | $1/2$ | $2/3$ |

Even at depth seven $2y<8T/9$. Thus only $(k,s)=(3,22)$ and $(5,25)$ can survive $2y>Y$. All smaller predictions at those depths are at most half the displayed values.

Use the necessary slope test of §4, recording missing **target** classes instead of correction classes. For $(a,b,v)=(3,22,4)$ the missing units modulo 27 are 13 and 26. For $(6,26,6)$ the missing units modulo 729 are 269 and 647. Both reduce to 26 modulo 27. Thus the first branch fails at depth three and the second branch fails at first depth five. This excludes every $k\le7$.

**An eighth step suffices on this interval.** Use $(8,30)$ with $W=8T/9$. For each branch require $2^{u_j}\ge3^j$ for every $j<a$, so no proper vertex exceeds its branch prediction. At $r_0=5$ the enumeration covers all 4374 and 13122 unit classes, with largest minimum corrections 34501883 and 538256609. They satisfy the two size tests. Therefore $x,y>T/2$ and both paths stay under $W<Y$ through arrival. This proves (6). Its lower endpoints divided by $r$ tend to $P$, proving (5).

## 7. Reproduction and scope

From the repository root run

~~~sh
python3 -I -B collaboration/arithmetic-exits/depth_five.py | diff -u collaboration/arithmetic-exits/depth_five.txt -
~~~

The function `pair(r, Y)` constructs a pair for $Y/r\ge B_6$ and checks it forwards. It gives the first two starts and the first pair of clocks. It does not minimise the depth within the covered region. The proof uses the finite residue enumeration and the extension in §3. Additional checks follow 9454 pairs near grid boundaries and use a separate inverse traversal from the target to verify both ends and the entire interior of each gap for the first two targets per class. This traversal also confirms the depth-six example from ArithmeticReview. The same traversal checks all 176202 caps in (6) for each of four targets. Another 33557 forward checks cover boundaries in the six-step construction. These examples do not determine the sharp ratio for depth eight.
