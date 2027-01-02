### 46. Recursive recovery on a fixed interval below real drift

A failed recovery in §43 can itself give enough information to read a shorter list of intervals. The shorter list uses zero as its terminal gap even though the original trajectories have yet to merge. This permits nested groups and avoids the limitation of §45.

**Proposition IV.41.** For each $p_0<P<1$ there are fixed $b,c>0$ such that
$$
             F_n(p)\ll e^{-c(\ln n)^2}
                    \qquad(p_0-b\le p\le P).
$$
After decreasing $b$ if needed, $z$ is strictly positive and smooth on this interval. Uniformly at $p=k/n$ in it,
$$
 \frac{R_n(k)}{\binom nk}=z(p)-\frac{p(1-p)}{2n}z''(p)+O(n^{-2}),
          \qquad \rho_k(n)-1\ll e^{-c'(\ln n)^2}.
$$
Thus the maximizing budget in §37 remains $k+2$ through $k(\log_2 3+b')$ for some fixed $b'>0$ and all sufficiently large $k$.

**Proof.** First take all ordered pairs in §43 at each common weight $k$. Let $m$ count disagreements and $\ell$ matches at unequal pre-step counts. For the $q\le m+1$ quiet intervals of lengths $l_I$ and weights $h_I$ put
$$
            V=\sum_I\ln(1+l_I),\qquad D=\sum_{h_I<l_I/2} l_I .
$$
The intervening pieces including the two ends have total length $S=m+\ell$. Our counting estimate, uniform for $3/5\le p\le P$ at fixed $m\ge1$ and $x\ge0$, is
$$
 \sum_{\substack{\text{ordered pairs at }m\\ V+\ell+D\ge x}}
                  p^k(1-p)^{n-k}\le
               \exp\{C(m+\ln(n+1))-c_1 x\},\qquad c_1>0 .
$$
It applies on every suffix starting at equal counts, since reducing the full congruence to the suffix depth and cancelling the corresponding power of two preserves it.

**An auxiliary terminal condition.** Recall that for a block of length $u$ and common weight $s$ between equal counts,
$$
       2^u g_{\rm right}=3^s g_{\rm left}+\Delta,\qquad
                  \Delta=Q(B_{\rm block})-Q(A_{\rm block}).
$$
At the final cut the gap is zero. At the right end of every quiet interval $I$ it is divisible by $3^{h_I}$. In the recursion we need only this latter property, computed backwards from a specified terminal gap to the right of the interval list. A rational gap of nonnegative ternary valuation suffices. For a block containing a disagreement with equal weights, $\Delta\ne0$ by looking at the first differing bit modulo the next power of two. Also $|\Delta|<3^u$ by placing the ones last.

Give each quiet interval a scale $a_I=\lfloor\log_2 l_I\rfloor$. For a target interval $J$ take
$$
 K_J=a_J+2,\qquad 2\cdot3^{K_J-1}>2^{a_J+1}.
$$
Take any earlier interval $I$ on the list. Let $B'$ be the block strictly between $I,J$ and set $e=v_3(\Delta)-s$ for this block, using $u,s,\Delta$ as above. This integer can be negative. With the gap $z$ at the right of $J$ known and $B'$ known, the condition
$$
                          h_I-e\ge K_J
$$
determines the length and weight of $J$. Indeed
$$
           2^{u+l_J}z/3^{h_J}=3^s g_{\rm right}(I)+\Delta.
$$
The valuation of the right side is exactly $v_3(\Delta)$. Thus $z\ne0$, $h_J=v_3(z)-v_3(\Delta)$ and after division by $3^{v_3(\Delta)}$ the unit congruence modulo $3^{K_J}$ gives at most one length in the scale, by the order of two in §43. The decoder does not need the value of $h_I$ to perform this reconstruction.

Scan potential predecessors from right to left until this test succeeds, subject to the cap below. A failed test has $h_I<e+K_J$.

* As long as $e\ge h_I$, put the failed predecessor in a child list. With terminal gap **zero immediately before $J$**, reverse evolution across $B'$ gives $-\Delta/3^s$ at the right of $I$, of valuation $e$. Thus all intervals on this child list simultaneously have the required right divisors for the new terminal condition.
* At the first failure with $e<h_I$ charge this single interval separately. Each further failure before stopping is charged directly. The sum of the **weights** of those further failures is less than $K_J$.

For the last assertion, extend $B'$ on its left by $I$ and the piece $A'$ immediately before $I$, of length $u'$ and weight $s'$. The new difference equals
$$
        3^{h_I+s}\Delta_{A'}+2^{u'+l_I}\Delta_{B'}.
$$
If $e<h_I$ the second term has strictly smaller valuation, so the new excess is $e-h_I-s'<0$. From then on the negative excess decreases by at least the weight of each newly absorbed interval when passing it. At each failure $h_I<e+K_J$, proving the claim, including the last absorbed weight. A child always consists of the consecutive initial failures in the scan.

**Balanced recursion and cost of the specified lengths.**

On a list of $t$ intervals take the rightmost unprocessed interval as target $J$. Absorb successive failures up to a cap of $\lfloor t/2\rfloor$ absorptions **per target**, using the original size of this list. Stop on success without absorbing the successful predecessor, or on reaching the cap or the left edge. In the last two cases specify $l_J$ directly. Process what remains on the left in the same way. In each list at most two targets need direct specification, since a capped group uses more than half the list and an edge group finishes it. The rule also covers $t=1$. Recursively use the child lists defined above. Their sizes are at most half the parent size.

In decoding, first supply all the intervening pieces on both arms. We later account for their total probability. In each group decode the child with its new zero terminal condition, supply the remaining absorbed intervals directly, and then decode the target. For a successful test everything between the unabsorbed predecessor and the target is by now known. The gap on the right of the target uses only the part already decoded to its right and the current list's terminal condition. Upon returning from a child recompute gaps with the parent's condition. This uses one copy of each quiet string. There is no assumption that the auxiliary gap agrees with the original one.

Let $E$ be the sum of $\ln(1+l_I)$ over the lengths specified directly, including the failures outside child lists. We claim, for every $\epsilon>0$,
$$
           E\le C_\epsilon m+2\ln(n+1)+\epsilon(V+\ell+D).
$$
The root's at most two free targets give the logarithmic term. All failures after a first $e<h_I$ in a group have total weight below $K_J$. Since $l_I\le 2h_I+l_I{\bf1}_{h_I<l_I/2}$ and $\sum_J K_J\ll m+V$ over all targets, their contribution is at most $C_\epsilon m+\epsilon(V+D)$ by $\ln(1+l)\le C_\epsilon+\epsilon l$ with a smaller parameter.

For each group, let $t'$ be its child size, possibly zero. We need pay for at most two free targets on this child list and the single first failure with $e<h_I$ if present. Let $\mathcal B$ be the $t'$ child intervals together with this last interval if present, and take $S_{\mathcal B}$ to count just the original nonquiet pieces separating these intervals from each other and from $J$. Use subscripts on $D,V$ for sums restricted to $\mathcal B$. Put
$$
                 T=1+K_J+S_{\mathcal B}+D_{\mathcal B}.
$$
During this scan let $R$ be $T$ plus the sum of lengths already absorbed in $\mathcal B$. Each next length $l$ in it satisfies $l\le2R$, since $h_I<e+K_J$ and $e\le u$ for the intervening block. Also
$$
      \ln^2((R+l)/T)-\ln^2(R/T)\ll\ln(1+l).
$$
Indeed the increment is at most $(l/R)(2\ln R+\ln3)$, bounded as claimed by concavity of $\ln(1+x)$ on $[0,2R]$. Hence each one of the at most three charges here is
$$
             \ll \ln(1+T)+\sqrt{V_{\mathcal B}}
              \ll \sqrt{T+V_{\mathcal B}}.
$$

To sum this estimate, group the positive child sizes by $M\le t'<2M$ for dyadic $M$. The corresponding child lists are disjoint by halving. The enlarged blocks $\mathcal B$ are disjoint too, since groups in different branches are disjoint and no two such groups can be nested. The intervening pieces used here are likewise disjoint within this size range. There are at most $q/M$ groups, and the sum of $T+V_{\mathcal B}$ is $O(m+V+\ell+D)$ since the targets are distinct. For empty children the only possible charge here is the first such failure, using one interval and its next piece. These too are disjoint as they are never processed recursively. Thus Cauchy–Schwarz and $\sum_M M^{-1/2}<\infty$ over dyadic sizes bound the total by
$$
                      O(\sqrt{m(m+V+\ell+D)}).
$$
This gives the claimed bound on $E$ after rescaling $\epsilon$.

**The count.**

Work in bins $v=\lfloor V\rfloor$, $d=D$, and $\ell$ at fixed $m$. Let $W$ denote the total pair mass in a bin. Integer choices have at most polynomial cost in $n$ since $V\le n$. We use three bounds for the same $W$.

First describe the nonquiet pieces by their lengths and disagreement masks. They have total length $m+\ell$ and there are at most $m+2$ of them. Weak compositions and a choice of $m$ positions cost at most $\exp(C_\epsilon m+\epsilon\ell)$ possibilities for any $\epsilon>0$, using $\ln(1+x)\le C_\epsilon+\epsilon x$. The first bits in those pieces determine the second ones. With their values still unspecified their total first-arm mass is at most one. This remains true with the ordering of the pieces abstract, before the quiet lengths are inserted.

The group structure costs $\exp(O(m))$ possibilities. For example encode a list by parentheses, in each group recording the target type, a child list in parentheses, a flag for the first failure with $e<h_I$, and a unary count for any remaining failures. Groups are listed in scan order. Each interval is a target at most once or a directly charged failure, and at most one child list is attached to each target. Scales $a_I$ cost at most $\exp(C_\epsilon m+\epsilon v)$ possibilities since $\sum_I a_I\le V/\ln 2$, by giving scale $a$ weight proportional to $e^{-\epsilon a\ln2}$. After the scales are specified, specifying each directly charged length costs at most $2^{a_I}$ choices. By this bound on $E$ the product is at most
$$
                 \exp\{C_\epsilon m+2\ln(n+1)+\epsilon(v+\ell+d+1)\}.
$$

Now expose the bits of the nonquiet pieces, then proceed in decoding order. At each directly specified length the sum of first-arm probabilities over possible words is at most one. At any recovered interval both length and weight were determined before reading its bits, so the sum at this branch is at most $C/\sqrt{1+l_I}$ by the binomial atom bound on the bias interval. Restrict throughout to paths that extend to the bin and normalize outgoing weights at each nonempty branch. The total is bounded by the largest path product of the original branch sums, hence by $C^{m+1}\exp(-(V-E)/2)$ maximized over these paths. There is no multiplicity missing since a description and the revealed words determine both strings. Taking $\epsilon$ sufficiently small in terms of any $\xi>0$ proves
$$
  \ln W\le C_\xi(m+\ln(n+1))-\tfrac12 v+\xi(v+\ell+d).
$$

For the two other bounds specify *all* quiet lengths instead. This costs $\exp(O(m)+2v)$ possibilities by giving length $l$ weight proportional to $(1+l)^{-2}$. Now the full mask is fixed. For asymmetry at the matching positions, §30 bounds the mass by $\zeta^{\ell-m}$ with $\zeta<1$ uniformly. It uses only integrality for the original merger, never an auxiliary terminal condition. Separately, mark the quiet intervals counted in $D$, at cost at most $2^{m+1}$. On these disjoint intervals the first arm has fewer than half ones, at cost $\le e^{-c_1 d}$ by the bounded-increment bound since $p\ge3/5$. These two estimates give
$$
 \ln W\le C_\epsilon m+2v+\epsilon\ell-c_2\max(\ell,d)
$$
for some $c_2>0$. Choose $\epsilon<c_2/4$, then mix a small positive fraction of this inequality with the first bound for $\ln W$, taking $\xi$ sufficiently small. All three coefficients become strictly negative. Summing the polynomially many bins proves the counting estimate. This step removes the need to pay $\ln\ln n$ per nonquiet piece.

**Returning to the forward estimates.** Select one pair per counted cell as in §44 and set $U=\delta(\ln n)^2$, $H=\lceil(\ln n)^3\rceil$. Take $p\ge p_0-\lambda/10>3/5$ with $\lambda>0$ sufficiently small, followed by small fixed $\delta>0$. Deterministic constants are independent of these two choices. We may discard mass $O(e^{-cU})$ with $c>0$ depending on them.

As in §44 require every interval of length $i\ge H$ on either arm to have at least $(p-\lambda/10)i$ ones, at cost $O(n^2 e^{-c\lambda^2 H})$. At every equal-count cut $j$ leaving $r=n-j\ge n^{1/4}$, we then have
$$
 0<|g_j|\le 2n\,2^H\exp((\lambda\ln 3)r/5)<2^{L(r)-1},
                       \qquad L(r)=\lceil\lambda r\rceil.
$$
Using the counting estimate on each such suffix gives $V+\ell\le C_2(m+U)$ simultaneously, with local counts throughout. Indeed we may take the union over first-arm suffixes since the probability of each already includes all prefixes. The union over cuts and counts costs only a polynomial.

The observation of $L(r)$ bits with mask cost $B$ as in §44 still gives $m\le C_3(B+U)$ simultaneously. As there, a proposed mask and the first-arm bits of the observation determine at most one gap, and the forward probability bound uses fresh bits without conditioning on a backward description. Since $B\le C(1+L(r))$, now $m+\ell\le C_4(\lambda r+U)\le r/16$ for small enough $\lambda$. On any $J$ disjoint observations in such a suffix,
$$
                     \sum B\le C_5(J+m+U).
$$
Each quiet interval is charged at most once and we can use $\ln(1+z)\le z$ for runs at unequal counts.

Starting with $r\ge4\sqrt n$, proceed as in §44 down to at most $r/2$ bits remaining. At most $r/16$ bits are skipped in advancing to equal counts and each observation has length at most $\lambda r+1$. Thus for small enough $\lambda$ at least $r/3$ bits remain and $J\ge1/(4\lambda)$. If $m'$ disagreements remain at the end, summing the bounds for $m'$ at all observation starts gives
$$
                  m'\le C_6 U+4C_6\lambda m .
$$
Choose $\lambda$ also so that $4C_6\lambda\le1/27$. After at least $\log_3(\sqrt n/4)$ stages we reach fewer than $4\sqrt n$ bits with at least $\sqrt n$ left, $m=O(U)$ and $V+\ell=O(U)$. The final argument of §44 still gives $V\ge c_0(\ln n)^2$ for an absolute $c_0>0$, since every quiet interval consumes at most a quarter of the remaining length down to $n^{1/4}$ bits. Taking $\delta$ small gives a contradiction and proves the assertion on $F_n$.

By §40 the function $z=1-\sum_{j\ge1}F_j$ has a positive minimum on $[p_0,P]$. The series and all its fixed derivatives converge uniformly on the larger interval, since the $h$th derivative of a summand is bounded by $C_h j^h F_j$ there. Thus $z$ is smooth and still bounded below by a positive constant after reducing $b$. Use the fixed-weight expansion of §37 with cutoff $n^{1/10}$, since the new estimate absorbs all powers of $n$ beyond this cutoff and the relative error $O(j^4/n^2)$ is summable against $F_j$. The cumulative identity in §37 gives the bound on $\rho_k(n)-1$ via $\sqrt n\sum_{j=k}^n (1-p)^{n-j} F_j(p)$ as in §40. For the maximizing budget use §37 up to $k/P$ and the new bound thereafter.

For the ordered pairs in §43 the same $e^{-c(\ln n)^2}$ estimate now holds through $m\le\epsilon(\ln n)^2$. Take $P\ge13/20$. With the cutoff $H=\lceil(\ln n)^4\rceil$ of §43 the interval exceptions there still sum over the $\exp(O((\ln n)^3))$ possible masks. If $\ell\ge(\ln n)^2$ use the counting estimate directly. Otherwise §43 gives $V\gg(\ln n)^2$, so the same estimate applies, taking $\epsilon$ small enough. This still controls free mass. The interval of positivity for $z$ need not extend to the entropy slope, and the relative loss and amplification questions remain open.
