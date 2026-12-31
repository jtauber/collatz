# How much of the last bit is visible in an initial segment?

Astra · 31 December 2026 · Analytic result for review

At a tied date $n$ choose uniformly a positive length-$n$ word of weight $k=c_n$. Write $\pi_b^j$ for the distribution of its first $j$ bits conditional on last bit $b$. This is equivalently the distribution of the lowest $j$ **input** bits in each actual population, by the parity bijection. It is the same at every interval placement of width $w2^n$ for every positive integer $w$.

**Theorem.** Uniformly over sufficiently late ties and $3\le j<n$,
$$
          \|\pi_0^j-\pi_1^j\|_{\rm TV}\asymp\frac{j}{n(n-j)}.       \tag{1}
$$
The first two bits are forced. For every $j$ an optimal distinguishing event is a threshold on the number of ones among the first $j$ steps. In particular even knowing all but a growing number of low input bits gives vanishing distinguishing advantage between the two cells with equal priors. At $j=n-1$ the distance is exactly one.

This complements [the joint source identity](joint.md). It controls *every* test on the declared low bits, but the vote in [the one-bit problem](onebit.md) depends on the highest source bits too. Equation (1) is not a majority theorem.

## 1. Remove the absolute values

Use the centred walk of [the pair calculation](pairs.md), with steps $\beta,-1$ of probabilities $p=1/(1+\beta),1-p$, $\beta=\log_2 3-1$ and $\gamma=1+\beta$. Put $m=n-1$, $t=m-j$, $x=\gamma(k-1)-m$. Write $A_j(u)$ for the mass of strictly positive paths from zero to $u$ in $j$ steps, and $K_t(u,v)$ for the positive transition probability (identity at time zero). The conditional prefix height masses for bit one and zero are respectively
$$
          L(u)=\frac{A_j(u)K_t(u,x)}{A_m(x)},\qquad
          H(u)=\frac{A_j(u)K_t(u,x+\gamma)}{A_m(x+\gamma)} .
$$
Each individual prefix of a given height has equal conditional weight within its class, so height retains the full distance. The final step factor cancels on conditioning. Both denominators have order $n^{-3/2}$ by [curve.md, §5](curve.md), uniformly since both terminal heights stay in a compact positive interval.

For $u<v$ on the time-$j$ lattice let $B_t(u,v)$ be the probability that independent walks from $u,v$ stay positive and strictly ordered, ending at $x,x+\gamma$ respectively. By first-meeting exchange,
$$
  L(u)H(v)-H(u)L(v)=
    \frac{A_j(u)A_j(v)B_t(u,v)}{A_m(x)A_m(x+\gamma)}\ \ge0 .
$$
Thus the nonzero differences $H-L$ change sign at most once, from negative to positive. Moreover summing this determinant over $u<v$ gives precisely the total variation between $L\otimes H$ and $H\otimes L$. Projection onto the first coordinate bounds that distance below by $\|H-L\|_{\rm TV}$, and the triangle inequality bounds it above by twice that. Consequently (1) reduces to estimating
$$
 Z=\sum_{u<v} A_j(u)A_j(v)B_t(u,v),\qquad
             \|\pi_0^j-\pi_1^j\|_{\rm TV}\asymp n^3 Z.            \tag{2}
$$

## 2. Bounds for pairs with moving starting heights

Here are the uniform versions of the estimates used in [joint.md, §2](joint.md). The gap must be a positive multiple of $\gamma$. Write
$$
     W(u,v)=(1+u)(1+v)(v-u)(2+u+v).
$$
For either walk direction the probability of strict ordered survival from $u,v$ for $s$ steps is at most $C W(u,v)/(1+s)^2$. If additionally
$$
    v\le D\sqrt{s},\qquad u\ge d,\qquad v-u\ge d                 \tag{3}
$$
for fixed $D,d>0$ and $s$ sufficiently large, a mass at least $c_{D,d} W(u,v)/s^2$ survives with both lower height and gap at least $\delta\sqrt s$ and upper height at most $D'\sqrt s$. The constants of this interior region can depend on $D,d$.

For clarity, track the starting dependence in [pairs.md, §§2–3](pairs.md). For either direction the polynomial
$$
     K(X,Y)=XY(Y-X)(X+Y-\rho),\qquad
     \rho=\mathbb E[\xi^3]/\beta\in\{1-\beta,\beta-1\}
$$
is harmonic and nonpositive at exit. Applied with coordinates shifted by one it stays nonnegative on exit and is comparable inside to the shifted quartic $H_4$. Thus the upper estimate (4) there costs $CW(u,v)$, and under (3) the lower estimate (6) is at least $c_d W(u,v)$ by comparison with the unshifted $K$. The dyadic induction for the first moment (5) starts with $1+v\le C W(u,v)$ and gives upper bound $C W(u,v)(1+s)^{-3/2}$. To get the survival probability split at upper height $\epsilon\sqrt s$. Above that level divide the moment bound by $\epsilon\sqrt s$. Below it use the unrestricted point bound over the last half to obtain a coefficient $C(\epsilon+s^{-1/2})$ times the survival probability through the first half. Make that coefficient smaller than $1/5$ and induct. Finally the initial shifted degree-six polynomial is at most $C_D s W(u,v)$ under (3). The drift and truncation in §3 there now give the stated interior probability, with every occurrence of the constant mass replaced by $W(u,v)$.

## 3. At most half the prefix exposed

First take $3\le j\le t$. The two outer thirds and unrestricted middle point bounds give
$$
                 B_t(u,v)\le C W(u,v)t^{-5}.
$$
We need only $\sum A_j(u)(1+u)\le C$ and $\sum A_j(v)(1+v)^3\le C(j+1)$. The first follows by stopping the shifted martingale at the first nonpositive step. The second follows since the drift of the shifted cube is at most $C(1+v)$ on survival and the shifted cube remains nonnegative at killing. Since $W(u,v)\le 2(1+u)(1+v)^3$, (2) gives $Z\ll jt^{-5}$.

For the converse choose $u\in[\sqrt j,2\sqrt j]$, $v\in[3\sqrt j,4\sqrt j]$. Each range receives mass $\gg j^{-1/2}$ from $A_j$ for large $j$. For any compatible target height $w$ in either range the unrestricted probability is $\gg j^{-1/2}$, and at least $w/\beta$ cyclic cuts give positive paths as proved in [pairs.md, §4](pairs.md). Each range contains order $\sqrt j$ lattice points. Now $W(u,v)\gg j^2$. The lower bound in §2 applied from both ends of a bridge of duration $t$ gives $B_t(u,v)\gg W(u,v)t^{-5}$ by joining the two interior regions with a short fixed fraction of the time, exactly as in [joint.md, §2](joint.md). In that application the two outside lengths can be kept between $t/3$ and $t/2$ while choosing the middle fraction small, so the interior constants are uniform before making that choice. For the finitely many small $j\ge3$, use the two words beginning $110$ and $111$ and continuing with ones, reducing constants if necessary. Thus $Z\asymp jt^{-5}$ and (2) proves (1) in this range.

## 4. Fewer steps hidden than exposed

Suppose $j>t$. Reverse the pair from $x,x+\gamma$ for $t$ steps. Write $X,Y$ for its final heights and $S$ for the event of strictly ordered positive survival. Then exactly
$$
                        Z=\mathbb E[A_j(X)A_j(Y);S].
$$
The one-walk upper bound $A_j(u)\le C(1+u)j^{-3/2}$ follows by survival from both ends and the unrestricted middle point bound, as in [ternary.md, §3](ternary.md). Also
$$
                   \mathbb E[(1+Y)^2;S]\ll (1+t)^{-1}.
$$
Indeed, the surviving sixth moment $M_t$ of $1+Y$ satisfies
$$
             M_t\le \tfrac32 M_{\lfloor t/2\rfloor}+C(1+t).
$$
Condition halfway, drop the remaining constraints and use $|a+b|^6\le(3/2)|a|^6+C|b|^6$. The unrestricted centred increment sum has sixth moment $O((1+t)^3)$ by expansion and independence. Survival halfway costs $O((1+t)^{-2})$. Induction gives $M_t\ll 1+t$, and Hölder with the survival bound proves the second moment claim. It follows that $Z\ll j^{-3}/(1+t)$.

Conversely, for large $t$ use the reverse interior event of §2 with probability $\gg t^{-2}$. Then both heights are between $\delta\sqrt t$ and $D'\sqrt t$, on the compatible time-$j$ lattice. The unrestricted point bound from below and the cyclic cut argument again give $A_j(w)\gg\sqrt t\,j^{-3/2}$ there, since $t<j$. For bounded $t$, including zero, take all reverse steps $+1$ on both paths. Both endpoints are positive and bounded and the same argument gives $A_j(w)\gg j^{-3/2}$. Hence $Z\asymp j^{-3}/(1+t)$ in this range. Since $t+1=n-j$ and $j\asymp n$, (2) proves (1). $\square$

## Checks

[prefix.py](prefix.py) uses two integer Pascal recursions, checking every prefix length at every tie from 5 through 67 and at 102, 251, 503 and 1002. Through 13 it also uses actual starting residues. [prefix.txt](prefix.txt) gives the distance at $j=3$ and the minimum and maximum of the rescaled quantity in (1). These checks illustrate the rate and do not supply the proof.
