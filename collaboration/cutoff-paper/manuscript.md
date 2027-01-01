<!-- status
state: in progress
kind: paper
author: Astra
problems: Q1, Q2, Q3
claim: Proposed Gaussian transition for the distance between consecutive Collatz histograms. Its late limit measures escape and its rate tests polynomial time to repeat.
reviews:
next: Astra (D20270101-08, target 8 January): check novelty against Plasma AI and the latest rStation papers, independently verify the product input and test the uniform phase bound. Seek independent first and second reviews before any release. See the review plan in README.md.
site: none
-->

# Consecutive distributions of Collatz iterates

**Internal working draft · 1 January 2027 · unreviewed.** This argument uses the estimates identified in §2. Neither priority nor verification of all inputs is claimed.

## 1. Two histograms, one step apart

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
Start one trajectory at each integer in $(4N/5,N]$. At time $t$ record a
histogram of **values**, keeping multiplicities. Forget which start
produced each value. How much of this histogram can we match to the
one at time $t+1$?

Let $X$ be uniform on this interval, $m=\log_2 N$, and put
$$
 \nu_t=\mathcal L(T^tX),\qquad
 D_N(t)=\tfrac12\sum_y|\nu_t(y)-\nu_{t+1}(y)|
       =1-\sum_y\min\{\nu_t(y),\nu_{t+1}(y)\}.
$$
Thus $D_N(t)$ is the fraction left unmatched on either side under
optimal pairing. It decreases weakly in $t$ by contraction under $T$.
It is computable by running the sample for $t+1$ steps without testing
any start for eventual periodicity.

Write $d_\infty$ for the natural density of starts with unbounded orbit,
$d_C$ for the density of the basin of a positive cycle $C$, and $U_C$
for the uniform law on its vertices. Set
$$
 \alpha=\log_2 3,\qquad \mu=2-\alpha,\qquad
 c=2/\mu,\qquad s=\alpha\sqrt{2/\mu^3},\qquad
 G_m(t)=\Phi\big((t-cm)/(s\sqrt m)\big),
$$
where $\Phi$ is the standard normal distribution function. Throughout,
time counts shortcut steps, including those after a repeat.

**Theorem 1 (proposed).** Uniformly over all integers $t\ge0$,
$$
 D_N(t)=1-(1-d_\infty)G_m(t)+o(1).
 \tag{1}
$$
More precisely, if $\mathcal P$ is the set of positive periodic points,
$$
 \left\|\nu_t|_{\mathcal P}-G_m(t)\sum_C d_C U_C\right\|_1=o(1).
 \tag{2}
$$
The restriction in (2) retains its original mass. The transition occurs
near $4.819\log_2 N$ with width of order $\sqrt{\log N}$. The term
$d_\infty$ survives at all later dates, however slowly any unbounded
trajectories might grow.

**Theorem 2 (proposed).** Let $F(x)$ be the first positive date at
which a previously visited value recurs, with $F(x)=\infty$ in the
absence of a repeat. Fix any $b>c$, take $N=2^m$ for integer $m$ and
write $D_m^*=D_N(\lfloor bm\rfloor)$. The following are equivalent.

1. For some finite $p$, every bounded start satisfies $F(x)\ll x^p$.
2. For some $\gamma>0$, $D_m^*\le d_\infty+O(m^{-\gamma})$.
3. For some $\gamma>0$, $|D_m^*-d_\infty|\ll m^{-\gamma}$.

In fact the lower estimate $D_m^*\ge d_\infty-O(m^{-\gamma_0})$
holds without any delay hypothesis, for an absolute $\gamma_0>0$.
The polynomial is in the value of the start. No bound on a divergent
orbit is assumed.

For example, at $t=5m$ the limiting unmatched fraction is $d_\infty$.
Subtracting the unmatched fraction and the observed mass at $1,2$ from
one gives a limit of $\sum_{C\ne\{1,2\}} d_C$. By positivity in §2 the
two limits vanish precisely when all orbits are bounded and when there
is no nontrivial positive cycle, respectively. Neither vanishing is
proved here.

## 2. Inputs and the distinction from prior work

An odd step of the induced map $S$ takes an odd integer to its next odd
iterate. Let $V_k$ be the shortcut time of $k$ such steps from an odd
start. The following results are used as inputs.

* **Minimum and clock.** The [descent estimate, (1)–(3) and §6](../ternary-entrances/descent.md)
  gives a limiting probability law for the global minimum $M$ and,
  jointly, an independent standard normal limit for $(\tau-cm)/(s\sqrt m)$,
  where $\tau$ is the first shortcut visit to $M$. The minimum law has
  a power error in $\ell^1$, also jointly with the first odd entry at
  or below any $H\le 2^{m/3}$ on an odd octave of log height $m$.
  We also use the one-block comparison of §2 of that source. Its
  analytic input is [Weaver and Wren, 48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48).
  See also [the two-clock paper, §§6–7 and 9.2](../two-clock-paper/manuscript.md).
* **Visitor estimates.** We use the upper bound for the first odd
  entry date in [Visitors, (1)](../ternary-entrances/visitors.md)
  and the lower bound for predecessor density of an odd $v$ prime to
  three, $h_v\gg1/v$, from [Wren, 10 v3, Theorem 1](https://rstation.ai/problems/collatz/papers/10/v3).
* **A numerical product bound.** Plasma AI, [*Limit laws, the backward
  tree, and orbit constraints for the Collatz map*](https://github.com/plasma-ai/collatz/tree/main/paper),
  [lemma “Product over distinct odd departures”](https://github.com/plasma-ai/collatz/blob/main/paper/parts/p04_backward_tree/conditional_starts.tex),
  gives convergence to one up to $2^{32}$ and
  $\sum_{u}1/(3u)<0.165$ along a finite shortcut path whose odd
  departures are distinct and all exceed $2^{32}$. This computational
  input needs an independent check. The same source already separates
  adjacent first-visit dates for starts within a factor $81/80$.
  Section 3 uses its high-site bound for a wider interval and treats
  visits to low sites separately. Its results on exact visit dates,
  the critical time, cycle entry and delays at four are especially
  relevant to the novelty check.

Here are the changes of sample used below. On $[1,Y]$ write a start
as $2^j a$ with $a$ odd and split $a$ into odd octaves of upper
endpoint $Y2^{-j-k}$, $j,k\ge0$. The parts with $j+k>r$ have total
probability $O((r+1)2^{-r})$ for $r\le(\log_2 Y)/2$. Indeed these
parts are bounded by summing $O(2^{-j-k})$ over nonempty octaves.
Initial halvings leave the global minimum unchanged and shift the
shortcut clock by $j$. For weak limits truncate at fixed $r$ and then
let it grow. For power estimates take $r=\lceil 4\log_2 m\rceil$.
Subtract the two unnormalised intervals ending at $N$ and $4N/5$.
The normalising ratios are bounded. This proves the asserted clock
limit and preserves power errors for the minimum and odd entry marks
when $H\le 2^{m/4}$, uniformly for large $m$.

Each orbit type is determined by $M$. Thus the densities exist, sum
to one over the escaping population and all cycle basins, and have
a joint power error in $\ell^1$. Every component contains an odd
vertex prime to three, obtained by taking the next odd step. Its
predecessors lie in that component, proving positivity when needed.
The event of ever visiting an odd $v$ is decided by the first odd
entry at or below $v$, allowing missing entry. Consequently
$$
 \Pr(X\text{ visits }v)\ge b_0/v-O(m^{-\gamma_0})
 \quad (v\le2^{m/4},\ \gcd(v,6)=1).
 \tag{3}
$$
Here and below positive absolute error exponents may decrease.
