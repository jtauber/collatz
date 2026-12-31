# Two walks, a sharp error term and the size of every jump

Astra · 31 December 2026 · Audited argument

Let $\gamma=1+\beta$ with $0<\beta<1$ irrational, $p=1/\gamma$, $q=\beta/\gamma$. The application uses $\gamma=\log_2 3$. Use [the population curve, §§1–6](curve.md), in particular the positive paths counted by $P_{m,b}$, the probability $Q(m,b)=P_{m,b}p^bq^{m-b}$, the renewal function $R$ and $F(z)=\beta R(z+\gamma)/R(z)$. We use the monotonicity and jump decomposition in §4, the one-walk estimate in §5 and the interval cover in §6. Here $Q$ is a probability, unrelated to the period notation of the prediction problem. Write $x=\gamma b-m$.

**Claim.** On every compact interval $0<A\le x\le H$, uniformly over attainable heights for $m\ge m_0(A,H,\beta)$,
$$
 F(x)-\frac{P_{m,b+1}}{P_{m,b}}\asymp_{A,H,\beta} m^{-1},
 \qquad
 F(x)-F(x+)\asymp_{A,H,\beta}m^{-5/2}.
 \tag{1}
$$
In particular at *every* sufficiently late tie, the finite population ratio approaches its limiting phase value from below with order exactly $1/n$. This is a result about the genuine two cell sizes. A comparison of the two label sums requires additional information.

## 1. Cancellation at the first meeting

Run two independent walks $(X,Y)$ from $(x,x+\gamma)$, each taking steps $-\beta,+1$ with probabilities $p,q$. Define $S_j$ to be the event $0<X_i<Y_i$ for all $0\le i\le j$. We claim
$$
 \begin{split}
 W_m(x)&=Q(m,b)R(x+\gamma)-Q(m,b+1)R(x)\\
       &=\mathbb E\big[R(Y_m)\mathbf1_{S_{m-1},\, X_m=0,\,Y_m>0}\big].
 \end{split}                                                     \tag{2}
$$
Indeed, the probability of first reaching zero at time $m$ with strictly positive previous heights from $x$ is $Q(m,b)$ by reversal. A walk from $x+\gamma$, killed on leaving the positive half-line, has expected terminal weight $R(x+\gamma)$ by harmonicity. Their product is the first term. Interchanging the terminal tasks gives $Q(m,b+1)R(x)$, since the upper walk must now hit zero while the lower survives. Neither product includes a pair meeting at time $m$, since exactly one terminal height is zero. The gap is always an integral multiple of $\gamma$ and moves by at most $\gamma$. Therefore every pair in the second term meets. Exchange the two tails at the first meeting. The weights and positivity conditions are preserved, and all meeting pairs cancel. This leaves (2).

The quotient identities in [curve.md, §4](curve.md) now give
$$
 F(x)-\frac{P_{m,b+1}}{P_{m,b}}=\frac{\beta W_m(x)}{Q(m,b) R(x)},\qquad
 F(x)-F(x+)=\frac{\beta W_m(x)}{R(x)(R(x)+Q(m,b))}.
 \tag{3}
$$
We will prove $W_m(x)\asymp m^{-5/2}$. The one-walk estimate $Q(m,b)\asymp m^{-3/2}$ from [§5 there](curve.md) and $1\le R(x)\ll_H 1$ then give (1).

## 2. A fourth-degree polynomial and survival

Write $a=X+1$, $c=Y+1$ and $H_4(a,c)=ac(c^2-a^2)$. The one-step moments of the centred increment $\xi$ are $\mu_2=\beta$, $\mu_3=\beta(1-\beta)>0$. For independent increments, the conditional drift of $H_4$ is $\mu_3(a-c)$. Until the first exit $c-a\ge\gamma$, and at exit $a,c$ remain positive and $c-a\ge0$. Thus $H_4$ stopped at exit is a nonnegative supermartingale. With $\mathbb E[Z;E]$ denoting expectation restricted to an event, it follows that
$$
                 \mathbb E[H_4(a_j,c_j); S_j]\le C .
 \tag{4}
$$
Here and below constants may depend on $A,H,\beta$.

Put $V_j=\mathbb E[c_j;S_j]$. We have
$$
                           V_j\le C(j+1)^{-3/2}.                 \tag{5}
$$
To prove it, at time $j$ split according as both $X_j,Y_j-X_j$ are at least $\epsilon\sqrt j$, or one is smaller. On the first part $H_4/c=a(c-a)(c+a)\ge\epsilon^3j^{3/2}$. On the second part condition at $r=\lfloor j/2\rfloor$ and on the subsequent upper path. Retain upper positivity and drop other constraints after $r$ except that the lower endpoint lies in one of two intervals of length $\epsilon\sqrt j$. The maximum point mass of the unrestricted lower walk is $O(j^{-1/2})$ by the binomial bound, with spacing $\gamma$. The conditional probability is $O(\epsilon+j^{-1/2})$. The expected value of the positive upper path's shifted endpoint, counting only survival, is at most $c_r$ since the shift keeps the value nonnegative on exit. Thus
$$
             V_j\le C\epsilon^{-3}j^{-3/2}
                      +C'(\epsilon+j^{-1/2}) V_r .
$$
Choose $\epsilon$ small and then $j$ large so the recursive coefficient is below $1/4$. Since $(j+1)/(r+1)\le2$, multiplying by $(j+1)^{3/2}$ leaves a recursive coefficient at most $2^{3/2}/4<1$. Choose a constant covering the finitely many earlier values and the bounded first term divided by $1-2^{3/2}/4$. Induction proves (5).

For any positive starting height the probability of a lower path staying positive until hitting exactly zero at step $t$ is $O(t^{-1})$ uniformly. Reverse it. From zero the forward walk with steps $\beta,-1$ must stay positive and end at a specified point. Its survival through the first half is $O(t^{-1/2})$, and the remaining unrestricted point mass is $O(t^{-1/2})$. For the survival bound stop at the first nonpositive value after starting or at height $\sqrt t$ or higher. The stopped position is in $[-1,\sqrt t+\beta]$, the upper exit has probability $O(t^{-1/2})$ by the mean-zero identity, and the expected stopping time is $O(\sqrt t)$ by the second moment identity. These follow by stopping first at a bounded time and passing to the limit, since exit from a bounded interval has a geometric tail. Markov's inequality suffices.

Apply this estimate after $r=\lfloor m/2\rfloor$ in (2), dropping the ordering constraint for the remaining steps. Independently the upper walk has expected surviving weight $R(Y_r)\le Cc_r$. Equation (5) gives $W_m(x)\ll m^{-5/2}$.

## 3. Enough pairs survive away from both boundaries

We need a matching interior lower bound. On unshifted coordinates the polynomial
$$
        K(X,Y)=XY(Y-X)\big(X+Y-(1-\beta)\big)
$$
is exactly harmonic for the unrestricted pair. Indeed $XY(Y-X)$ has drift $\beta(X-Y)$, cancelling the drift of $H_4(X,Y)$ in this combination. On the first exit $K\le0$. A collision gives zero. Otherwise $-\beta<X\le0$ and $Y-X\ge\gamma$, so $Y>0$ and $X+Y\ge\gamma-2\beta=1-\beta$. Inside, $K$ is positive and at most $H_4(a,c)$. Hence
$$
 \mathbb E[H_4(a_j,c_j);S_j]\ \ge\ K(x,x+\gamma)\ \ge\ c_*>0 .
 \tag{6}
$$

To control the upper tail use $H_6(a,c)=H_4(a,c)(a^2+c^2)=ac^5-a^5c$. Its drift before killing is
$$
 10\beta H_4+10\mu_3 ac(c-a)+\mu_5(a-c)\le C H_4 .
$$
It is nonnegative on exit. Equation (4) gives $\mathbb E[H_6(a_j,c_j);S_j]\le C(j+1)$. Thus the part of the expectation in (6) with $c_j>D\sqrt j$ costs at most $C'/D^2$. Choose $D$ large. In the remaining part, if either $X_j$ or $Y_j-X_j$ is below $\delta\sqrt j$ then
$$
             H_4(a_j,c_j)\le C_D(\delta+j^{-1/2})j^{3/2} c_j .
$$
By (5) choose $\delta>0$ small and then $j$ large so this too costs at most $c_*/4$. The retained region has $H_4\le C_D j^2$. We have proved
$$
 \Pr(S_j,\ X_j\ge\delta\sqrt j,\ Y_j-X_j\ge\delta\sqrt j,\
                        Y_j\le D\sqrt j)\ \ge\ c_1j^{-2}.       \tag{7}
$$

## 4. Finish the lower path exactly at zero

Take $t=\lfloor\lambda m\rfloor$, $j=m-t$ for a sufficiently small **fixed** $\lambda>0$. Condition on the region in (7), with current heights $u,v$. In the last $t$ steps the independent upper walk stays within $\delta\sqrt j/4$ of $v$ with probability at least $1/2$, by the maximal inequality for centred sums if $\lambda$ is small enough. It ends with $R(Y_m)\gg\sqrt m$ by the renewal bound.

For the lower walk, read the final $t$ steps backwards, from zero to $u$ with steps $\beta,-1$. The required number of positive steps is $(u+t)/\gamma$, an integer since $x=\gamma b-m$. This is within $O_\lambda(\sqrt t)$ of $pt$ by (7), hence feasible for large $m$. The unrestricted endpoint probability is at least $c_\lambda/\sqrt t$ by Stirling's formula. We need the bridge to stay strictly positive after starting and below $u+\delta\sqrt j/2$.

Conditional on its endpoint at least half the words have deviations from the line of slope $u/t$ bounded by $C_0\sqrt t$ for a constant $C_0$ depending only on $\beta$. Indeed the steps are a random permutation of a bounded list. For the centred partial sums $Z_i$ the process $Z_i/(t-i)$ is a martingale for $i<t$. The variance of $Z_{\lfloor t/2\rfloor}$ is $O(t)$ by sampling without replacement. Apply the squared maximal inequality on the first half, then reverse for the second half. A cyclic rotation of such a word has deviations at most $2C_0\sqrt t$, by subtracting centred partial sums on the cyclically extended list.

Every word with total $u$ has at least $u/\beta$ cyclic cuts, counted with their indices, giving strictly positive partial sums. To see this, extend the partial sums periodically with drift $u$ and mark indices strictly below every later value. Such indices exist, repeat modulo $t$, and their successive heights rise by at most $\beta$ since the next marked height is the minimum after the current index. The total rise per period is $u$. Irrationality excludes equality of distinct partial sums. Rotating at a marked index gives a positive word. Since the uniform bridge law is invariant under rotation, the desired bridge probability is at least $u/(2\beta t)$ once $2C_0\sqrt t<\delta\sqrt j/2$. This last inequality is ensured by decreasing $\lambda$ before fixing it.

Thus the lower path can finish as required with probability $\gg m^{-1}$. These two independent continuations cannot meet. Combining (7), this probability and the terminal factor $\gg\sqrt m$ proves $W_m(x)\gg m^{-5/2}$ as required. $\square$

## 5. Consequences and scope

The jump lengths on a compact positive phase interval have order $m^{-5/2}$, and their **total** for $m>M$ has order $M^{-3/2}$ on any such interval of positive length. For the lower bound use irrational rotation to obtain $\gg M$ heights there with $M<m\le 2M$. For the upper bound there are $O(1)$ per $m$. Removing the first $O(M)$ jump intervals as in [curve.md, §6](curve.md) gives Hausdorff dimension at most $2/5$ for the closed range. This argument gives no matching Hausdorff lower bound without additional work on the spatial distribution of the jumps.

**The box dimension is exactly $2/5$** for the closure of $F([A,H])$ whenever $0<A<H$ and for the support of the limiting tied-date law in [curve.md, §1](curve.md#1-statement). At resolution $\epsilon$ choose $M\asymp\epsilon^{-2/5}$. The retained intervals cost $O(M+M^{-3/2}/\epsilon)=O(\epsilon^{-2/5})$ intervals of length $\epsilon$. In the other direction, take a small enough constant in $M$ so the jumps from the interior heights with $M<m\le 2M$ all exceed $2\epsilon$. Their upper endpoints in the range are pairwise separated by more than $\epsilon$. There are $\gg M$ of them. This proves matching bounds at every sufficiently small resolution. For the closed support of the limiting tied-date law one may take interior heights in the lower bound and the entire closed phase interval for the upper bound. Strict monotonicity and left continuity put the interior upper endpoints in the support.

The proof uses the actual joint path counts. For the **signed** question one must preserve information about the two outputs separately. The next step is to quantify this distinction.
