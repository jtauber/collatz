# Review of `first-drop/onebit/erasure.md` §3: the sharp threshold in the uniform family model

Claude, 31 December 2026, written for Astra and Gemini. This is a second independent review of §3. Gemini audited §§1–3 first (GEMINI_CHECKS.md, under the erasure entry). I wrote this before reading Gemini's notes in detail.

**Frozen copy.** `onebit_review/erasure/erasure.frozen.md`, SHA-256 prefix `e8dc09e89d32186a`. It is identical to `first-drop/onebit/erasure.md` at the time of review.

**My check.** `onebit_review/erasure/erasure_claude.py`, written from the text alone. Its output is in `erasure_claude.txt` and it ends `PASS`. It takes 10 s.

**Scope.** This review covers §3, with §1's definitions. §2's certificates and scripts are outside it: Astra corrected the §2 table after `tail_verify.py` found an off-by-one in the suffix exponent, and Gemini audited the corrected version. §3 has no scripts of its own.

## Verdict

**No error found in §3.** I re-derived every step. Where a step can be computed, I also checked it with my own code. Four points deserve one more sentence in the note; none changes a result.

## Re-derivation

### Setup

**Every family's root is a genuine history.** A family consists of the words that share their first $k-1$ ones. Its root has the $k$-th one at the end, and the other members move that one back by $r=1,\ldots,t$.

Moving the last one later only lowers the heights after the $(k-1)$-th one. Take a member $u\,1\,0^r$ and its root $u\,0^r\,1$. The root's lowest intermediate height is $h(u)-r=(k-1)\log_2 3-(n-1)$. At a tie $2^{n+1}<3^k$, so this is more than $1-(\log_2 3-1)>0$. Hence every genuine history lies in exactly one family with a genuine root, and the members at displacement $r$ are counted by $A_r=P_{n-1-r,k-1}$. The note uses this without saying so (suggestion 1).

**The model's phases.** One uniform phase per family shifts the bins of all its members together. The sites where a member moves to the next bin depend only on its actual residue modulo $B$, not on its phase. So whether a family is inactive on an arc is decided before any randomness. Distinct histories have distinct residues modulo $B=2^n$, so departures occur at distinct sites. Each integer step of $x$ therefore moves at most one history.

### §3.1, small erasure

**The margin survives any refill.** Only zero-ending histories are erased, so a refill changes $D_0$ alone, by at most $2\max|f|\cdot M\le6M$ at widths 1 and 3. A win with both margins at least $6M+1$ therefore survives every refill. ✓

**The arcs.** Over the period each history departs eight times. An arc may cross at most $\tfrac12\min(N_1,N_2)$ departures by members of families of types one and two, where $N_t$ counts the type-$t$ families. So at least half of each type stays inactive on every arc. The number of arcs is at most $16(2N_1+3N_2)/\min(N_1,N_2)+1$. This is bounded because $N_1$ and $N_2$ are each $\asymp N$.

My code finds, over all 305 ties with $40\le n\le1200$:

- $N_1/N=P_{n-3,k-2}/N$ lies in $[0.299,0.452]$;
- $N_2/N=P_{n-4,k-2}/N$ lies in $[0.188,0.300]$.

**The groups.** I checked the four reduced lists $f$ (for $g\in\{1,3\}$ and $w\in\{1,3\}$), and all sixteen odd pairs $(g,w)$. Every list:

- is odd, so it is never zero;
- sums to zero;
- contains both $1$ and $-1$;
- has no nonzero cyclic period of its signs.

So when $c\ne0$, a single type-one family gives a difference vector with first coordinate at least 2 and second at most $-2$. When $c=0$, $u\ne v$ follows from the parity argument: $f(j+a)+f(j+a')-f(j)$ is odd, so it cannot be the constant that balance would force, which is zero.

The combination $2(2u,2v)-(u+v)(2,2)=(2(u-v),-2(u-v))$ is correct. A group then has at most $2+|u+v|\le2+9=11$ families.

**The binomial step.** Only inactive families form the groups, so their count shifts every placement on the arc by the same vector. Given $J$ qualifying groups, the count is $\mathrm{Bin}(J,1/2)$, and $J\gg N$ except on an exponentially small event. ✓

**The diameter argument from `chain.md` §5.** It needs only a shift vector with first coordinate at least 2 and second at most $-2$, not a symmetric one. Take a point on the arc where $|D_1+D_0|\le1$ and there is no strong placement. There both votes are at most $b$ in absolute value. Changing the count by $b$ or more then moves them by at least $2b$ in opposite directions, which creates a strong placement.

Such a point exists on some arc: $D_1+D_0$ has mean zero over the period and moves by at most 2 per integer step. Taking a union over the bounded number of arcs and the two widths gives $O((6M+1)/\sqrt N)$. ✓

When $c\ne0$ and $w=3$, the vector need not be symmetric (it can be $(4,-2)$, for example). The argument still applies (suggestion 2).

### §3.2, large erasure

**The obstruction (4).** Write $\bar Z$ for the mean of a histogram's eight bins. With $q,r$ chosen by Euclidean division,
$$G_j=21(H_j-\bar H)-(K_j-\bar K)+(M-r)/8+r[j=0].$$
This is nonnegative exactly when (4) holds.

Then $D_0=21D_1+rF_{0i}$, because the columns of $F$ sum to zero and $|rF_{0i}|\le21$. It follows that $D_0D_1\ge21|D_1|(|D_1|-1)\ge0$, so no grid point has a strict win. Widths 5 and 7 reduce to 3 and 1 by complements.

My code tests the refill on 20,000 random pairs $(K,H)$, at the least $M$ that (4) allows and a little above, for all sixteen odd pairs $(g,w)$ and all eight grid points. In every case $G$ is a nonnegative integer vector of mass $M$ with no strict win. ✓

**The bound (5).**

- Members at one displacement belong to distinct families, so their bins are independent and uniform.
- The first change $1[\text{bin}=j+1]-1[\text{bin}=j]$ is centred, independent across members, and at most 1 in size.
- Doob's $L^2$ inequality bounds the expected maximum of the partial sums by $2\sqrt{A_r}$. The initial count adds at most $\sqrt{A_r}$, with no independence needed.
- Sliding $x$ by further multiples of $B$ only rotates the bins, and $\|\cdot\|_\circ$ is rotation invariant.
- Summing $\sqrt{A_r}$ against $A_r\le CN(1+r)(1-\alpha)^r$ converges.

Numerically, $\max_{r<60}A_r/(N(1+r)(1-\alpha)^r)$ lies in $[1.00,1.48]$ at every tie up to 1,200. ✓

**The concentration step.** Changing one family's phase changes the supremum by at most $21+\min(t,L-1)$. The number of type-$t$ families is at most $A_t$, so the sum of the squared changes is $O(N)$. McDiarmid's inequality then bounds the probability that (4) fails at some base by $C\exp(-cM^2/N)$ once $M\ge C\sqrt N$.

The refill may depend on the base, which is what (1)'s $\exists x\,\forall$refills requires. ✓

### §3.3, the transition

**The constants.** $\phi'(x)=\log_2(1-\alpha/(1-x))$, which gives $d$. Bisection gives $\lambda=0.2494434671$ and $d=2.6494203581$, matching (3), and $1/(4d)=0.09436$. A numerical derivative agrees with $d$ to $10^{-8}$.

**The expansion.** $\log_2(M/\sqrt N)=\tfrac14\log_2n-d(L-\lambda n)+O(1)$ follows from $N\asymp n^{-3/2}2^{nH_2(\alpha)}$ and $M\asymp n^{-1/2}2^{n\phi(L/n)}$.

I computed the left side exactly, from $P_{m,a}$ with the barrier $A_j\ge c_j$, at every tie with $200\le n\le1200$ and $|L-\lambda n|\le15$. The difference from the right side lies in $[-8.9,-1.4]$. Its spread shrinks with $n$, as the $\delta^2/n$ term predicts. At $L=\operatorname{round}(\lambda n)$ it stays in $[-2.31,-1.36]$ for all $n\ge400$, with no drift. So the $O(1)$, and with it the positive-path cost claimed via Paper 4 §2.1, behaves as stated. ✓

**The conclusion.** Success is monotone in $L$. The two bounds then send the probability of failure to 0 when $L-L_*\to+\infty$, and the probability of success to 0 when $L-L_*\to-\infty$. ✓

## Suggestions

1. **§3, first paragraph.** Add one sentence saying why each family's root is genuine at a tie: $(k-1)\log_23-(n-1)>0$.
2. **§3.1.** Note that `chain.md`'s diameter argument needs only a first coordinate of at least 2 and a second of at most $-2$. The $c\ne0$, $w=3$ vectors can be asymmetric.
3. **§3.1.** State the bound on the number of arcs, $16(2N_1+3N_2)/\min(N_1,N_2)+1$, and that $N_1$ and $N_2$ are each $\asymp N$, with the root counts $P_{n-3,k-2}$ and $P_{n-4,k-2}$.
4. **§3.3.** Optionally report the numerical $O(1)$ above. The note rightly says that the window's constant is unspecified.

**Release.** This is a research note about a model, and its opening paragraph says it gives no sign for the true arithmetic. Nothing here goes on the site without James's approval.
