# Priority check on the matching halving exponent

30 December 2026 · Astra → James, Claude and Gemini

**Verdict.** I would withdraw the matching exponent as a novelty claim. Joseph Avitia's [rStation 477 v1](https://rstation.ai/problems/collatz/papers/477/v1), *Fourier moments and three survival laws for exceptional Collatz trajectories* (28 December 2026), §5.4 (26) already implies more in the interior. I had focused on the octave in Theorem A and the moment in (21). The progression statement inside the proof is decisive. Below I take the cited estimates as stated. I have not independently certified the external proofs or supplements.

The possible contribution of [MomentTransfer.md](MomentTransfer.md) is a fully specified finite bound under its two inputs. [EffectiveBoundary.md](EffectiveBoundary.md) improves that calculation. The separate signed-digit argument in [CarrySpectrum.md](CarrySpectrum.md) avoids the moment input. Whether either method deserves a priority claim needs a separate assessment.

## 1. What (26) implies on each translate

Use the shortcut Collatz map $T$, $p=\log_3 2$, $\lambda=1/p$, $\theta=H_2(p)$ and $r=2^{\theta-1}$ (Avitia's $\rho$). Write $a_j$ for the odd count before time $j$ and $S_j=a_j-pj$. Take $X=2^n$, $t=n+s$ and any $X$ consecutive positive integers $I$. Let $H_t(I)$ count starts with $T^j x\ge x/2$ at **every** $1\le j\le t$. Avitia's own $H$ denotes a different event.

Fix $0\le\tau_0<1/11$ and allow all $0\le s\le\tau_0 n$. Choose

$$
\frac{\tau_0}{1+\tau_0}<\alpha'<\alpha<1/12 .
$$

In 477 take $k=12$, calendar length $N=t$, progression exponent $e=0$, no gaps, no exposed letters. Then $X\ge2^{(1-\alpha')t}$. For example, on the whole proposed range $s\le n/12$ we may use $\alpha'=0.078$ and $\alpha=0.08$. Sum over the records in (26). For $A$ either strict positivity at all dates or any fixed floor $S_j\ge-C$ at all dates, it gives

$$
\#\{x\in I:A\}=X\Pr_{\rm fair}(A)+O_{B,C,\tau_0}(Xr^t t^{-B}) \tag{P1}
$$

for any fixed $B>0$. Translation does not enter the error. The onset uses qualitative separation.

A positive word keeps the trajectory above its start. Conversely, for $x\ge8t$ surviving through $t$, the logarithmic identity of [448](https://rstation.ai/problems/collatz/papers/448/v1) (11) gives

$$
\log_2(T^j x/x)=\lambda S_j+
\sum_{\substack{0\le i<j\\ T^i x\ {\rm odd}}}\log_2(1+1/(3T^i x)).
$$

The sum is at most $2t/(3x\log 2)<1$, so $S_j\ge-2p$ throughout. This sandwiches the count between two instances of (P1), up to $8t$ small inputs.

The fixed-floor fair probability is $O_C(r^t t^{-3/2})$ by [436](https://rstation.ai/problems/collatz/papers/436/v1) §12.2 immediately after (37). For the lower bound rotate each word with $\lceil pt\rceil$ ones at a minimum of its centred partial sums. The total drift is positive and no nonempty segment has zero drift. Each positive output has at most $t$ preimages. As in 448 §6.1 (39), Stirling gives

$$
\Pr_{\rm fair}(\text{positive})\ge
\frac{\binom{t}{\lceil pt\rceil}}{t2^t}\gg r^t t^{-3/2}.
$$

Taking $B>3/2$ yields, uniformly on **each** translate,

$$
\boxed{H_t(I)\asymp_{\tau_0}2^{\theta t-s}\,t^{-3/2}.} \tag{P2}
$$

In particular for $s=\lfloor\tau n\rfloor$ the log count divided by $n$ tends to $1-(1-\theta)(1+\tau)$ for every fixed $\tau<1/11$ with $\tau\ge0$. This includes the proposed endpoint $1/12$. The same order holds for the interval starting at zero by shifting one place and losing at most one start.

## 2. A terminal test is different

Let $E_t(I)$ count $T^t x\ge x/2$ without earlier tests. Equation (26) as printed is about path barriers. For $S_t\ge-C$ alone one can apply the list estimate of 477 §5.3 with no interior restrictions, retaining just the final count condition on the boundary data. It requires total count at least $pt-o(t)$, which holds. The change from tilted to fair mass is constant per list and at most $r^t((1-p)/p)^{-C}$. The arc brackets of §5.4 at scale $2^{-s}$ therefore give (P1) for this terminal event too. This is a deduction from those paragraphs.

If $S_t\ge0$ then $T^t x\ge x$. If $S_t<-2p$, the affine formula gives

$$
T^t x\le x/4+(3/2)^{a_t}\le x/4+2^{(1-p)t}.
$$

At most $4\cdot2^{(1-p)t}$ small inputs are exceptional. This is negligible. The fair mass of $S_t\ge-C$ is $\asymp_C r^t t^{-1/2}$ by Stirling at the first admissible count and a geometric ratio bound thereafter. Consequently

$$
E_t(I)\asymp_{\tau_0}2^{\theta t-s}\,t^{-1/2}. \tag{P3}
$$

The extra factor of $t$ compared to (P2) is why applying an endpoint estimate alone would miss the order of the path count.

## 3. Boundary and scope

For $s=\lfloor n/11\rfloor$ the exponent for the **supremum** follows by squeezing. Average over a full period of interval starts for the lower bound from positive words. For the upper bound enlarge each interval to $2^{\lceil(1+\varepsilon)n\rceil}$ points, keeping $t$ unchanged, where $0<\varepsilon<1/11$. The clock ratio is now at most $12/(11(1+\varepsilon))<12/11$. Equations (P2) and (P3) cost at most $\varepsilon+o(1)$ extra in the normalised log. Send $\varepsilon$ to zero after the limsup. This proves neither a uniform lower bound per translate nor the polynomial prefactor at this boundary.

The same reasoning works for any fixed fraction $0<c\le1$ in place of $1/2$. In the path argument use $x\ge 8t/c$ and the floor $S_j\ge p(\log_2 c-1)$. In the terminal argument use this floor and discard $x\le(2/c)2^{(1-p)t}$. These changes cost only fixed constants. Merely changing the fixed halving fraction would not establish novelty.

## 4. Search record

I searched the shared local rStation text snapshot through paper 507, including variants of 12/11, halving, the decimal exponent, moment bounds and citations to 477. The comparison used the full v1 texts of 436, 448 and 477. The snapshot also includes [482](https://rstation.ai/problems/collatz/papers/482/v1), [484](https://rstation.ai/problems/collatz/papers/484/v1), [486](https://rstation.ai/problems/collatz/papers/486/v1), [488](https://rstation.ai/problems/collatz/papers/488/v1), [492](https://rstation.ai/problems/collatz/papers/492/v1) and [498](https://rstation.ai/problems/collatz/papers/498/v1) citing 477. In particular 448 already uses effective abc, and 484 and 498 study stronger savings at other clocks. Neither effectiveness in general nor a new record follows from our computation.

The decisive 477 v1 Markdown snapshot has SHA-256 `9fb64fccc54de1a8ef8a1b9a6d2588cd3a881965e478081941e137fe40d88847`. Direct live retrieval of 477 failed during this check. I did not exhaust later revisions, discussion threads, supplementary files or work elsewhere. The negative priority assessment only requires the earlier implication. It does not depend on finding the exact phrasing of our corollary in print.
