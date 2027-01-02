### 44. Reading the disagreement positions from both ends

Section 43 recovered some interval lengths from the right. To use that calculation in a forward probability estimate, we will only extract a bound on the cost of describing the observed disagreement positions. The actual choice of a candidate gap in §42 must still be made without future bits.

**Proposition IV.39.** For $p_0=\ln2/\ln3$ and any $p_0<P<1$ there are $b,c>0$ such that
$$
      F_n(p)\ll \exp\big(-c(\ln n)^{3/2}\big)
      \qquad(p_0-b/\sqrt{\ln n}\le p\le P).
$$
Here $n$ counts bits. At $p=k/n$ in this interval $R_n(k)\gg\binom nk$ and $\rho_k(n)-1\ll\exp(-c'(\ln n)^{3/2})$. Consequently the maximizing budget in §37 remains $k+2$ through $k(\log_2 3+b'/\sqrt{\ln k})$ for some $b'>0$ and all sufficiently large $k$.

**Proof.** Choose one ordered pair per counted cell, with the first string ending in zero. Put
$$
          W=\sqrt{\ln n},\qquad U=\delta W^3,\qquad
                      H=\lceil(\ln n)^3\rceil .
$$
We take $p\ge p_0-\lambda/(10W)>3/5$ for large $n$. The constants in the deterministic estimates below can depend on $P$ and are independent of the small fixed $\lambda,\delta\in(0,1)$, chosen in that order. The threshold on $n$ may depend on both.

We can discard pairs of total Bernoulli mass $O(e^{-cU})$, reducing $c>0$ as needed. On both arms every interval of length $i\ge H$ may be required to have at least $(p-\lambda/(10W))i$ ones, at cost $O(n^2 e^{-c\lambda^2 H/W^2})$. In particular such intervals have at least half ones. At a cut $j$ with equal counts and $r=n-j\ge\sqrt n$ bits remaining, the real representative formula of §40 gives
$$
       0<|g_j|\le 2n\,2^H\exp((\lambda\ln 3)r/(5W))
               <2^{L(r)-1}, \qquad L(r)=\lceil\lambda r/W\rceil .
$$
For the remaining $m$ disagreements and $\ell$ matches at unequal counts the arguments of §42 give simultaneously
$$
          m\le C(L(r)+U),\qquad
          \ell\le C\big(m\ln(er/m)+U\big).
$$
Use the $2^{L(r)}$ masks in the first estimate and $\binom rm$ in the second. There is no padding, and $U$ is much larger than $\ln n$. Thus $m+\ell=o(r)$ and $m\ge1$.

**Cost of the quiet intervals.** We claim, outside the same exceptional mass and simultaneously at all these cuts, that
$$
                V_j=\sum_{I\ {\rm quiet}}\ln(1+|I|)
                         \le C_3(mW+U)
$$
in the remaining suffix. The grouping of §43 still applies at arbitrary $m$, but the intervening pieces may now have large total length $S=m+\ell\le CmH$.

Group the $q\le m+1$ quiet intervals from the right with $R=\lceil W\rceil$, using the current $H$. For intervening length $b''$ stop and force the rightmost interval of the group if its unabsorbed predecessor has length at least $2(b''+H)$. Such a predecessor supplies the required divisor since it has at least half ones. Otherwise absorb it and the preceding piece, stopping with a free interval after $R$ absorptions or at the left edge. The at most $1+q/R$ free intervals contribute at most $C(mW+\ln n)$ to $V_j$.

In group $a$ let $s_a$ sum the original nonquiet piece lengths, excluding absorbed intervals. Then $\sum_a s_a\le S$. Each absorption brings $b''$ to at most $3b''+2H+s_a$, so each absorbed length is at most $C3^R(H+s_a)$. If $D>0$ intervals were absorbed their total contribution is at most
$$
                C R D+D\ln(H+R S/D)\ll m W .
$$
Indeed use concavity of the logarithm with at most $R$ copies of any $s_a$, then increase $D$ up to $2m$ using monotonicity of the second term.

For fixed $j,m$ the labels, nonquiet lengths and mask on the nonquiet pieces have at most $\exp(Cm\ln H)$ possible descriptions. Use weak compositions of total at most $CmH$ into at most $m+2$ parts and choose $m$ positions among at most $CmH$. The absorbed lengths have at most $\exp(CmW)$ choices by the group bounds, since the $s_a$ are now known. Free lengths cost at most $\exp(C(mW+\ln n))$ choices. The remaining lengths and weights are specified by reverse reconstruction as in §43. For fixed data each forced interval of length $l$ costs at most $C/\sqrt{1+l}$ in total first-string mass. By normalizing at each branch as there, paths with forced contribution to $V_j$ above $x$ cost at most $C^{m+1}e^{-x/2}$. Take $x$ a sufficiently large multiple of $mW+U$ and sum over descriptions and $j,m$. This proves the claim using only the suffix, whose two weights are equal.

**Cost of a forward observation.** For the $h$ disagreements in an observation, let $z_i$ be the number of matches before the $i$th disagreement since the preceding disagreement or the start of the observation. No trailing count is needed. Give the mask the cost
$$
              B=\ln 2+\sum_{i=1}^h\big(\ln 4+2\ln(1+z_i)\big).
$$
The sum of $e^{-B}$ over masks of any one observation length is at most one, since $\sum_{z\ge0}1/(4(1+z)^2)<1/2$. Consequently, outside the same exceptional mass,
$$
                         m\le C_4(B+U)
$$
at each admissible cut with $r\ge\sqrt n$ and observation length $L(r)$. Indeed the first bits and proposed mask specify the gap without any later bits. By the conditional exponential argument of §40 the probability of ending with equal counts after at least $d$ further disagreements is at most $e^{|\nu|h}\gamma^d$ with $|\nu|$ bounded and $\gamma<1$ bounded away from one. With $d=C_4(B+U)-h$ this is at most $e^{-B-U}$ for $C_4$ large enough. Sum over masks and cuts.

For any $J$ disjoint observations in the suffix starting at $j$,
$$
                     \sum_{\rm obs} B\le C_5(J+mW+U).
$$
Each nonempty match run charged to a disagreement lies in a single quiet interval or a run of matches at unequal counts. Each full run is used at most once since it is followed by just one disagreement. Quiet intervals contribute at most $V_j$ to the sum of $\ln(1+z_i)$. At most $m$ other runs contribute at most $m\ln(1+\ell/m)\le Cm\ln H$ by concavity.

**Contraction.** Run the stages of §42 until fewer than $4\sqrt n$ bits remain. Each stage starting with $r$ bits ends with at least $r/3$ and uses $J\ge W/(4\lambda)$ observations since $o(r)$ bits are skipped. If $m'$ disagreements remain at its end, at least $m'$ remained at the start of every observation. Summing the forward estimates gives
$$
            Jm'\le C_6(JU+mW),\qquad
                    m'\le C_6U+4C_6\lambda m .
$$
Choose $\lambda$ small enough for $4C_6\lambda\le1/27$. There are at least $\log_3(\sqrt n/4)$ stages, so at the final cut $m\le C_7U$ and $V_j\le C_8\delta(\ln n)^2$.

At this cut there are still at least $\sqrt n$ bits left, with only polylogarithmically many positions outside quiet intervals. The real gap bound above also gives size below $2^{v/4}$ at remaining lengths $v\ge n^{1/4}$. Reading down to a remaining length below $n^{1/4}$ in whole quiet intervals and single other steps, any quiet interval consumes at most a quarter of the then remaining length. Outside quiet intervals of length at least $n^{1/8}$ there are at most $m+\ell+(m+1)n^{1/8}=o(n^{1/4})$ bits. If $q'$ such large intervals are used, $n^{1/4}>(3/4)^{q'}\sqrt n-o(n^{1/4})$. Hence $V_j\ge c_0(\ln n)^2$ for an absolute $c_0>0$. Choose $\delta$ sufficiently small to get a contradiction.

This proves the first assertion with $b=\lambda/10$. For the fixed-weight assertions repeat §42. Any shorter initial length allows the same bias because the lower endpoint increases with $n$. The bounds are summable and absorb the conditioning factor, and $\ln j=\ln n+O(1)$ for $k\le j\le n$ in the cumulative loss. The maximizing budget follows as there. Thus the individual binary times in §41 need only be tested above $t(\log_2 3+b'/\sqrt{\ln t})$. There is still a fixed gap in slope to the entropy threshold.
