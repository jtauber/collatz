# Two recent parities and the remaining obstruction

30 December 2026 · Research note for [Paper 4](paper4.md) by Astra, directed by James Tauber · Independent review pending

**Status.** The infinitude of strict two-bit gains is open here. Section 4 raises the guaranteed share of placements with strict three-bit gain from $1/16$ to $5/32$ infinitely often. We give an extra sufficient test using only one bit, force odd path counts in two short phase intervals infinitely often and obtain an infinite family of triples of dates. If both tests eventually fail, a specific run of five odd coefficients must occur at every sufficiently late member of this family. The first triple escaping both tests begins at date 4272. We also obtain a bound on how frequently exact ties must mask a strict gain if two bits never help at those dates.

Use the shortcut Collatz map, first-drop cutoff and observation model in Paper 4. We predict first drop within three further steps among starts that have survived through date $n$. We compare the best rule knowing the count and an ordered suffix with the best rule knowing the count alone. Write $B=2^n$, $Q=8B$ and let the interval width $W$ be any odd multiple of $B$. All claims about actual trajectories require the interval to lie above the cutoff through $n+3$. Placement counts refer to a complete period of $Q$ left endpoints.

The [local certificates](local.md) now resolve both triples missed by these tests, at dates 4275 and 5630. The resulting finite coverage is 91 out of 91. Section 4 of that note gives an eight-residue pattern sufficient for the infinite question.

## 1. Two tests

Write $P_{m,b}$ for the number of length-$m$ words with $b$ ones and at least $c_r=\lceil r\log_3 2\rceil$ ones through every prefix $r$. Put

$$
 \beta=\log_2 3-1,\quad h=1-\beta,\quad
 d_b=\lfloor\beta b\rfloor,\quad f_b=b+d_b,\quad
 x_b=\{\beta b\},\quad a_b=P_{f_b,b}\bmod 2 .
$$

Here $h$ denotes a phase length. Use $b\ge 3$. At the dates we need,

$$
 n=f_b+1,\quad h<x_b<2h,\quad
 (c_{n-1},c_n,c_{n+1},c_{n+2},c_{n+3})=(b,b+1,b+1,b+2,b+3).
$$

Indeed $f_{b+1}=f_b+2$ and $f_{b+2}=f_b+3$. At count $k=b+1$ precisely four of the eight future words drop. We call such an $n$ a tied date. Each surviving history has one start per block of length $B$ and all eight futures once per period $Q$.

Denote by $(p,q,q,r)$ the parities of the populations of suffixes $(11,10,01,00)$ in a block at count $k$. They are the parities of $P_{f_b-1,j}$ for $j=b-1,b,b,b+1$, respectively. Both mixed suffixes are admissible. Over $\mathbb F_2$,

$$
 p=\mathbf1_{x_b>\beta}a_{b-1},\qquad q=a_b+p,\qquad r=a_{b+1}+p. \tag{1}
$$

We have $f_{b-1}=f_b-1$ precisely when $x_b>\beta$. Otherwise $f_{b-1}=f_b-2$ and the weight $b-1$ is unavailable. The final Pascal addition gives $p+q=a_b$. From date $f_b-1$ to $f_{b+1}$ the eligible three-letter completions are $110$ from weight $b-1$, $100,010$ from $b$ and $000$ from $b+1$. Thus $a_{b+1}=p+r$. The inequality for $p$ corrects a reversed comparison in the first version of [three.md](three.md) §4. The three-bit proof did not use that section.

**Swap test.** If $q=1$, the final two bits give strict gain on at least $Q/16$ placements by Paper 4 §4.1.

**Crossing test.** If $a_b=1$ and $a_{b+1}=0$, the final bit gives strict gain on at least four placements. This is a count of placements, with no uniform positive fraction claimed.

To prove the latter test, the parities for the last bit $1$ and $0$ are $p+q=a_b$ and $q+r=a_b+a_{b+1}$, both odd. Label drops $+1$ and survivals $-1$. The sum in each group is odd at every placement, with mean zero over all placements. Each group must take both signs. On shifting the interval by one unit the departing and entering starts have identical histories through $n$ because their difference is a multiple of $B$. Hence only one of the two sums can change. Moreover, a change requires an odd departing start, since even starts have already dropped.

Each group changes sign at least twice on the circle. The two sets of changes are disjoint, so agreement alternates with disagreement at least four times. Each disagreement interval has length at least two because changes only occur at odd departures. This proves the bound. Opposite strict majorities give a strict improvement, even after including the other counts. The same proof works for any two disjoint observable groups of odd population in a tied count.

The two tests together detect exactly the cases with at least two odd two-bit cells. Indeed when $q=0$, only $p=r=1$ remains, covered by the crossing test.

## 2. Odd coefficients near both ends of the phase range

**Proposition.** Put $\eta=3-5\beta=0.07518749\ldots$. There are infinitely many $i$ with $a_i=1$ and $0<x_i<\eta$. There are also infinitely many with $a_i=1$ and $1-\eta<x_i<1$.

Here is a proof with a finite covering check in §3. It uses no assumptions about the distribution of digits of $\beta$.

In $\mathbb F_2[[X,Y]]$ define

$$
 G=\sum_{i,j\ge0}(P_{i+j,i}\bmod2)X^iY^j,\qquad
 E=1+\sum_{i\ge0}a_iX^iY^{d_i+1},\qquad D=1+X+Y.
$$

Give $X^iY^j$ weight $\beta i-j$. Appending one step to a positive path either produces another positive path or fails by a zero immediately after date $f_i$. Thus $DG=E$. All nonconstant terms of $G$ have positive weight and all those of $E$ have negative weight. The same sign restrictions hold for the respective inverses by geometric expansion.

For $\partial=X\,\partial/\partial X$, logarithmic differentiation gives

$$
 \frac{X}{1+X+Y}=\frac{\partial G}{G}+\frac{\partial E}{E}. \tag{2}
$$

The first summand has only positive weights, the second only negative weights. This identifies the two parts coefficient by coefficient. The coefficient on the left at $(i,j)$, for $i>0$, is $\binom{i+j-1}{j}$ modulo two. It equals one exactly when $i-1$ and $j$ have no common binary one. For example, expand $1/(1+X+Y)$ as $\prod_{s\ge0}(1+X^{2^s}+Y^{2^s})$.

Section 3 gives infinitely many pairs with $i-1$ and $j$ disjoint in binary for each of $0<\beta i-j<\eta$ and $-\eta<\beta i-j<0$. A logarithmic derivative cannot supply infinitely many terms in one of these intervals from finitely many terms of its original series in that interval. Indeed expand the inverse geometrically. The absolute weights of all factors add, so only factors from the same interval can contribute. A finite nonempty set has a strictly positive minimum absolute weight, bounding the number of factors and hence the number of possible products. If there are no such factors there are no products.

Consequently $G$ has infinitely many terms of weight in $(0,\eta)$ and $E$ infinitely many in $(-\eta,0)$. In $G$ these necessarily have $j=d_i$ and coefficient $a_i$. In $E$ their weight is $x_i-1$. This proves the proposition. The indices obtained for the factors need not equal the indices on the left of (2).

## 3. A finite cover implying infinitely many disjoint pairs

Let $M=512$, $L=665M$ and $\mathcal S=\{1,2,4,5,8,10\}$. For $\sigma=\pm1$ form the following integer points on the circle of circumference $L$.

$$
 \mathcal P_\sigma=\{\sigma(665r-389(c+1))\bmod L:
  0\le c,r<M,\ c\mathbin{\&}r=0\}.
$$

The finite assertion is that for every **real** $z$ on this circle there exist $N\in\mathcal S$ and $p\in\mathcal P_\sigma$ such that

$$
 Nz-p\bmod L\in(1,48). \tag{3}
$$

The function `cover()` in [two.py](two.py) sorts the points and takes the closed gaps between the open arcs $(p+1,p+48)$, retaining singleton gaps and wrapping the last gap. Starting from $[0,L]$, intersect with the inverse images of those gaps under multiplication by each $N$. The inverse images of $[a,b]$ are $[(a+tL)/N,(b+tL)/N]$ for integers $t$. With the gap list starting after the first point and ending by $2L$, shifts $-1$ through $N$ suffice. Multiplication of coordinates by 40 makes every endpoint integral. This is an interval calculation, with no grid sampling.

| Sign | $1$ | $2$ | $4$ | $5$ | $8$ | $10$ |
|---|---:|---:|---:|---:|---:|---:|
| $+$, remaining intervals | 1133 | 391 | 116 | 12 | 1 | 0 |
| $-$, remaining intervals | 1133 | 434 | 133 | 9 | 1 | 0 |

To apply the cover, let $s$ be any sufficiently large integer and set $z=\sigma 665\beta 2^s\bmod L$. Use (3) and its $N,c,r$. There is an integer $j\equiv r\bmod M$ such that

$$
 1<\sigma(665\beta N2^s+389(c+1)-665j)<48.
$$

The integer inequalities $3^{665}>2^{1054}$ and $3^{971}<2^{1539}$ give $389/665<\beta<568/971$. The difference of these fractions is $1/(665\cdot971)$. Replacing $389(c+1)$ by $665\beta(c+1)$ therefore costs less than $512/971<1$. Set $i=N2^s+c+1$. We obtain

$$
 0<\sigma(\beta i-j)<49/665<\eta .
$$

For all sufficiently large $s$, uniformly over the finite choices, $\lfloor j/2^s\rfloor=\lfloor\beta N\rfloor$ since $j=\beta N2^s+O(M)$ and none of the six $\beta N$ is integral. Those six floors are $0,1,2,2,4,5$ respectively, each disjoint in binary from its $N$. The low nine bits of $i-1$ and $j$ are $c$ and $r$, disjoint by construction. The intervening bits of $i-1$ vanish. Thus $(i-1)\mathbin{\&}j=0$ and $i$ is unbounded, as required in §2.

## 4. A stronger three-bit placement bound

**Theorem.** Infinitely many dates admit strict three-bit gain on at least $5/32$ of placements, for every allowed width. This improves the $1/16$ in Paper 4 along a subsequence.

Take a large $i$ with $a_i=1$ and $0<x_i<\eta$ from §2. Put $m=f_i$ and $n=m+2$. Then $b=i+1$, $x_b=\beta+x_i\in(\beta,2h)$ and $k=i+2$. Since $f_{i-1}=m-2$, we have $c_{m-1}=i$. Every positive word counted by $P_{m,i}$ ends in zero, so $P_{n-3,i}=P_{m,i}$ is odd. From these hidden prefixes all of $110,101,011$ are admissible, each giving the same final count. Thus the signed sums for these three cells are always odd.

Work modulo $Q$ and put $\rho=-2^{n-3}3^{-k}$ using the modular inverse. The source residue formula in Paper 4 §1.1 translates $110$ to $101$ by $2\rho$ (moving the last one one step later), then $101$ to $011$ by $3\rho$ (moving the penultimate one one step later). The shift from $110$ to $011$ is therefore $5\rho$. These translations preserve every future and its label.

On any cycle of shift $\rho$, of length 64, let $g(t)$ be the sign of the sum for $110$ at placement $x+t\rho$. The three signs at that placement are $g(t),g(t-2),g(t-5)$. Write

$$
 b_j=\#\{t\bmod64:g(t)\ne g(t-j)\}.
$$

Each of the eight cycles of shift $8\rho$ visits every placement in its residue class modulo $B$. The **signed sums** on this cycle add to zero since each labelled residue is counted exactly $W/B$ times for width $W$. Therefore each cycle contains both signs. It follows that $b_8\ge16$ and $b_2\ge4$, the latter because the two cycles of shift $2\rho$ each contain a cycle of shift $8\rho$. By the triangle inequality for sign disagreements $b_3+b_5\ge b_8$. The number of placements with both signs present among the three cells is exactly

$$
 \frac{b_2+b_3+b_5}{2}\ \ge\ 10,
$$

since each such triple contributes two unequal pairs. Each of the 64-cycles thus gives strict gain on at least $10/64=5/32$ of its placements. The sign count by itself is sharp. A block of 32 plus signs followed by 32 minus signs attains 10. This need not be realisable by the actual path populations.

Only $0<x_i<2-3\beta$ is needed for this theorem. The smaller $\eta$ supplies a second opportunity three steps later.

## 5. What avoiding two bits would force

For the same $i,m$, the following three tied dates are consecutive in the list of tied dates. Let $\lambda=2\beta-1$. Formula (1) gives

| Date | $b$ | $x_b$ | $p$ | $q$ | $r$ |
|---|---:|---|---:|---|---|
| $m-1$ | $i-1$ | $h+x_i$ | $0$ | $a_{i-1}$ | $1$ |
| $m+2$ | $i+1$ | $\beta+x_i$ | $1$ | $1+a_{i+1}$ | $1+a_{i+2}$ |
| $m+5$ | $i+3$ | $\beta+\lambda+x_i$ | $a_{i+2}$ | $a_{i+2}+a_{i+3}$ | $a_{i+2}+a_{i+4}$ |

Indeed $x_i+\lambda<2-3\beta$ since $\eta+\lambda=2-3\beta$. The third row is the second row with $i$ replaced by $i+2$. The intervening indices $i,i+2$ have phases below $h$.

If both tests miss all three dates, the first row forces $a_{i-1}=0$. In the second row $q=0$ forces $a_{i+1}=1$, then $r=0$ forces $a_{i+2}=1$ by the crossing test. Repeating this in the third row forces

$$
 (a_{i-1},a_i,a_{i+1},a_{i+2},a_{i+3},a_{i+4})=(0,1,1,1,1,1). \tag{4}
$$

Conversely (4) makes both tests miss all three dates. In this case the $5/32$ theorem applies at **both** $m+2$ and $m+5$ by the same calculation with $i+2$.

Thus either two recent parities strictly help infinitely often, or infinitely many pairs of dates three steps apart **both** have first useful suffix length exactly three and enjoy the $5/32$ placement bound. This alternative holds separately for each fixed odd width multiplier, interpreting the minimum suffix length at that width. The definition of $D_3$ in Paper 4 uses multiplier one.

### 5.1. Exact ties required for an actual failure

Test failure is weaker than absence of gain. Suppose at all three dates the two-bit observer never improves, at a given allowed multiplier. In each row exactly one extreme cell ($00$ or $11$) has odd population. Consequently the whole count has a strict sign everywhere and this sign equals the sign of that cell.

Consider a 32-cycle of $\delta=-2^{n-2}3^{-k}$. The sign of the odd cell must change on at least two edges, since its sum along the cycle is zero. In fact there are at least two edges with disjoint endpoints. Each of the four subcycles with step $4\delta$ sums to zero, so each sign occurs at least four times. If there are only two change edges, this separates them. If there are four or more, two must be disjoint.

Across a change edge $x,x+\delta$ the signed sum for $10$ at $x$ equals that for $01$ at $x+\delta$. It must vanish, since otherwise one endpoint has a cell strictly opposing the odd cell. Thus on each cycle at least two placements tie in $10$, at least two tie in $01$, and at least four distinct placements tie in at least one of the two. The mixed cells are populated, as is seen by a prefix with its $b$ ones first.

**Necessary consequence.** At each of the three dates at least $1/8$ of placements must have an exact mixed-cell tie against a strict count majority. At either of the last two dates the tied cell splits at length three into two odd populations (one contains $110$ or $101$ as in §4), so those ties do give strict three-bit gain. A proof that the necessary tie frequency fails at even one date in infinitely many of these triples would settle the two-bit question.

## 6. Checks and limits

Run `python3 -B two.py` in this directory. The [transcript](two.txt) includes the finite cover required for §2. The remaining computations illustrate the arguments.

- Through $3\le b\le4096$ there are 1,699 tied dates. The swap test certifies 827, the one-bit test 464, and their union 940. The one-bit test adds 113 dates. These are sufficient tests only.
- Of 91 low-phase odd indices $6\le i\le4092$, 89 give at least one certificate in the triple. The exceptions $i=2696,3549$ give dates $(4272,4275,4278)$ and $(5624,5627,5630)$. A proof that the pattern (4) is impossible would be false. The tests give no verdict on actual two-bit gain at either exception.
- At $n=5$ direct enumeration verifies the two residue translations and all 64-cycle counts for four width multipliers. At $n=24$ a separate sweep of changes in the interval sums for $110$ uses 17,637 hidden prefixes. It finds at least 30 of 64 placements in every cycle, with 75,968,072 of 134,217,728 placements certified in all at width $B$.
- At $n=18$, literal trajectories give strict one-bit gain at the tied count on 702,720 of 2,097,152 placements for width $B$.

No claim of independence of the $a_i$, uniformity of their phases, priority or Lean verification is made. The logarithmic derivative and finite cover provide a separate route to the three-bit result. The earlier proof in Paper 4 remains available without the finite check.
