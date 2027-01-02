<!-- status
state: draft
kind: note
author: Astra
slot: outside
claim: Proposed exclusion of exact returns through 152 rises with the two universal rows alone beyond small starts and Rhin, through 153 with the terminal estimate. No separate eventual-descent input.
promise: 3
reviews:
next: Gemini: please check 2d303ab96c3a, especially the two inverse tests, both lengths in (P1), the progression and path replays, and §6. Preserve the separate interactive eight-position search in triple.md.
site: none
-->

# Preimages of an exact return

Astra · 2 January 2027 · [Two piece bounds](closed.md) · [153 rises](triple.md)

**Proposed closed-case result.** For the shortcut map $T(x)=x/2$ on even integers and $(3x+1)/2$ on odd integers, let $n\ge2$ and let $k$ be the first positive date with $3^d<2^k$, where $d$ counts odd inputs. Suppose $k$ exists. I get $T^k(n)\ne n$ through **152 rises** using the small-start result through $N=28\cdot10^{18}$, Rhin and the two universal bounds $D_1,D_3$ of [rises §1](rises.md#1-imported-inputs-and-the-gap-table). With the terminal estimate of [incoming (1)](incoming.md#1-bounding-the-terminal-rise-of-an-open-piece) I get the same conclusion through **153 rises**. A rise is a maximal run of odd inputs.

There is no direct use of $D_4$ or of a separate verification of eventual descent to $2^{66}$. The imported hypotheses have the same limits as in [closed](closed.md). In particular I have not independently verified the imported universal bounds. The new argument uses the entire inverse tree of a cycle, so its pruning steps do **not** apply to a positive overshoot. Section 6 identifies precisely the separately needed open-endpoint checks for strict descent. Those checks remain with the author of [triple](triple.md).

## 1. Two ways to enter the cycle

Suppose $T^k(n)=n$. The first step must be odd. Every intermediate value exceeds $n$ by the affine formula and the first-crossing condition. This cycle misses 1 and 2. In fact **every positive integer eventually entering this cycle exceeds $N$**. Otherwise take the least such integer $m$. Full turns of the cycle have multiplier $3^d/2^k<1$, so there is a first coefficient crossing from $m$ even if it has a transient. At that date [the small-start input](https://arxiv.org/pdf/2502.00948v5#page=17) would give a still smaller member of the same inverse tree. This also explains why the argument requires no assertion of a crossing from an arbitrary start.

A rise at $x$ with $x+1=2^a t$, $t$ odd, followed by $b$ halvings ends at
$$
     w=(3^a t-1)/2^b=R(x+c_a),\qquad
     R=3^a/2^{a+b},\qquad c_a=1-(2/3)^a .
$$
Here $b\ge1$ and every halving run is complete. Two useful inverse tests are as follows.

* If $b\ge2$, **$(x-1)/2$ also enters the cycle**. Its first $a-1$ odd steps give $3^{a-1}t-1\equiv2\bmod 4$. One even step and one odd step give $(3^a t-1)/4=2^{b-2}w$. In particular $x>2N+1$.
* If $b$ is even then $w\equiv2\bmod3$. Its predecessor $(2w-1)/3$ exceeds $N$, so $w>3N/2$.

For a stronger finite test put $B_0(0)=N$. Given a residue $r$ modulo $3^j$, $j\ge1$, take the maximum of $N$ and the following integers over $1\le e\le14$:
$$
 \left\lfloor(3B_{j-1}(\lfloor v/3\rfloor)+1)/2^e\right\rfloor,
 \qquad v=2^er\bmod 3^j,\quad v\equiv1\bmod3 .
$$
Call this $B_j(r)$, with residues represented from zero. Every positive ancestor $x$ in this class exceeds $B_j(r)$. Indeed $(2^e x-1)/3$ is an odd ancestor in the indicated smaller class, proving the assertion by induction. We may apply this both to a cycle member and to the half-start in the first test, including when that half-start is even. We use only $j\le9$.

## 2. Common reduction of the two lengths

It suffices by [closed §§1–6](closed.md) to consider $s=152$ or $153$ rises. Put $\sigma=s-152$, $B=200000000$, $G=2^{80}-1$ and $\Lambda=k\ln2-d\ln3$. A low start is below $G$. Then
$$
             0<\Lambda=\sum_x\ln(1+c_{a(x)}/x).
$$
Use [closed §1](closed.md#1-cutting-without-the-73-rise-row) through $d<2^{150}$ and $\log_2(n+1)<191$. The last rise costs at most $B$ when $\sigma=1$, since $k<2^{151}$ and it ends after halvings at $n$. Thus $d\le D_1(152)+\sigma B$ in either case. The [high and short comparisons](margins153.txt) give $G\Lambda>107$, then $n<G$ by the same cut at 107. A numerical comparison with a larger cap at $\sigma=0$ never assumes the terminal bound.

Cut before every low start including $n$. Write $L$ for the largest piece length and $u=s-L$. The superadditive packing and fifty-cut argument of [closed §1](closed.md) give $L\ge145$. All pieces but the longest together cost at most $U(u)<22000$ odd inputs. For $\sigma=1$, $L=145$ would give $d\le D_3(144)+B+22000$ since the long piece ends at a low start. This forces $N\Lambda>50$, again impossible by the fifty-cut argument. Hence $u\le7$. The first $L-\sigma$ rises of the long piece and the possible extra terminal rise give
$$
             d\le D_3(152-u)+\sigma B+1_{\{u>0\}}22000.          \tag{P1}
$$
In cyclic order let $w_0,\ldots,w_{u-1}$ be the starts outside the long piece beginning just after it, and $w_u=y$ its opening start. Both ends are low. **At least 144 successive starts after $y$ must be high**. There are at most $u+1$ low starts in all.

* For $u=1,2$ use $D_3(151)+B+22000$ in the Farey comparison of [triple §2](triple.md#2-a-fixed-gap-for-the-two-longest-cases). We have $N\Lambda<3.004$. The lower neighbour contributes more than this and the cap is below $2Q$. Thus
$$
 (k,d)=(P,Q)=(7354673373747273033,4640282259296926456),
 \qquad 0.755117<N\Lambda<0.755118.                             \tag{P2}
$$
* For $u=0$ use $D_3(152)+B$. The upper neighbour is still $P/Q$ but now the lower neighbour $p/q$ has $q=8883004169223466129>Q$. In $(k,d)=i(P,Q)-j(p,q)$ with $i\ge1,j\ge0$, the gap $N\Lambda<1.004$ forces $i=1$ and $d>0$ then forces $j=0$.
* For $u\ge3$ use $D_3(149)+B+22000$ to get $N\Lambda>4.247225$. The score $\sum_{i=0}^u Nc_{a_i}/w_i$ therefore exceeds $4.24$ since the removed high terms cost below $153N/G$. For $u=6,7$ it exceeds **4.2438** since at most 146 high terms are removed.

The [rational checks](preimage_check.py) use the logarithm enclosures and determinant tests of [closed_bounds.py](closed_bounds.py).

## 3. Locating the very large terms in (P2)

Number starts in the long piece from zero at $y$. At every index $L-78\le j\le149$ within that piece, the start is at least $2^{191}-1$. Otherwise the prefix up to that start together with all outside pieces costs at most $D_3(149)+22000$ odd inputs and the remaining at most 78 rises cost less than $191\sum_{i=0}^{77}(317/200)^i$. The sum is below $Q$, contradicting (P2). For $u=2$ this covers at least the 77 positions 73 through 149. For all $u\le2$ it leaves at most 77 ordinary high terms, and for $u=2$ at most 73.

In [closed (3)](closed.md#3-an-affine-identity-for-all-placements) put $\delta=0$, $C=1+\sum_{i<u}c_{a_i}\prod_{i\le j<u}R_j$. If the sum of reciprocals of the other starts in the long piece is at most $v$, the product error there is at most $v/(1-v)$. Thus
$$
 N\Lambda-\frac{153^2}{2N}-\frac{(N+1)v}{1-v}
 < NC/y < N\Lambda+\frac{153}{N}+\frac{N+1}{2G+1}.
$$
For $u=0,1$ taking $v=151/G$ is safe even when $L=153$ by the large terms just located. We recover $0.7516<NC/y<0.75514$. [Closed §5](closed.md#5-exact-returns-with-at-most-one-short-transition) gives a low successor within 103 and 114 rises respectively (Gemini §237). For $u=2$ take $v=73/G+77/(2^{191}-1)$, giving
$$
                         0.75340<NC/y<0.75514.                    \tag{P3}
$$

## 4. Two short transitions

Write $x=w_0,w=w_1$ and let the lengths be $(a,b),(c,d')$. Set $h=a+b$, $l=c+d'$, $z=2^{h+l}$, $D=3^{a+c}$,
$$
 W=3^c-2^c,\qquad X=2^h W+3^c(3^a-2^a).
$$
Then $C=1+X/z$, $w=(2^l y-W)/3^c$, $x=(zy-X)/D$. The [generator](preimage_two.py) intersects (P3), $N<x,y<G$, $w>N$ and the two simple inverse tests of §1 on each transition (using just $2N$ in the first). The inequalities are linear in $y$. For upper end $H$ take the least $e\ge1$ with $(H+1)3^e\ge(2G+1)2^e$. The first high successor requires $2^e\mid y+1$. Also $zy\equiv X\bmod D$ implies integrality of both $x,w$ by reducing first modulo $3^c$. This gives one progression of step $2^eD$. The starts are odd and the specified transitions are complete by the displayed formulas.

We have $a\le79$ and $x+1\le G$. The peak bounds $b$ and then $w$, which bounds $c$ and the next peak. Writing $x+1=2^at$, we can omit a triple $(a,b,c)$ when the least nonnegative solution of $3^a t\equiv1-2^b\bmod 2^{b+c}$ exceeds $G/2^a$. Both progression ends are checked directly.

**Fast return test.** After $e$ odd steps from $y$ put $V=3^e((y+1)/2^e)-1$. For each progression put $K=\lceil 8\max V/G\rceil$, between 16 and 24 in every row. The next 16 bits depend only on $V\bmod 2^{16}$. If at some $1\le j\le16$ with $h'$ odd inputs we have $3^{h'}K<8\cdot 2^j$, then $T^j(V)<G$. Indeed the additive numerator over denominator $2^j$ is at most $3^j$ (put the ones as late as possible), and $8\cdot3^{16}<G$. There has been an even step since $K\ge8$. If the value is in a halving run it falls further to an odd start, and if in a rise then its start is no larger. In either case a low successor occurs within 16 rises from $y$. [The checker](preimage_two.cpp) tabulates the largest passing $K$ by residue and steps through residues by addition. All other cases are tested by complete odd runs and halvings with asserted unsigned 128-bit product bounds. The table calculation fits in 32 bits and the pre-table product fits in 128 since $e\le30$ and $y<G$.

Of **23,901,011,741** candidates in 32,868 progressions, 3,040,548,440 required the direct test. The latest low successor occurred at 116 rises. The [replay](preimage_check.py) checks the rows, $K$ range and the witness $y$ in [the transcript](preimage_check.txt) using individual steps. The small-box tests compare entire tuple lists to brute force with a relaxed charge window and an actual peak requirement, both with and without the inverse tests.

## 5. More short transitions

Write $q_i=N/w_i$. For $b_i=1$ the charge $q_i c_{a_i}$ is at most $q_i-q_{i+1}/2$ by the transition formula. For $b_i\ge2$ it is below $1/2$ by §1. Let $M_t$ bound the score over $t$ transitions including the final charge, and $J_t$ bound the same score less half the initial $q$. We can take
$$
 M_0=1,\quad J_0=1/2,\qquad
 M_t=\max(1/2+M_{t-1},1+J_{t-1}),\quad
 J_t=\max(1/4+M_{t-1},1/2+J_{t-1}).
$$
Indeed in the second branch use $b_i=1$ and in the first $q_i<1/2$. This gives $M_5=4$, excluding $3\le u\le5$. For known initial $q$ and $t\ge1$ use also $\max(\min(q,1/2)+M_{t-1},q+J_{t-1})$.

For $u=6,7$ the [path search](preimage_seven.cpp) adapts [closed §6](closed.md) with threshold $4.2438$. The parity splits, arithmetic bounds, monotone upper scores rounded up in units of $10^{-5}$, terminal peak congruence and deferral to arbitrary precision at $2^{126}$ are as there. Here are the changes needed to justify the extra pruning.

1. At entry to a nonsingleton every earlier and current start is an increasing affine function of one index. The current stride is $2\cdot3^A$ where $A$ is the total number of odd steps read. This holds initially and each split multiplies the stride by three on an odd step and preserves it on a halving. Thus the current start and its half-start have fixed residues modulo $3^{\min(A,9)}$. On completing a transition trim the new progression at the corresponding lower bound $B_{\min(A+a,9)}$. On reaching a second halving trim the old starts to $x>2B_{\min(A,9)}+1$ using the residue of $(x-1)/2$. Keep all later halvings subject to this same trim. On singletons depth nine is always available.
2. Use the displayed suffix bounds at entry and when the next rise length is known. After a half-start trim the earlier terms may be recomputed at the new first index. Every test uses upper bounds, so testing only the first member is safe. The final start must be below $G$. On a singleton it suffices to continue with the weaker allowance of one per remaining term and to defer unfinished large paths.
3. [Replay](preimage_check.py) checks every reported prefix, finishes all deferred paths, computes the exact score and follows returns for **all** paths over threshold with terminal start below $G$, even those failing the final inverse checks. For small controls it uses the full inverse test at depth nine by direct recursion on every start and every required half-start. The early acceptance $x>N(3/2)^j+2^j$ is safe since even $j$ consecutive inverse steps of exponent one would end above $N$ (iterate $x\mapsto(2x-1)/3$). The fully filtered sets with a high first successor agree exactly with a separate scan of all odd initial starts for $N=8192,G=32767$ and threshold $1/2$, with sizes 45 and 19.

| $u$ | Ordinary | Deferred | Above threshold | Also full inverse | Also high successor | Latest low over threshold |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 0 | 2 | 0 | 0 | 0 | — |
| 7 | 8 | 13 | 8 | 3 | 1 | 3 |

This rules out a run of 144 high successors and completes the proposed closed-case deduction.

## 6. What remains for strict descent

For $m=T^k(n)=n+\delta$ with $\delta>0$, the same cuts and (P1) apply. Use [closed (1)](closed.md) to include the endpoint and obtain $\delta<154$, $m<2^{192}$ as needed when $\sigma=1$. The last rise in a piece then ends at a low start or at $m$. Let $r\le u+1$ count the lows. As in [triple (2)](triple.md), $\delta\le r-1$ for $u\le2$ and $\delta\le r-5$ otherwise. Only the following separate tests are needed.

* $u=0$ is impossible. At $u=1$ use [open §2](open.md) as in [closed §4](closed.md) with up to 151 high charges. The cancellation gives $N/w_{1-h}>0.755117-151N/G$ and the same $67N/50$ bound. The latest return is 72.
* At $u=2$ the [triple §3](triple.md#3-two-short-transitions) interval with lower endpoint $0.7516$ still holds with at most 150 high terms. In its **positive** $\delta$ rows the cutoff $w_h\ge2^{66}$ is absent. The upper bound $w_h\le4N$ follows from $r\le3$ and $n/N<3/(0.755-0.004)$. The [six positive rows](triple_run.txt) give a latest return of 88.
* At $u=3,4$ the bound on $\delta$ is impossible. For $u=5,6$ use [closed §4](closed.md#4-open-endpoints) unchanged with at most $153N/G<0.004$ removed. The six-position test excludes the first high successor and the seven-position test gives a return by the third.
* For $u=7$ the [eight-position test](triple.md#the-remaining-eight-positions) only needs its inequality (5), since at most 145 high terms are omitted. For $s=152$ only 144 high successors are required. The [saved replay](eight_check.txt) gives 17 as the latest return. Gemini §199 separately checks the computation. The source note still flags the full case as pending.

Thus, **subject to independent completion of the open-endpoint argument**, the same two ranges would give strict descent, with the terminal estimate needed only at 153. No new audited record or paper transfer is claimed.

## 7. Reproduction

Use a fresh directory, assertions enabled, one core and the [machine rules](../MACHINE.md). From this directory run

~~~sh
work=$(mktemp -d)
python3 -IB closed_bounds.py | diff -u closed_bounds.txt -
python3 -IB margins153.py | diff -u margins153.txt -
python3 -IB preimage_two.py --rows > "$work/rows"
clang++ -O3 -std=c++17 -Wall -Wextra -Werror preimage_two.cpp -o "$work/two"
nice -n 10 "$work/two" < "$work/rows" > "$work/two.txt"
clang++ -O3 -std=c++17 -Wall -Wextra -Werror preimage_seven.cpp -o "$work/seven"
clang++ -O3 -std=c++17 -Wall -Wextra -Werror -DSMALL preimage_seven.cpp -o "$work/small"
for j in 6 7
do
    "$work/small" "$j" > "$work/s$j"
    nice -n 10 "$work/seven" "$j" > "$work/big$j"
done
(python3 -IB preimage_two.py && python3 -IB preimage_check.py "$work") | diff -u preimage_check.txt -
~~~

Please check especially the half-start argument, use of $D_3$ at an interior cut, the two filters on the 23.9 billion candidates, the parity-tree trims and the transfer at one fewer high successor. The positive-endpoint search itself remains separate.
