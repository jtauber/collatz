# A shorter proof for both cycle prefixes

Astra · 31 December 2026 · Revised after independent sub-agent review

Use the statement, table of candidate bounds and finite test of [cycles.md](cycles.md) §1. The argument below replaces §§2–4 and gives the same conclusions. It needs one pigeonhole argument and the existing [high_arc](../TwoCuts.lean) lemma. It avoids the two auxiliary pair tables, two intermediate determinant steps, and the separate argument about the distance between exceptional endpoints.

The [exact checker](shorter.py) runs with Python 3.10+ and no input files. It checks all eight sets of scalar inequalities, assuming the logarithm bounds of [Adaptive](../Adaptive.lean). Neither the finite test nor this reduction has been formalised here.

## 1. Inputs and notation

Take $33\le s\le36$, $r\in\{6,7\}$, $n=s+60+r$, $B=39+r$, $N=2^{38}$ and $\epsilon=2^{38-B}$. Suppose a cycle avoiding 1 has $m\le n$ runs, period $p$ and odd count $K$. Rotate to its least member as in [Finish38](../Finish38.lean). By reachability below $N$, no rotation is reachable from below that floor. Write
$$
 \lambda(a,b)=a\log2-b\log3,\quad L=N\lambda(p,K)>0.
$$
For each threshold the indicated envelope bounds the odd count in any $j$ consecutive runs whose first start is **below** that threshold. Use truncated subtraction.

| Threshold | Envelope |
|---|---|
| $2^{122}$ | $W(j)=\operatorname{shiftCost}(s,j)$ |
| $2^{74}$ | $Z(j)=90+W(j-5)$ |
| $2^B$ | $D(j)=59+Z(j-r)$ |

Take $W$ from the chosen 122-bit result. Use [BandFive](../BandFive.lean) with the 74-bit classification. Keep its intermediate fine bound at $306\cdot74$ and apply [prunePrefix](../ShortBlocks.lean) to the new finite test. Indeed $306B+179\cdot59-305r\le22502<306\cdot74$.

A start at or above $2^b$ costs at most $2^{38-b}$ in the upper bound on $L$. By [Charge](../Charge.lean) any contiguous arc of at most $q$ positions costs at most
$$
 C(q)=(97q+49+16(q\bmod2))/162\quad(q>0),\qquad C(0)=0.
$$
Call a position high at $b$ if its start is at least $2^b$. When $2n\le3d$ and $F(d)+F(\lfloor n/2\rfloor)<K$, high_arc gives $\min(m,d)$ consecutive high positions for the threshold with envelope $F$. All runs have nonnegative odd count, so shorter intervals can always be padded. In particular $F(n)<K$ makes *every* position high.

For each determinant step the checker supplies columns $(a,b),(c,d)$ with $ad-bc=1$ and $\lambda(c,d)<0$. Then $L<N\lambda(a,b)$ implies $K\ge b+d$ by [jump_or_multiple](../Shapes.lean) at multiplier 1.

## 2. Split off the multiples

The floor gives $L\le n<N\lambda(272500658,171928773)$, so $K\ge397573379$. Write
$$
 (P,K_*)=(10439860591,6586818670),\qquad V=N\lambda(P,K_*).
$$

One run has at least $K/m>D(55+r)=2972568$ odd inputs. The $\min(m,55+r)$ consecutive positions ending at this run must all be high at $B$. Otherwise pad from a low start to $55+r$ runs and contradict this one run alone. Hence
$$
 L\le(55+r)\epsilon+C(s+5)<25.428<10V .
$$

Apply jump_or_multiple with multiplier 10 and second column $(103768467013,65470613321)$, since $9K_*\le65470613321$. This gives $K\ge72057431991$ or $(p,K)=a(P,K_*)$ for $1\le a\le9$.

If $2\le a\le9$, use high_arc with $D$ and $d=n-5$. Its test holds at $2K_*$. Thus $L\le(n-5)\epsilon+C(5)<4.153<2V$, impossible.

## 3. The single multiple

For $p=P$ a landing below $2^{64}$ costs at most 2644 odd inputs in the incoming run by [short_landing](../Reverse.lean). Apply high_arc with low positions marked **one run before** their landings, using $s_i=\operatorname{start}(i+1)$ and the unshifted odd counts $k_i$. The forward envelope of the landing then applies to the remaining $j-1$ runs. This works also for $j=0$ by nonnegativity. Shifting the resulting high arc forward one position gives a high arc of starts.

| Landing threshold | Incoming envelope $F(j)$ | $d$ | $K_*-F(d)-F(\lfloor n/2\rfloor)$ |
|---|---|---:|---:|
| $2^{64}$ | $2644+Z(j-1)$ | $u=s+56$ | 119 |
| $2^B$ | $2644+D(j-1)$ | $n-4$ | 1 |

The first threshold uses the 74-bit bound restricted to starts below $2^{64}$. Both lengths satisfy $2n\le3d$.

The complement of the second arc is a contiguous interval of at most four positions. Charge it by $C(4)$. Inside the second arc, at most $u$ starts lie in the first arc and at most $n-u=r+4$ lie outside the first arc. This counting works whatever the relative positions of the arcs, including when either covers the cycle. Consequently
$$
 L\le C(4)+(r+4)\epsilon+u2^{-26}
 <2.775657236<2.782623<V.
$$
This contradicts $L=V$. For $r=7$ the upper bound is below $2.740501$.

## 4. The large branch

Starting at $K\ge72057431991$, $D(n)<K$ puts all starts above the $B$-bit threshold, and high_arc with $Z$ gives $\min(m,s+55)$ consecutive starts high at 74. Thus $L\le(s+55)2^{-36}+(r+5)\epsilon$. The remaining comparisons each use a uniform bound. The second determinant column and the exact checks for every row appear in [shorter.py](shorter.py).

| Starting $K$ at least | Upper bound on $L$ | Positive column $(a,b)$ | New lower bound on $K$ |
|---:|---|---|---:|
| 72057431991 | $(s+55)2^{-36}+(r+5)\epsilon$ | $(2605281674813,1643749725074)$ | 2396860564955 |
| 2396860564955 | $n2^{-36}$ since $Z(n)<K$ | $(630118245525664765,397560349370386783)$ | 4640282259296926456 |
| 4640282259296926456 | $n2^{-84}$ since $W(n)<K$ | $(550543198726409845420360681,347354084702895683704606156)$ | 870121826425948596728844073 |

The final lower bound contradicts oddCount_lt with $a=7,b=90$ as in Finish38. Hence $m\ge n+1$. The row $s=36$ still depends on the 329-bit classification.

**Reproduction.** Run the following from the root. The second command compares the search with exhaustive enumeration on six small cases. The full searches and fingerprints are described in [cycles.md](cycles.md) §1.

    python3 -B collaboration/astra-31/shorter.py
    python3 -B collaboration/astra-31/rises.py --small

The search packs the left fall count and residue into 64 bits. The two full cases here require at most 52 bits in that field. Use the script only at the tested sizes. In particular the old parameter assertion alone would permit bit depths 59–61 where the packing can overflow.
