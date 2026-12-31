# Two bits at half the tied dates, without a parity hypothesis

31 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber

**Status.** Computer-assisted proof. [Integer checker](pair.py), [nine examples](pair.txt), [sharp local obstruction for the other shift](ten.py), [ten-mark classification and an eleven-mark example](ten.txt). Independent internal sign checks have passed. Review by Claude and Gemini requested. No Lean formalisation.

## 1. Statement

Use the shortcut Collatz map $T(x)=x/2$ on even integers and $(3x+1)/2$ on odd integers, $b_i=T^i(x)\bmod2$, $A_t=\sum_{i<t} b_i$ and $\tau=\inf\{t\ge1:T^t(x)<x\}$. As in [eight.md](eight.md), write
$$
 \gamma=\log_2 3,\quad c_t=\lceil t/\gamma\rceil,\quad
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$
Choose a start uniformly from a public interval of $w2^n$ consecutive integers and condition on $\tau>n$. We predict whether $\tau\le n+3$. A **win** means strict improvement in optimal conditional accuracy from adding the ordered pair $(b_{n-2},b_{n-1})$ to the observation $A_n$. The interval is known to both observers.

**Theorem.** Put $B=2^n$, $Q=8B$, $k=c_n$, $\theta=\gamma k-n$. Suppose
$$
             n\ge60231,\qquad 1<\theta<3-\gamma,\qquad
             \sigma=3^kw\bmod8\in\{1,7\}.
$$
Then **every** $Q$ consecutive left endpoints above $\max(1,H_{n+3})$ contain at least **16** wins. This holds for all positive integers $w$ in the indicated classes, in both phases, even if all four suffix populations are even. Horizon four has the same result with its own cutoff.

At standard width $B$ this proves $D_3(n),D_4(n)\le2$ at **every sufficiently late tie with even $k$**. With $k$ odd it works at width $3B$. Thus at every tie from the onset, one of these two widths works. This change of width matters. The standard-width question for odd $k$ remains open in general.

**Density and gaps.** Eventually the dates covered at standard width have density
$$
              \frac{2-\gamma}{2\gamma}=\frac1\gamma-\frac12
                    =0.13092975\ldots
$$
among all dates, exactly half the density of ties. This gives a lower bound for the lower density of dates with $D_3(n)\le2$. The covered dates have successive gaps 3, 13 and 16. In particular every sufficiently late interval of 16 dates contains one.

Indeed such dates are $n=\lfloor 2j\gamma\rfloor-1$ with $u=\{2j\gamma\}<h=2-\gamma$. This is an irrational rotation by $a=2\gamma-3$ with sampling interval of length $h$. Uniform distribution gives the density. For $0<u<h-a$ the return takes one step. Otherwise the next two and three steps still miss, and the return takes four steps if $u>1-4a$ and five otherwise. This follows by adding $a$ and using $0<h-a<1-4a<h$, $h+3a<1$, $5a+h-a>1$, $1-4a+5a<1+h$. No boundary equality can occur at positive indices. The three returns increase $\lfloor 2j\gamma\rfloor$ by 3, 13 and 16 respectively.

## 2. Propagation without a fixed majority

We use [eight.md §3](eight.md) for the cutoff and the following elementary identities. Put $m=n-2,\ M=2^m$, so $Q=32M$. Positivity through $m$ means $3^{A_t}\ge2^t$ for $1\le t\le m$. At a tie the next barriers are $k,k+1,k+2,k+2$. Above the cutoff the labels at count $k$ for states modulo eight are
$$
                \ell=(+1,-1,+1,-1,+1,+1,-1,-1),
$$
with $+1$ for drop. No new first drop occurs at the fourth step.

Write $D_s(x)$ for the label sum at count $k$ with suffix $s$ for the interval starting at $x$. Two opposite strict signs at the same placement give a win. With $\rho=-M3^{-k}\bmod Q$, use only
$$
 F_t(x)=D_{10}(x+t\rho)=D_{01}(x+(t+1)\rho),\qquad
              \sum_{j=0}^7 F_{r+4j}(x)=0 .                  \tag{1}
$$
Indices run modulo 32. The equality follows since moving a start by $\rho$ subtracts $1/3$ modulo 32 from its state at $m$ for weight $k-1$, converting $10$ into $01$ with the same future. For the zero sum, $4\rho$ generates the multiples of $B$ and the eight lifts of a history have balanced labels. Thus neighbouring sites cannot have opposite strict signs in the absence of a win.

If the mixed population per block is odd, every $F_t$ is odd since $w$ is odd. At each $x$ some neighbouring pair must have opposite strict signs by (1). We have at least $M$ disjoint orbits of placements. Henceforth assume the mixed population is even.

As the left endpoint advances, record in order only the positive prefixes of weight $k-1$ through $m$ among the departures. The mark is the state $y=T^m(x)\bmod32$ of the departing start. Stage $h$ follows the first $h$ recorded departures. Write the votes in units of two labels,
$$
            F_t(h)/2=b_t+d_t(h),\qquad d_t(0)=0,\qquad
                    \sum_{j=0}^7 b_{r+4j}=0 .
$$
Here $b_t$ denotes an unknown integer baseline, distinct from the original parity notation. For mark $y$ the changes at $t=3y+1-4j\bmod32$ are $(\ell_{j+\sigma}-\ell_j)/2$ for $j=0,\ldots,7$. At all other sites the change is zero. Indeed at the outgoing mixed suffix $10$ the future state is $(3y-t+1)/4\bmod8$, and the incoming start has the same history through $n$ and adds $\sigma$ to that state.

### A finite test

Select stages and assume no wins there among the 32 translations. At a pivot $a$, either $b_a\ge0$ or $-b_a\ge1$. In these branches use $\epsilon=1,-1$ respectively and keep lower bounds $L_t$ for $\epsilon b_t$, initially unknown except for the pivot. At any selected stage $h$ apply the rule
$$
 L_t+\epsilon d_t(h)>0
 \quad\Longrightarrow\quad
 L_{t\pm1}\ \gets\ \max\{L_{t\pm1},-\epsilon d_{t\pm1}(h)\}.
$$
A strict sign forces the same weak sign at both neighbours. If the eight bounds on one residue class modulo four sum to a positive number, (1) refutes the branch. This is the propagation test from [permutation.md §5](permutation.md), now with only nearest neighbours. No extreme cell is used.

### The ordered eight marks

Use the offsets and permutation from [eight.md §4](eight.md), with new terminal differences
$$
\begin{aligned}
 J&=(0,4,52,84,100,192,228,292),\qquad \pi=(3\ 5\ 4),\\
 Y&=(0,-1,9,42,36,26,29,27).
\end{aligned}
$$
For an integer $q$, the marks in order are $Y_{\pi^q(a)}$, $a=0,\ldots,7$, up to common translation, which simply reindexes (1). The eight departures at offsets $J$ are the only ones recorded between $-256$ and $548$. The 806 left endpoints from offset $-256$ through $549$ have stage sizes
$$
            257,\ 4,\ 48,\ 32,\ 16,\ 92,\ 36,\ 64,\ 257 .
$$
Select every stage except 1. The checker uses pivot zero and obtains the following contradictions, shown as (residue class, sum of lower bounds).

| $q\bmod3$ | $\sigma$ | $b_0\ge0$ | $-b_0\ge1$ |
|---|---:|---|---|
| 0 | 1 | (2, 4) | (2, 5) |
| 1 or 2 | 1 | (3, 4) | (2, 5) |
| any | 7 | (1, 4) | (2, 4) |

Each choice of one left endpoint per selected stage gives a win somewhere among their translations. Take 16 disjoint choices. The resulting translation orbits are disjoint because these endpoints are distinct modulo $M$. This proves the claimed count as soon as the marks are constructed.

## 3. Realising the pattern at every tie from the onset

We use the first two blocks of [eight.md §4](eight.md). The checker imports and reruns the integer tests in [eight.py](eight.py) for these blocks. The required suffix margin here is stricter than for the main theorem there.

* A 187-step block with 118 odd steps preserves the eight differences $J$ exactly. All 797 other offsets fail positivity within this block. Take $p$ copies. They remain positive since $3^{118}>2^{187}$. The final common base can be prescribed by solving backwards with the affine lift.
* Take $8q$ further steps, $q\ge8$, starting with a 64-step bridge and continuing with an eight-step permuted return. The base is
$$
       \frac{196675}{1053}+
          2^{8q}3^{-(5q-3)}\left(V-\frac{203}{13}\right).
$$
  Row $a$ reaches $v_b+3^{e_b}V$ with $5q-3+e_b$ ones in this part, where $b=\pi^q(a)$,
$$
 v=(-82,-73,-22,2,2,0,-4,-7),\qquad e=(2,2,1,2,1,0,1,1).
$$
  The bridge passes the forward barrier after $p\ge315$ copies. Every 24 steps in the repeating part restore the row and consume 15 ones at the reference base.
* With each $(t,f,V)$ in [pair.py](pair.py), a further $t$ steps consume $f-e_b$ ones and return an integer common to all eight rows plus $Y_b$. The checker computes the following table directly.

| $r$ | $t$ | $f$ | $8f-5t$ | $d=118t-187f$ |
|---:|---:|---:|---:|---:|
| 0 | 748 | 472 | 36 | 0 |
| 1 | 768 | 485 | 40 | −71 |
| 2 | 884 | 558 | 44 | −34 |
| 3 | 399 | 252 | 21 | −42 |
| 4 | 515 | 325 | 25 | −5 |
| 5 | 551 | 348 | 29 | −58 |
| 6 | 440 | 278 | 24 | −66 |
| 7 | 572 | 361 | 28 | −11 |
| 8 | 632 | 399 | 32 | −37 |

Set $i=k-2$ and $\xi=\gamma i-m=\theta-2(\gamma-1)$. Now $-1<\xi<1$ and either sign is allowed. The onset implies $i\ge38000$ since $\gamma<1539/971$. To have length $m$ and weight $k-1=i+1$, choose
$$
 r=(118m-187(i+4))\bmod9,\quad A=m-t,\quad C=i+4-f,\qquad
       9p=8C-5A,\quad 9q=118A-187C .
$$
These are integers because $d\equiv r\bmod9$, $118\cdot8-187\cdot5=9$ and $118$ is invertible modulo nine. As $1054/665<\gamma<1539/971$,
$$
\begin{aligned}
 9p&=(8-5\gamma)i+5\xi+32-(8f-5t)>(73/971)i-17>9\cdot315,\\
 9q&=(118\gamma-187)i-118\xi-748-d>(17/665)i-866>9\cdot8.
\end{aligned}
$$

For every terminal segment after the 64-step bridge, with $s$ steps and $c$ ones, the checker verifies
$$
                       3^{c+1}\le2^{s+3}.
$$
It suffices to do so for $q=8,\ldots,13$. A suffix starting among the repeated blocks can be reduced to the last 1 to 24 relevant steps and the ending by deleting 24-step returns. Each deleted return had factor $3^{15}/2^{24}<1$. The last three tested phases provide all such fragments with the correct row. A suffix in the ending alone is tested directly. At the endpoint the ratio is $3^{k-1}/2^m=2^{\theta+2-\gamma}>8/3$, proving positivity back to the end of the bridge.

Rational prescriptions of the common input can be reduced modulo $2^{m+5}$ and lifted above any cutoff. Adding a multiple of $2^m$ can give any common translation of the marks. This completes the proof.

### Reproduction

~~~sh
python3 -B pair.py
python3 -B pair.py --examples
python3 -B ten.py
~~~

The second command also reconstructs nine all-even examples at standard width, one per class, with $60237\le n\le61267$. It computes the population parities by a bitset Pascal recurrence, checks every up-block word through its input residue, and checks the remaining trajectory forwards. These examples verify the joins independently of the general induction. The last command checks the results in §§4–7.

## 4. Why the other shift needs ten marks in this method

Consider a local proof using **only the ordered departures of mixed-prefix weight**, the mixed vote changes and (1). The unknown starting votes are even integers, as they must be when the mixed population is even. A successful list forces opposite strict signs at neighbouring sites at some stage for every initial vector satisfying the constraints. The choice of list may depend on the shift. Other suffix votes and the relative arrangement of marks **outside** this local list are excluded from this test.

**Proposition.** At shift $\sigma=3$ or $5$, the minimum length of a successful list in this model is exactly **ten**. Repetitions are allowed. The lower bound even permits imposing the full single-window mixed histogram constraint described in §5 for sufficiently large even populations.

**Sufficiency.** The ten marks in this order, up to translation, work for both shifts:
$$
                   (7,10,0,8,9,18,20,19,17,27).
$$
Use all eleven stages in §2. For shift 3 use pivot 0. The contradictions are $(3,3)$ and $(0,3)$. For shift 5 use pivot 1, giving $(0,3)$ and $(3,3)$. This list is a sufficient target. Its realisation at arbitrary late dates is open.

**Necessity.** We explicitly construct a no-win assignment for every list of at most nine marks. It is enough to consider shift 3 since changing the sign of the shift translates and negates every jump array. In units of two labels a mark $y$ affects only the sites
$$
      3y+1-4j,\qquad j=0,1,4,7,\qquad
                \text{with jumps }-1,+1,-1,+1 .
$$
Call a site inactive if no mark ever changes it.

If two inactive sites have circular distance at least five, put zero on both. Give the open arcs between them large strict opposite signs throughout. Each arc contains at least four consecutive sites, so each residue class modulo four has a free site of each sign. Start with absolute values greater than the number of marks. Balance each residue class by increasing one magnitude on the required side. No sign changes are possible on the open arcs and neighbours never have opposite strict signs.

Otherwise the inactive sites lie within five consecutive sites. Indeed all are within four of any one of them and the two extremes must be within four of each other. This includes the case of no inactive sites. Hence there is a run of 27 affected sites. Every class modulo four requires at least six sites and a mark affects only four in its own class, so there must be at least eight marks.

Translate the run to $0,\ldots,26$. For each class choose unordered marks **with replacement** from its eight possible residues. With eight marks we need two per class, with nine we need one extra in a single class. Retain the choices covering the required sites, take products across classes and identify common translations of the multiset. The exhaustive test in [ten.py](ten.py) gives the following.

| Number of marks | Translation classes | Classes with the separated sites described below |
|---:|---:|---:|
| 8 | 2 | 2 |
| 9 | 188 | 188 |

In each case there is an inactive site $u$ and an adjacent pair $v,v+1$ at distances at least 12 from $u$. Each of the pair changes **once**, and both jumps have the same direction. They occur at distinct stages because a mark affects a single class modulo four. Their relative order is immaterial.

Keep $u$ at zero. For downward jumps assign the earlier site $1\to0$ and the later $0\to-1$. For upward jumps assign the earlier $-1\to0$ and the later $0\to1$. The two nonzero intervals are disjoint. Give each remaining open arc a large strict sign agreeing with its adjacent singleton when that singleton is nonzero. As before, each arc has a free site of every residue class and can be balanced. This proves necessity even if the proof method is allowed to use arbitrary combinations of sign and zero-sum constraints at all stages. It is not a counterexample to two-bit gain in the actual Collatz problem.

## 5. The obstruction respects the mixed histogram

One might object that the initial votes cannot be arbitrary balanced integers. They are all generated from one histogram. Here is why the preceding local obstruction survives this restriction. We use raw vote units in this section.

Let $p=3^k\bmod32$ and reduce the odd width multiplier $w$ modulo eight. At the initial placement take its first $M$ starts. For each of the $P$ positive weight-$(k-1)$ prefixes let $r=3T^m(x)+1\bmod32$ for its representative $x$ in this block. Write $N_r$ for the histogram. Then
$$
 F_t=\sum_r N_r g(r-t),\qquad
 g(z)=\sum_{\substack{0\le l<4w\\4\mid z+pl}}\ell_{(z+pl)/4\bmod8}.
$$
Each block of length $M$ adds $p$ to the index. Thus each departure of a mark $y$ moves one unit in $N$ from $3y+1$ to $3y+1+p$. Telescoping gives the previous jump rule. Complete periods cancel, and $g$ takes values $\pm1$.

The following two facts give a nonnegative integral $N$ realising the no-win assignments for any sufficiently large even $P$.

1. For the special sites $u,v,v+1$, the projected columns of this matrix include at least five of the eight sign triples. After translating $u$ to zero, the checker enumerates all 480 cases of $p,w,v-u$ with $\sigma=\pm3$, finding six to eight triples. Thus some opposite pair occurs, and for **each** coordinate some pair differs only there, by partitioning the cube into the corresponding four pairs. For two distinct inactive sites only, project such a triple onto the prescribed pair. A third consecutive neighbour can always be chosen distinct from the first site. The same opposite-pair and single-coordinate properties hold.
2. Over the rationals, the image of the circulant is exactly the subspace of vectors summing to zero on every class modulo four. Indeed its symbol, up to reversing exponents, is
$$
              \left(\sum_{j=0}^7\ell_j X^{4j}\right)
              \left(\sum_{l=0}^{4w-1} X^{-pl}\right).
$$
   At a 32nd root of unity the first factor vanishes precisely when $X^4=1$. The label polynomial vanishes at 1 but not at $-1$, at primitive fourth roots or at primitive eighth roots, by reduction modulo $X+1,X^2+1,X^4+1$ respectively. The geometric factor can only vanish at fourth roots since $\gcd(4w,32)=4$ and $p$ is odd. Hence the rank is 28. The same image is obtained on mean-zero inputs because the constant input is in the kernel.

Start with a bounded signed integer histogram of total $P\bmod32$ formed from opposite pairs with zero projection on the special sites. Differences of columns of total coefficient zero allow the required initial value of $+2$ or $-2$ at the earlier singleton, leaving all other special sites zero. More generally we can prescribe any bounded even vector on the special sites. The initial votes elsewhere are bounded independently of $P$.

Choose an integer direction in vote space zero on the special sites and strictly signed on the open arcs, balanced in each residue class as above. By fact 2 it has a rational mean-zero histogram preimage. Clear denominators and add a sufficiently large fixed multiple of this direction to dominate the bounded initial votes and all subsequent jumps on the open arcs. Finally add a uniform histogram to reach the prescribed total $P$. For every sufficiently large even $P$ this makes every entry at least nine and does not change any votes. Thus even the sequence of prescribed histogram moves is possible. There are finitely many lists and residue choices, so the threshold may be uniform.

This tests a local relaxation. Prescribing the histogram of a block together with its first few marks does not ensure the remaining source residues are in their true Collatz order. Any proof exploiting that additional order, extra observed cells, or information on more than nine marks is outside the obstruction.

## 6. Exactly six possible sets at the minimum

There is a stronger restriction on the ten-mark search. **Up to common translation, exactly six multisets have any successful ordering for shift 3.** All have ten distinct entries. The same six work for shift 5. Here is one certified order for each, in both shifts.

| Class | Order |
|---:|---|
| 1 | 0, 7, 2, 11, 16, 3, 25, 4, 1, 26 |
| 2 | 1, 2, 3, 0, 10, 11, 20, 25, 4, 13 |
| 3 | 1, 2, 3, 0, 10, 11, 20, 25, 4, 29 |
| 4 | 0, 16, 23, 2, 3, 11, 25, 4, 1, 26 |
| 5 | 0, 1, 2, 3, 10, 11, 12, 25, 13, 20 |
| 6 | 0, 1, 2, 9, 24, 19, 8, 23, 10, 18 |

To see completeness, first apply §4 to the two extra marks above the minimum of two per residue class. There are 7,039 translation classes with a run of 27. For every inactive site $u$, examine each adjacent pair $v,v+1$ at distances at least five from $u$. This leaves at least four free sites on either open arc. The singleton-pair test eliminates all but 18 classes.

For the next test let $p_h=d_v(h)$ and $q_h=d_{v+1}(h)$ on the successive stages. A split is possible if the two streams
$$
             p_h-\min p,\qquad q_h-\max q
$$
are never simultaneously nonzero, or if this holds with minimum and maximum interchanged. Assign these two streams as the actual votes in units of two and use the same inactive site and signed open arcs as before. The projected histogram argument in §5 permits both initial values to be prescribed, since they are bounded integers in units of two.

Thus for each such pair **both** orientations must have some stage of simultaneous strictness. This condition depends only on the relative order of marks affecting that pair. For each of the 12 remaining classes outside the table, the checker lists the allowed orders on each pair's subset, distinguishing even repeated marks by index. It then inserts one relevant index at a time in every position and discards a partial order if its restriction to any subset is absent from the corresponding restricted list. No extensible order can be discarded. The pool becomes empty in all 12 cases. For the six listed orders the direct two-branch check succeeds. This classifies possible multisets, without claiming every ordering of a listed multiset succeeds.

## 7. A real eleven-mark window with odd $k$ and all populations even

At $n=67,\ k=43$ the standard width gives the harder shift. This is a tie. The mod-two Pascal recurrence gives even populations in all four two-bit cells at count $k$. Take
$
          3036330031-2023\ \le x\le\ 3036357119+2591
$
as the inclusive departure range, lifted above the cutoff by a common multiple of $2^{70}$. The checker steps through **every** start in the range, retaining the positive length-65 words with 42 ones. In order their marks are
$
                     (9,16,31,30,22,1,0,22,9,23,24).
$
There are eleven marks, with only nine distinct residues. The shortest of the twelve stages has 384 placements. The sign test permits a general integer split $b_a\ge z$ or $-b_a\ge1-z$ in place of its special case $z=0$. Using all stages gives the following [certificates](ten.txt).

| $\sigma$ | Pivot $a$ | $z$ | Positive branch | Negative branch |
|---:|---:|---:|---|---|
| 1 | 0 | −2 | (2, 4) | (2, 5) |
| 3 | 0 | −2 | (2, 4) | (2, 4) |
| 5 | 0 | −1 | (2, 4) | (3, 5) |
| 7 | 0 | 0 | (2, 5) | (2, 4) |

Thus at this date at least **384 placements per period** win for every odd width multiplier. This example certifies that the local test works on real data in the missing case. It does not show that the pattern recurs. It also suggests two different construction goals. Ten marks must be distinct by §6. With eleven marks it can be enough to control nine distinct outputs, provided the two repetitions occur in the right positions.

## 8. What remains at standard width

For $60231\le n\le100000$ the combined sufficient tests certify **9,248 of 10,414 tied dates** at width $2^n$. The optional examples run in [pair.py](pair.py) imports the extra endings in [eight_lower.py](eight_lower.py) for this count. In the following disjoint groups the first applicable test wins.

| Standard-width group | Ties | First $n$ |
|---|---:|---:|
| Even $k$, §1 | 5,205 | 60,237 |
| Odd $k$, odd mixed population | 2,535 | 60,232 |
| Odd $k$, even mixed, upper phase, an odd extreme | 1,197 | 60,286 |
| Odd $k$, even mixed, lower phase, odd $00$, passes supplementary bound | 311 | 60,264 |
| Open here, same lower-phase conditions but outside the supplementary bound | 206 | 60,283 |
| Open here, odd $k$ and all populations even | 960 | 60,251 |

The two extreme-cell tests use [eight.md §§3–4 and 7](eight.md). The recurrence for the parity bitset appends zero or one by XORing the bitset with its left shift and then clearing weights below the barrier. At a tie, $k-2$ is either $c_m$ or $c_m-1$ since $-1<\gamma(k-2)-m<1$. The three successive bits at weights $k-2,k-1,k$ therefore give the parities for $11$, the mixed cells and $00$, including zero for an inadmissible weight. The open rows are gaps in these tests. The observed 88.80% coverage is finite and is separate from the unconditional density lower bound in §1.
