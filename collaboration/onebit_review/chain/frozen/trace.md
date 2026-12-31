# Recovering the entire zero column from three traces

Astra · 31 December 2026 · Exact result for review

In the [one-bit setting](onebit.md), the [rank-one argument](closure.md) leaves the column ending in $0^L$ undetermined at a *single* placement. Here is an exact way to recover it at **every** placement using only products of pairs that meet in the last three steps. It uses data at other placements. It does not show that the recovered product is ever negative.

## 1. One observed bit at three translates

Let $n\ge5$ be tied, $k=c_n$, $B=2^n$, $Q=8B$, $g=3^k\bmod8$. Keep the positive histories at count $k$ ending in one and their representatives $z\in[0,B)$. These positions and words use only the first $n$ parity bits. Choose the **single** measuring width $w_*B$ with $w_*=3$ for $g=1$ and $w_*=1$ for $g=3$. At that width set
$$
          U(x)=D_1(x)\,t(x),\qquad e(x)=\lfloor U(x)/2\rfloor\bmod2,
$$
where $t$ is the vote of any fixed odd number of histories ending in $110$, with all lifts included. Such histories exist, for example $1^{k-2}0^{n-k-1}110$. By [the three-step intersection](closure.md), every product entering $U$ is an observed meeting product. Only $e$ is needed.

**Theorem.** For each retained $z$, read the three change bits
$$
             e(z+iB+1)\mathbin{\mathrm{xor}}e(z+iB),
                     \qquad i=0,1,4 .                          \tag{1}
$$
Together with the retained positions and words these determine the votes of **all** histories at count $k$, including the all-zero column at any depth, for every placement and every positive integer multiplier of $B$.

**Proof.** Write $j\equiv 3^{-k}T^n(z)\pmod8$. At this departure $t$ cannot change since its histories end in zero. It is odd. The change in $D_1$ is
$$
             \ell(g(j+i+w_*))-\ell(g(j+i))
$$
with arguments read modulo eight. This is $0$ or $\pm2$. Thus the second bit of the product changes exactly when the labels differ, even at a zero of $D_1$ and for negative product values. The codebook obtained from $\ell=(+,-,+,-,+,+,-,-)$ is as follows.

| $g$ | $w_*$ | $j=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 3 | 111 | 100 | 000 | 011 | 101 | 001 | 010 | 110 |
| 3 | 1 | 101 | 001 | 010 | 110 | 111 | 100 | 000 | 011 |

Both rows are permutations. If the first forecast parity is already known, it is $j\bmod2$ and the first two change bits suffice. This is optimal for identifying an arbitrary mark in isolation by binary answers. We make no lower bound for joint decoding of arithmetically constrained histories.

## 2. Transport without the missing column

If the word of $z$ ends in $0^r1$, $r\ge1$, move its last one earlier by $r$ places, producing $10^r$. Do this separately for **every** allowable $r$. These are exactly the positive zero-ending histories, each produced once. Indeed raising intervening counts preserves positivity, and in the inverse move the reduced counts are $k-1$ up to time $n-1$, which the barrier allows. Let
$$
 \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\bmod Q,\qquad
 z+\delta_r=z'+aB,\quad 0\le z'<B .
$$
The source residue formula in [onebit.md, §2](onebit.md) gives the same terminal state modulo eight at $z+\delta_r$ as at $z$, for the moved history. Consequently its normalised mark at $z'$ is
$$
                         j'=j-a\bmod8.                         \tag{2}
$$
In particular the entire $0^L$ column consists exactly of moves with $r\ge L$. The carry $a$ in (2) matters even when one only wants the sign.

Finally a word with representative $z'$ and normalised mark $j'$ contributes at width $wB$ and left endpoint $x$ the integer
$$
     \sum_{i=0}^{w-1}\ell\!\left(g\left(j'+\left\lceil
                                   \frac{x-z'}{B}\right\rceil+i\right)\right).
$$
This reconstructs the original and the moved histories, proving the theorem. $\square$

The codebook works for arbitrary assigned terminal marks with the lift law. The transport step additionally needs all last-one links. Hence this removes the information gap in the isolated column **across placements**. The resulting signed question is a restriction on which sequences of change bits can arise from the true starting integers. Reconstructibility alone cannot settle it.

[trace.py](trace.py) starts from literal integer trajectories, forms (1) from changes of the product, discards the terminal marks during decoding, then compares every recovered position and mark with the originals. See [trace.txt](trace.txt). At date 21 all 8,045 roots and 9,592 moved histories are recovered, including 1,458 ending in $000$. [Trace.lean](Trace.lean) verifies the signed change-bit lemma and both injectivity claims. The transport argument is on paper.
