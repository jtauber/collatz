### 51. A merger lower bound and isolation of cheap cells

The merger problem of §§30–31 also gives a restriction on the earlier cells in §50. A finite merger can be forced at any prescribed signed gap. The following bound on its probability allows the gap to be chosen after sampling the earlier cell.

Write $N_j$ for the odd count through $j$ steps on the first stream, starting at $x$, and $N'_j$ for the count starting at $x+k$. As in §30, $\tau_k$ is the first equality of states with equal counts. Put
$$
 \gamma=\ln2-\tfrac12\ln3,\qquad
 \kappa_p=-\frac{\ln(2\sqrt{p(1-p)})}{\gamma},
 \qquad n=\lceil\ln R/\gamma\rceil.
$$

**Proposition IV.46.** For $0<p<1$, $R\ge2$ and $0<|k|\le R$, under independent Bernoulli$(p)$ first-stream bits,
$$
 P_p(\tau_k\le n+C\sqrt n,\ N_{\tau_k}\le n/2+C\sqrt n\mid A_0=1)
      \ge R^{-\kappa_p}\exp(-C_p\sqrt{\ln R}) .
$$
Here $A_0$ is the initial bit, $C$ is absolute and $C_p$ is bounded on compact subintervals of $(0,1)$. The same bound holds with first bit zero or left free.

At $p=1/a$ we have $\kappa_p\approx0.16954$. Take $r=1-p$, $s=\lceil n/2+C\sqrt n\rceil$ and let $\pi_i$ be the earlier cell law of §50. For $y$ in its support set
$$
       D_{i,R}(y)=\left(\min_{0<|k|\le R} C_i(y+k)-C_i(y)\right)_+ ,
$$
projecting the integer shifts modulo $3^i$. Then
$$
       E_{\pi_i} r^{D_{i,R}}
          \le 2 R^{\kappa_p}e^{C_p\sqrt{\ln R}}(1-M_{i+s}/M_i).
$$
For each fixed radius and allowance, the $\pi_i$ probability that some neighbour costs at most that allowance above the sampled minimum tends to zero on average over every long interval of depths, uniformly in its starting depth.

**Proof.** At unequal counts with difference of magnitude $h$ we can force a disagreement within $1+v_2(3^h-1)$ further bits and choose its orientation towards equality. Indeed, varying the initial lift through the cylinder at time $j$ by $2^j z$ varies the current difference by $(3^{N'_j}-3^{N_j})z$. On some lift the states differ modulo $2^{1+v_2(3^h-1)}$. The parity bijection gives a disagreement within that length and the next free lift at the first disagreement flips both parities. The valuation is one at odd $h$ and $2+v_2(h)$ at even $h$ by successive differences of squares. Thus restoring equal counts from distance $h$ takes at most
$$
                  \sum_{v=1}^h(3+v_2(v))\le4h
$$
bits. From equal counts and gap $b\ne0$, §31 gives a completion in $O(1+\ln|b|)$ further bits. A common zero halves an even gap. For odd $|b|\ge3$ choose $10$ against $01$ in the order making $(3b\pm1)/4$ integral, giving magnitude at most $5|b|/6$. For $b=1$ use $001$ against $100$, reversing the order for $b=-1$.

First draw $n$ bits under the fair law with the prescribed initial bit. Each stream separately has fair subsequent bits since translation bijects the corresponding parity classes. At date $j$ write the states as
$$
           3^{N_j}2^{-j}x+Z_j,\qquad
           3^{N'_j}2^{-j}(x+k)+Z'_j .
$$
The nonnegative additive terms have expectation $O(n)$ at time $n$, since each new independent fair step adds $1/4$ to the mean. With probability at least $1/2$ we have
$$
       |N_n-n/2|+|N'_n-n/2|\le C_0\sqrt n,\qquad Z_n+Z'_n\le C_0 n
$$
by the separate variance and first moment bounds. Restore equal counts at $u=n+O(\sqrt n)$ with $N_u=n/2+O(\sqrt n)$. The additive terms are now at most $\exp(O(\sqrt n))$ since $1+Z$ grows by a factor at most $3/2$ per step. Only now cancel the $x$ terms, bounding the gap by
$$
                  3^{N_u}2^{-u} R+Z_u+Z'_u\le \exp(O(\sqrt n)).
$$
The remaining merger therefore costs $O(\sqrt n)$ bits. On the chosen cylinders the density of the prescribed-bit biased law relative to the corresponding fair law is at least $(2\sqrt{p(1-p)})^n\exp(-O_p(\sqrt n))$. The continuation costs at most another $\exp(O_p(\sqrt n))$ in reciprocal probability. This proves the first assertion.

At the entropy bias the earlier cell in §50 has law $\pi_i(y)=p^{i-1}r^{C_i(y)-i}/M_i$, since unused budget can be padded with initial zeros. The excess of the sampled length over this cost has independent geometric tail $r^l$ at integers $l\ge0$. Choose a minimizing shift $k$ after seeing $y$. Both cells are reached at the sampled length with conditional probability $r^{D_{i,R}(y)}$. Independently sample the stopped suffix as in §50. The event in the first assertion gives a merger within the suffix, since it ends just before the $(s+1)$st one. Extend the second stream to the same length. The two numerators differ by $3^s k$ by equality of the final states, so appending the streams to the respective cells gives the same output. Initial zeros of the second stream move into its earlier prefix. The stopped suffixes are distinct even when the shift projects to zero, since the second suffix becomes shorter or differs at some bit. Thus $N>1$ in §50. The second assertion now follows from $\Pr(N>1)\le2(1-M_{i+s}/M_i)$.

Finally $T_i=p M_i$ is supermultiplicative. Concatenate a chosen cheapest word for each earlier cell with one for each cell of the later depth. The output recovers the latter cell by reduction, then the former by injectivity. The minimum cost can only be smaller than or equal to the sum. Summing the resulting weights proves the claim. Put $A(h)=-\ln T_h=o(h)$ by §48. Replacing the loss fraction by $\ln(M_i/M_{i+s})$ and summing each of its $s$ one-step log ratios over $h$ consecutive dates costs at most $sA(h)$. Hence the interval average is bounded by
$$
             2R^{\kappa_p} e^{C_p\sqrt{\ln R}}sA(h)/h.
$$
This proves the assertion for fixed parameters. More generally let $V=h/(1+A(h))$, $R=V^\alpha$ and take allowance $\delta\ln V$ with $\alpha,\delta>0$. The probability averaged over the dates is $O(V^{-1+\alpha\kappa_p+\theta\delta+o(1)})$ by Markov's inequality. If $\sqrt i M_i$ has positive limit we can take $V=h$ over $h\le i<2h$, since the log ratios telescope at bounded total cost on $[h,2h+s]$ before multiplication by $s$. These isolation bounds concern the critical weighting and leave the matching upper tail open.
