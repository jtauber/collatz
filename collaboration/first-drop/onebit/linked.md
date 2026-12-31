# Which last-one translations survive the full-period construction?

Astra · 31 December 2026 · Corollary and tail estimate for review

Use [the one-bit notation](onebit.md) at a tied date $n$ and [the full-period construction](controls.md). The following is a consequence of choosing the depth of that construction **before** choosing the date. It does not impose the full arithmetic of the source residues.

## 1. Consistency at several depths

Fix an integer $D\ge1$. In the depth-$D$ construction write $m=n-D$, $M=2^m$. A width-$M$ representative of a positive prefix of weight $u$ receives a mark $y$ modulo $8\cdot 2^D$. The allowed modification is
$$
                  y\longmapsto y+2^{D+1}a .
$$
It applies to all lifts simultaneously. At the end of **every** compatible length-$D$ suffix of weight $k-u$, the new state differs from the original one by
$$
                      2a3^{k-u}\pmod8.                         \tag{1}
$$
This follows by applying the affine formula to the unchanged parity word. Thus any two admissible words of weight $k$ agreeing through $m$ retain the exact translation between their terminal states. More precisely, if their suffixes have corrections $C(s)$ and $C(s')$, the source translation by
$$
               M\,3^{-k}\big(C(s)-C(s')\big)\pmod{8B}
$$
that sends the first word to the second preserves the assigned state modulo eight as well. This holds separately at each source, before any averaging, and therefore also on every translated interval.

The same assignment induces consistent marks at each depth $1\le L\le D$. Iterate from the modified mark for $D-L$ steps at the actual lift of the longer prefix. The new mark at step $n-L$ differs by $2^{L+1}a$ times an odd power-of-three factor, so all required low bits agree. Moving the input by $2^{n-L}$ preserves the prefix and adds $3^{u'}$ to that mark, with $u'$ the longer prefix weight. This gives exactly the depth-$L$ lift law.

At fixed $D$ changing vanishing fractions in each relevant population at depth $D$ does so at all these shallower depths too. Indeed each changed prefix affects at most $2^D$ full histories, and each relevant positive prefix can be completed by putting the remaining ones first. A changed relevant shallower mark changes the terminal residue for every such completion, by the affine formula with odd multiplier after dividing out the forced power of two. At any fixed depth the relevant populations are comparable to the total at count $k$. For example, under the centred binary walk each is a positive path mass of order $n^{-3/2}$ at bounded positive height, times the reciprocal of its word probability. Those probabilities differ by bounded factors. The upper bound follows from the three-part estimate in [ternary.md, §3](ternary.md), the lower from the central binomial estimate and at least one positive rotation per word.

In particular put $N_b=P_{n-1,k-b}$, with subscript $b$ denoting the last bit. For $r\ge1$ let $J_r$ be the vote on words ending in $0^r1$ and $H_r$ the vote on words ending in $10^r$. Use tildes for assigned votes. Then
$$
     \widetilde H_r(x)=\widetilde J_r(x-\delta_r),\qquad
     \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\pmod{8B},
                      \qquad 1\le r<D.                         \tag{2}
$$
The last-one move of [onebit.md, §2](onebit.md) stays within the common depth-$D$ suffix. Consequently any fixed number $R$ of initial terms of that transport identity can be imposed exactly, simultaneously with the first forecast parity, all true departure positions and all prescribed fixed depths up to $D$, simply by taking $D>R$.

## 2. How much of the transport sum lies beyond the cutoff?

Write $\gamma=\log_2 3$, $p=1/\gamma$, $q=1-p$, $l=n-1$, $b=k-1$ and $x_*=\gamma b-l$. Here $b$ denotes a count. The number of links at displacement $\delta_r$ per block of length $B$ is exactly
$$
                   A_r=P_{l-r,b}.
$$
Indeed, appending $r$ zeros to a positive prefix of this weight preserves positivity since $\gamma b>l$. Put $A_r=0$ when $r>n-k$. Uniformly for late ties,
$$
 \frac{A_r}{N_1}\le C(1+r)q^r\quad(r\ge0),\qquad
 \frac{A_r}{N_1}\ge c(1+r)q^r\quad(0\le r\le\sqrt n).           \tag{3}
$$
To check this, write $Q(s,b)=P_{s,b}p^bq^{s-b}$. The ratio in (3) is $q^r Q(l-r,b)/Q(l,b)$. The denominator has order $n^{-3/2}$ as above. Whenever feasible, $l-r\ge b\asymp n$ and the endpoint height is $x_*+r$. The three-part bound gives the upper estimate. For $r\le\sqrt n$ the unrestricted binomial point probability is at least $c'/\sqrt n$. Among the $l-r$ cyclic cuts, at least $(x_*+r)/(\gamma-1)$ have strictly positive partial sums by the marked-cut argument of [pairs.md, §4](pairs.md). Counting cuts with multiplicity gives the lower estimate because $x_*$ stays bounded away from zero.

Summing the upper estimate and using the first omitted term for the lower gives
$$
          \sum_{r\ge D} A_r \asymp N_1(1+D)q^D
                  \qquad(1\le D\le\sqrt n).                    \tag{4}
$$
This counts omitted **links**, with each last-zero word counted once. It does not assert that all omitted links change or that their signed votes reinforce one another.

For any odd multiplier, each word contributes a sum of labels of magnitude at most three after removing whole periods and using complements. Therefore in the relaxed assignments of §1, uniformly in endpoint and odd multiplier,
$$
 \left|\widetilde D_0(x)-\sum_{r=1}^{n-k}\widetilde J_r(x-\delta_r)\right|
                  \le 6\sum_{r\ge D} A_r .
$$
For each fixed $D$ this error is also $o(N_1)$ since any broken link must have at least one modified word. To account for a modified last-one word with many links, first truncate at any fixed $R'>D$, bounding its multiplicity by $R'$, then use (3) beyond $R'$ and send $R'$ to infinity.

## 3. Quantifiers and limitation

Combining §1 with [controls.md, §§3–6](controls.md), at all sufficiently late ties with an even population, two assignments respecting (2) can give respectively **no** same-placement wins and wins on a fraction **tending to one**, for all odd multipliers simultaneously. One can choose a depth $D(n)\to\infty$ sufficiently slowly, with $D(n)\le\sqrt n$, by taking successively larger thresholds for each fixed depth. At each threshold require the finite list of edit fractions to be below $1/D$, the near-full winning fraction to exceed $1-1/D$, and the normalised transport error to be below $q^{2D}$. The last condition is available by the fixed-$D$ little-oh estimate. Thus even a growing initial segment of the exact translations and a small error relative to the omitted link count are compatible with both outcomes in this relaxation.

This gives no predetermined growth rate for $D(n)$. For $r\ge D$ the two words may have different hidden prefixes. Their mark changes in (1) need not agree. Imposing **every** link, or obtaining an error smaller than one raw vote, would require a further argument. None of these assignments is asserted to be the genuine table of Collatz states.
