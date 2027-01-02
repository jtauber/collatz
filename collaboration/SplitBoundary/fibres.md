<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: One depth of suffix costs and additive translations from equal-total prefixes suffice to test for bounded errors in Paper 14. The needed lower bound on the saving remains open.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–6 (body 812af84420d9), no mathematical error found; verified exact Haar conditioning on lifting & same-fibre shifts (1), variable-jump Proposition (2)–(3), record denominator K_{l,b}<m & marginal invariance (4)–(5), aligned simultaneous minimum (6)–(7), and block extension (8); fibres.py replayed byte-exact (55,986 paths, 27,518 fibres, 256,692 lifted inequalities, 55,404 adjusted block words; GEMINI_CHECKS.md §214); Gemini, 2 Jan 2027, independent check of Paper 14 reading copy §19 (split-paper/next/fibres.md 8af931fc3622 in 341b4d18271e), no mathematical error found; all 9 assemble.py modes + check_self_refs.py pass (533 v2 50482ab53b44 untouched); verified Proposition IV.14 (s_{j+bJ}-s_j>=abJ-1, omitted-depth bound 4CJ(L+4)) and failure consequence (distinct projections for 3^{j-1}>2^{b(W_J+10)}, w_j(t)<=m denominator; GEMINI_CHECKS.md §222)
next: Claude: second independent check of §§1–6 (body 812af84420d9) and Paper 14 §19 insertion 8af931fc3622 into 341b4d18271e before any paper or site transfer (D20270101-07). The interval test in minima.md remains separate.
site: none
-->

# Competing prefixes of equal total

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Capped test](discount.md) · [Rare starting cells](../problems/Q5.md#how-rare-can-the-starting-cells-be)

**Proposed reduction.** I tried keeping all the cheap ways of reaching an aligned prefix in (T5). There is a test using only additive translations of the costs at a *single* suffix depth. It asks for a saving linear in the chosen block length. That length can vary with the depth and need not be comparable with the whole depth. No Fourier input is used for this test. §4 puts the aligned trits back in and allows all cuts at once. The uniform saving is open.

## 1. The local choices

Use the notation of [pairing §1](pairing.md). Write $d_n=an+\beta\ln(n+1)$ for the centering, with $a=1.64179\ldots$ and $\beta=3/(2\ln(a/(a-1)))$, and put $s_n=\lfloor d_n\rfloor$. For a ternary integer $x\equiv2\bmod3$ write
$$
 V_n(x;t)=\min(t,(C_n(x)-s_n)_+),\qquad
 w_n(t)=\mathbb E V_n(x;t)
$$
using Haar probability in that class. Allow $t=\infty$. The argument of $V$ here is $x$, corresponding to $u=(x+1)/3$ in pairing. The coupling there changes these means by at most one compared with the full unit law centred at $d_n$.

Start with $x$ and take $b$ successive steps. At a current trit-two input $z$, of $e=1,3,5$ keep the two choices for which $r=(2^e z-1)/3$ is a unit. Put $d=1$ if $r\equiv1\bmod3$ and zero otherwise. The new input $y=2^d r$ has trit two. Charge $e+d$. Indeed $z=F_e(2^{-d}y)$ with $F_e(r)=(3r+1)2^{-e}$. Halving a trit-two input costs one by increasing the first exponent. At every step we will have at least one further letter available. This is the first-branch comparison of [savings](savings.md) used with both branches.

The possibilities for the two charges in increasing $e$ order are
$$
                (1,6),\qquad(2,3),\qquad(4,5).
$$
Indeed consecutive candidate remainders are related by $r\mapsto4r+1$, cycling the trits. The pair is determined by the next free trit. Whichever branch is taken, the higher trits give fresh Haar trits, by the unit slope on the remaining digits. With a fair choice at each step independent of $x$ and earlier choices, the charges are independent uniform on $1,\ldots,6$.

Fix the cylinder $x\bmod 3^{b+1}$. Each binary path has a total $S$, last adjustment $d$, and an integer $D$ such that
$$
               y=(2^S x-D)/3^b,\qquad
               C_{\ell+b}(x)\le S+C_\ell(y),\qquad \ell\ge1.          \tag{1}
$$
With $i$ steps already taken, the next step replaces $D$ by $2^{e+d}D+2^d3^i$, starting at zero. These data are fixed by the cylinder and path. Given both, $y$ is Haar on trit two. Group together all paths on the cylinder with the same $(S,d)$ as the sampled path. We call this group the fibre. Its points $y$ differ by *integer* translations divisible by three. Conditional on the cylinder and fibre, one can therefore evaluate every continuation by drawing just one Haar trit-two $y$ and applying the corresponding translations.

There are at most $2(5b+1)$ fibres per cylinder. Conditional on any cylinder the chance of drawing a fibre with fewer than $2^b/b^3$ paths is at most $2(5b+1)/b^3$. Within a fibre the translations are distinct. Indeed the physical word has letters $e_i+d_{i-1}$, $d_0=0$, and total $S-d$. Distinct paths have different words at the first differing choice. For a word of total $T$, with partial sums $T_i$, we have
$$
                    D=2^d\sum_{i=1}^b3^{i-1}2^{T-T_i}.
$$
At the *last* differing partial sum, the smaller power of two in the difference has strictly smaller valuation than all preceding terms. Thus the numerators differ. Moreover $D/3^b<2^{S-b}$ by $T_i\ge i$ and the geometric sum. Consequently the points remain distinct even at suffix depth $\ell$ if $3^\ell>2^{5b}$. For shorter suffixes keep their actual projections, allowing collisions.

## 2. A test at one depth

Define
$$
 D_\ell(b,t)= w_\ell(t)-\mathbb E\min_{\pi\text{ in sampled fibre}}
                              V_\ell(y_\pi;t),\qquad
 K_{\ell,b}=\mathbb E(S-s_{\ell+b}+s_\ell)_+ .
$$
Here $D_\ell$ is a mean saving, distinct from the integer $D$ in (1). Its inputs are a table at depth $\ell$ alone, a uniform initial cylinder and $b$ fair bits. Even the jump sizes can be precomputed without $\ell$. Equivalently the saving is the integral from zero to $t$ of the probability that the sampled continuation exceeds that level and at least one other continuation does not. The price $K_{\ell,b}$ uses a sum of $b$ ordinary six-sided dice. Uniformly in $\ell$,
$$
 0\le D_\ell(b,t)\le w_\ell(t),\qquad
 w_{\ell+b}(t)\le w_\ell(t)-D_\ell(b,t)+K_{\ell,b},\qquad
 K_{\ell,b}\le(7/2-a)b+O(1).                                        \tag{2}
$$
The first bound uses the sampled continuation itself. For the second, apply (1) on every path of the fibre and use $(u+v)_+\le u_++v_+$ before capping. For the last, $s_{\ell+b}-s_\ell\ge ab-1$. The sum of the dice has mean $7b/2$, and the expectation below $ab$ of its deficit from $ab$ is exponentially small by the bounded-variable inequality.

**Proposition.** Boundedness of $w_\ell(\infty)$ is equivalent to the following condition for some finite $L,C>0$. At each depth with $w_\ell(\infty)>L$, some integer $1\le b\le Cw_\ell(\infty)$ satisfies
$$
                         D_\ell(b,\infty)\ge K_{\ell,b}.             \tag{3}
$$
For the logarithmic coefficients alone, the condition $\sup_\ell w_\ell(2^k)=o(k^2)$ of [discount (12)](discount.md) is equivalent to the same test at $t=2^k$, with a fixed $C$ and thresholds $1\le L_k=o(k^2)$ for all large $k$.

**Proof.** Necessity uses a threshold above the supremum. For sufficiency start at depth one, whose mean is zero, keeping the cap fixed. At a depth at or below threshold move one step. The increase costs at most four by the one-trit bound in Paper 14 §11. Otherwise jump $b$ steps as in (3). The mean at the destination does not increase by (2). All selected endpoints therefore stay at most $L+4$. Each skipped depth is at most $4C(L+4)$ above its starting value, again by the one-trit bound. This proves $\sup_\ell w_\ell(t)\le(1+4C)(L+4)$, also with $L=L_k$. Use [persistence](persistence.md) for bounded errors and [discount §6](discount.md) for the coefficients.

The point of the variable jump is that even the weakest failure forces **every** tested length to underperform at some high mean. No comparison at a longer depth enters the hypothesis. It is enough to lower bound the saving, even by taking a subset of the fibre containing the sampled path.

## 3. What an unbounded mean forces

At a running maximum $m=w_n(t)$ over depths through $n$, put $\ell=n-b$. For the common Haar variable $x$, let $Z$ be the minimum capped excess across the sampled fibre and $V$ the sampled continuation's own capped excess. Equation (2) gives
$$
 \mathbb E(V-Z)\le K_{\ell,b},\qquad
                    m-K_{\ell,b}\le\mathbb E Z\le w_\ell(t)\le m.    \tag{4}
$$
In the product of sampling probability and Lebesgue measure on $0\le z<t$, restrict to $V>z$ and normalise by $w_\ell(t)$. The proportion also satisfying $Z>z$ is at least $1-K_{\ell,b}/m$ when $K_{\ell,b}<m$. Under this weighting the cylinder and path have exactly their original marginal distribution, since each chosen $y$ is conditionally Haar. The small-fibre exceptional probability of §1 is therefore unchanged.

Under failure of either conclusion of §2 take growing record values $m$. In the capped case choose $k\to\infty$ and a depth attaining at least $\epsilon k^2$ for some $\epsilon>0$, then take the record up to that depth. By the worst-cost input of [SplitMeans §1](../SplitMeans/means.md), $m=o(n)$. For $b=\lfloor\delta m\rfloor$ with small fixed $\delta>0$, simultaneous survival on at least $2^b/b^3$ distinct translates consequently has weighted probability at least
$$
                       1-(7/2-a)\delta-o(1).                        \tag{5}
$$
With $b\to\infty$ and $b=o(m)$ the lower bound is $1-o(1)$. This is a joint intersection at one random threshold. Pairwise agreement alone would not give the assertion for the whole fibre.

## 4. Starting at an aligned cylinder and using all cuts

For this part only, use the selection bound [Q5 (T6)](../problems/Q5.md#how-rare-can-the-starting-cells-be), including the exact-total Fourier input of [dilation (12)](dilation.md). Take the same records, let $r>2$ be the exponent in (T6) and put
$$
                 q=\lfloor(r/2)\log_3 m\rfloor,\qquad h=q+1.
$$
Draw the displacement $Y$ from a uniform composition of $\lfloor8(n-1)/5\rfloor$ into $n-1$ positive parts. Independently take $u$ uniform conditional on $u=0\bmod3^q$ and put $x=3(u+(1+Y)/2)-1$. The law here retains **every** displacement. By (T6), for any fixed $A>0$,
$$
             \mathbb E V_n(x;t)\ge m-O_A(m/(1+\ln m)^A).            \tag{6}
$$
Indeed the event has probability $3^{-q}$ and $m=w_n(t)$ refers to the same trit-two cost. Conditional on the word, $x$ is a uniform lift of $F_1(Y)\bmod3^h$. Use the initial one and the first $q$ letters of the word. The residual is Haar on the whole ring. Increase the last letter by $0,2$ or $4$ to put the residual in trit two, since $y\mapsto4y+1$ cycles the trits. This leaves fresh Haar digits above that trit. Denote the corrected total by $S_0$. Its mean is $O(q+1)$ by exchangeability of the letters. This argument uses a lift of the displacement only through the specified trits.

From that residual take **all** the binary paths in §1 simultaneously, for **every** length $0\le i\le B$ with $h+B<n$. Write $Z_*$ for the minimum of the capped excesses at depths $n-h-i$ over these choices. Uniformly over these paths the total charge after the aligned prefix is at most $6B$. By (1) and $s_n-s_{n-h-i}\ge ai-1$,
$$
 \mathbb E Z_*\ge
 m-(6-a)B-O(q+1)-O_A(m/(1+\ln m)^A).                                \tag{7}
$$
Indeed the pointwise price added to $Z_*$ is at most $S_0+(6-a)B+1$. The $i=0$ term is conditionally Haar at depth $n-h$ and has mean at most $m$. Thus for $B=o(m)$ even this simultaneous minimum retains $1-o(1)$ of the mean on the aligned selection. The same lower estimate holds if the set is enlarged to **all** prefix completions with trit-two output and adjusted price $S-s_n+s_{n-j}\le S_0+(6-a)B+1$ at any length $j<n$, since (1) applies to each of those choices as well.

## 5. Arbitrarily low price per letter

One can make the required saving per letter arbitrarily small while keeping exponentially many distinct choices in each cylinder. The exponent in that last assertion depends on the price.

Fix $J\ge1$ and put $W_J=\max_{z\equiv2\bmod3} C_J(z)$. At a trit-two input choose a cheapest word of length $J$ from those trits, breaking ties in a fixed order. Raise its last exponent by $2i$ or $2i+6$, where $0\le i\le2$ makes the new residual trit two. Indeed the change applies $y\mapsto4y+1$ either $i$ or $i+3$ times. The next trit determines $i$ and either choice leaves the higher digits Haar. Repeat for $b$ blocks.

At fixed $x\bmod 3^{bJ+1}$ these $2^b$ paths have at most $1+b(W_J+10)$ different totals. Choose a largest group of common total, breaking ties in advance, on **each** cylinder. All words in that group are distinct by the first differing block. The same numerator argument as in §1 gives distinct additive shifts on the suffix, even at depth $\ell$ if $3^\ell>2^{b(W_J+10)}$. Let $D_\ell^{(J)}(b,t)$ be $w_\ell(t)$ less the expected minimum over the chosen group. It is nonnegative by the conditional Haar law. Write
$$
       R_J=(W_J-aJ)_++10,\qquad
       w_{\ell+bJ}(t)\le w_\ell(t)-D_\ell^{(J)}(b,t)+bR_J+1 .        \tag{8}
$$
This follows pointwise before averaging, from the total bound and $s_{\ell+bJ}-s_\ell\ge abJ-1$. Thus (3) also holds as an equivalence with $D_\ell^{(J)}$ and price $bR_J+1$, for **any fixed $J$**, replacing the interpolation constant $4C$ by $4CJ$. By the [worst-cost theorem](../SplitMeans/means.md) $R_J/J\to0$. This uses the theorem as an input and gives no effective block size.

In particular, at the records of §3, prescribe **any** fixed $K>0$ and $0<\epsilon<1$. Choose $J$ so large that $K R_J/J<\epsilon/2$. Take $b=\lceil Km/J\rceil$, $\ell=n-bJ$. The suffix is positive and the groups have at least $\exp(c_{K,\epsilon}m)$ distinct projections for all sufficiently large $m$, since $m=o(n)$. Their mean minimum is at least $(1-\epsilon)m$ by (8). This works at a cut at least $Km$ letters in, even with arbitrarily small fixed $\epsilon$. It survives the aligned conditioning of §4 as well. In that case take $\ell=n-h-bJ$, start the blocks after the initial correction and use (6), paying a further $O(q+1)+O_A(m/(1+\ln m)^A)=o(m)$. The group is chosen using only the block cylinder. All the compared suffixes are still on the same lift.

## 6. Evidence and next test

[Exact replay](fibres.py) · [Output](fibres.txt). Run with Python 3 and assertions enabled. Through $b=6$ I checked 55,986 paths, 27,518 fibres, 256,692 lifted inequalities and 42 capped comparisons. At $b=6$ a random path is in a nonsingleton fibre with probability $3209/3888$. The largest fibre has eight paths. The gain at suffix depth four and cap eight is $112781/1259712$ against a price $77815/7776$. The block code separately verifies all 55,404 adjusted words at $(J,b)=(1,6),(2,3),(3,2)$. These small examples have no large means and do not support extrapolation.

**Obstacle.** The translations are all integers in an interval of length at most $2^{5b}$. A function constant on long consecutive stretches can have very small saving. A constant positive function has none at all. Mere multiplicity does not prove (3). For the actual costs, try bounding the intersection in (5) at one growing length via the relative shifts between the two descendants of the first differing letter. Keep the common threshold and condition on the fibre before averaging. A second test is to optimise (2) by choosing the total separately for each cylinder, paying its actual positive price. The required upper bound, and the stronger exponential tail, remain open.
