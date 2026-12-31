# Five recent parities suffice at every sufficiently late three-step tie

30 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review pending

## 1. Statement

Use the shortcut Collatz map, the first-drop cutoff $H_{n+3}$ and the observation model of Paper 4. We predict whether a trajectory surviving through $n$ drops in the next three steps. The count of odd steps through $n$ is always visible. The question is whether seeing the last $L$ parities in order can strictly improve the optimal accuracy on **some** placement of the starting interval. For width $B=2^n$ the least such $L$ is $D_3(n)$.

Put $\alpha=\log_3 2$, $\gamma=1/\alpha$, $c_j=\lceil\alpha j\rceil$, $k=c_n$. Call $n$ tied if

$$
 2-3\alpha<\{n\alpha\}<1-\alpha,
 \qquad\text{equivalently}\qquad
 1<\gamma k-n<3-\gamma .                                      \tag{1}
$$

The barrier at the next three steps is then $(k,k+1,k+2)$. At count $k$, exactly four of the eight future words drop. At every other count the fair decision is strict. The other three possible barrier patterns have no tie at any count, as one sees by listing the eight words (Paper 4 §5).

**Theorem A (finite certificates and elementary arithmetic).** For every tied $n\ge17000$,

$$
                         D_3(n)\le 5 .
$$

More generally let the width be $W=wB$ for any positive integer $w$. The bounds in the first two rows guarantee a strict gain on at least eight placements per period of $8B$ left endpoints above the cutoff.

| $w\bmod 8$ | Sufficient suffix length |
|---|---:|
| $1,2,3,5,6,7$ | 5 |
| $4$ | 7 |
| $0$ | No gain even with the whole history |

The last row follows because every history then has the same number of representatives of each future. In all rows we compare the best rule using the suffix and count with the best rule using only the count, with placement public. The lower bound of eight is a count of placements. It gives no fixed positive **fraction** of placements. The earlier [three-bit result](two.md) gives such a fraction along a subsequence. A [further construction](branches.md) gives at least $2^{n/7}$ winning placements with seven bits at every sufficiently late tie for odd width multipliers.

**Corollary B (using the asymptotic argument in Paper 4).** At width $B$, for all sufficiently large $n$,

$$
 D_3(n)\le 5 \quad\Longleftrightarrow\quad n\text{ is tied}.
$$

Along all the other dates $D_3(n)/n\to1-\alpha$. In particular the set of dates with $D_3(n)\le5$ has natural density $2\alpha-1=0.2618595071\ldots$ and its successive gaps are eventually **exactly 3 or 5**. Both occur infinitely often. There are just two subsequential limits of $D_3(n)/n$, namely $0$ and $1-\alpha$. On every sufficiently late tied date, both adjacent dates and both horizons 2 and 5 at the same date obey the linear law along their respective sequences.

The reverse implication in the displayed equivalence has an explicit onset from Theorem A. The other direction uses the fixed-weight equidistribution proof in Paper 4, whose onset is ineffective. That argument still needs independent review. There is no claim of optimality for five or of a proof that two suffice infinitely often. No odd path count or recurrence of either eight-residue pattern is needed here.

## 2. Why the dates have this spacing

An exact integer indicator of (1) is

$$
 I_n=c_{n+3}-c_{n+1}-1 .
$$

Indeed $1<2\alpha<2$, and the difference of the ceilings is two just when $\{(n+1)\alpha\}>2-2\alpha$. After subtracting $\alpha$ this gives (1), with no wrap. Hence on *any* $N$ consecutive dates starting at $a\ge1$,

$$
 \sum_{n=a}^{a+N-1}I_n
 = c_{a+N+1}+c_{a+N+2}-c_{a+1}-c_{a+2}-N
 = (2\alpha-1)N+O(1),                                        \tag{2}
$$

with absolute error less than two.

Move the tied interval to $(0,d)$ with $d=2\alpha-1$ and continue rotating by $\alpha$ modulo one. Set $u=2-3\alpha$ and $v=5\alpha-3$. Both are positive and $u+v=d$. From $x\in(0,d)$, the first two steps miss this interval. Step three adds $-u$ modulo one, so it returns if $x>u$. If $x<u$, step four adds $4\alpha-2=2d$ and misses, and step five adds $v$ and returns. These assertions follow from $3/5<\alpha<2/3$. Equality at an endpoint is excluded by irrationality. The density in (2) is irrational, ruling out either constant gap eventually.

For the other dates, Paper 4 Theorem 2 applies since the final barrier jump is at least two steps out and every fair answer is strict. The table in Paper 4 §5 gives the same hypotheses at horizons two and five for every tied date. This proves Corollary B given Theorem A. In particular (2) counts dates with $D_3(n)\le5$ **exactly** on intervals beyond the ineffective onset.

## 3. Comparing many suffixes at once

Here is the idea behind Theorem A. A single history entering or leaving the interval changes one cell's vote. A change forces a strict sign either before or after it. Different suffixes place copies of this vote at different translations. If no placement gains, a strict sign forces every vote it meets to have the same weak sign. A further change in the right direction makes a weak sign strict. We will follow these implications until an entire collection of votes that sums to zero has one weak sign, with at least one strict vote.

### 3.1. A common coordinate for the copies

Use $(L,r)=(5,2)$ or $(7,3)$. Set

$$
 m=n-L,\quad M=2^m,\quad d=2^L,\quad R=8d,\quad Q=MR=8B,\qquad
 \rho=M3^{-k}\pmod Q .
$$

Here and below inverses of three are modular. We use only length-$m$ positive prefixes of weight $k-r$. A positive word has at least $c_j$ ones in every prefix of length $j$. For actual trajectories the cutoff in Paper 4 §1.1 makes the two survival tests identical.

Take all length-$L$ suffixes $s$ with $r$ ones for which **every terminal segment** of length $b$ with $a$ ones satisfies $3^a<2^{b+1}$. These are admissible from every such prefix. Indeed $3^k>2^{n+1}$ by (1), so $3^{k-a}>2^{n-b}$ at the corresponding date. There are nine suffixes for $(5,2)$ and thirty for $(7,3)$. Define

$$
 A_s=-\sum_{j:s_j=1} 2^j3^{r-\sum_{h=0}^j s_h},
 \qquad T^L(y)=(3^r y-A_s)/d
$$

on the residue having suffix $s$, indexing from zero. The $A_s$ are distinct modulo $d$ by parity coding.

Let $D_s(x)$ be the sum of labels in the width-$W$ interval starting at $x$, for histories with count $k$ and suffix $s$. Give drops label $+1$ and survivals $-1$. Work periodically modulo $Q$, always lifting intervals above the cutoff. For each fixed $a\bmod R$,

$$
             F_a(x)=D_s\bigl(x+(a+A_s)\rho\bigr)               \tag{3}
$$

is independent of the chosen $s$. In fact, moving the source by $(A_{s'}-A_s)\rho$ preserves the hidden prefix and changes the state at $m$ by $3^{-r}(A_{s'}-A_s)\bmod R$. This replaces $s$ by $s'$ and preserves the state modulo eight at $n$, hence the entire future label. Translation is a bijection between the two labelled cells.

Let $g=\gcd(w,8)$. For every $a$ and $x$,

$$
                \sum_{j=0}^{8/g-1}F_{a+gdj}(x)=0 .            \tag{4}
$$

The starts in (3) run over one coset of the multiples of $gB$ modulo $Q$. Every source residue is counted $w/g$ times, and the complete labelled cell has sum zero since each history has four futures of either sign.

It suffices to treat the shift $\sigma=3^k w\bmod8$ up to sign, taking $\sigma=1,2,3,4$. Adding whole periods to the width does not change any vote. Replacing a residual width by its complement negates all votes at the complementary placement, a bijection preserving opposite signs. Also $g=\gcd(\sigma,8)$.

### 3.2. The six changes

Suppose a short interval contains exactly six positive prefixes through $m$, each of weight $k-r$. Index them $i=0,\ldots,5$ in increasing order and write $Y_i$ for their states at $m$ modulo $R$, up to a common translation. Section 4 supplies these windows. The residues $Y_i$ are distinct modulo $d$. Adding the same multiple of $M$ to every start shifts their terminal states by a common multiple of the odd number $3^{k-r}$, so we may normalise $Y_0=0$.

As $x$ advances past mark $i$, the only possible changes are to

$$
          a_{ij}=-3^rY_i+dj\bmod R,\qquad 0\le j<8 .
$$

Indeed the outgoing source at $x+(a+A_s)\rho$ has state $Y_i+3^{-r}(a+A_s)$ at $m$. It has suffix $s$ precisely when $a\equiv-3^rY_i\bmod d$, and for $a=a_{ij}$ it has state $j\bmod8$ at $n$. The incoming source has the same history through $n$ and state $j+\sigma\bmod8$. The labels at $0,\ldots,7$ are

$$
            \ell=(+1,-1,+1,-1,+1,+1,-1,-1).
$$

Thus the jump in the vote at coordinate $(i,j)$ is

$$
           2C_j=\ell_{j+\sigma}-\ell_j .                       \tag{5}
$$

All 48 coordinates are distinct by the condition modulo $d$. Each has just one possible time of change. Between the six marks all these votes stay fixed. All other starts passed in the window have already failed before or at $m$, also after every translation in (3) since those translations are multiples of $M$.

### 3.3. A finite sign argument

Divide the placements into seven stages $b=0,\ldots,6$, according to how many of the six marks have passed. Make a vertex $(i,j,e)$ for the value of $F_{a_{ij}}$ before ($e=0$) or after ($e=1$) mark $i$. There are 96 vertices. The two sides are present at stages $b\le i$ and $b>i$ respectively. Attach the following set of placement indices to either side:

$$
             H_{ij}=\{a_{ij}+A_s\bmod R:s\text{ selected}\}.
$$

Join two vertices when they coexist at some stage and their sets $H$ intersect. Include each vertex itself among its neighbours. By (3), a meeting means that at some common placement of the form $x+t\rho$ both votes are visible to the observer as cell sums. Opposite strict signs force a gain because either count-only answer loses on at least one of the two cells.

Assume there is no gain on any of these placements. Fix a sign $\epsilon\in\{-1,1\}$. Call a vertex strong if its vote times $\epsilon$ is strictly positive and weak if the product is nonnegative. From a single strong vertex apply the following rules.

1. Every neighbour of a known strong vertex is weak.
2. For $C_j=0$ weakness carries to the opposite side of the same coordinate, since the vote did not change.
3. From a weak vertex $(i,j,e)$ with $(1-2e)C_j=\epsilon$, mark $(i,j,1-e)$ strong by (5).
4. Stop with a contradiction if for a strong vertex $(i,j,e)$ all $(i,h,e)$ with $h\equiv j\bmod g$ are weak. At a stage on that side these votes sum to zero by (4).

Take $i=0$ and the least $j$ with $C_j\ne0$. At least one of two cases holds by (5). Either the before vote has strict sign $-C_j$ or the after vote has strict sign $C_j$. For **each** of the rows in §4 and every listed $\sigma$, both starting cases reach rule 4. The finite check uses only integer sets. Here is pseudocode, with the opposite side denoted by a star.

~~~
strong = {starting vertex}
repeat
    weak = union of the neighbour sets of all strong vertices
    include v* for every v in weak with C_j = 0
    check rule 4 at every strong vertex
    add v* to strong for every v in weak with (1-2e) C_j = epsilon
    fail the certificate if strong did not grow and rule 4 did not fire
~~~

For example, the first row of the table with $\sigma=3$ uses $j=0$. Both branches reach 22 strong vertices. On the before branch all eight votes of mark zero on its before side have the same weak sign with one strict. On the after branch the same contradiction occurs on its after side. The [transcript](density.txt) gives the mark, congruence class, side and size of the strong set at each contradiction. The [checker](density.py) verifies the placement sets again by direct forward iteration on every lift.

This argument needs one choice of $x$ from each of the seven stages, since all 48 votes are constant throughout their respective sides. In §4 the stages have at least eight placements each within a window shorter than $M$. Make eight disjoint choices of seven representatives, one from each stage. The corresponding translated placements for different choices are disjoint since $\rho$ is a multiple of $M$ and all the representatives are distinct modulo $M$. Thus the contradiction forces at least eight winning placements.

## 4. Realising the windows at every tied date

We reuse the first two blocks of [the six-residue construction](recurrence.md) with **different endings**. The following details and the stand-alone checker make the positive-path argument independent of the earlier search.

### 4.1. Simultaneous adjustments of the six starts

For rationals with odd denominator use numerator parity. Adding $2^a U$ to a start preserves its first $a$ steps and adds $3^b U$ to its state after them, if there were $b$ odd steps. This follows by induction and holds for every $U$ with odd denominator.

Put $u=-6027/7153$. Of the starts $u-j$ for $31\le j\le141$ exactly the following six are positive through 380 steps. In increasing order of start, the parameters are

| $j$ | $d_i$ | $h_i$ | $z_i$ | $e_i$ |
|---:|---:|---:|---:|---:|
| 134 | 0 | 134 | 19 | 2 |
| 106 | 1 | 316 | 58 | 1 |
| 94 | 1 | 280 | 46 | 0 |
| 86 | 1 | 257 | 76 | 0 |
| 70 | 1 | 208 | 38 | 1 |
| 38 | 1 | 112 | 31 | 0 |

All assertions about these rows and the endings below are finite integer tests. The 380 steps have $240+d_i$ ones and end at $3^{d_i}u-h_i$. Each such state returns to itself after 19 steps with 12 ones. The first 380 steps followed by one copy are positive. As $3^{12}>2^{19}$, positivity holds after any number $p\ge0$ of copies. Put $a=380+19p$. Using the adjustment above, the common base

$$
 x=u+2^a3^{-(240+12p)}(U-u)
$$

gives states $3^{d_i}U-h_i$ at time $a$ at all six starts $x-j$. The remaining 105 starts have already failed.

At $U_0=3737/5$ the next 150 steps have $87+e_i-d_i$ ones and yield $z_i/5$. These states return to themselves after five steps with three ones. For $q\ge31$ take $q-30$ copies after the 150 steps. This part takes $5q$ steps and contributes $3q-3+e_i-d_i$ ones. With

$$
 U=U_0+2^{5q}3^{-(3q-3)}(V-31/5)
$$

the output becomes $v_i+3^{e_i}V$, where $v_i=(z_i-31\cdot3^{e_i})/5$ is integral. Both adjustments use a single base common to all starts.

### 4.2. Endings and the reverse barrier

For each row below, start at $v_i+3^{e_i}V$ and run $t$ steps. The number of ones is $f-e_i$. The outputs, after subtracting the first output, are exactly the indicated $Y$ in start order.

| $L$ | $r$ | $\sigma$ | $t$ | $f$ | $V$ | $Y$ |
|---:|---:|---|---:|---:|---:|---|
| 5 | 2 | 1, 2, 3 | 44 | 27 | 100700397793112 | 0, 6, 4, 9, 1, 10 |
| 5 | 2 | 1, 2, 3 | 36 | 22 | 251884350104 | 0, 6, 4, 9, 1, 10 |
| 5 | 2 | 1, 3 | 47 | 29 | 723017682340902 | 0, −3, 3, 6, −1, 8 |
| 5 | 2 | 2 | 89 | 56 | 2675513624049370911248133670 | 0, −2, 6, 18, −5, 4 |
| 7 | 3 | 4 | 29 | 18 | 973592486 | 0, 3, 7, 16, 1, 10 |
| 7 | 3 | 4 | 21 | 13 | 3412696 | 0, 3, 7, 12, 1, 16 |
| 7 | 3 | 4 | 32 | 20 | 18113866660 | 0, 7, 4, 16, −3, 13 |

For every terminal segment with $b$ steps and $c$ ones of the 150-step block followed by **one** five-step block and the ending, the checker verifies

$$
                      3^{c+r}<2^{b+L+1}.                       \tag{6}
$$

The same holds for any positive number of copies. A segment starting in the repeated part consists of a nonempty terminal portion of one copy, possibly whole copies, and the ending. A segment starting earlier also gains only whole copies. Each inserted copy multiplies the ratio in (6) by $27/32<1$.

Provided the six prefixes have total length $n-L$ and weight $k-r$, their weight with $b$ steps left is $k-r-c$. By (1) and (6),

$$
                    3^{k-r-c}>2^{n-L-b}.
$$

This proves positivity everywhere after the first part, also at the join.

### 4.3. Fitting the prescribed date

Choose the row with the required $\sigma$ and $k\equiv237+r+f\bmod3$. The table covers all twelve pairs. Put

$$
 A=n-L-380-t,\qquad E=k-r-237-f,\qquad
 p=(5E-3A)/3,\qquad q=(12A-19E)/3 .
$$

These integers solve $19p+5q=A$ and $12p+3q=E$, exactly the required length and weight equations. For $\theta=\gamma k-n$, (1) gives $1<\theta<3-\gamma<17/12$. The two integer comparisons $3^{20000}>2^{31699}$ and $3^5<2^8$ give $1.58495<\gamma<1.6$. The table then gives

$$
 \begin{aligned}
 3p&=(5-3\gamma)k+3\theta-45-5r-5f+3L+3t>0.2k-50,\\
 3q&=(12\gamma-19)k-12\theta-57-12L-12t+19r+19f>0.0194k-111 .
 \end{aligned}
$$

Since $n\ge17000$ implies $k\ge10625$, we have $p\ge0$ and $q\ge31$.

Finally reduce $x$ modulo $Q$ by inverting odd denominators and lift by periods as necessary. This preserves the first $m$ steps and their final states modulo $R$. We may apply the common translation in §3.2. The six passing starts are separated by at least eight, with seven failed starts on either side of the outermost marks in the checked window. Counting the first placement before any departure and the last after every departure gives at least eight representatives at each stage. This supplies every input to §3 and proves Theorem A.

## 5. Reproduction and review

Run `python3 -B density.py` and compare [density.txt](density.txt). The checker uses only Python integers and the standard library. The direct tests at dates 17007, 17010 and 17018 reconstruct full-length starts to check the adjustments. The proof for all later ties is the repetition and inequality argument above.

Two points merit particular scrutiny. First, the common vote (3) is a statement about *entire translated cells*. Only the changes in those votes are evaluated from the six individual trajectories. Second, a graph edge can be witnessed at any common stage of its two vertices. Different edges need not use the same placement. The contradiction assumes no placement gains, and a vertex represents a single fixed vote throughout all its stages.

This is a computer-assisted argument, without a Lean formalisation. The three-bit subsequence result remains useful because of its positive placement fraction. The [two-bit certificates](local.md) address the separate question of lowering the suffix length, which remains open asymptotically.
