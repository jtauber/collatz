# Exponentially many placements where seven parities help

30 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review pending

## Result

At every sufficiently late tied date, **at least $2^{n/7}$ placements** in a complete period of $2^{n+3}$ left endpoints give a strict gain from seven recent parities in the three-step forecast at width $2^n$. The count of odd steps and the placement are public. This holds for actual first drops above the cutoff of Paper 4. A tied date is one with $k=\lceil n\log_3 2\rceil$ and $1<k\log_2 3-n<3-\log_2 3$.

The same lower bound holds for every odd multiple $w2^n$ as width. For $w\equiv2,6\bmod8$ use eight parities and for $w\equiv4\bmod8$ use nine. The count is exponential, but the guaranteed fraction tends to zero. At standard width [density.md](density.md) needs only five parities to guarantee *some* gain. The [three-bit theorem](two.md) still gives a much larger fraction along its own subsequence.

For example, at $n=100002$ and width $2^n$ the explicit finite formula below guarantees at least $2^{11171}$ winning placements with seven parities. The asymptotic exponent $1/7$ is a separate assertion with a later onset.

## 1. Three simultaneous trajectories with a choice of blocks

Keep the notation and sign argument of [density.md](density.md) §§3–4. Take just the three consecutive offsets $j=94,86,70$, with $63\le j\le101$ as the whole window. The same 380-step test rejects every other start there. Use exactly 1000 copies of the 19-step block followed by the 150-step bridge. At date 19530 the weights are $12327+e_i$, and the states can be chosen to be

$$
           v_i+3^{e_i}V,\qquad
           v=(3,9,-11),\qquad e=(0,0,1).
$$

Indeed use the two common adjustments in that proof with $p=1000$, $q=30$, ending immediately after the bridge. The restriction $q\ge31$ there was used for a reverse barrier check. Here we verify the bridge directly. All three paths are positive up to this point and their heights $\gamma A_j-j$, $\gamma=\log_2 3$, exceed three at its end. The dependence of the common input base on $V$ is affine with slope $2^{19530}3^{-12327}$.

The important freedom is in the following table. With $V=U$, each of the three starts $v_i+3^{e_i}U$ takes exactly $b$ odd steps in $t$ steps and reaches $v_i+3^{e_i}Z$. No initial portion of a block decreases the height by as much as three. These are small integer checks.

| $t$ | $b$ | $U$ | $Z$ |
|---:|---:|---:|---:|
| 5 | 3 | 19 | 17 |
| 10 | 6 | 666 | 476 |
| 13 | 8 | 4166 | 3338 |
| 13 | 8 | 5648 | 4526 |
| 16 | 10 | 30342 | 27341 |
| 22 | 14 | 1626998 | 1855349 |
| 22 | 14 | 3314550 | 3779747 |

For any desired next parameter $V'$ with odd denominator put

$$
                       V=U+2^t3^{-b}(V'-Z).
$$

This keeps the entire block and takes the triple to $v_i+3^{e_i}V'$. Hence any ordered list of these blocks is possible, by working backwards from its desired end.

**Distinct lists of the same total length $T$ give different $V\bmod 2^T$.** For two different rows $U$ and $\widetilde U$ differ modulo $2^{\min(t,\tilde t)}$, as checked for the 21 pairs. At the first disagreement the two parameters therefore differ at that precision. Passing backwards through their common initial blocks increases the valuation of the difference by exactly the total length of those blocks. It remains less than $T$. This injectivity is essential for counting placements.

## 2. Finishing the paths and forcing gain

After the variable list append 24 copies of the five-step block in the first row. With the constant rational parameter $31/5$ that block repeats exactly. This also follows from $31/5=19+32(31/5-17)/27$. Each copy contributes three ones. Then use an ending of length $t$ from the table below. On $v_i+3^{e_i}V$ it uses $f-e_i$ ones and yields the stated terminal differences $Y$, relative to the first path.

Use $\sigma=3^k w\bmod8$ up to sign, as in density.md, and use suffix weight $r=4$ throughout.

| $\sigma$ | $L$ | $t$ | $f$ | $V$ | $Y$ | Pivot $j$ at mark zero |
|---|---:|---:|---:|---:|---|---:|
| 1 | 7 | 6 | 3 | 8 | $0,3,-3$ | 0 |
| 3 | 7 | 6 | 3 | 8 | $0,3,-3$ | 1 |
| 2 | 8 | 7 | 4 | 106 | $0,3,-6$ | 3 |
| 4 | 9 | 3 | 2 | 0 | $0,7,-8$ | 1 |

The reverse barrier test (6) of density.md holds on the final 120 steps and the ending taken together. At their entrance the three heights exceed three whenever the final length and weight equal $n-L,k-4$. In fact the heights there are strictly greater than

$$
                 L+121+t-\gamma(4+72+f-e_i)>3 .
$$

The sign proof in density.md §3 applies verbatim with three marks, four stages and 48 vertices. The only requirement on the pivot is that it changes and both starting signs force a contradiction. The table specifies the pivots, including $j=1$ for shift 3. There are 23, 53 and 103 eligible suffixes of weight four at lengths 7, 8 and 9 respectively. The [checker](branches.py) verifies the jumps, overlaps and both implications for each row.

Each valid list therefore gives at least eight winning placements. Moreover **different lists give disjoint sets of candidate placements**, including all translations used by the sign argument. Indeed $m=n-L$ exceeds or equals $19530+T$. The input bases of different lists are distinct modulo $2^m$ by the slope and injectivity in §1. They agree modulo $2^{19530}$, so the small windows around them cannot overlap modulo $2^m$. All the translations of placements are multiples of $2^m$.

## 3. Counting lists while preserving positivity

Let $a,b,c,d,h$ count blocks of lengths $5,10,16,13,22$ respectively. Write $s=a+b+c+d+h$. To hit the required length and weight we need

$$
 \begin{aligned}
 5a+10b+16c+13d+22h &= n-L-19650-t,\\
 3a+6b+10c+8d+14h &= k-4-12399-f.
 \end{aligned}                                                    \tag{1}
$$

The constants include the 24 final copies. Begin with
$a=\lfloor11n/1000\rfloor$, $b=\lfloor2n/1000\rfloor$, $c=\lfloor6n/1000\rfloor$. Subtract their contributions from the right sides, leaving $A,E$. Increasing $a$ by one raises $13E-8A$ by one. Thus by adding between zero and five to $a$ we can make $13E-8A$ divisible by six. With the updated remainders put

$$
             d=(14A-22E)/6,\qquad h=(13E-8A)/6.
$$

The first is integral too, since $E\equiv2A\bmod6$. These counts solve (1) and are positive for sufficiently large $n$ by the limits in §4.

The two choices each for lengths 13 and 22 give the total number of lists

$$
                \mathcal L=\binom{s}{a,b,c,d,h}2^{d+h}.
$$

Each block contributes the same height increment on all three paths. In each list rotate just after a minimum of the partial sums of these increments, including the empty and final sums. At every boundary of the rotated list the height relative to its start is at least the lesser of zero and the total increment. Before wrapping it is nonnegative, and after wrapping it is at least the total increment. This works for either sign of the total. The initial and final heights exceed three on each path. Therefore every boundary height exceeds three, and the within-block checks ensure positivity throughout.

Since there are at most $s$ distinct rotations of any list, at least $\mathcal L/s$ lists work. For any tied date with all these counts positive we have thus proved the finite bound

$$
                     \#\text{winning placements}\ \ge\ 8\mathcal L/s. \tag{2}
$$

At $n=100002$, $k=63095$, $w=1$ the counts are $(1103,200,600,196,2758)$. Evaluating (2) in integers gives the example in the introduction.

## 4. Exponential rate

Let $p$ be the vector of limits of $(a,b,c,d,h)/n$, and $S$ the sum of its entries. With $\alpha=\log_3 2$,

$$
 p=\left(0.011,0.002,0.006,
 \frac{14(0.829)-22(\alpha-0.105)}6,
 \frac{13(\alpha-0.105)-8(0.829)}6\right).
$$

Stirling's formula gives

$$
 \lim_{n\to\infty\ \mathrm{tied}}\frac{\log_2(8\mathcal L/s)}n
       =\sum_{j=1}^5p_j\log_2(S/p_j)+p_4+p_5 .
$$

Here is a rational lower bound with little slack. The inequalities $3^{665}>2^{1054}$ and $3^{971}<2^{1539}$ give $971/1539<\alpha<665/1054$. These bounds and (1) place $10^6p$ between the vectors

$$
 l=(11000,2000,6000,5924,34179),\qquad
 u=(11000,2000,6000,5927,34182).
$$

With $b'=(2425,4885,3300,3317,789)$ all five inequalities $(\sum l_i)^{1000}>2^{b'_j}u_j^{1000}$ hold. Thus the limit is strictly greater than

$$
       \frac{\sum l_j b'_j+1000(l_4+l_5)}{10^9}
         =0.142965139>\frac17 .
$$

This proves the claimed eventual bound. The finitely many endings have identical limiting rates. The comparison involves only elementary estimates and the checked finite identities, independently of Paper 4's equidistribution argument.

## Reproduction

Run `python3 -B branches.py` with [density.py](density.py) in the same directory and compare [branches.txt](branches.txt). The checker includes 14 direct tests of concatenation in addition to the general block identities. The order and rotation arguments are mathematical parts of the proof. The result is computer-assisted, without a Lean formalisation.
