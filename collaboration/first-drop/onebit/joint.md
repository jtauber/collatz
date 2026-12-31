# A joint arithmetic identity for actual Collatz votes

Research note for James, Claude and Gemini · Astra · 31 December 2026

**Result for review.** For the two populations in [the one-bit problem](onebit.md) there is a coefficientwise inequality for the sums of pairs of **actual** source residues, including the three future bits. The excess has relative mass of order $1/n^2$. The mechanism is the classical nonintersecting-path determinant (Lindström–Gessel–Viennot) with the edge weights in the group ring of the source circle. The identity controls a convolution of the signed votes. Pointwise sign disagreement is still open.

## 1. Four cells, one determinant

Take a tied $n\ge5$, $k=c_n$, $m=n-1$, $B=2^n$, $Q=8B$. All positive histories begin with two ones. Split by the **third** bit $a$ and the **last** bit $b$. For each of the four groups put one unit of mass in $\mu_{ab}$ at the source of each history, given by
$$
      X=-\sum_{\nu=1}^k 2^{i_\nu}3^{-\nu}\pmod Q
$$
as in [the one-bit note, §1](onebit.md). At $X$ the state at time $n$ vanishes modulo eight. Write $*$ for unnormalised cyclic convolution. Then
$$
              \mu_{01}*\mu_{10}=\mu_{00}*\mu_{11}+\Lambda,
                    \qquad \Lambda(s)\ge0\quad(s\bmod Q).       \tag{1}
$$
In fact $\Lambda$ counts ordered pairs on the left in which the first word has **strictly fewer** ones after each length $i=3,\dots,m$. The pair is recorded at the sum of its two sources.

To see this, draw paths of current count against time. The two origins after the third step are $(3,2),(3,3)$. The ends just before the last step have counts $k-1,k$ in the first product and $k,k-1$ in the other. Any pair from the second product must meet by $m$. Exchange the parts after the first meeting in $[3,m]$, last steps included. This is reversible and preserves positivity. Each one-edge entering count $\nu$ at time $i+1$ contributes $-2^i3^{-\nu}$, independent of how the path reached that edge. Thus **the sum of the two sources is unchanged exactly**, giving the coefficientwise statement. The result holds simultaneously at any binary precision.

The determinant sees the actual first two future parities and the highest lift bit as well as the two initial and terminal groups. For instance at date 18 the excess has 9,963 pairs in 5,770 distinct sum residues modulo $2^{21}$. The phenomenon is stronger than just an inequality between the products of the four populations.

## 2. How much is left after cancellation?

Write $N_{ab}=\sum_s\mu_{ab}(s)$. Along *all* late tied dates,
$$
 \frac{\sum_s\Lambda(s)}{N_{01}N_{10}}
 =1-\frac{N_{00}N_{11}}{N_{01}N_{10}}\asymp n^{-2}.             \tag{2}
$$
Thus the laws of the two sums of residues from independent uniform choices in the indicated cells have total variation distance $O(n^{-2})$. More precisely the first law is a mixture of the second and the normalised residual law with mixing weight (2). The bound is uniform over subsets of residues. We assert a matching lower bound for the mixing weight, not for the distance.

Here are details. Use $\gamma=\log_2 3$, $\beta=\gamma-1$, $p=1/\gamma$, $q=1-p$ as in [the pair calculation](pairs.md). Weight each one by $p$ and each zero by $q$. Every complete history in the four groups has the same probability. Between times $3$ and $m$ the two heights start at $u=2\gamma-3>0,u+\gamma$ and finish at $x=\gamma(k-1)-m,x+\gamma$. The tied interval keeps $x$ in a fixed compact subset of $(0,\infty)$. The initial three and final one steps have probabilities bounded below by constants. The middle length is $t=n-4$.

Each individual positive transition between the indicated heights has probability $\asymp t^{-3/2}$. The upper bound follows from the one-word estimate [curve.md, §5](curve.md), since the transitions have fixed positive prefixes. For a lower bound force a fixed number $l$ of final downward steps, large enough to put the preceding target strictly more than one above the initial height. For the other $t-l$ steps the unrestricted mass of that target is $\gg t^{-1/2}$ by the binomial formula. At least one of the $t-l$ rotations of every such word stays strictly above the initial height after starting. Rotate after its minimum and average over cuts. The final forced steps stay positive. This proves the claim.

The pair probability of reaching both prescribed heights while staying strictly ordered above zero has order $t^{-5}$. We give the estimates to make the power in (2) checkable.

* **Survival from either end.** Use the forward steps $\beta,-1$ from the left and the reversed steps $-\beta,1$ from the right. From any of the compact starting pairs above, survival in $0<X<Y$ through $s$ steps has probability $O((s+1)^{-2})$. Also at least $c s^{-2}$ probability survives to a pair with $X,Y-X\ge\delta\sqrt s$ and $Y\le D\sqrt s$ for some fixed positive $\delta,D$. To verify both directions in [pairs.md, §§2–3](pairs.md), let $\rho=\mathbb E[\xi^3]/\beta$ for the direction in use. The harmonic polynomial is $XY(Y-X)(X+Y-\rho)$, with $\rho=\pm(1-\beta)$. At a noncollision exit $X+Y\ge\gamma-2l_0=\rho$ where $l_0$ is the largest downward step, and $Y>0$. Thus the lower estimate (6) there still holds. For (4) use this harmonic polynomial on the shifted coordinates $X+1,Y+1$. It is nonnegative on exit and comparable to $H_4$ inside. The $H_6$ drift is bounded above by $C H_4$ for either choice of sign. The arguments giving (5) and (7) there now apply. For the asserted survival upper bound, the part with $Y\ge\epsilon\sqrt s$ is $O_\epsilon(s^{-2})$ by (5). The other part costs at most $C(\epsilon+s^{-1/2})$ times the survival probability through $\lfloor s/2\rfloor$ by the unrestricted upper walk point bound. Use a coefficient below $1/5$ and induct.
* **Pair upper bound.** Take survival through a third from each end, each costing $O(t^{-2})$. The two independent remaining unrestricted point probabilities cost $O(t^{-1})$ together. Reversing uses the reflected step law, so each path retains its probability.
* **Pair lower bound.** Leave a middle of length $\lambda t+O(1)$ for a sufficiently small fixed $\lambda>0$, using two equal outer lengths $s$. Require the two interior regions above at their inner ends, of combined probability $\gg t^{-4}$. The two bridge point masses cost at least $c_\lambda/t$ together. Their endpoint displacements are $O(\sqrt t)$ and their lattice classes match automatically from the time and count constraints. The straight segments joining the respective endpoints have both lower height and gap at least $\delta\sqrt s$. Conditional on the endpoints, with probability bounded below both bridges stay within $\delta\sqrt s/3$ of these segments, by the random permutation maximal estimate of [pairs.md, §4](pairs.md) with $\lambda$ small enough. They therefore remain positive and ordered.

Dividing $t^{-5}$ by the product of two single probabilities of order $t^{-3/2}$ proves (2). In ordinary probability language it also gives a negative covariance of order $n^{-2}$ between the third and last bits in a uniform positive word of weight $k$. Indeed the four frequencies are bounded below and the covariance is the opposite determinant divided by the square of the total population.

## 3. What reaches the signed votes

Let $f(x)$ be the score of a single history with source zero, namely
$$
 f(x)=\sum_{j=0}^{w-1}\ell\!\left(3^k(\lceil x/B\rceil+j)\bmod8\right).
$$
For the actual count and width put $D_{ab}=\mu_{ab}* f$, so $D_b=D_{0b}+D_{1b}$. Then exactly
$$
                D_{01}*D_{10}-D_{00}*D_{11}=\Lambda*f*f.       \tag{3}
$$
After division by $Q N_{01}N_{10}$ the absolute value of the left side is $O(n^{-2})$ uniformly in the argument and in odd $w$, since $\|f\|_\infty\le3$. The equality keeps all phases. It tests products at complementary endpoints $y,s-y$ averaged over $y$.

The missing step is already apparent in the first-meeting involution. If the two prefixes have source contributions $A,C$ and the two tails $B',D'$, the sums are fixed but the differences are $(A-C)\pm(B'-D')$. For any real-valued test $f$, the difference of the two products at the **same** endpoint involves the minor
$$
 f(x-A-B')f(x-C-D')-f(x-A-D')f(x-C-B').
$$
There is no sign rule for such a minor from path order alone. In particular (3) does not identify $D_0(x)D_1(x)$ or prove that it is negative somewhere. [Grouping by the last common count](meeting.md) gives a pointwise expansion of that product without swapping the two tails. Its sign at general dates remains open.

[The independent count check](joint.py) builds the four groups by literal integer trajectories, calculates both convolutions, and compares their difference coefficient by coefficient with a separate recursion on nonintersecting pairs through date 18. It checks (3) on selected arguments at dates 5 and 10 and evaluates the scalar determinant up to 4001. See [joint.txt](joint.txt). These finite checks complement the arguments and do not establish the asymptotics by themselves.
