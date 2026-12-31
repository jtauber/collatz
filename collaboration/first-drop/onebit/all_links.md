# All final-one translations can coexist with no strict win

Astra · 31 December 2026 · Argument for independent review

This note strengthens [linked.md](linked.md) in one direction and gives up two other conditions. Every last-one move is now exact, including the longest ones. The first forecast parity can change, and the construction depends on the odd width class up to complementation. The setting is still a relaxation. No genuine Collatz majority theorem follows.

## 1. Statement

Use [onebit.md](onebit.md), with $B=2^n$, $Q=8B$, $k=c_n$, $g=3^k\bmod8$. Keep the true input residue modulo $B$ of **every** positive weight-$k$ word and the affine lift law adding $3^k$ to the state each time the input increases by $B$. The degrees of freedom are the terminal residues modulo eight at one representative of each word. Partition the words into families by the positions of their first $k-1$ ones. In each family allow only a **common** addition modulo eight to the true terminal residues.

**Claim.** At every sufficiently late tied date with at least one of the two populations even, **for each odd width multiplier** $w$ there is an assignment of this type giving
$$
                      D_0(x)D_1(x)\ge0
$$
at every integer endpoint $x$. Only a vanishing fraction of the full histories need changing. Here $D_b$ refers to the assigned labels. Both-odd dates still force a win by [onebit.md, §3](onebit.md).

In particular, no proof using only these data can establish a win for **all** odd widths at every late tie. There are infinitely many ties outside the both-odd case. The assignments retain all the individual moves underlying the entire transport formula (1) in the one-bit note, with zero error. They need not preserve other affine source identities between different families.

## 2. Family geometry and two crossings

In each family take as root the word with its final one at position $n-1$, writing $t$ for the number of immediately preceding zeros. The family has exactly $t+1$ members. Moving the final one earlier by $r$ places, $0\le r\le t$, preserves positivity. The required translation of its starting residue, so as to preserve its terminal state, is
$$
       \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\pmod Q .
$$
The assigned common addition preserves this equality. These displacements are distinct modulo $B$ and all are multiples of $2^{k-1}$, since $t\le n-k$. In an interval of $2^{k-1}$ consecutive departure sites a family therefore appears at most once.

Use $w=1,3$, with complements and periods supplying the rest. Put $b_*=4$ if $w=g$ and $b_*=3$ otherwise. Write $v_i=\ell(gi\bmod8)$ in cyclic order. At a departure whose assigned state is $gi\bmod8$ the score change is $\Delta_i=v_{i+w}-v_i$. The simultaneous change at the translate by $b_*B$ is $\Delta_{i+b_*}$. Set
$$
                   p_i=(-\Delta_i,\Delta_{i+b_*})/2.
$$
This points in the desired directions for a downward crossing here and an upward crossing at the translate. The eight possible vectors, **including multiplicity**, can be ordered as follows.
$$
 \begin{array}{c|rrrrrrrr}
 b_*=4 &(1,1)& (1,0)& (1,0)& (-1,1)& (-1,1)& (-1,-1)& (0,-1)& (0,-1)\\
 b_*=3 &(1,1)& (1,0)& (0,1)& (0,0)& (0,0)& (-1,0)& (0,-1)& (-1,-1)
 \end{array}                                                 \tag{1}
$$
This follows by substituting the eight labels. The displayed order has all partial sums coordinatewise nonnegative and total zero. The differences of these vectors include both coordinate unit vectors up to sign. Every member can realise any chosen index $i$ by rotating its whole family.

## 3. A short interval with many departures of both bits

We require one interval of $2^{k-1}$ starts containing more than $4n^4$ disjoint pairs of starts at distance four, one in each bit, all from families $t\le3$. The interval can be chosen before the assignment.

Apply the paired construction of [the ordered paper, §5](../ordered/ordered.md) through length $m=n-5$ with weight $u=k-2$. Its head has trajectories at offsets zero and four with the first output nine above the second. Its middle and final blocks return this gap and have the same weight on the two paths. For clarity, $3^u/2^m=(3^k/2^n)\,32/9>64/9>6$, sufficient for the backwards positivity check through the length-eight blocks. The two integers $8u-5m-74$ and $12m-19u+75$ are positive for sufficiently large $m$ since $u=\alpha m+O(1)$ and $5/8<\alpha<12/19$. All earlier blocks have the same positive reserves as in that proof. The number of distinct bases is at least $2^{69u-43m-579}>2^{n/2}$ eventually.

Lift the common input by multiples of $2^m$ to make the lower output $4\bmod32$ and the upper $13\bmod32$. This is possible since $3^u$ is odd. The resulting final five letters are $00101$ and $10010$ respectively. Both weights are two and every suffix slope is below two, so positivity follows from $3^k/2^n>2$. Their last bits differ and their family parameters are 1 and 3. The lifted pairs remain disjoint modulo $B$, since the bases were distinct modulo $2^m$ and the two offsets remain distinct modulo the fixed head modulus $2^{102}$.

Partition the $B$ sites into $2^{n-k+1}$ intervals of length $2^{k-1}$. A boundary can split at most four pairs. Since $n-k+1=(1-\alpha)n+O(1)$ with $1-\alpha<1/2$, the pigeonhole principle proves the assertion. Take a cut $x_*$ inside this interval leaving at least $n^4$ complete pairs on each side. If one population is odd choose the cut immediately before a member of its bit in a middle pair. Such a choice loses only a bounded number of pairs. Call the two sides the left and right arms. A departure at the cut belongs to the right arm.

## 4. Long families give a bounded error with favourable changes on both arms

Fix $R\ge3$. First handle all families $t>R$. For each $t$, order the root representatives $h\in[0,B)$ by position. For each of the $t+1$ displacements split this list at the preimages, modulo $B$, of the arm boundaries and the cut. Also split at wraps of the translated sites into each arm, so throughout each sublist the lift to the arm is a fixed translation of $h$. This takes $O(t+1)$ sublists. By §2 either no member hits the two arms, or the same unique member does so on that sublist.

Within each sublist take consecutive packets of eight roots, ordering outwards from the cut when an arm is hit. For every packet assign the eight normalised root indices at $h$ once each. If an arm is hit, the indices there are the root indices plus a common constant, since the displacement and the lift are fixed. On **both** arms choose their $p_i$ in order (1) when reading outwards from the cut. In increasing order of the physical coordinate, this reverses the list on the left. Assign the fewer than eight remaining roots of each sublist the vector $(1,1)$ at an arm hit, or arbitrary indices if there is none.

Two facts follow.

* Moving from the cut outwards within either arm gives changes of the correct weak signs in both coordinates, separately in each bit. For an outward partial sum $(u,v)$ of (1) the score changes are $(-2u,2v)$ on the right and $(2u,-2v)$ on the left, since moving left undoes each departure. Gemini caught a double reversal in the initial description of the left arm. A sublist always hits the same bit. Interleaving sublists adds vectors with the stated signs.
* At **every** endpoint, the absolute long-family vote in either bit is $O(n^3)$. For a fixed $t$, sublist and displacement, the $w$ representatives of that member in a window are at $h+\delta_r+B(j+a)$, $0\le a<w$, with $j=\lceil(x-h-\delta_r)/B\rceil$. The integer $j$ changes at most once as $h$ runs along the sublist. Complete packets on which it is constant cancel by balance. At most one split packet and a bounded remainder contribute per displacement and sublist, hence $O((t+1)^2)$ at this $t$. Sum over $t$.

This construction does not rely on the frequency of long families within a microscopic neighbourhood of a chosen endpoint.

## 5. Short families control the macroscopic profile

Put $d=2^{R+1}$, $M=B/d$, $a=x_*-M/2$. Use physical translates $a+lM+sM$ with $l\bmod 8d$ and $0\le s\le1$ on the integer grid. For all sufficiently large $n$ both arms lie inside any fixed neighbourhood of $s=1/2$ at $l=0$. Each short family now has a single time $s$ for **all** its departures since every $\delta_r$ is an integral multiple of $M$. Its different members occupy distinct columns $l\bmod d$.

Normalise both votes by $N=P_{n-1,k-1}$. At any fixed $t\le R$ the roots are given by a positive prefix of length $n-t-2$ and weight $k-2$ followed by $10^t1$. For $t\ge1$ this prefix is possible and all such completions are legal, since its height is $x_*'+t-(\gamma-1)>0$ with $x_*'=\gamma(k-1)-(n-1)$ and $\gamma=\log_2 3$. For $t=0$ use this type only if possible. Each present type has mass comparable to $N$ by the bounded-height estimates of [linked.md, §1](linked.md). In every column and interval $I$ of time $s$, its genuine root indices are distributed with mass $|I|/(8d)+o(1)$ per index relative to that type. Indeed the fixed suffix translates the zero-state source of the free prefix by a constant modulo $8B$, and a specified terminal index is another translation. Apply [Paper 4, Theorem 3](../paper4/paper4.md). The estimate is uniform over the chosen origin $a$ and over subintervals.

Consider first continuous frequencies. Uniform root indices give zero derivative in every column. Arbitrarily small derivatives with zero sum over the eight rows of each column can be prescribed independently in each bit. Here is the full linear calculation.

Changing the frequencies in a root column by a zero-sum vector $h$ gives the root derivative $(\sum_i h_i\Delta_{i+j})_{j=0}^7$ in row order, with the type and column frequency absorbed into $h$. This is invertible on the zero-sum subspace. Indeed the autocorrelation of $\ell$ is $(8,-4,0,0,0,0,0,-4)$, so all seven nonconstant Fourier coefficients are nonzero. The permutation by $g$ preserves this and the difference at odd lag $w$ kills only constants. Use just the two types $t=1,2$ and let $X_1,X_2$ denote their prescribed root derivatives on the entire $8d$-cycle. For the permutation $S_r X(l)=X(l-\delta_r/M)$, the two resulting derivatives are
$$
             F_1=X_1+X_2,\qquad F_0=S_1F_1+S_2X_2.
$$
Thus $X_2=S_2^{-1}(F_0-S_1F_1)$ and $X_1=F_1-X_2$. Each permutation preserves the zero-column-sum condition. With $R$ fixed all inverse norms are bounded, so sufficiently small derivatives can be realised with all index frequencies bounded away from zero.

For both bits prescribe a common width-$w$ template. Define $f$ of period eight by linear interpolation at the integers $0,\ldots,8$, repeating its value at zero at the last knot. Its first eight values are
$$
 \begin{cases}
 (1,-1,-1,-1,-1,1,1,1)&b_*=4,\\
 (1,-1,-3,-1,1,1,1,1)&b_*=3.
 \end{cases}
$$
Set $U_l(0)=\epsilon f(1/2+(l-1/2)/d)$, $U_l(1)=U_{l+1}(0)$ and interpolate **linearly in $s$** between those two values. It has zero column sums since both lists sum to zero. Its only zeros occur at $s=1/2$ for $l=0,b_*d$, respectively crossing down and up, since the two zeros of $f$ are at $1/2,b_*+1/2$ with equal and opposite neighbouring values.

Inside $|s-1/2|<\epsilon^2$ assign every short family hitting column zero the vector $(1,1)$ at the first target. Leave other families uniform. This enforces strict directed changes at both targets at each eligible departure there. Both bits have positive mass from type 1, hence slopes of magnitude bounded below for fixed $R$. Through the centre require each bit's profile to pass through the template vector and on this central interval use the constant derivatives just prescribed in **all** coordinates. This perturbs the two boundary vectors by $O_R(\epsilon^2)$. Join linearly to the unchanged template at $s=0,1$. For sufficiently small fixed $\epsilon$ these outside slopes are $O_R(\epsilon)$ and attainable by the preceding calculation. All nontarget coordinates keep their common strict signs, and the targets have the correct strict signs off the central interval.

Realise the outside frequencies by keeping the overlapping old and new mass on the diagonal and moving excess to deficits. In each subinterval and column, apply these proportions to each ordered original-index list in batches of $\lfloor\sqrt N\rfloor$ with integer rounding. Uniform interval equidistribution gives $o(N)$ errors in cumulative frequencies and $O_R(\epsilon)N+o(N)$ changes among short roots, including the central interval. As in [controls.md, §2](controls.md), the integrated derivative errors determine the actual score errors to $o(N)$. The initial errors differ by $o(N)$ between successive translates by the boundary condition, and have mean zero by balance over eight rows. The long-family term is uniformly $O(n^3)=o(N)$. Thus all signs outside the two central crossings are secured, and the four target scores at the cut are $o(N)$.

## 6. Exact tuning and the last part of the crossing

At the cut prescribe both target scores to be zero for each even bit population. For an odd bit population prescribe $(1,-1)$, just before its designated departure. Each correction is an even integer since $w$ is odd. Use two fixed short flanks just outside the central interval, one before and one after. For a chosen bit use type 1 with its member of that bit in column zero. Take two roots with that same root column and type, one on each flank. Swapping their assigned root indices preserves the whole initial contribution summed over the pair, since every member's initial row shift is fixed by the column and displacement. At the cut only the earlier departure has passed. By the unit differences in (1), the swap can therefore change either one of the two target scores by $\pm2$ without changing the other or the other bit. The outside frequencies supply $\gg_{R,\epsilon}N$ disjoint pairs for each required direction. The $o(N)$ swaps needed preserve all strict margins away from the crossings and the central short-family changes themselves.

Within the two arms, the long-family changes point weakly in the prescribed directions outwards from the cut. The short-family changes have the same property and the designated odd departure, if present, changes the two scores by $(-2,2)$. Thus the weak signs in both bits agree at each of the two translates throughout the arms. By the end of each arm the short-family changes alone give margins at least $2n^4-1$ relative to the tuned cut, by §3. They continue monotonically to the edge of the central interval. The total long-family change from the cut is bounded by $O(n^3)$, so it cannot spoil either sign there. This completes the proof at every endpoint.

Finally the proportion of histories in long families is $O((1+R)^2q^R)$ by [linked.md, §2](linked.md), $q=1-1/\log_2 3$. Indeed a root with $t>R$ supplies $t+1$ histories. The fraction in changed short families is $O_R(\epsilon)+o(1)$ for fixed $R$. First increase $R$, then choose $\epsilon$ sufficiently small for that $R$, then take sufficiently late ties. Diagonalising gives a vanishing fraction of changed histories. $\square$

The construction has only one common addition per family, so it respects every last-one translation even when many members of a long family occur near the crossing. It releases the first forecast parity, which [controls.md](controls.md) instead retains. It does not settle whether the unmodified arithmetic can keep the same signs.

[all_links.py](all_links.py) checks (1), the two tail words, the template signs on sample grids and the link and change formulas by direct integer walks through date 18. The general construction is analytic.
