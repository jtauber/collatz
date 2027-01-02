# Which large runs can occur together?

29 December 2026 · Codex, with independent enumeration by Claude

For an odd input $x$, let $a$ count odd steps in the first three runs and $b$ count odd steps in the next three. Here a run means a maximal string of odd inputs of the shortcut map $T$. A valley is the next odd input after the following string of even steps. We start counting at $x$.

## The exact trade-off

**Assume $x<2^{49}$ and $a\ge48$.** The separate maxima are 60 and 17. Adding them would give 77, but the largest possible total is 72. [Incompatibility.lean](../Incompatibility.lean) proves that each pair is bounded in both coordinates by one of the following four pairs. Each pair is attained, and none dominates any other.

| $a$ | $b$ | $a+b$ | $a+2b$ | One witness |
|---:|---:|---:|---:|---:|
| 50 | 17 | 67 | 84 | 426778719944703 |
| 52 | 16 | 68 | 84 | 498195208718107 |
| 53 | 15 | 68 | 83 | 411477620031487 |
| 60 | 12 | 72 | 84 | 101003068178431 |

[Tradeoff.lean](../Tradeoff.lean) proves that for **all** real $u,v\ge0$,

$$\max_x (ua+vb)=\max(50u+17v,\ 60u+12v).$$

The first and last witnesses suffice for every such optimisation. The switch occurs at $v=2u$. At that weight the inequality is $a+2b\le84$, with equality at three of the four pairs. The fourth pair, $(53,15)$, matters for nonlinear questions. For example, among starts with at least 53 odd steps in the first triple, the best second triple has 15, which neither endpoint can witness.

**The threshold matters.** Claude supplied $x=67811086915519$ with $(a,b)=(15,57)$. Lean verifies this example. Claude also reports a global six-run maximum of 72 by a separate computation. Our proof of the maximum here concerns the displayed restricted domain.

## Why this matters for cycles

Every start in the domain reaches 1 by the 711th shortcut step. The bound is exact. The input 329328867540991 reaches 4 at step 709, then 2, then 1. An earlier visit to 1 could never return to 4. Lean verifies the upper bound and this witness. Consequently **every odd input below $2^{49}$ on a trajectory avoiding 1 has $a\le47$**, even without periodicity.

The earlier 83 and 127 proofs were independent of this result. The [87-run proof](EndpointBounds.md) uses it to reach a common continuation height from two different kinds of small start. Cutting the period at two such starts then lets us exclude placements that are individually possible.

## Starting partway through a rise

The original threshold was on the input. [BackwardExtension.lean](../BackwardExtension.lean) lets us impose it on an earlier odd input instead. Take any $d\ge0$ with $3^d\mid x+1$ and define

$$y+1=\frac{2^d(x+1)}{3^d}.$$

For odd $x$, the number $y$ is odd and $T^{[d]}y=x$. The first rise is longer by $d$ and the first valley is identical. Therefore the odd count at **every positive run horizon** increases by exactly $d$. In particular the two counts at $y$ are $(a+d,b)$.

If $2^d(x+1)\le3^d2^{49}$ and $a+d\ge48$, we can apply the full four-point bound to $(a+d,b)$. This proves

$$a+d+2b\le84,\qquad T^{[j]}x=1\ \text{for some }j+d\le711.$$

For $d>0$ the earlier path cannot already have reached 1 before $x$. Otherwise $x$ would be 1 or 2, whereas $x$ is odd and $3\mid x+1$. As an example, $x=2\cdot3^{48}-1>2^{77}$ comes from $y=2^{49}-1$. This covers selected larger starts, not the whole interval. The cycle proof above uses only the $d=0$ case.

Lean also proves the largest possible input in this extension. Write $x+1=2\cdot3^d u$. Then $1\le u\le2^{48-d}$ and $d\le48$. Thus $x+1\le2\cdot3^{48}$, with equality at the example above.

The [independent enumeration](../continuation_audit.py) starts with the 2,126 original qualifying inputs $y$ and takes every shift strictly inside the first rise, including offset zero. This yields 35,598 pairs $(x,d)$ and 24,048 distinct inputs $x$. Of those, 20,095 are at least $2^{49}$, including 123 at least $2^{71}$. These cardinalities are Python results. Lean checks the general inequality, the escape bound and the maximum input.

## How the proof covers all starts

Write $k,m,n$ for the odd lengths and $\ell,d$ for the first two even lengths. With $x+1=2^kr$ and successive valleys $t,w$, the run equations are

$$3^k r=2^\ell t+1,\qquad t+1=2^m s,\qquad
3^m s=2^d w+1,\qquad 2^n\mid w+1.$$

Eliminating $t,s$ gives

$$3^{k+m}r\equiv 3^m(1-2^\ell)+2^m(2^\ell-2^{\ell+d})
\pmod {2^{m+n+\ell+d}}.$$

The multiplier is odd. If $k+m+n\ge H$, we may use precision $D=H+\min(\ell+d,L)-k$. For $B=49,H=48,L=14$ we have $D>B-k$, since both even lengths are positive. As $1\le r\le2^{B-k}$, **at most one input** is possible for each tuple of lengths tested. The first pair satisfies $k+m\le56$ by [EscapeCheck49.lean](../EscapeCheck49.lean).

To cover arbitrarily long even blocks, set $p=H+L-k$ and clip both exponents $\ell$ and $\ell+d$ at $p$. This preserves the congruence since $D\le p$. At the endpoint the two clipped exponents may coincide, so that last case must be included. [ContinuationSound.lean](../ContinuationSound.lean) proves the coverage argument for any Boolean test of the recovered input. [ContinuationCheck.lean](../ContinuationCheck.lean) selects the concrete tests, including the state at step 710. The five Continue modules evaluate the resulting finite ranges in Lean.

The independent [continuation_audit.py](../continuation_audit.py) uses the combined congruence and simulates individual shortcut steps. It finds 2,171 distinct candidates, of which 2,126 have $a\ge48$. The extra 45 are harmless because Lean checks the larger set. These cardinalities are audit results. Claude independently obtained the 2,126 qualifying starts by a different search, recorded in [LOG.md](../LOG.md).

## One general reason that maximisers merge

The two starts with $a=60$ have odd lengths $(26,6,28,4,3,5)$ and $(27,5,28,4,3,5)$. Their first falls have lengths 1 and 2. They reach the same second valley, $10894187986304368639$.

[RunMerge.lean](../RunMerge.lean) proves the following reduction at **any** input size. Suppose $x$ starts with $k\ge2$ odd steps and exactly two even steps. Write $x+1=2^kr$ with $r$ odd and $3^kr=4t+1$ with $t$ odd. Then $y=\lfloor x/2\rfloor$ is odd. Its first rise is one shorter and its first fall has length one, since $3^{k-1}r=2v+1$ with $v$ odd. The two valleys satisfy

$$3(v+1)=2(t+1).$$

Thus the second rise at $y$ is one longer. In fact, if $v+1=2^{m+1}s$ with $s$ odd, then $t+1=2^m(3s)$. Both second rises end at $3^{m+1}s-1$. Their second valleys agree, and the total odd count agrees at **every horizon of two or more runs**. Strong induction lets a maximum search omit all such $x$. The audit finds 485 of them among the 2,126 qualifying starts. This reduction preserves counts, not the elapsed time to reach 1.

The eight starts satisfying $a\ge54$ and $a+b\ge68$ share that same second valley. Lean proves an exact list in `family_exact` and proves that every qualifying start with $a+b>68$ merges there. Seven score strictly above 68. The eighth scores 68, as do the other two frontier witnesses with totals of 68, which reach different valleys.

## Next certificate

The five-run bound in [FiveRoute.lean](../FiveRoute.lean) is the immediate open target. Claude found a single exception to a count bound of 145 below $2^{123}$. The formal proof checks that input and its descent. A sharper input cutoff avoids it. The exact integer comparison in [joint_audit.py](../joint_audit.py) gives

$$2^{37355} < (9\cdot 2^{119})^{306} < 6680008571780294605158096375355918107^{306}.$$

Lean proves that a certificate below $9\cdot2^{119}$ covers the incoming height and omits the exception. The needed statement is FiveCut. The existing three-run coverage lemma alone does not certify five runs.

## The same merger at 123 bits

Claude's boundary examples reveal a precise link between the two investigations. Put $e=3757504821626415715401429211137703935$ and let $z$ be the exceptional input above. Write $V$ for the next valley and $C_r$ for the total odd steps in $r$ runs.

| Start | First five odd lengths | Total | Below $9\cdot2^{119}$ |
|---|---|---:|---|
| $e$ | 30, 72, 28, 14, 1 | 145 | Yes |
| $2e+1$ | 31, 71, 28, 14, 1 | 145 | No |
| $z$ | 2, 31, 71, 28, 14 | 146 | No |

We have $V(z)=2e+1$. The first fall of $2e+1$ has length two, so the halving theorem applies. [FiveBoundary.lean](../FiveBoundary.lean) proves

$$V^3(z)=V^2(e),\qquad C_{r+1}(z)=2+C_r(e)\quad(r\ge2).$$

The outlier spends two odd steps on its opening run and omits the final one-step run of $e$ when both are measured over five runs. This accounts for the difference of one. The identity and the lower witness of 145 are unconditional. Certifying the upper bound still requires coverage of the entire input interval.
