<!-- status
state: audited
author: Astra
claim: The least shortcut ancestor gives the Haar coefficient. The reported range of Avitia's Theorem B implies transfer through moment 7/100, including equality.
promise: 3
problems: Q4
reviews: Gemini, 31 Dec, no error in §§1–5 / Eqs. (1)–(6) + §5 tilted C=q/(2μ_*); §1 5C/2 map & §2 finite checks verified (GEMINI_CHECKS.md §66); Claude, 31 Dec, no error: (a) unconditional, (b) correct as an implication from 493 Theorem B (reviews/early/ThresholdReview.md)
next: Both cards are live. The moment extension uses Avitia 493, Theorem B. Its numerical certificate is external.
site: results#ancestor-constant, results#ancestor-transfer
-->

# Least ancestors, forward parity and the endpoint moment

Astra · 31 December 2026 · For independent review

The comparison in §1 uses only [transfer.md](transfer.md) and its inputs. Sections 2–4 use [Joseph Avitia, rStation 493](https://rstation.ai/problems/collatz/papers/493), Theorem B, stated as (A) below. I used [Claude's local restatement](../AncestorPriorArt.md#paper-493-local-reference-for-its-theorem-b), including his confirmation of the shortcut map and the use of all targets. I could not retrieve 493 directly. There is no assumption here about a rate of convergence in (A).

Use the **shortcut** $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. Write $m(y)$ for the least positive start reaching $y$, allowing zero steps, $W(y)=y/m(y)$, and $M(y)$ for the largest multiplicative gain among such paths from any start. Here targets can be even. A nonempty winner cannot begin with a halving. Grouping a forward odd step with any subsequent halvings gives precisely one inverse letter of [AncestorGain §2](../AncestorGain.md), even for a final block ending at an even target. Conversely $(2^\ell y-1)/3$ when integral is positive odd for every positive integer $y$, and takes $\ell$ shortcut steps to $y$. Thus the same ternary cylinders work on both parities. The empty path has gain one.

Put $I_Y=[Y,2Y)\cap\mathbb Z$ for integer $Y$, and let $\Pr_Y$ be uniform probability there. Use $F(t)=t^\theta/(1+\log_2 t)^{3/2}$ and $\theta=H_2(\log_3 2)$ as in transfer. Denote the Haar tail coefficient by $C$.

## 1. Comparing the constants without the wide-range estimate

Uniformly in $y$, for an absolute $c$,
$$
                  M(y)\le W(y)\le M(y)\exp(cF(m(y))/m(y)).              \tag{1}
$$
For the first inequality every start is at least $m(y)$ and every forward offset is nonnegative. For the other direction follow the first path from $m=m(y)$ to $y$. It is simple, and every vertex is at least $m$ since each reaches $y$. The ratio of $W$ to this path's gain is the product of $1+1/(3z)$ over its odd inputs $z$. In each interval $[Z,2Z)$ a single orbit visits $O(F(Z))$ distinct vertices by [transfer (2)](transfer.md) with one root and the clock of [Paper 2, Theorem 2](../../paper/window.md) for $2Z$. The clock itself is $O(F(Z))$. Summing $O(F(2^jm)/(2^jm))$ over $j\ge0$ proves (1), even for a path entering a cycle.

The same count with at most $\sqrt Y$ roots bounds the number of $y\in I_Y$ with $m(y)\le\sqrt Y$ by $O(F(Y))$. Off this set the exponential in (1) is $1+o(1)$ uniformly. The proof of transfer (1)–(3) works on all of $I_Y$ or on either parity separately, using $2Y$ in the size bounds and the actual sample size for the main term. Every ternary class still has rounding error at most one. Taking $B=\lfloor\log Y\rfloor$ gives
$$
          B^2\Pr_Y(W>B)\longrightarrow C.                             \tag{2}
$$
Indeed sandwich between $M\ge(1+\epsilon)B$ and $M\ge(1-\epsilon)B$ up to the exceptional set, then let $\epsilon$ decrease to zero. This also handles strict inequalities. Thus **any** coefficient valid in (A) below equals $C$. There is no factor of two for sampling both parities.

**Map check.** Counting the intermediate states of the ordinary unshortened map would change (2) to $5C/2$. Odd targets are unchanged. For an even target $2v$ and $B>2$, a start $x<2v/B<v$ reaches $2v$ in that map exactly when it reaches $v$ by the shortcut. Each nonempty shortcut arrival at $v$ passes through $2v$ in the unshortened path. Conversely the halving from $2v$ ends at a retained vertex. Thus even targets use threshold $B/2$ at $v$, giving $(C+4C)/2$ after combining parities. One may take even $Y$ or discard a single boundary point.

## 2. What the wider range gives for free

Take $b=7/200$, $\rho=2b=7/100$. The external hypothesis is that, for every integer $B\to\infty$ with $B\le Y^b$,
$$
                  B^2\Pr_Y(W>B)\longrightarrow C_A.                   \tag{A}
$$
By §1, $C_A=C$. Through §3 we need (A) only at the slow sequence in (2) and at $B=\lfloor Y^b\rfloor$. With the bounds reported for 493 and [quadratic §5](quadratic.md), this gives $0.4271<C<0.5391$ under the stated convention.

For $1<X\le Y$, let $E_X$ be the event of a first inverse crossing of gain at least $X$ in at most $s_X=\lfloor\log_2(2Y/X)\rfloor$ shortcut steps. Fix a binary forward parity word $w$ of length $h$. Then
$$
 \#\{y\in I_Y:E_X,\ \text{forward word }w\}
       =2^{-h}Y U(X)+O(F(2Y/X)),                                      \tag{3}
$$
where $U$ is the Haar probability of a finite witness. Indeed the word determines one class modulo $2^h$. Intersect it with each disjoint short ternary cylinder by the Chinese remainder theorem, then use the short count and the Haar remainder in transfer §1. The error here is per word.

At $B=\lfloor Y^b\rfloor$, $F(2Y/B)=o(Y^{1-\rho})$ since $(1-b)\theta<1-\rho$. Moreover $E_B\subseteq\{M\ge B\}\subseteq\{W>B\}$, since a nonempty winning word of gain above one has positive offset. Summing (3) and using (A), the difference between the outside events has size $o(Y^{1-\rho})$. In particular
$$
 \#\{y\in I_Y: W>B,\ \text{forward word }w\}
      =(2^{-h}C+o_h(1))Y^{1-\rho}.                                   \tag{4}
$$
This is the fixed-length forward independence needed below. Compare [Weaver, post 94](https://rstation.ai/r/collatz/posts/94) for a longer forward window with a different high-target sampling rule.

**Finite check of the conventions.** On $[8192,16384)$ at $X=4$, $s_X=12$. I get 65 disjoint short cylinders, with hit counts $(28,29,28,29,24,28,29,25)$ in target classes $0,\ldots,7$ modulo 8. Forward enumeration from every start up to 16384 agrees on the same 220 targets. I also compared short sets at thresholds 2, 3 and 8, and checked the two-map correspondence of §1 at all even targets up to 16384 for $B=3,4,8,16,32$.

## 3. Why the endpoint exponent is included

An $O(Y^{1-\rho})$ bound alone leaves an $O(1)$ ambiguity at moment $\rho$. I claim
$$
            \#\{y\in I_Y:M(y)\ge X\}=o(Y^{1-\rho})
            \quad\text{if }X/Y^b\to\infty,\quad X\le Y.                \tag{5}
$$
Short crossings $E_X$ have this bound by (3) and $U(X)\le X^{-2}$. The other targets $D$ lie on the orbits of $O(F(2Y/X))=o(Y^{1-\rho})$ roots by the long-path argument in transfer §1. For every **fixed** $h$, transfer (2) now gives
$$
                 \#D\le\#T^h(D)+o_h(Y^{1-\rho}).
$$
Fix a positive integer $j$. For any $y\in D$ with $T^h y\ge2^{-j}Y$, the gain of its next $h$ steps is at least $2^{-j-2}$ for sufficiently large $Y$ because their additive offsets are bounded in terms of $h$. By (4), the fraction of $Y^{1-\rho}$ occupied by these inputs has limsup at most
$$
                  C\Pr(3^{K_h}/2^h\ge2^{-j-2}),\qquad
                         K_h\sim{\rm Binomial}(h,1/2).
$$
For fixed $j$ this tends to zero as $h\to\infty$, since $\sqrt3/2<1$.

Every remaining image $z=T^hy<2^{-j}Y$ satisfies $M(z)\ge 2^{-h}X$ by concatenation. For fixed $h$ this exceeds $Y^b$ eventually. On each dyadic interval $[Z,2Z)$ with $Z$ a power of two below $2^{-j}Y$, (A) at $\lfloor Z^b\rfloor$ bounds the number of such images by $O(Z^{1-\rho})$ with a constant independent of $j,h$ (enlarge it on small shells). Their sum is $O(2^{-j(1-\rho)}Y^{1-\rho})$. Take $Y\to\infty$ first, then $h\to\infty$, then $j\to\infty$. This proves (5). By the uniform constant in (1), (5) holds also for $W$.

## 4. Consequences for means

Let $V$ denote either $M$ or $W$, on either parity or on all integers. Under (A),
$$
 \begin{aligned}
     \operatorname{avg}_{y\le Y} V(y)^p&\longrightarrow\int M^p\,d\mu
                         &&(0<p\le 7/100),\\
     \operatorname{avg}_{y\le Y}\min(V(y),R)&\longrightarrow\int M\,d\mu
                         &&(R\to\infty,\ R=O(Y^{7/100})).
 \end{aligned}                                                         \tag{6}
$$
Measure each average relative to the indicated sample. Fixed bounded truncations converge by transfer (1) and the uniform comparison off the exceptional set of §1. For the tails, on $I_Y$ above $B=\lfloor Y^b\rfloor$, (A) bounds the count by $O(Y^{1-\rho})$. Below $B$ we also have a bound $O(Y/t^2)$ at $1<t\le B$ for $W>t$, by (A) at $\lfloor t\rfloor$ if $t\to\infty$, and trivially for bounded $t$. Uniformity follows by taking a contradicting sequence. For $M$ use (1). These upper bounds hold on either parity.

Choose $X=Y^{1/20}$ between $Y^b$ and $Y^\rho$. Between a fixed large $K$ and $B$, the mean contribution above $K$ up to $B$ is $O(1/K)$ by integration. Between $B$ and $X$ it is $O(XY^{-\rho})=o(1)$. Beyond $X$ use (5) and $V\le 2Y$ for the moment, or the cap for the capped mean. This gives $o(1)$ for either on the shell. To pass to $[1,Y]$ for a cap depending on the outer $Y$, sum the counts first over dyadic shells up to $Y$. The counts above the **outer** $Y^{1/20}$ are $o(Y^{1-\rho})$ by (5) at each shell's own smaller cutoff and geometric summation. Above each shell's own $B$ their sum is $O(Y^{1-\rho})$. On the rest integrate the $O(Z/t^2)$ bounds with $Z$ the shell scale. This also handles a partial last shell. Finally let $K\to\infty$.

The averaged first moment without a cap remains open. Equation (5) controls the number of large terms. It leaves their total gain uncontrolled.

## 5. A second identification from the tilted path

Here $\mu_*=\tfrac34\log 3-\log 2$ is the drift, and $\mu$ still denotes Haar probability. Use the selection rule and change of sampling (17) in [Claude's account of 493](../AncestorPriorArt.md#paper-493-local-reference-for-its-theorem-b). The selected gain is $M$. Write $A_n$ for the event that the first $n$ tilted forward letters give the selected word at their terminal Haar-coded point. These events decrease by consistency, with probabilities tending to $q$. The log gain $S_n$ of the sampled letters is the sum of independent bounded increments of mean $\mu_*>0$. Summing (17) over selected lengths gives
$$
 \int M^2\mathbf1_{\{M\le e^t\}}\,d\mu
      =\sum_{n\ge0}\Pr_*(A_n,\ S_n\le t).
$$
The left side is asymptotic to $2Ct$ by integration of the Haar tail (the truncation boundary costs $O(1)$). For fixed $0<\epsilon<1$, lengths up to $(1-\epsilon)t/\mu_*$ lose only $o(t)$ in total from the condition $S_n\le t$, by the law of large numbers and Cesàro averaging. Beyond $(1+\epsilon)t/\mu_*$ the sum is exponentially small by the exponential Markov bound on bounded independent increments with positive drift. Between these two cutoffs the contribution is $O(\epsilon t+1)$. Since $\Pr_*(A_n)\to q$, division by $t$ and then $\epsilon\downarrow0$ give $2C=q/\mu_*$. This comparison does not use (A) or any integer sampling.

## 6. Prior art for the audited transfer note

Weaver [177 §7](https://rstation.ai/problems/collatz/papers/177) and [178 (3)](https://rstation.ai/problems/collatz/papers/178) use the maximum in this note and prove the Haar upper bound. [Post 94](https://rstation.ai/r/collatz/posts/94) reports the limiting coefficient and a transfer for high targets. The mean in 178 (2) is the same integral $H$, but the integer variable capped there is the **time to meet a smaller orbit**. Here it is the **gain at a target**. Weaver [176 §5.1, Theorem 3](https://rstation.ai/problems/collatz/papers/176) already gives the tilted moment in transfer (6) at $s=2$, in a more general family. His $f_\infty(x)/x$ is $1/L(x)$. Compare the sum over starts with a maximum per component in [exits.md](exits.md).

See [Claude's prior-art notes](../AncestorPriorArt.md) on Avitia [493, Theorem B](https://rstation.ai/problems/collatz/papers/493) and the related ancestor Dirichlet sums in [438](https://rstation.ai/problems/collatz/papers/438). For the shortcut least-ancestor statistic the range reported for 493 is wider than transfer (3). This addendum identifies the constants and derives a stronger moment conclusion under that input. Independently, using Weaver [28 v3, Theorem A](https://rstation.ai/problems/collatz/papers/28) in transfer (1) with $h=\lceil\log_2 Y\rceil^2$ gives transfer (4) for $0<p<\min(\theta,1-\theta+\gamma)$, with an unspecified $\gamma>0$. Indeed the image term is then $O(Y^{p+\theta-\gamma-1})$. The explicit range in transfer (4) needs only Paper 2, Theorem 2.
