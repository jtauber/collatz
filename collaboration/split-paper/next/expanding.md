### 37. The worst overlap below the real drift threshold

The maximum in §36 cannot in general be evaluated just at the last budget. In a substantial part of its range the exact maximizing budget eventually lies only two steps above the minimum.

Write $p_0=\ln 2/\ln 3$ and allow the Bernoulli parameter $p$ to vary. For $i$ bits and $k$ ones use the counts $R_i(k)$ in §34, with $R_0(0)=1$ and zero outside the triangle. Set
$$
 d_i(k)=R_{i-1}(k)+R_{i-1}(k-1)-R_i(k),\qquad
 Z_i(p)=\sum_k p^k(1-p)^{i-k}R_i(k),\qquad z(p)=\lim_i Z_i(p).
$$
Here $d_i(k)$ counts cells admitting both final bits by §35. Thus $Z_i(p)$ decreases, and summing the defects gives
$$
        R_i(k)(\rho_k(i)-1)=\sum_{j=1}^i d_j(k)\qquad(k\ge1)
$$
by the first-letter count in §36.

**Proposition IV.32.** For each fixed $1<b<\log_2 3$ and all sufficiently large $k$,
$$
      \max_{k\le i\le bk}(\rho_k(i)-1)=\rho_k(k+2)-1
                         =\frac{2}{k^2+k+2}.
$$
The maximizer is unique. All the other excesses in this range are $O_b((1+\ln k)^6/k^3)$. On compact subintervals of $p_0<p<1$ we have, uniformly for some $c>0$,
$$
    F_i(p):=Z_{i-1}(p)-Z_i(p)\ll e^{-ci}.
$$
The limit $z$ is positive and real analytic there. When $p=k/i$ is in the same interval,
$$
  \frac{R_i(k)}{\binom ik}=z(p)-\frac{p(1-p)}{2i}z''(p)+O(i^{-2}),
          \qquad \rho_k(i)-1\ll e^{-ci},
$$
decreasing $c$ as necessary. At the endpoint $Z_i(p_0)\gg i^{-1/2}$ and just above it $z(p)\gg p-p_0$. The summability test of §36 extends to the larger slope $a$, beyond this range.

**Proof.** For bits $A_j$ indexed from zero let $N_j$ be the count before bit $j$ and put
$$
 D_j=N_j\ln3-j\ln2,\qquad
 Q=\sum_{j<i} A_j2^j3^{k-N_{j+1}},\qquad
 X_i=Q/3^k=\tfrac13\sum_{j<i}A_j e^{-D_j}.
$$
The cell is $2^{-i}Q\bmod 3^k$. For each cell counted by $d_i(k)$ select one pair of opposite final bits. By §30 their $X_i$ values differ by a nonzero integer $g$, and this starting gap makes the two parity trajectories merge with equal counts for the first time at $i$. No string is used twice. Let $m$ count disagreements and $l$ equal bits at unequal counts. We first prove
$$
                       \ln|g|+D_i\le(m+l)\ln3 .
$$
At each equal-count date take the absolute state difference or one, whichever is larger. A single equal bit before merger multiplies it by $3^{A_j}/2$. On an excursion to unequal counts of length $v$ with $w$ ones on each arm the heights before and after satisfy
$$
 H\le 2^v3^{-w} H'+2^{v-w}\le 2^v3^{-w}H'(1+(3/2)^w)
$$
by the bound $Q_{\rm block}\le2^{v-w}(3^w-2^w)$ from placing the ones last. The last factor is at most $3^v$. Multiply backwards, using total excursion length $m+l$.

On the specified compact interval $D_i\ge c_0 i$ and $X_i\le e^{\eta i}$ except on strings of exponentially small mass, for some $c_0>0$ and any fixed $\eta>0$. Use bounded-increment concentration and, for the latter, exclude $D_j<-\eta i/2$ at any $j\le i$. Drop a pair if either string is exceptional, using equality of their Bernoulli masses. If $m\le\epsilon i$, we have $l-m\ge(c_0/\ln3-2\epsilon)i$. For a fixed disagreement set the backward estimate of §30 bounds the first-string mass over all orientations and gaps by
$$
 \xi^{(c_0/\ln3-2\epsilon)i},
          \qquad \xi=\tfrac12(p+\sqrt{p^2+4(1-p)^2}).
$$
That argument uses only $0<p<1$. Since $\xi$ is uniformly below one, the sum over at most $\sum_{j\le\epsilon i}\binom ij$ sets still decays exponentially for small $\epsilon$. For $m>\epsilon i$ the conditional exponential estimate in §30 costs at most $(2\sqrt{p(1-p)})^{\epsilon i}$ per gap. Choose $\eta$ small enough to sum over $0<|g|\le e^{\eta i}$. This proves the estimate for $F_i$.

For complex $w$ near the compact interval, bound $|F_i(w)|$ by
$(|w|+|1-w|)^i F_i(|w|/(|w|+|1-w|))$. Thus $z=1-\sum F_i$ is analytic. At a fixed weight the values of $X_i$ in each cell are distinct and congruent modulo one by parity coding. Consequently $Z_i(p)\ge\Pr_p(X_i\le M)/(1+M)$. Positive drift makes $X_\infty$ finite almost surely, giving positivity for $p>p_0$.

For the endpoint estimates let $\tau$ be the first $j$ with $D_j<0$. At $p_0$,
$$
 \Pr(\tau>j,\ D_j\in[h,h+1))\ll(1+h)(1+j)^{-3/2}\quad(h\ge0).
$$
Use flat survival on the first third, its reverse from height $h+1$ on the last third and a binomial local bound in the middle, as in §35. Also $\Pr(\tau>i)\gg i^{-1/2}$ by restricting $D_i$ to $[\sqrt i,2\sqrt i]$ and rotating as in §36. Bounding $A_j$ by one and testing survival for the remaining steps gives
$$
 E[X_i;\tau>i]\ll
 \sum_{j<i}\sum_{h\ge0}\frac{e^{-h}(1+h)^2}{(1+j)^{3/2}\sqrt{1+i-j}}
       \ll i^{-1/2}.
$$
A fixed large $M$ retains half the survival probability. For $\delta=p-p_0>0$ small the positive solution of $E_p e^{-\lambda D_1}=1$ satisfies $\lambda\asymp\delta$ by Taylor expansion and strict convexity. Stopping this exponential at first crossing from height $x$ and using overshoot at most $\ln2$ bounds the eternal survival probability between $1-e^{-\lambda x}$ and $1-e^{-\lambda(x+\ln2)}$. Thus survival from zero costs order $\delta$ by taking a positive initial step. The likelihood ratio to $p_0$ at $j$ is
$$
 \exp\left\{D_j(\ln3)^{-1}\ln\frac{p(1-p_0)}{p_0(1-p)}
              -j\,{\rm KL}(p_0\Vert p)\right\},
$$
with nonnegative Bernoulli relative entropy. The coefficient of $D_j$ is below $1/2$ for small $\delta$. Using the local bound and the remaining survival estimate $O(\delta(1+h))$ gives $E_p[X_\infty;\tau=\infty]\ll\delta$ by summing $e^{-h/2}(1+h)^2(1+j)^{-3/2}$. Again use fixed large $M$.

Iterating the integer recursion gives
$$
 \frac{R_i(k)}{\binom ik}=1-\sum_{j=1}^i\sum_{v=0}^j d_j(v)
                            \frac{\binom{i-j}{k-v}}{\binom ik}.
$$
At $p=k/i$, terms past $C\ln i$ cost $O(i^{-3})$ for large $C$, since conditioning on the total costs $O(\sqrt i)$. For earlier terms write $P=p^v(1-p)^{j-v}$. Expanding the falling factorials in the binomial ratio gives $P-p(1-p)P''/(2i)+O(Pj^4/i^2)$, since the first relative correction times $2i$ is $j(j-1)-v(v-1)/p-(j-v)(j-v-1)/(1-p)$. Sum using the exponential bound on $F_j$ and its differentiated series. This proves the claimed expansion. In the cumulative defect identity, $d_j(k)\le F_j(p)p^{-k}(1-p)^{k-j}$. Divide by $\binom ik$ and sum for $j\ge k$, using the central binomial probability $\gg i^{-1/2}$ and the positive compact minimum of $z$. This gives the exponential overlap estimate.

**Near the minimum budget.** Write $s=i-k$, $t=2/3$, and let $l_h$ count ones before zero $h$ in chronological order. By summing the increases and decreases of $2^j/3^{N_j}$,
$$
      X_i=1-2^s t^k+Y,\qquad Y=\sum_{h=1}^s 2^{h-1}t^{l_h}.
$$
In a pair write $B$ for the string ending in zero and $A$ for the other. The last two bits of $B$ must both be zero, since otherwise $Y_B$ has reduced denominator $3^k$, larger than that of $Y_A$. There are no defects at $s<2$. At $s=2$ we have $Y_B=2t^{k-1}$, forcing $l_2(A)=k-1$ and $l_1(A)=0$. These positions work. Thus $d_{k+2}(k)=1$ for every $k\ge1$ and the recursion gives $R_{k+2}(k)=\binom{k+2}k-k$. This proves the stated value.

For $s\ge3$, among the gaps $l_1,l_2-l_1,\ldots,k-l_s$ call those below twelve short. At least one string must have three short gaps. Otherwise $B$ has just its last two gaps short, both zero. Its final two terms give reduced denominator $3^{k-1}$ and all earlier denominators are at most $3^{k-12}$. Hence $l_s(A)=k-1$, already one short gap. Put $\lambda=2t^{12}<1/60$. Each long internal gap reduces the next term by a factor at most $\lambda$, so
$$
 t^{l_1(B)}\le Y_B\le t^{l_1(B)}(1+3\lambda/(1-\lambda))<1 .
$$
If the initial gap of $A$ is long then splitting at its one possible short internal gap gives $Y_A\le3t^{12}/(1-\lambda)<1$, impossible. Thus all internal gaps of $A$ are long, forcing $l_1(A)=0$ and $Y_A-1=Y_B$ since $Y_A\le t^{l_1(A)}/(1-\lambda)$. Comparing first remaining terms puts $2t^{l_2(A)-l_1(B)}$ in $[1-\lambda,1+3\lambda/(1-\lambda)]$, strictly between the consecutive possible values $8/9$ and $4/3$. This proves the claim. The gap vector is a uniform weak composition of $k$ into $s+1$ parts. Prescribing three parts and counting exceptional strings gives
$$
 \frac{d_i(k)}{\binom ik}\le
            12^3\binom{s+1}{3}\frac{s(s-1)(s-2)}{i(i-1)(i-2)}.
$$

We also need $d_i(k)/\binom ik\ll e^{-cs}$ uniformly for $1\le s\le q_0 i$ with $q_0$ sufficiently small. Take $q=s/i$, $p=1-q$. The reverse height bound gives $l+m\ge c_0 i$ uniformly. Discard pairs with either $X_i>e^{\eta s}$ at mass cost $O(e^{-\eta s})$, since $E_pX_i\le\tfrac13\sum_{j\ge0}(2q+2p/3)^j\ll1$. For $m\le M=\epsilon s/\ln(1/q)$ the backward estimate per disagreement set gives at most $\xi^{c_0 i-2M}\le e^{-c_0 s/4}$, since $\xi\le p+q^2/p\le1-q/2$. The set count is at most $\exp(M\ln(ei/M))\le\exp(2\epsilon s)$ for fixed small $\epsilon$ and then small $q_0$. For $m>M$ the fixed-gap bound is $(2\sqrt{pq})^M\le e^{-\epsilon s/4}$, so choose $\eta<\epsilon/4$ before summing over the gaps. Conditioning on weight $k$ costs $O(\sqrt{1+s})$ by Stirling. Decrease $c$ to absorb it.

Finally $R_i(k)\gg\binom ik$ uniformly in this sparse range. For $U_j$ zeros among the first $j$ bits at fixed weight, $E[3^{U_j}]\le(1+2q)^j$ by expanding $(1+2)^{U_j}$ and bounding each specified set of $h$ zeros by $q^h$. Thus $E X_i\ll1$ from $2^j/3^{N_j}=t^j3^{U_j}$, and use bounded multiplicity on a fixed real interval. For $s\ge3$ sum the defects at $k+3\le j\le i$, using the three-gap bound through $j-k=C\ln(k+1)$ and the exponential bound beyond it. Since $\binom{j-1}k/\binom jk\le q_0$, the normalized sum is $O((1+\ln k)^6/k^3)$, and the slack-two term contributes $O(k^{-3})$. Together with the compact estimate this proves uniqueness for all sufficiently large $k$.
