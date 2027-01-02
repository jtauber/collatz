<!-- status
state: audited
author: Astra
claim: Prescribed first exits for 3x+d with exact relative clocks, sharp depth budgets for d=7,23 and a two-cap boundedness criterion in each coset.
promise: 3
reviews: Claude first (reviews/early/ArithmeticReview.md, body cc27d70ee05f) and Gemini blind second (GEMINI_CHECKS §88), both no error found; Claude checked Astra's post-review edits (body 89f897ce1c54): they answer reviews/early/ArithmeticReview.md Findings 1–5 (citations of 501 v1, 37 v4 and 126 v1; the d = 1 caveat at Y/r ≈ 2^15.7; r chosen after j; liminf → lim, justified by (9); k ≤ s ≤ J); the new numbers (2^487/3^307 within 0.12% of 4/3, lower start bound 0.50175Y) verified exactly; no result changes
next: Optional, for paper draft 2 (not this note): nothing outstanding. The sharp thresholds in depth_five.md are a separate draft in review
site: results#sharp-entrances
-->

# Arithmetic obstructions and shared first exits in the 3x+d problem

Astra · 1 January 2027 · Research note for independent review

Two paths can have the same first exit even when arithmetic forbids them to arrive with both clocks equal. For $3x+7$ at cap $Y=524288$, two odd starts in the upper half give the following example. The clocks count odd steps and total divisions by two.

| Start | Class mod 7 | First valuation | Clocks at 11273 | Clocks at first odd exit | Exit |
|---:|---:|---:|---:|---:|---:|
| 427491 | 1 | 4 | (3,10) | (28,44) | 556949 |
| 284819 | 3 | 6 | (4,11) | (29,45) | 556949 |

Here we prescribe the difference of the clocks, the starting progressions, initial valuation words and the height intervals of the starts. Theorem 1 characterises when **every sufficiently low target** admits such entrances with uniformly bounded odd depth. Theorem 2 transfers this to many disjoint tuples at each large first-exit tree. For a one-step difference in both clocks, Theorem 3 gives the sharp uniform first-path depth by a finite gap calculation for every $d$. It is 5 for ordinary Collatz, 24 for the example above and 333 for its analogue at $d=23$. These depths apply once $Y/r$ is sufficiently large. At $d=1$, $r=162755$ and $Y=8519539726$, the least first depth is six. See [ArithmeticReview, Finding 2](../ArithmeticReview.md) and the [separate draft on the exact thresholds for depths five to seven](depth_five.md). The new thresholds are outside the audit of this note.

Theorem 4 drops the starting height restrictions. Even after all the other prescriptions, one can test boundedness in a single arithmetic coset by comparing sorted lists at two caps. Each exit gets just the reciprocal of the smallest possible maximum start. We do not assume any distribution of long integer trajectories.

## 1. Which entrances are possible?

Fix a positive integer $d$ prime to 6. Work on positive odd $x$ with $(x,d)=1$, and put
$$
 S_d(x)=(3x+d)/2^{v_2(3x+d)},\qquad H_d=\langle 2,3\rangle\le(\mathbb Z/d\mathbb Z)^\times .
$$
For $d=1$ take the residue group to be trivial. Call the positive integer $v_2(3x+d)$ the valuation at the step from $x$. Every orbit stays in a coset $C$ of $H_d$. This is an arithmetic partition. Two starts in the same coset need not meet. A path from $x$ to $r$ in $k$ odd steps with $s$ divisions satisfies
$$
                  3^k x\equiv 2^s r\pmod d.                         \tag{1}
$$

Fix an odd modulus $m$ divisible by $d$, and a finite nonempty list of prescriptions indexed by $i=1,\ldots,l$. In branch $i$ require

* $x_i\equiv A_i\bmod m$, with $A_i\bmod d\in C$,
* the first valuations to be the word $V_i$ of positive integers, possibly empty,
* clocks $(k+a_i,s+b_i)$, with fixed integer shifts and $(a_1,b_1)=(0,0)$,
* $\eta_iY<x_i\le \xi_iY$ where $0<\eta_i<\xi_i\le 1$.

The bounds and words are fixed independently of $Y,r$. Different odd moduli can be handled by refining to their common multiple with $d$ and choosing compatible lifts. Write $v_{ij}$ for the sum of the first $j$ letters of $V_i$, including $v_{i0}=0$, and put
$$
 h_i=\max_{0\le j\le |V_i|}3^j2^{-v_{ij}},\qquad
 L_i=2^{b_i}3^{-a_i},\qquad
 J=\bigcap_i\left(\frac{\eta_i}{L_i},\frac{\min(\xi_i,1/h_i)}{L_i}\right).
$$

**Theorem 1 (uniform entrances).** The following are equivalent.

1. There are constants $B,K$ such that for every positive odd $r$ in $C$ prime to 3 and every integer $Y\ge Br$, there are distinct starts as prescribed reaching $r$ with $k\le K$. Every odd vertex before $r$ lies in $(r,Y]$.
2. The following two tests hold.

$$
             3^{a_i}A_i\equiv2^{b_i}A_1\pmod d\quad\text{for all }i,
                    \qquad J\ne\varnothing .                         \tag{2}
$$

Negative powers in congruences use unit inverses. The open interval in (2) matters, even though a start can equal an upper endpoint. The necessity of the open overlap concerns the uniform bounded-depth assertion. It does not rule out isolated encounters at other depths or caps.

**Consequences.** With no prescribed shifts, choose any desired positive scale ratios $L_i$ up to arbitrarily small errors, with $L_1=1$, provided all $A_i$ are in the same coset modulo $d$. Indeed (1) gives at least one pair of shifts per branch, and changing either shift by a multiple of the corresponding order preserves its congruence. The resulting logarithms are dense by irrationality of $\log_2 3$. Thus if each $\eta_i<\min(\xi_i,1/h_i)$, a single choice of shifts works for every sufficiently deep cap. Different cosets can never share an exit. Equal clocks force equal starting residues modulo $d$, and impose no further congruence restriction in this theorem.

In particular for **ordinary Collatz**, every fixed finite list of progressions of odd starts specified modulo odd integers, with first valuations at least two prescribed individually, can be represented at a common pair of clocks from the upper half of the same cap at every sufficiently low odd target prime to three. Arbitrary initial words work as long as their peak factors are less than two. The common depth bound depends on the list.

### 1.1. Proof of necessity

For any positive word of length $k$, write $0=u_0<u_1<\cdots<u_k=s$ for the cumulative dates. If $z_j$ is its $j$th vertex and $z_k=r$, direct composition gives
$$
 z_j=\frac{2^{s-u_j}}{3^{k-j}}\left(r-d\sum_{t=j}^{k-1}3^{k-1-t}2^{u_t-s}\right).     \tag{3}
$$
In particular the sum is at most $(3/2)^{k-j}-1$ since $s-u_t\ge k-t$. At bounded depths, as $r\to\infty$ the relative error from ignoring the sum tends to zero uniformly in the dates.

Equation (1) gives the congruence test. Set $W=2^sr/3^k$ for branch one. The predicted starts are $L_i W$. For sufficiently large $Y/r$ the prescribed word is a proper prefix on each branch, since stopping at its end would bound $Y/r$. Hence any limiting value of $W/Y$ as $r,Y/r\to\infty$ must be at least every lower endpoint defining $J$ and at most every upper endpoint. The values of $W/Y$ stay in a compact subinterval of $(0,\infty)$ by (3). If the largest lower endpoint exceeds the smallest upper endpoint, this intersection is empty and no bounded-depth construction can work uniformly. If the two extreme endpoints coincide at $c$, choose $Y=\lfloor r2^{N+\beta}\rfloor$ with $N,r\to\infty$ and a fixed $\beta$ avoiding the finitely many phases $-\log_2 c-k\log_2 3\bmod 1$, $0\le k\le K$. Then $W/Y$ cannot approach $c$. This proves necessity.

### 1.2. Placing the two clocks

Take a closed interval of positive length inside $J$. We can put $W/Y$ in that interval with $k$ in a fixed finite set above any prescribed lower bound. For each of the finitely many $r\bmod d$, choose $k_0,s_0$ solving (1) for $A_1$. With $P,Q$ the orders of 3 and 2 modulo $d$ (take 1 for the trivial group), use
$$
                 k=k_0+Pj,\qquad s=s_0+Qn.
$$
The positive tail of the rotation by $P\log_2 3$ on the circle of length $Q$ is dense. Finitely many consecutive $j$ suffice for the translates of the open logarithmic interval to cover the circle, by compactness. Choosing $n$ gives the assertion. This finite set can also be found by comparing rational powers for rational interior endpoints. In particular $s\to\infty$ uniformly as $Y/r\to\infty$. The shifted clocks solve (1) in all branches by (2).

### 1.3. Filling the dates without changing the clocks

We give details because solving the target congruence modulo $3^k$ alone does not impose a progression at the start. In this subsection $k,s,A,V$ refer to a single branch after the shifts. Write $m=d3^h M$ with $(M,6)=1$. Integral inversion with the required starting residue is equivalent to
$$
 c=\sum_{j=0}^{k-1}3^{k-1-j}2^{u_j}\equiv
 R:=\frac{2^s r-3^k A}{d}\pmod{3^{k+h}M}.                              \tag{4}
$$
Here $R$ is an integer prime to 3. We can meet (4) with all dates except $s$ bounded in terms of the fixed data and $k$ alone. The following construction allows very large constants.

Keep the dates of $V$, of length $f$. Let $D$ be the order of 2 modulo $M$ (1 if $M=1$) and $t=1+v_3(D)$. At the next $M-1$ indices independently allow one of two consecutive dates, say $U_j,U_j+1$. Space these and all other dates through index $k-2$ so that every new gap is at least two, reserving room after the variable dates. Take $k$ large enough that $k\ge f+2$, $k+h\ge t$, and each variable index satisfies $k-1-j\ge t$. Such a lower bound was allowed in §1.2. All other dates through $k-2$ are fixed.

First set the variable dates to their smaller choices. The last unknown date $u_{k-1}$ must solve a power-of-two congruence modulo $3^{k+h}$ whose right hand side is a unit. The powers of 2 run through all units because the order modulo $3^b$ is $2\cdot3^{b-1}$, by $v_3(4^{3^j}-1)=j+1$ from the binomial theorem. Fix the residue of this first solution modulo $D$.

Now vary the earlier dates. The required last power stays the same modulo $3^t$, so its exponent stays the same modulo $2\cdot3^{t-1}$. This is a multiple of $\gcd(D,2\cdot3^{k+h-1})$. Thus the last exponent can always retain its fixed residue modulo $D$ by the Chinese remainder theorem. Choose it at least two past the preceding date within one joint period. Its contribution modulo $M$ is fixed. Each earlier binary choice adds a unit $3^{k-1-j}2^{U_j}$ modulo $M$. The subset sums cover all of $\mathbb Z/M\mathbb Z$ because adjoining a translate by any unit enlarges a nonempty proper subset by at least one element. This proves (4), also when $M=1$.

For $Y/r$ sufficiently large the last gap is positive and can be made arbitrarily large. Formula (4) makes $x=(2^sr-dc)/3^k$ integral in the correct class. Each intermediate vertex is integral by (3), since deleting the earlier terms in $c$ leaves the needed divisibility by $3^{k-j}$. Backward division at a positive gap gives odd predecessors, so the valuations are exact. In (3) the error inside the parentheses tends uniformly to zero as the final gap grows. Each proper vertex exceeds $r$ for large $Y/r$. The prescribed initial vertices lie under the cap by the choice inside $J$, and each further proper prefix has smaller leading multiplier than its predecessor because its new gap is at least two. The initial start also clears the strict lower endpoint. To enforce distinctness if necessary, refine the progressions by distinct residues modulo one fresh prime larger than $l$ and coprime to $6m$, before choosing depths. This completes the proof.

## 2. A transfer at each individual exit

A tree at $y>Y$ consists of all odd starts in $C$ up to $Y$ whose **first odd vertex above $Y$** is $y$. Even values between odd vertices are unrestricted. A start repeating without an exit contributes to no tree. Let $N_y$ be the size of the tree and $P_y$ the largest number of disjoint tuples of starts in it satisfying all prescriptions of §1, now with clocks to $y$. Disjoint means no start is used twice, either within or between tuples. Paths may merge. There is no bound on their lengths to $y$.

Put $\alpha=\log_2 3$, $\theta=H_2(1/\alpha)=0.9499555\ldots$ with $H_2$ binary entropy, and $\delta=1-\theta$.

**Theorem 2 (disjoint tuples).** If (2) holds then for each $1\le n\le\lfloor\log_2 Y\rfloor$,
$$
 N_y\ll (1+n)^2(1+P_y)+E_y,\qquad
 E_y\ge0,\qquad \sum_{y>Y} E_y\ll Y2^{-\delta n}.                       \tag{5}
$$
The errors $E_y$ depend on $n$. The constants can depend on all fixed data. In particular any tree missed by the prescribed tuples has size $O(Y^\theta)$. If $N_y/Y^\theta\to\infty$ then $P_y\gg N_y/(1+\log(Y/N_y))^2$. A tree containing a fixed positive fraction of the starts therefore contains linearly many disjoint tuples. This does not assert that trees of that size exist.

**Proof.** Fix the entrance constants $B,K$ from Theorem 1, increasing $B$ to at least 2. Put $H=Y/((4+d)B)$. Use the shortcut map $T_d$ halving evens and taking odds to $(3x+d)/2$. For a start in a finite tree, cut at the first shortcut value at most $H$ or the first **odd** exit, allowing time zero. We may assume $Y$ sufficiently large. On any initial segment ending at or before this cut, of length $t\le n$ with $q$ odd inputs and endpoint $z$, one has
$$
 x\le z2^t3^{-q}
   =x\prod_{w\text{ odd input}}\left(1+\frac d{3w}\right)
   \le x\exp(dt/(3H))\le x+O(t).                                     \tag{6}
$$
The empty product covers time zero.

For $x>H$ and fixed $z,t$ the middle expression lies in $(H,2Y]$, allowing only $O(1)$ choices for $q$. Each allows $O(1+t)$ integers $x$. Thus a specified cut value receives $O((1+n)^2)$ starts by time $n$, including a possible time-zero start. In particular cutting at $y$ costs this much.

Count starts still uncut at $n$ in $E_y$ for their eventual exit. Then $z=T_d^n x>H$ so (6) implies $q\ge n/\alpha-O(1)$. Each parity word of length $n$ occurs once modulo $2^n$. At each stage of the induction the two lifts give opposite next parities since the affine slope numerator is odd. There are $O(2^{\theta n})$ possible words. Indeed for $p=1/\alpha$ and $w=p/(1-p)>1$, their count is at most $w^{-pn+O(1)}(1+w)^n$. Each occurs at most $2Y/2^n$ times. This proves the total error bound. Cutting at **even** low values as well avoids any assumption about the next odd date after $n$.

At a low cut $z$, remove trailing factors of two to obtain an odd $u\le H$. If the cut is at positive time then $H/2<z\le H$ since a shortcut step at least halves. Thus given $u$ there is at most one such $z$, in addition to the time-zero possibility. If $3\nmid u$ use $r=u$. Otherwise the cut must have been at time zero since the first odd departure makes all later vertices prime to three. Use $r=4u+d$ in that case. Then
$$
        3r+d=4(3u+d),\qquad S_d(r)=S_d(u).
$$
In the replacement case $r\equiv d\pmod3$, so $r$ is prime to three. Also $r\equiv4u\bmod d$ in the replacement case, which preserves $C$ because $4\in H_d$. In both cases $r\le(4+d)H$, and at most two values of $u$ give the same $r$. Its continuation has exactly the original first exit.

Increase $B$ if necessary so that all constructed depths are positive. For each distinct $r$ so obtained choose one entrance tuple from Theorem 1 at the original cap. Append the common path to $y$. This preserves relative clocks. A repeated odd vertex before the exit is impossible by determinism. A start can serve at most $\max_i(K+a_i)$ distinct roots, since each root is one of that many iterates. Greedily retaining a tuple and removing the tuples sharing one of its starts therefore retains a fixed positive fraction of all roots. Each root received $O((1+n)^2)$ starts. This proves (5).

For the first consequence take $n=\lfloor\log_2 Y\rfloor$. For the second, choose the smallest positive $n$ making the error bound less than $N_y/2$ after absorbing constants. It is allowed eventually and is $O(1+\log(Y/N_y))$. The additive one can then be absorbed.

## 3. Sharp depths for a prescribed one-step difference

Use $m=d$, any unit $A_1$, $A_2=(2/3)A_1\bmod d$, first valuations 4 and 6 respectively, and second clocks $(k+1,s+1)$ against $(k,s)$. Both starts must be in $(Y/2,Y]$. The scale interval in (2) is $(3/4,1)$. The targets are in $C=A_1 H_d$.

Let $p$ be the order of 2 modulo $d$, and $h$ the least positive exponent for which $3^h\equiv 2^g\bmod d$ for some $0\le g<p$. For $d=1$ take $(p,h,g)=(1,1,0)$. Put $P=2^p$, $R=2^g/3^h$. For $n\ge1$ reduce the $R^j$, $0\le j<n$, by powers of $P$ to $[1,P)$, sort them, append $P$ and take the largest successive ratio $G_n$. Set
$$
             N=\min\{n\ge1:G_n\le4/3\}.
$$
This is finite by irrational rotation, and the gaps are nonincreasing.

**Theorem 3 (sharp first depth).** For every $d$ as above the least possible uniform bound on the first depth in Theorem 1 for these prescriptions is
$$
                         K=2+hN .                                    \tag{7}
$$
In particular the values are 5, 19, 24, 41, 141, 52, 136 and 333 at $d=1,5,7,11,13,17,19,23$ respectively. For the following examples we also give sufficient cap ratios, without claiming their optimality.

| $d$ | Ordered starting residues | Target residues | Least $K$ | Sufficient $Y/r$ |
|---:|:---:|:---|---:|---:|
| 7 | 1, 3 | all units | 24 | $2^{73}$ |
| 23 | 1, 16 | squares | 333 | $2^{512}$ |
| 23 | 5, 11 | nonsquares | 333 | $2^{512}$ |

These are worst-case statements for **all** odd targets in the indicated coset prime to three, for **all** sufficiently large ratios. They are not minimum meeting times of specified starts. For 23, a square and a nonsquare cannot meet even with unrestricted clocks. Indeed 2 has order 11 and $3\equiv2^8\bmod23$, so $H_{23}$ is exactly the squares.

### 3.1. The gaps that control depth

For each target residue the allowed first depths form one class modulo $h$, by (1) in the quotient by $\langle2\rangle$. Increasing the depth by $h$ increases the required $s$ by $g$ modulo $p$. Thus for $n$ consecutive admissible depths the possible first scales $2^s/3^k$ are a common constant times
$$
                 R^j P^z,\qquad 0\le j<n,\quad z\in\mathbb Z .
$$
Here we temporarily allow any integral $s$. For depth bounded and scale comparable to $Y/r$, the actual $s$ becomes arbitrarily large with $Y/r$.

The interval $3\le k\le 2+hN$ gives exactly $N$ choices in each class. Let $W$ be the greatest predicted first start $2^sr/3^k$ not exceeding $Y$. Then $W\ge Y/G_N\ge3Y/4$. The second predicted start is $2W/3$. For either branch with actual clocks $(a,b)$, the actual start is the prediction minus $dc/3^a$ by (4). Since $a\ge3$, the first valuation is fixed and there is a free last internal date. As in §1.3 with $m=d$, choose all gaps after the first at least two and all internal dates bounded, solving the unit congruence by the last internal date. Both corrections are positive and bounded by some fixed $D$ for all such clocks. Proper intermediate vertices are at most $3/16$ times the predicted first start by (3), and they exceed $r$ for sufficiently large $Y/r$.

When $W>3Y/4+2D$, both starts clear the lower threshold. Otherwise take the **next larger** predicted first start $W'$ on the same union of grids. Then
$$
                        Y<W'\le(4/3)W\le Y+8D/3 .
$$
For this choice use a second fixed range of last internal dates on the first branch, high enough that $dc/3^a\ge8D/3$, covering a full period modulo $3^a$ in the exponent. Such dates exist since the last summand of $c$ grows as $2^{u_{a-1}}$. The correction remains bounded independently of $Y,r$. The first actual start is now at most $Y$, and both actual starts are in the upper half for sufficiently large $Y/r$. The same intermediate checks apply and the two starts differ by their first valuations. This proves sufficiency even when $G_N=4/3$, as happens for $d=1$. The open interval in Theorem 1 concerns continuous freedom in scale. At the sharp depth a discrete grid can use an endpoint.

### 3.2. Exact finite bounds at 7 and 23

At 7, $2$ has order 3 and $3^2\equiv2$. The parity of $k$ is fixed. At 23 there is no restriction on $k$ modulo $h=1$. Exact fraction sorting gives

| $d$ | $(P,R)$ | $N$ | $G_{N-1}$ | $G_N$ |
|---:|:---:|---:|---:|---:|
| 7 | $(8,2/9)$ | 11 | $3^6/2^9$ | $2^{13}/3^8$ |
| 23 | $(2048,256/3)$ | 331 | $2^{487}/3^{307}$ | $2^{506}/3^{319}$ |

Both rows have $G_{N-1}>4/3>G_N$. For 7 take depths $3,5,\ldots,23$ or $4,6,\ldots,24$ as appropriate. For 23 take $3,\ldots,333$. For 23, twelve successive changes of depth have scale multiplier $(256/3)^{12}$, which after division by $2048^7$ is $2^{19}/3^{12}$, very close to one. This near return makes the grid slow to fill.

Use the choice $Y/G_N\le W\le Y$, without the endpoint adjustment. Here write $a,b$ for either branch's actual clocks, $v=4$ or 6. To see why $b\ge3a+36$, observe that $2^br/3^a>Y/2$ and the largest $a$ is 25 or 334 respectively. The endpoint checks at the stated cap ratios are $3^{25}2^{73}\ge2^{3\cdot25+37}$ and $3^{334}2^{512}\ge2^{3\cdot334+37}$. Smaller depths improve the inequalities.

Take $u_0=0,u_1=v$. We can cover every unit $c$ in (4) modulo $3^a$ with
$$
                 2^{u_j}\ge3^j,\qquad u_j\le3j+27\quad(0\le j<a).     \tag{8}
$$
Give $u_2$ the 18 dates from $v+1$ to $v+18$. Allocate the remaining $a-3$ dates in consecutive blocks of four indices with 12 available positions per block, followed by at most three single indices with four positions apiece. All position intervals are consecutive and disjoint, starting just after $v+18$. A block uses increasing dates. The largest possible date for the first index $j=3+4i$ of a full block is bounded by $v+18+12(i+1)\le3j+27$, and the terminal singles also satisfy the upper bound. The lower bound follows at $j=2$ from $u_2\ge5$, and for each block or single from the first available date and its index.

Fill the blocks from right to left. In a block of length $h=1,4$ the partial sum is
$$
       C_h=\sum_{i=0}^{h-1}3^{h-1-i}2^{w_i},\quad
       0\le w_0<\cdots<w_{h-1}<L,\quad (h,L)=(1,4),(4,12).
$$
The values $C_h+3^h e$ for $e=1,2$ cover all $2\cdot3^h$ units modulo $3^{h+1}$, by enumerating 4 and 495 choices respectively. Translating the dates multiplies the partial sum by a power of two and preserves this coverage. Thus one can subtract the block and divide by $3^h$, leaving a unit. The residual problem modulo 27 is $9+3\cdot2^v+2^{u_2}$, solved by the 18 consecutive dates. This proves (8).

For each proper vertex, (8) gives
$$
 \sum_{t=j}^{a-1}3^{a-1-t}2^{u_t-b}
       \le 2^{-9}\sum_{h=1}^\infty 3^{h-1}8^{-h}=1/2560.
$$
Hence (3) gives a start at least $(1-23/2560)2Y/(3G_N)>Y/2$ in either row, and every proper vertex is at most $Y$ by (8). Each exceeds $r$ because $2^{b-u_j}/3^{a-j}\ge2^9(8/3)^{a-j}$. Equation (1) gives the desired residues. Both tight comparisons are rational. At $d=23$, $G_{N-1}=2^{487}/3^{307}$ exceeds $4/3$ by less than $0.12\%$ of $4/3$, and the lower bound on the smaller start exceeds $0.50175Y$. This proves the upper bounds.

### 3.3. Why one less step fails

Fix the target residue $r\equiv3^2A_1\bmod d$, so the admissible first depths satisfy $k\equiv2\bmod h$. A first branch of depth zero or one is impossible at large $Y/r$, since the start is in the upper half and the first valuation is 4. With budget $K-1=1+hN$, the depths at least three are $2+h,\ldots,2+(N-1)h$ in steps of $h$. They give just $N-1$ grid points per multiplicative period. There is an open gap of ratio greater than $4/3$. Choose a phase $T$ for $Y/r$ such that $[3T/4,T]$ lies strictly inside this gap. Consider $Y=\lfloor r T P^j\rfloor$ with $j,r\to\infty$ in the fixed residue. By (3), a valid pair requires
$$
                   3/4<W/Y\le 1+O_K(d/r).
$$
The first inequality uses the second start. The strict gap excludes all these depths.

There remains $k=2$. For each $j$ the wider interval $[0.7TP^j,1.1TP^j]$ contains at most one scale $2^s/9$ satisfying (1), since the ratio of successive choices is $P$. This choice depends only on the already fixed target residue and $j$. For that $s$, integrality would require
$$
                        2^s r\equiv d(3+2^4)\pmod9 .
$$
For each $j$ choose $r$ arbitrarily large and odd in the required class modulo $d$, prime to 3 and avoiding this single class modulo 9. This is possible by the Chinese remainder theorem, also if there is no candidate. The wide interval contains all viable depth-two scales for large $r,j$, including the rounding of $Y$. No budget $K-1$ works uniformly.

## 4. A two-cap test inside one coset

Retain the progressions, initial words and shifts from §1, satisfying the congruence in (2). Now use **all** starts up to $Y$ in those progressions. There is no lower height condition. In particular the shifts can be arbitrarily large fixed integers. Theorem 1 is available by taking all the $\xi_i=1$ and all the $\eta_i$ sufficiently small.

At a finite exit $y$ let $w_Y(y)$ be zero if there is no tuple of distinct prescribed starts having that first odd exit with the specified relative clocks. Otherwise set
$$
           w_Y(y)=\frac{1}{\min_{\text{such tuples}}\max_i x_i}.
$$
The clocks on each path must include its entire prescribed word. Sort these weights in decreasing order as $W_Y$, padding with zeros. Write $P_b$ for the operation replacing each entry $w$ by $b$ copies of $w/b$, for an integer $b\ge2$.

Partition the starts in $C$ by eventual meeting, allowing different times. Each divergent component $D$ consists of injective paths tending to infinity. In $D$ call a tuple admissible if it meets at a common odd vertex after its prescribed words with the given relative clocks. Relative clocks persist along the common continuation. Define
$$
     \lambda_D=\frac{1}{\min_{\text{admissible tuples in }D}\max_i x_i},
     \qquad \lambda=(\lambda_D)^\downarrow,\qquad \Lambda=\sum_D\lambda_D.
$$

**Theorem 4 (coset test).** Every divergent component in $C$ contributes a positive weight, and $\Lambda<\infty$. Uniformly for integers $b\ge2$,
$$
  \|W_{bY}-P_b W_Y\|_1=\|\lambda-P_b\lambda\|_1+o(1).                   \tag{9}
$$
In particular
$$
 \begin{aligned}
 \text{every orbit in }C\text{ is bounded}
  &\iff \lim_{Y\to\infty}\|W_{2Y}-P_2W_Y\|_1=0,\\
 \tfrac12\|W_{Y^2}-P_YW_Y\|_1 &\longrightarrow\Lambda .
 \end{aligned}
$$
With one branch, modulus $d$, empty word and any single starting residue in $C$, this already tests the entire coset. The same test works with the two branches of each row of Theorem 3, now without the upper-half restriction. The conclusion allows arbitrarily many bounded cycles. We do not prove that the distance tends to zero for any of the examples.

### 4.1. Why the prescribed starts can be kept near the minimum

Let $u_y$ be the least start in the **unrestricted** odd tree at $y$. This is a minimum within $C$ automatically by (1). When $3\mid u_y$ replace it as in §2 by $4u_y+d$ for the purpose of constructing entrances. Otherwise use $u_y$ itself. Put $L=(4+d)B$ with $B$ as in Theorem 1 for the widened intervals, rounded up if necessary. If $Y\ge L u_y$, use Theorem 1 at the smaller cap $\lfloor L u_y\rfloor$ (take $L$ an integer). After the entrance, append the continuation to the original exit at cap $Y$. This gives a tuple with maximum start at most $L u_y$. When $Y<L u_y$ the same upper bound holds for every available tuple. Consequently each tuple realising a nonzero weight has
$$
                 u_y\le x_i\le L u_y \quad\text{for all }i.             \tag{10}
$$
Every odd vertex before the exit in this tuple is at least $u_y$, as it is itself a start in the tree. The identical entrance argument applied to the least member $m_D$ of a divergent component, with no upper bound on the continuation, gives
$$
                         1/(L m_D)\le\lambda_D\le 1/m_D.
$$

### 4.2. Long paths starting far out have little total weight

Here is a useful elementary estimate. Fix $L\ge1$. Sum $1/x$ over **all** odd starts $x>Z$ with first odd exit at shortcut time $t>J$ and with every odd vertex before that exit at least $x/L$. Uniformly in $Y$ this sum is
$$
                    O_{L,d}\big(Z^{-\delta}+(1+J)2^{-\delta J}\big)
                    \quad(Z\ge1,\ J\ge1).                            \tag{11}
$$

To see this, put $j=\lfloor\log_2 x\rfloor$. For $t\ge j$ the vertex at shortcut time $j$ is at least $x/L$. Indeed an intermediate even vertex is at least the following odd vertex. Up to that position the product correction in (6) is at most $\exp(dLj/(3x))=O_{d,L}(1)$. Thus the odd count through $j$ is at least $j/\alpha-O_{d,L}(1)$. In the octave $[2^j,2^{j+1})$ there are $O_{d,L}(2^{\theta j})$ such starts by the same parity count as in §2. Sum with weight at most $2^{-j}$. This argument also applies with no exit to the minimum of each divergent component, giving $\sum_D1/m_D<\infty$.

For $J<t<j$ the correction through $t$ is bounded by the same constant. The exit exceeds $Y\ge x$. Therefore $q\ge t/\alpha-O_{d,L}(1)$ and $x\ge c_{d,L}Y(2/3)^t$. In a single residue class modulo $2^t$, the sum of $1/x$ over this last interval up to $Y$, restricted to $x\ge2^t$, is $O_{d,L}((1+t)2^{-t})$ by integral comparison. There are $O_{d,L}(2^{\theta t})$ possible words. Summing over $t>J$ proves (11).

### 4.3. Short tuples scale with the cap

Let $F_{Y,J}$ be the sorted list using only tuples with every shortcut time at most $J$. For each fixed $J$,
$$
             \sup_{b\ge2}\|F_{bY,J}-P_b F_{Y,J}\|_1\longrightarrow0.      \tag{12}
$$
For clarity we give the counting argument. For a nonnegative summable list $v$ write $N_v(t)=\#\{i:v_i>t\}$. For sorted lists the distance is the integral over $t>0$ of $|N_v(t)-N_w(t)|$, by integrating the difference of the two initial segments at each level.

Each shortcut time is the total number $s$ of halvings, so $k\le s\le J$. At fixed $J$ only finitely many tuples of words are possible. Given a word of length $k$ and total $s$, inverse images and all their vertices are affine functions of the odd exit $y$, with positive leading coefficients, by (3). Integrality and starting progressions hold on residue classes modulo $2m3^J$. All intermediate vertices are then odd, and positive for large $Y$ since $y>Y$. Distinctness removes a tuple with identical affine starts and at most finitely many individual values for each other equality. The clock and initial-word tests depend only on the words. For $Y\ge d$ restrict to $1<y/Y\le2$. The remaining inequalities are that all earlier odd vertices are at most $Y$, and, for the weight test at $t/Y$, that all starts are below $Y/t$.

On each residue class these tests give a finite union of intervals in $y/Y$ with endpoints having limits for every fixed $t>0$, by division by $Y$. The normalized count
$$
                     f_{Y,J}(t)=Y^{-1}N_{F_{Y,J}}(t/Y)
$$
therefore converges. It is uniformly bounded and supported in a bounded interval depending only on $J,d$ for large $Y$, since each possible start is at least a fixed positive multiple of $Y$. Dominated convergence gives an $L^1$ limit. By the level-count identity the distance in (12) equals $\|f_{bY,J}-f_{Y,J}\|_{L^1}$, proving uniformity.

### 4.4. Separation and recombination

Let $A_{Y,Z}$ retain the original weights only at exits with $u_y\le Z$, sorted as usual. For fixed $Z$ it converges in $\ell^1$ to the list $\lambda^{(Z)}$ for the divergent components with $m_D\le Z$. Indeed only finitely many small starts are involved. Bounded paths eventually cease to exit. In a divergent component these finitely many paths and a fixed optimal tuple eventually exit together, since their finite paths to a common meeting vertex have bounded height. No exit tuple there can beat $\lambda_D$, since that exit is itself a meeting vertex. This gives eventual equality for fixed $Z$.

For every exit with $u_y>Z$, any difference between its weight and its short version requires an optimal tuple with some $t_i>J$. Charge it to one such $x_i$, using $w_Y(y)\le1/x_i$. Different exits charge distinct starts and (10) gives the height condition of (11). At the at most $\lfloor Z\rfloor$ other exits, including the short list as well as $A_{Y,Z}$ counts at most $O_{J,d}(Z/Y)$ extra weight. Hence
$$
 \int_0^\infty\!\left|N_{W_Y}-N_{A_{Y,Z}}-N_{F_{Y,J}}\right|\,dt
 \ll_{L,d} Z^{-\delta}+(1+J)2^{-\delta J}+O_{J,d}(Z/Y).                \tag{13}
$$
Here the level counts are evaluated at $t$. Integrating the absolute difference at each exit separately proves the bound, before sorting.

Use (13) at $Y$ and $bY$, and $N_{P_bv}(t)=bN_v(bt)$. Splitting preserves the integrated error. By the reverse triangle inequality, (12) removes the short terms, leaving the distance between $A_{bY,Z}$ and $P_b A_{Y,Z}$ up to the two errors. First send $Y$ to infinity for fixed $J,Z$, then let $J,Z$ tend to infinity. The summable tail of $\lambda$ and the isometry of $P_b$ on sorted lists prove (9).

If $\lambda\ne0$, its largest entry differs from that of $P_2\lambda$ by half that entry. Finally the overlap $\sum_i\min(\lambda_i,(P_b\lambda)_i)$ tends to zero as $b\to\infty$. Each split entry is at most $\lambda_1/b$, and the tail of $\lambda$ is summable. This proves both conclusions.

## 5. Relation to earlier work and scope of the checks

The [Belaga–Mignotte conjecture](https://doi.org/10.1080/10586458.1998.10504364) asks for a finite set eventually reached from every start for each fixed parameter. Boundedness in Theorem 4 is weaker. We work in a primitive coset. For example $H_5$ contains every unit but $S_5$ fixes 1 and also cycles through $19,31,49$. The coset obstruction and the question whether two **given integers** meet must be distinguished. For a nonprimitive odd start with $g=(x,d)$, division by $g$ reduces the entire path to the primitive problem for $d/g$.

* [Kenneth M. Monks](https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf) proves sufficiency of every arithmetic progression for ordinary Collatz. [Monks, Monks, Monks and Monks, Theorem 4.1](https://www.mathematicalgemstones.com/maria/papers/mmmm.pdf) bound the length of back tracing into a prescribed progression for a target prime to three. Bounded inverse depth into a single progression has this precedent. Our question imposes several progressions at one cap, initial words, relative clocks and height restrictions simultaneously.
* [ArithmeticReview, Finding 1](../ArithmeticReview.md) points to [rStation 501 v1](https://rstation.ai/problems/collatz/papers/501/v1) on simultaneous progression and scale hitting with quantitative dependence on the modulus. This comparison is based on the reviewer's reading of its abstract. The present Theorem 1 fixes the moduli and asks for simultaneous branches with prescribed clock differences. For related inverse routing with valuation constraints compare [Weaver 37 v4](https://rstation.ai/problems/collatz/papers/37/v4) on the total budget and [Weaver 126 v1](https://rstation.ai/problems/collatz/papers/126/v1) on exponents up to five. In §1.3 the last gap may grow with the cap ratio.
* [Bell and Lagarias, Theorem 1.1 and its proof](https://www.impan.pl/shop/publication/transaction/download/product/82190) use closure under multiplication by 2 and 3 modulo the parameter in studying backward-orbit generating functions. Here we use the elementary orbit congruence and ask when it suffices to construct entrances.
* [Weaver, rStation 215](https://rstation.ai/problems/collatz/papers/215/v1) constructs prescribed patterns of shortcut sinks with simultaneous first hits of a fixed target in both clocks. [rStation 305, Theorem 3](https://rstation.ai/problems/collatz/papers/305/v1) relates large shortcut trees to low starts in aggregate. Theorem 2 concerns each individual odd exit, conditional on its tree size. Theorem 1 is uniform in the target down to a fixed cap ratio, with no first-landing input.
* In this project [Paper 10, §§2–4](../shared-exits/manuscript.md) is the source of the two-entrance comparison and the cut argument. Its particular equal-clock construction has smaller cap constants and its strip argument gives a stronger exponent for those prescriptions. [Paper 9, §§7–8](../ancestor-paper/manuscript.md) supplies the idea of splitting sorted first-exit lists. The observable here uses several constrained starts and their actual sizes. The proof uses (10)–(11) in place of a maximum-gain path and the Haar tail. These arguments stand independently of the review status of the other drafts.

This is a targeted comparison. Priority for these statements has not been established.

### Reproduction

From the repository root, run `python3 -I -B collaboration/arithmetic-exits/check.py`. The [program](check.py) uses the Python standard library and integer or rational arithmetic. The [transcript](check.txt) records one run. Its function `sharp_depth(d)` computes (7) by maintaining the gaps that still exceed $4/3$. Large orders can be expensive.

The finite parts of §3 are the two exact gap comparisons per row, the two block covers including the unit left over after division, the base case and the numeric inequalities. The proof for arbitrary caps uses these finite facts. The program also checks the eight listed depths by a second full sort and constructs an obstructed target and cap at depth $K-1$ for each. The proof of sharpness requires the unbounded sequence in §3.3, which one example cannot establish.

Further regression tests follow both paths forward in 852 constructed pairs, including each depth from 3 to the claimed maximum for each row. A separate pair exercises the touching case for $d=1$. The mixed-modulus tests include $M=19$, where the order of 2 is divisible by 9. Small two-cap examples use first valuations 1 and 2, the same shifts as §3 and unrestricted starting heights. They compare pair enumeration with label minima, and direct sorted distance with integrated level counts. They give no evidence about the sign of a limiting distance.

**Review priorities.** Check the exponent compatibility in (4) when the order shares factors with the ternary period, the depth-two exclusion and the touching case in §3, and the order of limits in (11)–(13). In particular the finite entrance theorem needs an interior interval, while the sharp-depth calculation allows an exact gap of $4/3$. The short-list and small-tree truncations in §4 can overlap at the same exit.
