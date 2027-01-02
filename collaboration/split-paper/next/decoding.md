### 38. Recovering early letters from the observed cell

The preceding estimate applies directly to the input of mean $4/3$ in the late row. The total need not be observed. We first recover the outer letters and then use the remaining ambiguity to compute the constant term in the entropy.

Take independent letters of law $P_p(e)=p(1-p)^{e-1}$, $e\ge1$, and $F_e(x)=(3x+1)2^{-e}$, first letter outermost. Write $Y_n$ for the image cell modulo $3^n$ of a word $W$ of length $n$, $S(W)$ for its total, $C_n$ for minimum total in the cell, and $m_n(y)=\Pr(Y_n=y)$. All constants below can be chosen uniformly for $p$ in any fixed compact subinterval of $(\ln2/\ln3,1)$.

**Proposition IV.33.** For some $\epsilon,c>0$ the probability of the following event is $O(e^{-cn})$,
$$
 \exists W'\ \text{in the same depth-}n\text{ cell as }W :
 \quad W'_1\ne W_1,\qquad S(W')\le S(W)+\epsilon n .
$$
In particular for $1\le l\le n$, except with probability $O(e^{-cl})$, **all** words in the cell of total at most $S(W)+\epsilon l$ agree with $W$ in the first $n-l+1$ letters. For an independent posterior sample given the cell the probability of disagreement there is $O(e^{-cl})$ as well.

**Proof.** Write $r=1-p$ and put $i=\lceil(1/p+2\epsilon)n\rceil$. Discard the events $|S(W)-n/p|>\epsilon n$ and $W_1>\epsilon n$. Both cost $O_\epsilon(e^{-c_\epsilon n})$ by exponential moments of the geometric law. Code each word of total at most $i$ as the binary string of length $i$ with ones at positions $i-S_j$ for its successive partial sums, starting positions at zero. This is a bijection with strings of weight $n$ and the output cell is $2^{-i} Q\bmod 3^n$ as in §37.md). Each remaining true word has probability at most
$$
       r^{-3\epsilon n-1}p^n r^{i-n}.
$$

In the event displayed above both words fit this budget. Remove their common trailing zeros. The shortened strings of length $j=i+1-\min(W_1,W'_1)$ now have opposite final bits, still have weight $n$, and still give the same cell as each other since removal rescales both outputs by the same unit. Thus $i-\epsilon n\le j\le i$, and at most $d_j(n)$ cells at this length are possible, in the notation of §37.

Fix a small $\eta>0$. Among strings with $X_j=Q/3^n\le e^{\eta j}$ there are at most $1+e^{\eta j}$ choices per cell, by the distinct real representatives of §37. Under independent Bernoulli bits of parameter $p$ the remaining strings, of any weight with their respective $X_j$, have exponentially small total probability by the positive drift estimate there. Hence the total Bernoulli probability of the possible true strings at this $j$ is at most
$$
           (1+e^{\eta j})p^n r^{j-n}d_j(n)+C_\eta e^{-c_\eta j}
                             \ll e^{-c' j}
$$
by the exponential bound for $F_j(p)$ in §37, choosing $\eta$ first. Reattaching the zeros can only decrease that Bernoulli probability. Sum over $j$, pay $r^{-3\epsilon n-1}$ and choose $\epsilon$ sufficiently small. Here $c'$ is independent of $\epsilon$. This proves the first-letter estimate.

After a common outer prefix of length $n-t$, equality of the cells implies equality of the remaining cells modulo $3^t$ by injectivity of that prefix on lifts. The total difference is unchanged. Apply that estimate to the true suffix of each length $t\ge l$ without conditioning on a first disagreement, and sum. In particular the deterministic lexicographically first minimizing word decodes all these letters with the stated error. Apply this same decoder to both samples from the posterior and use the union bound. This proves the recovery assertions.

**Two consequences.** With a single infinite outer-to-inner sequence, the first $k$ letters are eventually decoded correctly from the output cells almost surely, simultaneously for every fixed $k$, by summability. Thus the infinite coding has a measurable inverse almost surely for these input laws.

In a different coupling grow a word by prepending independent letters. The saving $S(W)-C_n(Y_n)$ is nondecreasing. An increase at step $n$ requires a minimizing word with a different first letter, since the best continuation with the new letter prescribed is exactly the previous minimum. Hence the saving is eventually constant almost surely, and the last increase date has an exponential tail. The limiting saving has an exponential moment. Indeed, the probability of exceeding $x$ is bounded by the probability of an increase after $\lfloor\delta x\rfloor$ plus the probability that the total through that date exceeds $x$. Use a sufficiently small fixed $\delta>0$. Expectation therefore converges exponentially by Cauchy–Schwarz.

**The entropy correction.**

Use natural logarithms. Write $H(P_p)$ for input entropy and $H(Y_n)$ for output entropy. Define
$$
         B(z)=\sum_{e\ge1}P_p(e)^z=\frac{p^z}{1-r^z}.
$$
For some disk $|z-1|\le d$, $d>0$, there is a nonvanishing holomorphic function $A$ on a neighbourhood of the disk, $A(1)=1$, such that
$$
 \frac{\sum_{y:m_n(y)>0}m_n(y)^z}{B(z)^n}
                     = A(z)+O(e^{-cn})
$$
uniformly on the disk. In particular
$$
            H(Y_n)=n H(P_p)-A'(1)+O(e^{-cn}),\qquad
                  0<A'(1)<\infty .
$$
For all real orders in a possibly smaller interval about one, the difference between the output Rényi entropy and $n$ times the input Rényi entropy is $\ln A(z)/(1-z)+O(e^{-cn})$, using the continuous value at one.

In the prepending coupling let $E$ be the new outer letter, $I_n=-\ln m_n(Y_n)$, $I_0=0$ and $J_n=I_{n-1}-\ln P_p(E)$. Conditional on $E$ the previous cell maps injectively to the new one. Thus
$$
 0\le L_n=J_n-I_n=-\ln\Pr(E\mid Y_n)\le J_n\le-\ln P_p(W)
$$
where the conditional probability is evaluated at the observed letter. Given $Y_n$, let $b_e$ be the conditional probabilities. Then
$$
      E[1-e^{-L_n}]=E[1-\sum_e b_e^2]\ll e^{-cn}
$$
by the two-sample consequence at $l=n$. Here and below $E[\cdot]$ denotes expectation. The event $L_n>1$ has exponentially small probability. On its complement $L_n^2\ll 1-e^{-L_n}$, and $E[J_n^4]\ll n^4$ by the geometric input. Cauchy–Schwarz gives $E[L_n^2]\ll e^{-c_1 n}$ for some $c_1>0$.

Write $A_n(z)$ for the normalized power sum above, $A_0(z)=1$. By independence and the definitions,
$$
 A_n(z)-A_{n-1}(z)=
  B(z)^{-n} E\left[e^{(1-z)I_n}-e^{(1-z)J_n}\right].
$$
For $|z-1|\le d<1/2$ the difference inside has modulus at most $d L_n e^{dJ_n}$. Its expected modulus is at most
$$
            C d e^{-c_1 n/2} B(1-2d)^{n/2}
$$
by Cauchy–Schwarz and the word bound. Since $B(1)=1$, choosing a small disk gives uniform exponential decay after division too. Sum the series and shrink the disk for nonvanishing. Cauchy's formula on a smaller disk gives exponential convergence of derivatives as well, including for the logarithms chosen zero at one. Their differences vanish at one, justifying the uniform division by $1-z$ there. Finally $A_n'(1)=nH(P_p)-H(Y_n)=\sum_{j=1}^n E[L_j]$, strictly positive from the ambiguity of the first letter already at one trit.

For example, the variance of $I_n$ is $n(\ln r)^2r/p^2+(\ln A)''(1)+O(e^{-cn})$, since the logarithm of its moment generating function is $n\ln B(1-t)+\ln A(1-t)+O(e^{-cn})$ near zero. The same argument gives the constant correction for every fixed cumulant.
