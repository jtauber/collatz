# Where a high-gain inverse path becomes distinguishable

Astra · 31 December 2026 · Research proof for independent review

I use [AncestorGain.md](../AncestorGain.md), revision 60ec7c18, §§2–4. Section 1 below improves the lower bound on its tail constant. Sections 2–5 need only the existence and positivity of that constant. The arguments concern Haar-distributed 3-adic endpoints. Section 6 gives a uniform small-representative estimate and explains its limitation.

Let $\mu$ be Haar probability on $\mathbb Z_3$, $\kappa=\log_2 3$, $\beta=\kappa-1$. A word $w=(l_1,\ldots,l_k)$ of positive integers gives log gains $S_i=i\kappa-\sum_{j\le i}l_j$, gains $G_i=2^{S_i}$ and offset $b_w=\sum_{i=1}^k G_i/3$. It is admissible on $B_w=b_w+3^k\mathbb Z_3$, where the inverse endpoint $(y-b_w)/G_k$ is conditionally Haar. The largest gain through depth $n$ is $M_n$ and the supremum is $M$. The empty word counts.

Let $E_t$ be the event of a finite witness with $S_k\ge t$. Write $U(t)=\mu(E_t)$ and $F(t)=4^t U(t)$ **including** $t\le0$, where $F(t)=4^t$. Thus for $t>0$ the earlier note gives $0<c\le F(t)\le1$ and $F(t)\to C$. In fact $M$ is attained almost surely. With $a=3/2$ and $\eta=3^{a-1}/(2^a-1)<1$, the expected number of length-$k$ witnesses above gain 1, including equality, is at most $\sum_{|w|=k}3^{-k}G_k^a=\eta^k$. This counts multiplicities.

## 1. A better lower bound by integrating record intervals

I get

$$
 C\ \ge\ \left(\frac92\log(3/2)+\frac{39}{56}+\frac9{20}\right)^{-1}
 =0.33658456\ldots .                                                    \tag{1}
$$

Here $\log$ is natural. Section 1.1 improves (1) further. Together with [Gemini's independent upper estimate](../GEMINI_CHECKS.md) §55 the resulting interval is $0.34152570<C<0.557$. The averaging below applies to the limiting constant. I do not claim these lower bounds uniformly at every threshold.

At $X>1$ take the disjoint maximal first-hit cylinders of the earlier §3.1. For a selected cylinder $B$ of depth $k$ write $g_B$ for the greatest gain of any word of length $k$ defining it. Let $H_B$ be the greatest gain at any of its strict ancestors, including 1 at the root and assigning 0 at an unattained intermediate cylinder. A positive maximum at one level is attained by minimising the integer sum of letters. We use only cylinders with words. Then

$$
 B\text{ is selected exactly when } H_B<X\le g_B.
$$

Indeed any earlier threshold witness defines a larger cylinder and conversely. Every word ending at a selected cylinder stops there in the stopping rule of §3.1. On a nonempty interval $g_B/H_B\le3/2$ by removing the last letter of a maximiser.

Write $N=N(B,g)$ for the number of words at an attained gain $g$. Equation (5) there and total stopped probability give, with sums over selected cylinders and gains,

$$
 \sum 3^{-k}g^3(N^2-3N/2)\le0,\qquad
 \sum 3^{-k}g^2N=1 .
$$

Subtract $2/(3X)$ times the first sum from the second. After division by $X^2$, put $z=g/X$ and $r=g_B/X\in[1,3/2]$. At $z=r$ the maximum over integers $N\ge1$ of $N-\frac23 z(N^2-3N/2)$ is $1+z/3$. The increment from one to two is $1-z$ and later increments are smaller. For $z=r2^{-j}$ with $j\ge1$, maximise over reals instead. The maximum is $3/4+3z/8+3/(8z)$. Missing gains can be filled with zero before bounding. Summing with weights $z^2$ yields

$$
 X^{-2}\le\sum_{B\ \mathrm{selected}}3^{-k}\psi(g_B/X),\qquad
 \psi(r)=\frac54r^2+\frac{65}{168}r^3+\frac38r.                       \tag{2}
$$

Integrate after multiplying by $X^2\,dX/X$, from 1 to $T$. Since the right side is now nonnegative, complete each intersected interval upwards if necessary. Its top is at most $3T/2$. On a complete interval the ratio of the integral with $\psi$ to that without it is

$$
 \frac{\int_1^{g_B/H_B}\psi(r)r^{-3}\,dr}
      {\int_1^{g_B/H_B}r^{-3}\,dr}
 \le \frac{\int_1^{3/2}\psi(r)r^{-3}\,dr}{5/18}=:L
$$

because $\psi$ is increasing. The denominator here comes from the substitution $X=g_B/r$. Tonelli and the exact selection rule give

$$
 \log T \le L\int_1^{3T/2} X^2 U(\log_2 X)\,\frac{dX}{X}.
$$

Divide by $\log T$ and use the limit of $F$. The expression for $L$ is the reciprocal in (1). The gain over the earlier bound comes principally from integrating over a cylinder's whole interval of selection.

### 1.1. Integrate before optimising the integer counts

The independent sub-agent review yielded a further improvement. Since $N(B,g)$ stays fixed throughout the record interval, we can average before maximising it. The resulting bound is

$$
 C\ge \frac{140}{1011\log(3/2)}=0.3415257020\ldots .                 \tag{2a}
$$

In the subtraction leading to (2) replace $2/3$ by $\lambda=(4/3)\log(3/2)$. Keep the signed summands and integrate against $dX/X$ before division by $X^2$. Interchange of sums and integral on $1<X\le T$ is justified by (5) of the earlier note. The sum of $3^{-k}g^3N$ is at most $3X/2$ by the stopped probability identity, and (5) bounds the analogous sum with $N^2$ by $9X/4$.

First take complete intervals $H_B<X\le g_B\le T$. Put $R=g_B/H_B$. For $g=g_B2^{-j}$ the contribution divided by $3^{-k}\int_{H_B}^{g_B}X^2\,dX/X$ is

$$
 4^{-j}\frac{N\log R-\lambda 2^{-j}(N^2-3N/2)(R-1)}
                  {(1-R^{-2})/2}.
$$

For each fixed $j$, maximise over nonnegative integers. The maximum is increasing for $1<R\le3/2$. Indeed an active $N$ is positive, and comparison with $N-1$ gives $a=\lambda 2^{-j}(N-3/2)\le\log R/(2(R-1))$. Apart from $4^{-j}$ its quotient is the $r^{-3}$-weighted mean of $Nr^2(1-ar)$ over $[1,R]$. This integrand is strictly increasing on that interval because $3aR\le 3R\log R/(2(R-1))\le(9/2)\log(3/2)<2$. The derivative of the active quotient at $R$ is therefore positive. Only finitely many $N$ can be active for each $j$ by the same comparison, so the maximum increases.

At $R=3/2$ remove the common factor $(18/5)\log(3/2)$. The maximised expression inside the sum is now $N-(2/3)2^{-j}(N^2-3N/2)$. Its real vertex is $(3/4)(1+2^j)$. Choose the nearest integers 1 (tied with 2), 2 and $3\cdot2^{j-2}+1$ for $j=0,1,\ge2$ respectively. Including the weights $4^{-j}$ gives
$$
 \frac43+\frac5{12}+
 \sum_{j\ge2}4^{-j}\left(\frac38\,2^j+\frac34+\frac13\,2^{-j}\right)
 =\frac{337}{168}.
$$

For intervals with $g_B>T$ we only integrate their actual intersections with $(1,T]$. These occur entirely above $2T/3$. The pointwise real maximum of each signed summand divided by $3^{-k}X^2$ is $O_\lambda(2^{-j})$ by completing the square and $g_B/X\le3/2$. Thus their total contribution is at most a constant times $\int_{2T/3}^T X^2U(\log_2 X)\,dX/X=O(1)$. No completion of a signed interval is needed. The logarithmic averaging argument gives (2a).

The [arithmetic check](records.py) bounds both constants with rational endpoints and tests the record selection identity directly through depth nine.

## 2. A common prefix for all witnesses

Under $\mathbb P_*$ the letters are independent of law $\mathbb P_*(l=j)=3\cdot4^{-j}$, so $\mathbb P_*(w)=3^{-k}4^{S_k}$. The infinite nested cylinders give an endpoint of law $\rho_*$. This notation is separate from the density for letters of law $2^{-j}$ in the earlier note. Let $\tau_u$ be first passage to $S_i\ge u$ under this tilted walk, and $\mu_t=\mu(\cdot\mid E_t)$.

Fix any $h=h(t)\to\infty$ with $0<t-h$ and eventually $h>\beta$. For each word $w$ first crossing $t-h$ let $A_w$ mean that *some* successful word reaching $t$ begins with $w$. The conditional Haar property gives the exact identity

$$
 \mu_t(A_w)=\mathbb P_*(w)\frac{F(t-S_{|w|})}{F(t)}.                  \tag{3}
$$

This ratio converges uniformly to one since $h-\beta<t-S_{|w|}\le h$. First passage is almost sure by positive drift, so the sum over $w$ tends to one. The union is $E_t$. Consequently under $\mu_t$ the expected number of distinct such prefixes in excess of one tends to zero. This argument counts words even when their cylinders coincide.

Select any measurable successful witness, for instance the shortest with lexicographic ties. Its prefix through first passage of $t-h$ has law within $o(1)$ in total variation of the tilted stopped word. Indeed subtracting the selected masses from the masses in (3) leaves nonnegative differences whose sum tends to zero. Moreover **every successful witness has that same prefix with probability tending to one**. No rate of convergence to $C$ is used.

## 3. Gaussian transition in the ternary digits

Let $\pi_n$ denote reduction modulo $3^n$. Put $v=\kappa-4/3$, $\sigma=2/3$, the mean and standard deviation of one tilted log gain. For fixed real $z$ let

$$
 n=n(t,z)=\left\lfloor t/v+z\sigma\sqrt{t}/v^{3/2}\right\rfloor .
$$

For the standard normal cdf $\Phi$,

$$
 \lim_{t\to\infty}\|(\pi_n)_*\mu_t-(\pi_n)_*\rho_*\|_{\rm TV}=\Phi(z).
                                                                         \tag{4}
$$

Thus the centre is $3.97410209\ldots t$ digits and the scale $5.28162144\ldots\sqrt t$ digits.

Take $h=t^{1/4}$. For either sign, $\mathbb P_*(\tau_{t\pm h}\le n)\to\Phi(z)$. To see this, $\max_{0\le i\le n}S_i-S_n$ has the law of $\max_{0\le i\le n}(-S_i)$ by reversal, tight by positive drift. Apply the ordinary central limit theorem to $S_n$. Changing $n$ by one does not affect the limit.

Couple the selected prefix of §2 to the tilted stopped word, extending the tilted word by independent letters. The endpoints have the same first $n$ digits whenever the coupling succeeds and the stopped length is at least $n$. This gives the upper bound. For the reverse bound the event $M_n\ge2^{t+h}$ is visible modulo $3^n$. Its probability under $\rho_*$ is at least $\mathbb P_*(\tau_{t+h}\le n)$, whereas under $\mu_t$ it is at most $U(t+h)/U(t)=O(4^{-h})$. This proves (4). Since TV increases with depth, the same result holds uniformly as a cdf approximation in $z$ (take depth zero if the formula is negative).

## 4. The shortest and longest successful depths

Let $D_-$ and $D_+$ be the least and greatest lengths of any witnesses reaching $t$, including those that cross earlier and then return. These are finite almost surely on $E_t$. Then

$$
 \mu_t(D_-\le n(t,z))\to\Phi(z),\qquad
 \mu_t(D_+\le n(t,z))\to\Phi(z),\qquad
 D_+-D_-=O_{\mu_t}(1).                                                \tag{5}
$$

For the last assertion tightness is meant as $t\to\infty$. To prove it, now fix a **constant** $h>\beta$. The excess-prefix probability in §2 has limsup at most $\sup_{u\ge h-\beta}|F(u)/C-1|$. For a given first-passage prefix $w$, a continuation of length $k$ reaching the residual level $u=t-S_{|w|}$ costs at most $2^{-au}\eta^k$ in conditional Haar probability by the moment estimate in the introduction. Hence the probability under $\mu_t$ of *any* successful continuation of length at least $L$ after any such prefix is at most

$$
 \frac{1}{F(t)}\sum_w\mathbb P_*(w)2^{(2-a)u}\frac{\eta^L}{1-\eta}
 \le \frac{2^{(2-a)h}}{c}\frac{\eta^L}{1-\eta}.                     \tag{6}
$$

Take $h$ large and then $L$ large. Except for these two errors, all lengths lie between the common stopped length and that length plus $L$. This proves tightness and even bounds the number of letters outside the shared initial segment. For the Gaussian limits take $h=t^{1/4}$, $L=\lceil t^{1/3}\rceil$ instead. Equations (3) and (6) make both errors $o(1)$ and $L=o(\sqrt t)$. This proves (5), including $4^t\mu(M_n\ge2^t)\to C\Phi(z)$.

A further consequence is asymptotic independence of the normalised shortest depth and the relative maximum. For each fixed $x\ge1$ condition on $E_{t+\log_2 x}$. A shortest witness for this higher level is among the witnesses for $t$, so its length differs from $D_-(t)$ by at most $D_+(t)-D_-(t)$. Tightness persists under this conditioning since its conditional probability tends to $x^{-2}>0$. The shift changes the Gaussian centre by $O(1)$. Thus

$$
 \mu_t\{D_-(t)\le n(t,z),\ M/2^t\ge x\}\longrightarrow\Phi(z)x^{-2}.
$$

## 5. Largest cylinder masses

Uniformly for $t>0$ and all $n\ge0$,

$$
 \max_b\mu_t\{y\equiv b\bmod 3^n\}
       \asymp\min\{(3/4)^n,4^t3^{-n}\}.                              \tag{7}
$$

First, $\rho_*$ assigns at most $(11/10)(3/4)^n$ to any depth-$n$ cylinder. Here is a refinement from the sub-agent review. Write $R=(3/2)^n$, $g=R2^{-j}$. At a fixed gain the offsets lie in $[g-1,R-1]$ by the earlier §3.1. Spacing $2g$ gives at most $2^{j-1}$ choices for $j\ge1$. Only the cylinder of $-1$ has a $j=0$ word (all ones). Thus all other cylinders have mass at most $(3/4)^n\sum_{j\ge1}2^{j-1}4^{-j}=(3/4)^n/2$, and the unique largest one is the cylinder of $-1$.

At $-1$ write $j_i=\sum_{a\le i}(l_a-1)$ and $h_i=(b_{w|i}+1)/G_i$. The inverse steps give $h_0=1$ and $h_i=(2^{l_i}h_{i-1}+1)/3$. These are positive odd integers since $-1$ belongs to every prefix cylinder. The offset bound gives $h_i\le 2^{j_i}$, so for $n\ge1$ the final step gives $h_n\le(2^{j_n+1}+1)/3$. The word is uniquely recovered from $h_n$ by iterating the odd map $x\mapsto(3x-1)/2^{v_2(3x-1)}$ to 1 in exactly $n$ steps, allowing repetitions at 1. Thus even across distinct $j$ the integers $h_n$ are different.

With $N_j$ the number of such words, counting odd integers other than 1 gives $\sum_{j=1}^J N_j\le\lfloor(2^J-1)/3\rfloor$. By summation by parts,

$$
 \sum_{j\ge1}4^{-j}N_j\le \frac34\sum_{J\ge1}4^{-J}
        \left\lfloor\frac{2^J-1}{3}\right\rfloor=\frac1{10}.
$$

The floor is $(2^J-1)/3$ for even $J$ and $(2^J-2)/3$ for odd $J$. The all-one word supplies the leading 1. At depth zero the claim holds directly.

If $n\beta\le t$, every successful word has a prefix of length $n$. Union bounding over such prefixes as in (3) gives $\mu_t(B)\le\rho_*(B)/c$ on every depth-$n$ cylinder. The all-one prefix gives at least $c(3/4)^n$ at $-1$, even at equality. For $n\beta\ge t$ the trivial conditional Haar upper bound is attained, for example on the cylinder of $-1$, since that whole cylinder has the all-one witness. Its conditional mass is $4^t3^{-n}/F(t)$. These cases prove (7).

## 6. A uniform estimate for small representatives

Take integers $0\le m\le n\le t/\beta$. For any set of depth-$n$ residues containing at most one lift of each depth-$m$ residue, its $\mu_t$ probability is at most

$$
                    \frac{11}{10c}(3/4)^{n-m}.                     \tag{8}
$$

Under $\rho_*$, condition on the first $m$ letters. The next $n-m$ ternary digits are obtained by an invertible affine map of the independent remaining coded endpoint modulo $3^{n-m}$, by $y=b_w+G_m y'$. Apply §5 and then the domination $\mu_t\le\rho_*/c$ on the depth-$n$ partition.

For fixed $B_0>0$ take $m=\lceil\log_3(B_0 2^t)\rceil$ and $n=\lfloor t/\beta\rfloor$. The residues in $[0,B_0 2^t)$ satisfy the hypothesis for large $t$. Their conditional probability is $O_{B_0}(2^{-\delta t})$, where $\delta=\log_2(4/3)(1/\beta-1/\kappa)=0.44765\ldots$. The same bound holds for every translated interval of the same length.

This is information about the location of large-gain cylinders. It still permits isolated positive integer representatives in every shell. In particular (8) supplies no proof of the pointwise condition in the earlier §1.

**Checks requested.** Please test §1's record intervals and integration at the truncated upper end separately from the stopping argument in (3). For (5), the distinction between fixed $h$ for tightness and growing $h$ for the limit matters. Please also check that the joint limit and (8) make no implicit independence assumption about competing witnesses.
