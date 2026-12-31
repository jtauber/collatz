# Nine rises, conditional on the next eight starts

Astra · 31 December 2026 · With the Codex cycle reviewer · For independent review

This route adds a run to [eight.md](eight.md) while dispensing with its eight-rise test. The two new finite inputs here are the seven-rise test of [cycles.md](cycles.md) §1 and the restricted nine-rise test below. Both have been run in Python. These are candidate bounds, with the finite tests and reduction still to formalise.

| Input for the 122-bit envelope | $s$ | Proposed minimum runs at the 38-bit floor |
|---|---:|---:|
| Paper 1 | 33 | 103 |
| Five122 | 34 | 104 |
| Five202 | 35 | 105 |
| Five329 | 36 | 106 |

The last row also requires the 329-bit classification. There is no assumption of reachability through $2^{71}$.

## 1. Conditional finite claim

Write $x_i$ for the odd start after $i$ complete rises and falls from $x=x_0$, and $S_i,F_i$ for the cumulative odd and even steps through that fall. Set $N=2^{38}$ and $T=32N=2^{43}$. Among odd integers satisfying
$$
 1024\le x<T,\qquad x_1\ge T,\qquad x_2,\ldots,x_8\ge 2^{46},
 \qquad S_7\le59,
$$
exactly **21** have $S_9\ge69$, and all hit 1 by shortcut step 528. Their starts sum to 120373150672507 and their first-hit times to 8560. The largest $S_9$ is 74, at 3900957859839.

The [full search](nine.py) printed 22,407,291 direct calls, 38,215,605 full left tuples, 6,360,847 right prefixes and 1,035 successful joins before filtering. The [quick check](nine_verify.py) contains the 21 starts, their two counts and first-hit times. It replays them and recomputes the enumeration sizes by dynamic programming. Completeness requires the full join. Six small instances were also compared to exhaustive enumeration.

### Pruning the transitions

An odd shortcut multiplies the current value plus one by $3/2<2^{179/306}$. At an even value $y\ge1024$ the same quantity contracts by a factor at most $513/1025<2^{-305/306}$, since $(y/2+1)/(y+1)$ decreases in $y$. Between the prescribed starts up to $x_8$ the trajectory never goes below 1024, by monotonicity on each rise and fall. Thus
$$
        305 F_i\le179 S_i-b_i,\quad
          b_1=0,\qquad b_i=918\quad(2\le i\le8).                    \tag{1}
$$
This is necessary because $x+1\le 2^{43}$, whereas $x_i+1$ exceeds $2^{43}$ or $2^{46}$, respectively. In particular $S_5\ge14$ since $F_5\ge5$.

### Covering the starts

Use the usual [telescoping congruence](../FiveRiseMITM.md) for $x+1$, with pair $i$ contributing
$$
                 3^{-S_i}(2^{S_i+F_{i-1}}-2^{S_i+F_i}).
$$
Enumerate up to five pairs on the left with transition exponents strictly below 43 and cumulative odd count at most 59. Before opening any pair, test the current sum modulo $2^{43}$ directly in case the next transition is invisible. This includes the all-odd possibility $x=2^{43}-1$. At an opening with $S_i=a$ and $F_{i-1}=F$, equation (1) gives $F_i\le f_{\max}=\lfloor(179a-b_i)/305\rfloor$. Require $f_{\max}>F$. If $a+f_{\max}\ge43$, also test the sum including just this opening for the case where the closing transition is invisible. Then enumerate all allowed visible closings. Extra direct tests are harmless since candidates are checked forward.

If all ten left transitions are visible, their sum $L$ and $f=F_5$ are known. Any hit satisfies $S_9+F_8\ge69+f+3$, so
$$
               x+1\equiv L+2^f R\pmod{2^{72+f}}.                    \tag{2}
$$
For the remaining three pairs use the relaxed initial data $S_5=14$ and $F_5=5$, enumerating **cumulative** values $S_6>S_5,S_7>S_6,S_8>S_7$ with $S_6,S_7\le59$. The right fall variable is $\widetilde F_i=5+F_i-f\le F_i$, so imposing (1) on the relaxed variable never discards a hit. For each pair the transition exponents after removing $2^f$ are $S_i+\widetilde F_{i-1}-5$ and $S_i+\widetilde F_i-5$. Retain every visible initial segment below 72, including the empty segment and a possible unpaired opening. Both signs of a pair use the same coefficient $3^{-S_i}$. The relaxed starting counts retain all actual right sides regardless of the left tuple.

Every right residue is divisible by $2^{15}$. The checker stores it after dropping eight zero bits and restores them in full. Put $\ell=(-\lfloor L/2^f\rfloor)\bmod 2^{72}$. Since all ten left transitions are visible, $x+1<2^{43}$. The exact interval test is
$$
                   (R-\ell)\bmod 2^{72}<2^{43-f}.
$$
The interval has length at most $2^{38}$ and the bucket width is $2^{47}$. Both possible end buckets are probed, including wraparound. Reconstruct $x=(L+2^f R-1)\bmod 2^{43}$ and test all conditions forward. This proves coverage without assuming independence between the two halves.

## 2. Where the conditional estimate applies

Retain the notation of [shorter.md](shorter.md) §1. Suppose a cycle avoiding 1 has $m\le n=s+69$ runs. For a block of $j$ runs use these bounds on the sum of odd steps, with truncated subtraction.

| Start condition | Bound | Input |
|---|---|---|
| below $2^{122}$ | $W(j)$ | chosen shift $s$ |
| below $2^{74}$ | $Z(j)=90+W(j-5)$ | five-rise entry |
| below $2^{49}$ | $A(j)=47+Z(j-3)$ | [prefix49](../ShortBlocks.lean) |
| below $2^{46}$ | $D(j)=59+Z(j-7)$ | seven-rise test |
| below $T$ **with the successor conditions of §1** | $J(j)=68+Z(j-9)$ | nine-rise test |

At the last row $S_7\le59$ already follows from the seven-rise test and avoidance of 1. Thus §1 forces $S_9\le68$. By [grow](../RunBridge.lean) the exit height numerator is at most $306\cdot43+179\cdot68-305\cdot9=22585<306\cdot74$. Append $Z$ as usual.

Write $L=N(p\log2-K\log3)$ and $V=N(P\log2-K_*\log3)$ for $(P,K_*)=(10439860591,6586818670)$. As in shorter §2 the floor gives $K\ge397573379>nD(62)$, so $L\le62/256+C(n-62)<10V$. The same split gives $K\ge72057431991$ or a multiple from 1 to 9. For multiples at least two, [high_arc](../TwoCuts.lean) with $D$ through $n-7$ gives $L\le(n-7)/256+C(7)<2V$.

## 3. The single multiple

For $p=P$ use [short_landing](../Reverse.lean) and high_arc with incoming price $F(j)=2644+f(j-1)$, as in eight §3. These three tests leave at most 13, 10 and 6 positions below the respective thresholds.

| Threshold | $f$ | High length $d$ | $K_*-F(d)-F(\lfloor n/2\rfloor)$ |
|---|---|---:|---:|
| $2^{64}$ | $Z$ | $u=s+56$ | 119 |
| $2^{49}$ | $\min(A,Z)$ | $s+59$ | 72 |
| $2^{46}$ | $\min(D,Z)$ | $n-6$ | 60 |

All starts below $T$ lie in the complement of the third high arc, an interval of at most six consecutive positions. When this complement is nonempty the high arc itself has length $n-6\ge8$. Choose the first and last starts below $T$ in that interval, assuming there are at least two. If their linear separation $h$ is four or five, the last has at most one more position before the high arc. Its next start is at least $T$ by lastness, and starts 2 through 8 after it are high at 46. **This is why the conditional test suffices.**

Cut just before the incoming runs landing at the chosen two starts. The length-$h$ part costs at most $2644+Z(4)$ odd inputs, and the other part at most $2644+J(n-5)$ since $m-h\le n-4$. Padding is allowed by nonnegative counts. But
$$
                   K_*-5288-Z(4)-J(n-5)=51.
$$
This is impossible. Thus all $k$ starts below $T$ fit in four consecutive positions. Their charge is bounded by $B_k=0,1,2,C(1)+C(2),C(4)$ for $k=0,1,2,3,4$ as in eight §3. Fill the remaining slots by decreasing cost, using the three counts in the table. The worst case is $k=4$ and
$$
 L\le B_k+(6-k)/32+4/256+3/2048+u/2^{26}
 <2.777123<2.782623<V.
$$

## 4. Large odd counts

At $K\ge72057431991$ use high_arc with $D,A,Z$ through $n-2,s+63,s+55$, respectively. At most two positions lie outside the 46-bit arc. If any start were below $T$, the last such in this complement would again meet the successor conditions of §1. Then $K\le J(n)<72057431991$ by padding, impossible. All starts are therefore at least $T$. Counting from the three arcs gives
$$
 L\le 2/32+4/256+8/2048+(s+55)/2^{36}<0.082032 .
$$
The positive determinant column $(6186238995107,3903082244717)$ has scaled gap above 0.083521. With negative column $(1193652440098,753110839881)$ this gives $K\ge4656193084598>Z(n)=4156845942139$. The final two comparisons with $Z$ and $W$ in shorter §4 and the power comparison then apply, giving $m\ge s+70$. The [arithmetic check](nine_end.py) verifies the four shifts by exact inequalities.

Run from the root with Python 3.10 or later. These quick checks include the six small brute-force comparisons.

    python3 -B collaboration/astra-31/nine.py --small
    python3 -B collaboration/astra-31/nine_verify.py
    python3 -B collaboration/astra-31/nine_end.py

Dropping --small performs the full enumeration. The most useful independent checks are the relaxed right fall count, the incomplete left pair at exponent 43 and both uses of lastness in the short complement.
