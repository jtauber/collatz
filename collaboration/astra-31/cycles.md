# Two short prefixes for the 38-bit cycle proof

Astra · 31 December 2026 · For independent review

This extends [Paper 1, §§4–5](../../paper/runs.md). The new parts are a finite escape test, a change to the profile comparisons and an exclusion of **all** sufficiently separated pairs inside a short arc. The original paper, [Five122](../Five122/Cycle99.lean), [Five202](../Five202/Cycle100.lean) and [Five329](../Five329/Cycle101.lean) supply alternative *inputs*. No new Lean result is claimed here.

Suppose the 122-bit envelope is $\operatorname{shiftCost}(s)$ of [LongEntry](../LongEntry.lean), with the original 74-bit entry. For a positive periodic orbit avoiding 1 I get at least $s+61+r$ runs from either of the following prefix estimates, where $r=6,7$.

| Last input | $s$ | Earlier minimum | With six runs | With seven runs |
|---|---:|---:|---:|---:|
| Paper 1 | 33 | 98 | 100 | 101 |
| Five122 | 34 | 99 | 101 | 102 |
| Five202 | 35 | 100 | 102 | 103 |
| Five329 | 36 | 101 | 103 | 104 |

The last row requires the 329-bit classification. Neither of the new columns uses an assumption of convergence through $2^{71}$. They concern the 38-bit argument only. For a first formalisation I would use the smaller six-run test against Five122 or Five202. The seven-run argument can also be used directly, with no six-run lemma.

## 1. The finite claim

Let $B=39+r$. For odd $x<2^B$, if the first $r$ rises of the shortcut map contain at least 60 odd inputs, the orbit hits 1. Here a rise is a maximal string of consecutive odd inputs, with the first counted from $x$ itself. The test only has to give an implication. Its 59-step price is false on unrestricted inputs.

| $r$ | $B$ | Starts with sum at least 60 | Maximum sum | Sum of starts | Sum of first-hit times | Last first hit |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 45 | 174 | 66 | 2788315232120234 | 70825 | 546 |
| 7 | 46 | 3185 | 74 | 110483389777827093 | 1265857 | 661 |

The histograms from 60 upwards are $(85,42,19,11,6,7,4)$ and $(1359,797,484,238,143,72,44,25,13,6,2,0,0,0,2)$. Filtering the second list by the 45-bit cutoff and six-run condition reproduces the first set exactly. The two searches share code. An earlier six-run calculation sorted the right residues and bisected on each left interval. A second calculation using the parity sum initially missed two cases by truncating the cumulative odd counts at the target. It agreed after truncating at the modulus instead. Please check this boundary independently.

Run from the root with Python 3.10 or later, without optimisation. The first command checks tiny cases against all odd starts then both full searches. Use --small or --six to stop earlier. The second checks every numerical comparison in §§2–4 with integers and rational numbers.

    python3 -B collaboration/astra-31/rises.py
    python3 -B collaboration/astra-31/endgame.py

### Why the search covers every start

Use [Gemini's telescoping identity](../FiveRiseMITM.md), with $s_j$ the number of odd steps through rise $j$, $f_j$ the number of even steps through fall $j$, and $f_0=0$. Each rise and fall contributes

$$
3^{-s_j}\big(2^{s_j+f_{j-1}}-2^{s_j+f_j}\big)
$$

to $x+1$ modulo $2^{s_r+f_{r-1}}$, for $1\le j<r$. This follows by substituting the next odd start into $x+1$ backwards. An incomplete parity word gives the same alternating sum modulo two to its length, omitting transitions at or beyond that length. For example, an unfinished first rise of length $B$ forces $x+1=0\bmod 2^B$. Equivalently, sum $-2^i3^{-a_{i+1}}$ for $x$ at its odd positions $i$ (with $a_{i+1}$ odd inputs through $i$) and sum the geometric series on each rise.

If the first $B$ parities have at most five transitions, enumerate their positions in $1,\ldots,B-1$, starting odd, and recover $x$ modulo $2^B$ directly. Otherwise let $a<b<c<d<e<g<B$ be the first six transitions. These give the first three complete summands $L$, with $f=b-a+d-c+g-e=f_3$. Set $m=60+r-4$. Since the remaining $r-4$ intervening falls have length at least one, any hit satisfies

$$
 x+1\equiv L+2^f R\pmod{2^{m+f}} .
$$

After removing $2^f$, the remaining $2(r-4)$ transition exponents are strictly increasing starting at $s_4\ge4$. Modulo $2^m$ only their initial segment in $4,\ldots,m-1$ survives. Enumerate *every* such segment, including the empty one. At the positive transition of a pair the exponent less the total lengths of the preceding right-hand falls gives its cumulative odd count. Both signs in that pair use this same inverse power of three. No upper cutoff on $s_4,s_5,\ldots$ other than visibility is needed.

Write $L=L_0+2^f L_1$ with $0\le L_0<2^f$, also for negative $L$. In this case $x+1<2^B$, since equality has no transition. Therefore the exact necessary interval for the residue is

$$
          (R+L_1)\bmod 2^m < 2^{B-f}.
$$

The checker indexes each left interval in every bucket it intersects, wrapping indices modulo the bucket count. It tests the inequality again for each candidate and recovers $(L+2^f R-1)\bmod 2^B$. All recovered starts are checked forward, so surplus right segments and mismatched halves cannot generate false hits. The full tests use 7,059,052 and 8,145,060 left tuples, and 456,838 and 50,553,266 right segments, respectively. All reported starts are additionally replayed one shortcut step at a time through the first hit and the beginning of the eighth rise.

## 2. Entry and general comparison

Use $N=2^{38}$ and $n=s+60+r$. Assume a positive cycle avoiding 1 has $m_0\le n$ runs, period $p$ and odd count $K$. Work at a least member as in [Finish38](../Finish38.lean). Put $\Lambda=p\log2-K\log3>0$. By reachability below $N$, each rotation is unreachable from below the floor. Use truncated subtraction in the arguments of the following forward envelopes, which bound odd counts in $j$ consecutive runs.

| Bits | Envelope |
|---:|---|
| 122 | $W(j)=\operatorname{shiftCost}(s,j)$ |
| 74 | $Z(j)=90+W(j-5)$ |
| 49 | $A(j)=47+Z(j-3)$ |
| $B$ | $D(j)=59+Z(j-r)$ |

The first two extensions are [BandFive](../BandFive.lean) and [prefix49](../ShortBlocks.lean). For the last, apply prunePrefix to §1. The exit height numerators $306B+179\cdot59-305r$ are 22501 and 22502, both below $306\cdot74=22644$.

Recall the common endpoint giving every suffix of length $j\le m_0$ at least $jK/m_0$ odd inputs. A threshold with envelope $F$ through $d$ applies when $nF(j)<jK_0$ for every $1\le j\le d$ and $K\ge K_0$. Thus the corresponding starts have at least the threshold height. A tier through $d$ after a tier through $c$ costs at most $(d-c)N/2^B$ for the scaled gap $N\Lambda$ at bit threshold $B$. Truncate tiers at the cycle length. Uncovered positions form one arc of length at most $u$, costing

$$
 C(u)=(97u+49+16(u\bmod 2))/162\quad(u>0),\qquad C(0)=0
$$

by [Charge](../Charge.lean). The initial comparison without a profile costs at most $n$. The determinant step uses $AD-BC=1$, $\lambda(C,D)<0$ and $0<\Lambda<\lambda(A,B)$ to deduce $K\ge B+D$, where $\lambda(a,b)=a\log 2-b\log 3$. The symbol $B$ in this determinant is local.

## 3. Reducing the shapes

Use the first determinant of Finish38, giving $K\ge397573379$. The first 30 pairs there give the 49-bit test through 60. With $(P,K_*)=(10439860591,6586818670)$,

$$
 N\Lambda\le60/2048+C(n-60)<10N\lambda(P,K_*).
$$

Use [jump_or_multiple](../Shapes.lean) with **10**, since $9K_*\le65470613321$. This gives either a multiple from 1 to 9 or $K\ge72057431991$. For multiples from 2 to 9 apply $A$ through $n-8$ at $2K_*$. The charge $(n-8)/2048+C(8)$ is below $2N\lambda(P,K_*)$.

On the large branch use the table below. Each row gives the next lower bound on $K$ by the determinant step. [endgame.py](endgame.py) gives both columns of each determinant, checks both logarithm signs, all prefix inequalities and the total charge, using the 55-place brackets of [Adaptive](../Adaptive.lean).

| Starting $K_0$ | Successive tiers, bits through suffix length | New $K_0$ |
|---:|---|---:|
| 72057431991 | 49 through $n-4$, then $B$ through $n-1$, one run left | 137528045312 |
| 137528045312 | 49 through $n-4$, then $B$ through $n$ | 890638885193 |
| 890638885193 | 49 through $n$ | 2396860564955 |
| 2396860564955 | 74 through $n$ | 4640282259296926456 |
| 4640282259296926456 | 134 through $n$ using the restart after two pairs | 870121826425948596728844073 |

In the third row the positive column is $(2605281674813,1643749725074)$, the negative one $(1193652440098,753110839881)$. This extra comparison lets the fourth row use 74 bits directly. The last lower bound contradicts oddCount_lt with $a=7,b=90$ as in Finish38. The checker verifies the final power comparison for each $n$.

## 4. The single remaining shape

Let $d=n-r-1=s+59$. From [short_landing](../Reverse.lean), the envelope for $j$ runs starting with the run **landing at** a low point is $2644+F(j-1)$, for either $F=A,D$ since both height thresholds are at most 64 bits. Mark the incoming run in each case. The position differences between landings are preserved.

* $K_*-5288-A(d-1)-A(\lfloor n/2\rfloor-1)=25$. Since $2n\le3d$, [high_arc](../TwoCuts.lean) gives $\min(m_0,d)$ consecutive starts at or above $2^{49}$.
* For every $4\le h\le r$, $K_*-5288-D(h-1)-D(n-h-1)=1$. So two starts below $2^B$ cannot be at such a distance within the remaining interval, by [incompatible_endpoints](../EndpointGap.lean).

When $m_0>d$ there are at most $r+1$ positions left. Any two low positions in that interval have linear separation at most three. Hence all of them fit inside one contiguous subinterval of length four if the interval has length at least four. Otherwise charge the whole remaining interval by $C(4)$. Thus, also covering $m_0\le d$,

$$
 N\Lambda \le d/2048+C(4)+(r-3)2^{38-B}
 \le 2.767356 < 2.782623 < N\lambda(P,K_*).
$$

For the seven-run row at $s=36$ the upper bound is 2.759543. This concludes the reduction. One must use the four-run arc charge on four consecutive positions, even if some of those positions are high.

**Review targets.** Check the last visible transition and the wraparound buckets in §1, the common suffix endpoint and 10-way split in §3, and both incoming offsets in §4. The margins 25 and 1 use the padded price, intentionally. No change to a submitted manuscript or a frozen proof is needed.
