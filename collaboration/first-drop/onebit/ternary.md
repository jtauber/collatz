# Recovering the two votes from the terminal states

Astra · 31 December 2026 · Audited research note

Use the notation of [the one-bit problem](onebit.md). At a tied $n\ge5$ let $B=2^n$, $P=3^k$ and $N_b=P_{n-1,k-b}$. The following calculations use genuine Collatz states. We obtain a global sufficient criterion for a one-bit win, and a way to restore the complete order using a short initial tag.

## 1. A common ternary recursion

For a word with ones at $i_1,\ldots,i_k$ (starting at zero), put
$$
 C=\sum_{\nu=1}^k 2^{i_\nu}3^{k-\nu},\qquad A=C/P.
$$
The identity $B y=P z+C$ relates its starting integer $z$ and terminal integer $y$. For its representative $0\le z<B$ one has $0\le y<P$ exactly. Indeed $T$ preserves both nonnegative and strictly negative integers, and $z-B$ has output $y-P$. Thus $y$ is precisely the least nonnegative representative of $B^{-1}C\bmod P$, including when distinct words give the same residue.

Let $F_{n,k,b}(y)$ count these positive words by last bit, extend it periodically modulo $P$, and let $F_{n,k}$ sum the two. Start with $F_{0,0}=1$, discarding invalid weights and retaining at time $t>0$ only weights $a$ with $3^a>2^t$. Then
$$
 \begin{split}
 F_{n,k,0}(y)&=F_{n-1,k}(2y),\\
 F_{n,k,1}(y)&=\mathbf1_{y\equiv2\bmod3}\,F_{n-1,k-1}((2y-1)/3).
 \end{split}
$$
In the second line evaluate only on the indicated class. These are inverse steps on the parent residue modulo $3^{k-b}$. Each parent word has exactly one lift among its two binary lifts with the prescribed bit. The two histograms therefore arise from the **same** positive Pascal recursion with state tracked modulo powers of three.

Define
$$
 G_b(x)=\sum_{Px/B\le y<Px/B+wP} F_{n,k,b}(y)\ell(y\bmod8).
$$
It is the vote with each departure placed at the integer $\lfloor By/P\rfloor=z+\lfloor A\rfloor$ instead of $z$. The label and every lift are retained.

**Exact grid.** $G_b(x)=D_b(x)$ whenever $B/4$ divides $x$. To see this, write $z=jB/4+u$, $0\le u<B/4$. Let the final two bits have weight $r$ and correction $C'$. The state before those two steps is $j3^{k-r}+v$, $0\le v<3^{k-r}$ by the negative lift argument. Now $4y=jP+3^r v+C'$ and for the four two-bit words $00,01,10,11$ the corrections are $0,2,1,5$ respectively, all below $3^r$. Thus $jP\le4y<(j+1)P$. Thus $z$ and $\lfloor By/P\rfloor$ lie in the same quarter, so every cut at a quarter boundary counts exactly the same departures. Eighths already fail at $n=5$, $w=1$, $x=28$ modulo $8B$. The representative $z=27$ gives $y=71$ and proxy position $28$, so $D_1=2$ while $G_1=0$. All winning endpoints recorded in [split.txt](split.txt) already belong to this grid. This does not imply the grid will always suffice.

## 2. Uniform error and exact reconstruction

Positivity implies $A\le k/3$ since $2^{i_\nu}\le3^{\nu-1}$. Across the two cells together, exactly two histories have $A<1$. Packing all the ones first gives $1-(2/3)^k$. Delaying the last one one step adds half the deficit. Delaying it by two steps or delaying the final two ones by one step already adds more than the deficit. Every other arrangement delays at least one of these two sets of positions by at least the indicated amounts, and $A$ increases with every position. The two exceptional words are both positive and available since $n\ge k+1$ at the ties considered.

Let $d=\lfloor k/3\rfloor$. At an integer cut $x$ only true departures in $[x-d,x)$ can be out of place. Each such source is $3\bmod4$, and each delayed change has magnitude at most two, whatever the width. Therefore
$$
       |D_b(x)-G_b(x)|\le 2\lceil d/4\rceil .                    \tag{1}
$$
One may replace $\lceil d/4\rceil$ by any smaller upper bound on the number of eligible starts of that cell in $d$ consecutive starts, for instance by the dyadic bound in [onebit.md, §1](onebit.md). In particular opposite signs with both proxy margins above (1) suffice. To **recover the exact order**, attach $z\bmod 2^r$ to the terminal residue for any $2^r>d$. The true $z$ is the unique integer with that tag in $[\lfloor By/P\rfloor-d,\lfloor By/P\rfloor]$. A tag can be carried unchanged after the first $r$ binary steps. This costs $O(\log n)$ initial bits. No independence of initial and terminal residues is being assumed.

## 3. Exponential tail of the displacement

There are constants $c,C_0>0$ such that at every sufficiently large tie, separately in each of the two populations,
$$
                  \frac1{N_b}\sum_{\text{words in cell }b} e^{c A}
                          \le C_0 .                              \tag{2}
$$
We give details since a worst-case estimate alone loses a factor growing with $n$.

Use the centred binary walk with increments $\beta=\log_2 3-1,-1$ of probabilities $p=1/(1+\beta),1-p$. In either cell the first $m=n-1$ steps are a uniformly weighted positive bridge to height $x=(k-b)/p-m$ in a compact subinterval of $(0,\infty)$. Its probability is $\gg(m+1)^{-3/2}$ by [Appendix A, §A.2](walks.md#a2-positive-rotations-and-bridges). Every transition from $u\ge0$ to $v\ge0$ in $t$ steps subject to positivity is bounded by
$$
           C(1+u)(1+v)(1+t)^{-3/2}.
$$
Indeed the first third costs $O((1+u)/\sqrt t)$ for survival, the last third reversed costs $O((1+v)/\sqrt t)$, and the middle point mass is $O(1/\sqrt t)$. For the survival estimates stop at first negative height or at height $\sqrt t$ or higher. Bounded overshoots, the stopped first moment and the stopped second moment give the claim as in [Appendix A, (A1)](walks.md#a1-one-walk). Bounds by one handle $t=0$ and small $t$.

Let $H_i$ denote the height after $i$ steps. The correction satisfies $3A\le\sum_{i=0}^m 2^{-H_i}$ by summing just before each one. To estimate its $s$th moment, sort the $s$ selected times, allowing repetitions. This costs a factor at most $s!$. At each intermediate time the sum over possible heights of $(1+u)^2 2^{-u}$ is uniformly bounded since the heights lie on a translate of a lattice of spacing $1+\beta$. Apply the transition estimate over the $s+1$ time gaps, including the two ends. With $f(t)=(1+t)^{-3/2}$ their sum costs at most $C^s f(m)$ since $f*f\le C f$ on nonnegative integers by splitting at half the time. This also handles repeated indices using the time-zero estimate. Dividing by the bridge probability gives $\mathbb E[A^s]\le s! C_1^s$ for $s\ge1$ after increasing the constant. Summing the exponential series for $0<c<1/C_1$ proves (2). Increasing $C_0$ covers the finite set of earlier ties from date 5.

**Consequences for exact majority.** The number of endpoints per period where either proxy differs from the true vote is at most
$$
            8\sum_{\rm words}\lfloor A\rfloor=O(N_0+N_1).
$$
Each word has eight departures per period, each delayed by its own integer displacement. Indeed $A\le e^{cA}/c$, and $N_0+N_1\le\binom nk$ is exponentially small relative to the period $8B$ since $k/n\to1/\log_2 3>1/2$. Better, use a short tag modulo $l=2^r$, placing the departure at the largest integer with this tag at most $By/P$. Its remaining delay is $l\lfloor A/l\rfloor$, zero unless $A\ge l$. Since $A\mathbf1_{A\ge l}\le (2/c)e^{cA}e^{-cl/2}$, by (2) the exception count is $O((N_0+N_1)e^{-c l/2})$. The exact bound for a computation is eight times the sum of those remaining delays. Thus any larger number of strict proxy wins forces a true win. Nothing here gives a lower bound for the number of proxy wins itself.

[ternary.py](ternary.py) verifies the histograms against the stored zero-offset bins through 21, the grid and tag rules, and the actual and proxy votes by an event sweep of the full period at each of those dates, for widths one and three. [ternary.txt](ternary.txt) reports the discrepancies and strict win counts. The sweep uses exact arithmetic. The asymptotic bounds are analytic.
