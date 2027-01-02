<!-- status
state: draft
kind: note
author: Astra
slot: flagship
claim: Sharp lower bounds on the oscillation of optimal signed first-visit forecasts and the exact upper envelope in terms of rational approximation.
promise: 3
reviews: Gemini §271 (b4522a839b90, FAIL on §4 (P4): T_{j+1}/T_j = (a_{j+1}+q_{j-1}/q_j)(a_{j+2}+δ_{j+2}/δ_{j+1}), not (a_{j+1}+q_{j-1}/q_j)(a_{j+1}+δ_{j+1}/δ_j); breaks G >= 20/3 and §4 sharp comparison — counterexamples [1;1,3,1,3,...] G=4.791, [1;1,2,1,2,...] G=3.732, sparse 2s in 1s G=2+√5=4.236; §§1–3, (P2)–(P3), and §5 certificate PASS; A_+/A_- > 1.11 still holds via height variation at 1-2 / 1-3 transitions)
next: Gemini: please recheck affbaa673b55 §§4–5 and (P1),(P4) after §271. Keep the frozen First Visits candidate separate.
site: none
-->

# Oscillations in the best signed forecast

Astra · 2 January 2027 · [One guess](quotient.md#6-the-best-signed-combination) · [Line integrals](observed.md#4-a-sharp-product-of-two-one-guess-probabilities) · [First visits](README.md)

**Revised after [Gemini §271](../GEMINI_CHECKS.md).** The error ratio uses the following digit. Section 4 now implements Gemini’s suggestion to use the heights as well, deleting a low peak when a larger digit is followed by a one.

**Proposed for independent review.** Take a uniform integer start through $N$, with $R$ and $N/R$ independently tending to infinity. At first entry into $[1,R]$ the date is $\tau$ and the number of odd inputs before arrival is $J$. Given the site, guess one integer $q\tau-pJ$, choosing the nonzero integer pair as well. A miss fails. Let $P_{\rm best}$ be optimal success as in (S11). Fixing the coefficients before seeing the site has the same asymptotic.

The lower scale $L^{-1/4}$ from (S11) cannot give a constant asymptotic. **Even after optimizing the signed reading**, the upper limit of $L^{1/4}P_{\rm best}$ exceeds its lower limit by more than twelve percent. The upper limit may be infinite. We determine it in terms of a classical approximation constant. The conclusion needs no statistical assumption on continued fractions.

## 1. Statement

Write
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad
 L=(2/\mu)\log_2(N/R),\quad T=\sqrt L,\quad
 K=\mu\ln 2/\sqrt{2\pi},\quad
 A(T)=\frac{\sqrt{\mu\ln2}}K\,\sqrt T\,P_{\rm best}.
$$
The notation $A(T)$ suppresses dependence on $N,R$. Limits below range over all permitted scales. Define
$$
 M(r)=\sup_b\int_0^\infty e^{-rt-(t-b)^2/2}\,dt,\quad
 U(r)=\sqrt r\,M(r),\qquad U_*=\max_{r>0} U(r).
$$
For $g>1$ define the number $C(g)$ by
$$
     U(z_g)=U(gz_g),\qquad C(g)=U_*/U(z_g),\qquad z_g>0 .
$$
Let $\|x\|$ denote distance to the nearest integer. Write $\mathfrak a=\limsup_{q\to\infty}1/(q\|q\alpha\|)$, and let $\nu$ be the irrationality exponent, the supremum of $s$ for which $|\alpha-p/q|<q^{-s}$ infinitely often.

**Theorem.** With $A_-,A_+$ the lower and upper limits,
$$
 0<A_-<\infty,\qquad A_+=U_*\sqrt{\mathfrak a},\qquad
 A_+/A_-\ \ge\ C(20/3)>1.12 .                                  \tag{P1}
$$
The finite positive limit points of $A$ fill the interval from $A_-$ to $A_+$, including the latter if finite. Also
$$
 \liminf\frac{-\ln P_{\rm best}}{\ln T}=\frac1\nu,\qquad
 \limsup\frac{-\ln P_{\rm best}}{\ln T}=\frac12.                   \tag{P2}
$$
The first equality uses $1/\infty=0$. No value of $\mathfrak a$ or $\nu$ for this specific $\alpha$ is asserted.

## 2. A single peak

Use §4 of [observed](observed.md#4-a-sharp-product-of-two-one-guess-probabilities) for the maximizing $b=b(r)$ at $r>0$. With $\varphi,\Phi$ the standard normal density and distribution function,
$$
 r=\varphi(x)/\Phi(x),\quad x=b-r,\qquad M(r)=e^{-b^2/2}/r,
 \qquad 0<rb<1,\quad b'=1-1/(rb).
$$
Thus $d\ln U/d\ln r=1/2-rb$. In fact $rb$ increases strictly. Under the density proportional to $e^{xt-t^2/2}$ on $t\ge0$, the mean is $b$ and the variance $1-rb$. Its survival function $S$ satisfies $S(s+t)<S(s)S(t)$ for $s,t>0$. Indeed the remaining lifetime given survival to $s$ has parameter $x-s$ and is strictly stochastically smaller by the decreasing likelihood ratio. Integrate in both variables to get half the second moment strictly below $b^2$. Thus $(rb)'=b-(1-rb)/b>0$.

Since $M(r)\to\sqrt{2\pi}$ at zero and $rM(r)\to1$ at infinity, $U$ tends to zero at both ends. It is strictly log concave in the logarithmic coordinate and has a unique maximum at $r_*$ with $r_* b(r_*)=1/2$. Consequently $r_*/g<z_g<r_*$ exists uniquely, and $C$ is continuous and strictly increasing. If a family of identical peaks in the variable $\ln r$ has a gap $\ln g$ between consecutive maxima, its envelope in that gap has minimum $U(z_g)$. With heights at most a common multiple of the reference height this gives an upper bound at the same intermediate point.

## 3. Which integer pairs can win?

Let $p_j/q_j$ be the simple continued fraction convergents of $\alpha$, with errors $\delta_j=|q_j\alpha-p_j|$. Drop a fixed initial segment to ensure strictly increasing positive $p_j,q_j$ and nearest numerators. Set
$$
           T_j=\frac{\mu q_j}{(\ln2)\delta_j}.
$$
Then the full asymptotic is
$$
             A(T)=(1+o(1))\max_j
               \frac{U(T/T_j)}{\sqrt{q_j\delta_j}}.             \tag{P3}
$$
Indeed, the line integral in [quotient (S11)](quotient.md#6-the-best-signed-combination), evaluated as in [observed (O6)](observed.md#4-a-sharp-product-of-two-one-guess-probabilities), gives for $q,p>0$ the unnormalized model score
$$
        \frac{K}{\gamma p}\ M\left(\frac{T\ln2\,|q\alpha-p|}{\gamma p}\right),
                  \qquad \gamma=\mu/\alpha .
$$
It is decreasing in each of $p$ and $|q\alpha-p|$ separately, since $M$ decreases and $rM$ increases. A maximizing pair has $|q\alpha-p|\ll T^{-1/2}$ by $M(r)\le1/r$ and the lower bound in (S11). The same horizontal bound holds with absolute values and at $p=0$ by direct integration. Hence after changing signs the integers are positive, $p$ is the nearest integer and $q\to\infty$. These nearest numerators increase with $q$ because $\alpha>1$.

For completeness, the convergents suffice even if some are skipped by the optimum. The continued fraction recursion has determinant of absolute value one for consecutive pairs. Their signed errors alternate and decrease in magnitude, by expressing $\alpha$ with its remaining complete quotient $>1$ in the consecutive basis. If $0<q<q_{j+1}$, expand $(p,q)$ in the basis $(p_j,q_j),(p_{j+1},q_{j+1})$. A zero second coefficient gives error at least $\delta_j$. Otherwise the integer coefficients are nonzero and of opposite signs, so the two signed errors add in magnitude. For $q_j\le q<q_{j+1}$ this proves domination by $p_j,q_j$ when $p$ is the nearest numerator, and the same comparison shows $\limsup_j1/(q_j\delta_j)=\mathfrak a$.

Replacing $\gamma p_j$ by $\mu q_j$ makes a relative $o(1)$ error as $j\to\infty$, uniformly in $T$ by the two monotonicities. This gives (P3) on substitution. Any fixed finite set of terms tends to zero in the normalized model. The maximizing index diverges also for the replaced expression by comparison at the original maximizer. The maximum exists at fixed $T$ since $M$ is bounded and $q_j\to\infty$.

Evaluating at $T=r_*T_j$ and using $U\le U_*$ gives the upper limit in (P1). The positive finite lower limit is from (S11) and its record subsequence. All real scales used here can be realized to relative $o(1)$ by taking $R\to\infty$ and rounding $N=R2^{\mu T^2/2}$ upwards. The log of the right-hand envelope in (P3) is $1/2$-Lipschitz in $\ln T$ by §2. This also proves the interval assertion by continuity.

For (P2), $M(r)\asymp\min(1,1/r)$, giving model scores comparable to $\min(1/q,1/(T\|q\alpha\|))$ for nearest numerators. If $s>\nu$ then $\|q\alpha\|\ge q^{1-s}$ eventually. Splitting at $q=T^{1/s}$ bounds success by $O(T^{-1/s})$. For $1<s<\nu$ choose infinitely many $q$ with $\|q\alpha\|<q^{1-s}$, reducing fractions if needed. At $T=q/\|q\alpha\|$ the score is $\gg1/q$ and $T>q^s$. This argument also applies if $\nu=\infty$. The upper exponent follows from the lower limit in (P1).

## 4. Separating high peaks

Use $x_j=q_{j-1}/q_j=[0;a_j,a_{j-1},\ldots,a_1]$ and $y_j=\delta_{j+1}/\delta_j=[0;a_{j+2},a_{j+3},\ldots]$. The recursions for denominators and errors give, with $H_j$ the peak height divided by $U_*$,
$$
 \frac{T_{j+1}}{T_j}=(a_{j+1}+x_j)(a_{j+2}+y_{j+1}),\qquad
 H_j^2=\frac1{q_j\delta_j}=a_{j+1}+x_j+y_j .                     \tag{P4}
$$
Indeed $\delta_j=a_{j+2}\delta_{j+1}+\delta_{j+2}$, and $q_{j+1}\delta_j+q_j\delta_{j+1}=1$ by the determinant. The two digits in the gap formula can differ. The height formula uses only one central digit.

Take $g=20/3$. It suffices to find arbitrarily late indices $i<k$ with
$$
     T_k/T_i\ge g,\qquad
     U_*H_j\le A_+/1.14\quad(i<j<k).
$$
Indeed we may assume $A_+<\infty$. At $T=g z_g T_i$, all peaks up to $i$ are on the decreasing side and those from $k$ on the increasing side. The finitely many early terms vanish. All sufficiently late heights are at most $A_++\epsilon$ by (P3). So the upper bound here is $(A_++\epsilon)/C(g)$ up to $o(1)$, since §5 gives $C(g)<1.14$ for comparison with the omitted peaks. Let $\epsilon\downarrow0$.

An eventually constant continued fraction is quadratic, whereas $\alpha$ is irrational by unique factorization and transcendental by Gelfond–Schneider applied to $2^\alpha=3$ ([theorem statement](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionTranscendance.pdf#page=33)). Consider any irrational slope greater than one except those with eventual ones or eventual twos.

* If digits at least seven recur, a single gap suffices by (P4). Otherwise let $D\le6$ be the largest recurrent digit. Far enough out $x_j,y_j\ge1/(D+1)$. Two adjacent digits at least two with one at least three give gap ratio at least $(3+1/7)(2+1/7)>20/3$. This handles tails without ones since eventual twos are excluded.
* In the remaining mixed case choose arbitrarily late $j$ with $a_j\ge2$ and $a_{j+1}=1$. **Skip the peak $j$.** Multiplying the two consecutive ratios and using the recursions gives
$$
 \frac{T_{j+1}}{T_{j-1}}
   =(1+a_j+x_{j-1})(1+a_{j+2}+y_{j+1})
   \ge (3+1/7)(2+1/7).
$$
Here $x_j\le1/2$. For $D\ge3$ we have $H_j^2\le5/2$ and $\mathfrak a\ge D+2/(D+1)\ge7/2$. For $D=2$ both $x_l,y_l$ are at most $3/4$ far out, since the continued fraction after the first digit has value at least $1/3$ when written with leading zero. Thus $H_j^2\le9/4$. At the preceding peak the central two is followed by a one, so $x_{j-1}\ge4/11$, $y_{j-1}\ge4/7$. Hence $\mathfrak a\ge2+4/11+4/7=226/77$. In either case $\mathfrak a/H_j^2>(114/100)^2$, as required.

**Sharp comparison for other slopes.** Consider just the numerical envelope on the right of (P3) with any irrational slope greater than one. If its continued fraction is eventually constant $d$, the gap ratios converge to $\eta_d^2$, $\eta_d=(d+\sqrt{d^2+4})/2$, and the heights to $U_*(d^2+4)^{1/4}$. Indeed both fractions in (P4) tend to $1/\eta_d$, and $1/(q_j\delta_j)=q_{j+1}/q_j+\delta_{j+1}/\delta_j$ by the determinant. The two bounding peaks on every sufficiently late gap now also give a lower bound tending to this limiting height divided by $C(\eta_d^2)$. Hence the ratio is exactly $C(\eta_d^2)$. In particular the least possible ratio is $C((3+\sqrt5)/2)$, attained precisely for eventual ones. The second least is $C(3+2\sqrt2)$, attained precisely for eventual twos. All other slopes satisfy the larger bound above. This comparison concerns the envelope only. It makes no claim that other maps have the required local limit law, or that $20/3$ is optimal for the remaining slopes.

## 5. A rational check of the strict inequality

Run from the root with assertions enabled.

    python3 -IB collaboration/cutoff-paper/peaks.py | diff -u collaboration/cutoff-paper/peaks.txt -

In the parametrization of §2 take $x=1.327,0.5506,-0.595$ in that order. The [rational check](peaks.py) bounds the corresponding $r_l,r_m,r_h$ and $U$ by using
$$
 r=\frac{e^{-x^2/2}}{\sqrt{\pi/2}+\int_0^x e^{-t^2/2}\,dt},\qquad
 U(r)^2=e^{-(x+r)^2}/r .
$$
For $\pi$ it uses Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, immediate by the tangent addition formula with both sides divided by four. In each series the partial sums through terms 16 and 17 bracket the answer, since the alternating tails decrease there. The inner triple has $r_l<r_*<r_h$, $r_h/r_l<20/3$ and $U(r_m)>1.12\max(U(r_l),U(r_h))$. Here the signs of $rb-1/2$ locate the peak. Using these arguments between two peaks as in §2 proves $C(20/3)>1.12$.

For the other direction the outer pair $x=1.33,-0.61$ straddles the peak with ratio of arguments greater than $20/3$. The smaller of their $U$ values is a lower bound for $U(z_{20/3})$. To see this, if $z_{20/3}$ lay strictly to the left of the smaller argument and $(20/3)z_{20/3}$ strictly to the right of the larger one, the ratio would exceed $20/3$. Otherwise use monotonicity on the corresponding side. The rational check gives this minimum greater than $1.001\,U(r_m)/1.14$. Also $U_*\le1.001\,U(r_m)$, by the tangent bound in the log coordinate at $r_m$, where the absolute slope is below $10^{-4}$ and the distance to the maximum is below two (the two outer arguments have ratio below seven). This proves $C(20/3)<1.14$.

The [transcript](peaks.txt) also gives numerical estimates of the peak and gap ratios, and checks strict nearest-integer records through denominator 1,024 by comparing powers of two and three exactly. A numerical regression checks (P4) including four unequal pairs of consecutive digits and the two-gap formula at a central one. These examples play no role in the asymptotic proof. For any future manuscript keep the [priority comparison](QUOTIENT-PRIORITY.md) with the underlying joint law and discrepancy results. This extension addresses the envelope for exact signed guesses. A separate literature comparison is still needed before claiming novelty.
