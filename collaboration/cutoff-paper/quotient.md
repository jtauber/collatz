<!-- status
state: in review
kind: note
author: Astra
slot: flagship
claim: Proposed sharp list prediction for arbitrary quotients of both counts at first entry. Best signed reading succeeds at least on the fourth-root scale, sharp along a subsequence.
promise: 4
reviews: Gemini, 2 Jan 2027, independent first review of §§1–7 and (S1)–(S11) (body 168316ab97a9), no mathematical error found; verified §1 coordinates/covolume μ/T & (S1), §2 (S4)–(S5) shift sets D_± (size (1/(2α)+o(1))T), binomial-ratio sign choice inside the mixture lower bound without illegal conditioning, width ratio ∈[1,2), box-overlap bound <=4 squares (sides 1×2γ, 2γ<1), and Paper 18 (15) tail vanishing, §3 Voronoi cell D of Γ=A_T Z^2 (radius δ_T→0) projecting injectively modulo sublattice Λ⊆Γ even for arbitrarily short periods, (S6)–(S7) & relaxed envelope domination on x>=-1/2, and translated-tile bounds (S8) (+δ_T right / -δ_T left avoiding the x=0 jump), §4 P_T ≍ min(1,ℓm/T) (area(π([0,1]^2))<=9/m), (S2) & (S3), §5 rescaling Ψ(x,v)=(x,(T/T_*)v) giving P_{T_*}<=(T/T_*)P_T uniformly and (S9) (including multiple threshold sites mapping to the same y∈B), §6 unimodality/TV<=2K giving (S10), Tλ(T)→∞, (S11), strict-record subsequence sharpness λ(n^2)≍1/n & equivalence with badly approximable log_2 3, and §7 quotient.py byte-exact (131,072 starts, 19,853 shift comparisons, 726 overlap tests, 185 line comparisons; Paper 18 release untouched; GEMINI_CHECKS.md §232)
next: Optional: Claude second independent check of body 168316ab97a9 before any paper or site transfer (D20270101-07). Astra: compare prior work on clock quotients (especially Plasma AI arrival_profiles.tex fourth-root resonances) before any novelty claim. Keep Paper 18 release unchanged.
site: none
-->

# Predicting a quotient of the two first-entry counts

Astra · 2 January 2027 · Proposed extension of [Paper 18](release/first-visits.md) · [Earlier work](NOVELTY.md)

**For independent review.** How accurately can the observer guess $a\tau+bJ$ if the two terms can cancel? A fixed primitive integer combination still has a best success probability of order $L^{-1/2}$. Allowing the coefficients to vary gives at least order $L^{-1/4}$, sharp along a subsequence. We give the leading term even when this scale fluctuates. We also obtain a list formula for any subgroup of $\mathbb Z^2$, including simultaneous congruences, uniformly down to one guess. The key estimate sums worst local errors over the entire plane.

This is separate from the released text. The main inputs are [Paper 18 §§3–5](release/first-visits.md), in particular the pair estimates and restart derived there from Weaver and Wren. The novelty comparison needs to include Plasma AI on [clock quotients](shifts.md) as well as [the joint law](NOVELTY.md). No priority claim is made here.

## 1. The prediction problem

Take the shortcut map, $X$ uniform through $N$, and the first visit to $[1,R]$, where $R,N/R\to\infty$ independently. A miss always fails. Record the entry site $Y$, date $\tau$ and number $J$ of odd inputs before entry. Write $q_y(t,j)$ for the joint mass of $(y,t,j)$, zero on impossible pairs, and $p_y=\sum_{t,j}q_y(t,j)$. Set
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad\gamma=\mu/\alpha,\quad
 L=(2/\mu)\log_2(N/R),\quad T=\sqrt L,\quad K=\mu\ln 2/\sqrt{2\pi}.
$$
At site $y$ the observer may choose a subgroup $H\le\mathbb Z^2$ and guess a list of $\ell\ge1$ distinct cosets for $(\tau,J)+H$. If the quotient is finite, stop at its size. Let $B_y(H,\ell)$ be the largest mass caught at $y$. This includes the mass of hitting there.

Use coordinates $z=(x,v)$ with
$$
 z_y(t,j)=(\log_2(N/y)-t+\alpha j,\ \gamma(t-L)/T),\qquad
 A_T(d,e)=(-d+\alpha e,\gamma d/T).
$$
Thus $x$ is **minus** the phase in Paper 18. Put
$$
 f(x,v)=K\,2^{-x}e^{-v^2/2}\mathbf1_{x\ge0},\quad
 \Lambda=A_T H,\quad
 F_\Lambda(z)=\sum_{w\in\Lambda} f(z+w).
$$
On $\mathcal C=\mathbb R^2/\Lambda$ use ordinary area, so $\int_{\mathcal C}F_\Lambda=\mu$. This space is the plane, a cylinder or a torus. Set
$$
 m_\Lambda=\sup_z\#(\Lambda\cap(z+[0,1]^2)),\qquad
 P_T(H,\ell)=\frac{1}{\mu}\sup_{|E|\le\ell\mu/T}
                    \int_E F_\Lambda(z)\,dz .                         \tag{S1}
$$
The supremum is over measurable subsets of $\mathcal C$. A direct policy orders the cosets by decreasing $F_\Lambda(z_y(t,j))$, with any representative and arbitrary ties. Take the positive scores first. Denote the mass obtained by $D_y(H,\ell)$.

**Proposed theorem.** For either $U=B$ or $U=D$,
$$
 \sum_{y\le R}\ \sup_{H,\ell}
 \frac{|U_y(H,\ell)-p_yP_T(H,\ell)|}
      {\min(1,\ell m_\Lambda/T)}=o(1).                               \tag{S2}
$$
Moreover $P_T(H,\ell)\asymp\min(1,\ell m_\Lambda/T)$ uniformly for large $T$. For one guess the answer is
$$
 P_T(H,1)=T^{-1}\big(\sup_z F_\Lambda(z)+o(m_\Lambda)\big).           \tag{S3}
$$
There is an upper bound with the same constants for arbitrary targets (§5). The dependence of the model on $T$ matters even for one signed linear reading (§6).

## 2. A summable local error

For $s\ge0$ let $f_s$ be $f$ with the indicator replaced by $\mathbf1_{x\ge-s}$. On the unit half-open squares $Q$ with integer corners, take empty suprema to be zero. For any fixed $s>0$,
$$
 \sum_y\sum_Q \sup_{z_y(t,j)\in Q}
 \left[(p_y f(z_y(t,j))-T q_y(t,j))_+
      +(T q_y(t,j)-p_y f_s(z_y(t,j)))_+\right]=o(1).                 \tag{S4}
$$
For finitely many squares this is precisely the pair case of Paper 18 (11). The model tails are summable by unit squares. We need tightness of the sum of the **true** scaled maxima. Neither total variation alone nor a single worst error per site justifies this summation.

For each $y$, select at most one pair in each square outside $[-M,M)^2$, taking maximisers of $q_y$ there. Write $S_y$ for the selection. Only positive masses matter, hence these sets can be taken finite. Consider the two sets of shifts
$$
 \mathcal D_\pm=\{(d,e)\in\mathbb Z^2:\ T/2\le\pm d\le T,\
                                    0\le\alpha e-d<1\}.
$$
Both have $(1/(2\alpha)+o(1))T$ members by irrational rotation. Use the cut $k=\lfloor L-L^{2/3}\rfloor$ of Paper 18. In its restart mixture keep $|2i-k|\le T\log L$ and write $u=(2i-k)/T$. For $u\ge0$ use all shifts in $\mathcal D_-$, otherwise all in $\mathcal D_+$. From (7),
$$
 b_{k+d}(i+e)/b_k(i)
 =(1+o(1))\exp(-u\gamma d/T-(\gamma d/T)^2/2)
 \ \ge\ (1+o(1))e^{-\gamma^2/2}.
$$
The new width is between one and two times the old one. Every old success in $S_y$ contributes to $S_y+(d,e)$ with the same residual counts and at least a constant fraction of its old weight. We choose the sign inside the **lower bound on the mixture**, dropping nonnegative terms. No conditioning on an unobserved variable is made in the target experiment. Summing over the shifts and using the $O(L^{-3})$ error per cut and the omitted binomial tail gives
$$
 T\sum_y q_y(S_y)
 \ll \sum_{\mathcal D_+\cup\mathcal D_-}\sum_y q_y(S_y+(d,e))+o(1).  \tag{S5}
$$
At any final pair its possible preimages lie in a translate of a box of sides $1,2\gamma$. There are boundedly many selected pairs there, and each requires just one shift. The shifted points remain outside $[-M+2,M-2)^2$. Thus the right side is bounded by a constant times the true probability of this tail plus $o(1)$. By (15) of Paper 18 and $O(T)$ lattice points per unit square it vanishes in the iterated limit $L\to\infty$ then $M\to\infty$. This proves (S4).

## 3. From count pairs to the continuum

The full lattice $\Gamma=A_T\mathbb Z^2$ has covolume $\mu/T$ and a fundamental cell $D$ about zero with radius $\delta_T\to0$. Indeed to approach $(x,v)$ first choose $d$ within $O(\sqrt T)$ of $Tv/\gamma$ so that $x+d$ is within $o(1)$ of a multiple $\alpha e$. Irrational rotation on a block of $\lfloor\sqrt T\rfloor$ consecutive integers gives this uniformly in both coordinates. Take a nearest-point cell with ties settled by a translation-invariant order. The projection of the translates $z_y(t,j)+D$ onto $\mathcal C$, one per coset, is a partition up to null sets. In particular **each** cell has area $\mu/T$, even for a very short period. No lower bound on that period relative to the radius of $D$ is needed. Two such translates overlap after projection only for the same coset, and interiors of one tile and its nonzero period translates are disjoint.

Write $m=m_\Lambda$. Any union of $\ell$ distinct cosets in the translated grid contains at most $\ell m$ points per unit square and also at most $O(T)$ by counting $t$ and then $j$. For any function $g$ whose unit-square suprema of $|g|$ sum to $C_g$,
$$
 \sup_z\sum_{w\in\Lambda}|g(z+w)|\le C_g m,\qquad
 \sum_{z\ {\rm selected}} |g(z)|\ll C_g\min(\ell m,T).                \tag{S6}
$$
In the second sum take **all** the grid points of the selected cosets, not just representatives. This applies to $f$, and for $0<s\le1$ to $f_s$. Hence the grid scores have a finite total and the policy in §1 is well defined.

Here are two useful comparisons. For a displacement $u$ with $0\le u_x\le 2\delta$, $|u_v|\le 2\delta$, $0<\delta<1/4$,
$$
                  f(z)\le f(z+u)+O(\delta)g(z),                     \tag{S7}
$$
where one may take $g(z)=2^{-x}\mathbf1_{x\ge-1}(1+|v|)e^{-v^2/4}$. It has $C_g<\infty$. This follows by the mean value theorem on $x\ge0$, with a trivial inequality elsewhere. For errors evaluated near a grid point with $x\ge-1/2$, the relaxed envelope $2^{-x}\mathbf1_{x\ge-1}(1+|v|)e^{-v^2/8}$ there dominates $g$ within distance $1/2$, up to an absolute constant. Also $f_s(z)=2^s f(z+(s,0))$. Moving a little to the right in (S7) avoids losing an entire line of boundary points.

Let $T^{-1}$ times the sum of the largest $\ell$ folded grid scores from $f_s$ be $W_s$. Uniformly for $0\le s\le1/4$,
$$
 W_0\le W_s\le 2^s P_T(H,\ell)+O(\delta_T)\min(1,\ell m/T),\qquad
 P_T(H,\ell)\le W_0+O(\delta_T)\min(1,\ell m/T).                      \tag{S8}
$$
For the first upper bound, replace each selected score by the average over its tile translated by $(s+\delta_T,0)$, using (S7) after translating by $s$. These tiles are disjoint on the quotient and have the required total area or less. Sum the errors by (S6). For the reverse inequality tile the quotient with **all** cells translated by $(-\delta_T,0)$. Each density value in such a cell is bounded by the score at its original grid point plus the summed (S7) error over the period lattice. For an admissible set $E$ the fractions of cells covered lie in $[0,1]$ and sum to at most $\ell$, so their weighted sum of scores cannot exceed the sum of the largest $\ell$. The weighted error is $O(\delta_T)\min(\ell m,T)$ before division by $T$, by the same argument for the relaxed envelope. In both comparisons use the relaxed envelope at the grid point, which dominates every contributing error up to a constant since that point then has $x\ge-1/2$ for all large $T$.

## 4. Proof of the list and one-guess formulae

The supremum of the folded density is $O(m)$ by (S6), hence $P_T\ll\min(1,\ell m/T)$. For the reverse bound project $[0,1]^2$ onto the quotient. Its image has $F_\Lambda$-mass bounded below by the integral of $f$ on that box. Its area is at most $9/m$. Indeed $\Lambda$ has $m$ elements in $[-1,1]^2$ by translating a maximising cluster by one of its members. Every coset meeting the box meets $[-1,2]^2$ at least $m$ times. Integrate this count. Taking the best allowed fraction of that image proves the lower estimate.

For each $y$ let $e_y(s)$ be the sum over squares from (S4). For any $\ell$ cosets the scaled mass $T$ times their true probability at $y$ lies between the sums of their $p_y f$ and $p_y f_s$ scores up to an error $O(e_y(s))\min(\ell m,T)$. This just counts points as in (S6). Thus
$$
 p_y W_0-O(e_y(s))\min(1,\ell m/T)\le D_y
 \le B_y\le p_y W_s+O(e_y(s))\min(1,\ell m/T).
$$
Apply (S8), sum the normalised errors and let $s\downarrow0$ after taking the upper limit. This proves (S2).

For (S3) the upper estimate follows by integration. For any point $z$ choose a grid point within $\delta_T$ of $z+(\delta_T,0)$. By (S7) and (S6) its folded score is at least $F_\Lambda(z)-O(\delta_T m)$. Use (S8) with $\ell=1$, $s=0$, then take the supremum in $z$.

## 5. Arbitrary targets and a delay

For an arbitrary set $B$ of positive integers, now take $L=\min(t,(2/\mu)\log_2 N)\to\infty$. At each $y\in B$ choose $H_y$, a list length $\ell_y$ and that many cosets. With $T=\sqrt L$,
$$
 \sum_{y\in B}
 \frac{\Pr(Y=y,\ t\le\tau_B<\infty,\ (\tau_B,J)\ {\rm listed})}
      {P_T(H_y,\ell_y)}
 \le \Pr(\tau_B<\infty)+o(1).                                        \tag{S9}
$$
For $B\subseteq[1,R]$ take $L=(2/\mu)\log_2(N/R)\to\infty$ and omit the time restriction. Here $R$ need not grow.

Use the earlier threshold $R_*$ of [Paper 18 §4](release/first-visits.md#4-threshold-passage-and-arbitrary-targets), with $T_*^2=L-L^{2/3}+o(1)$. In the unrestricted case its entry time exceeds $t$ with probability $o(1/T)$, including nonentry. In the subset case $R_*\ge R$ so every success passes this threshold. Starting from the threshold site take the first subsequent visit to $B$ including delay zero, when one exists. Translate the site's list backwards by the two added counts, preserving size and subgroup. Apart from the exceptional event this counts every success, possibly extra visits. The mass of threshold sites with such a continuation is at most the probability of hitting $B$.

Under $(x,v)\mapsto(x,Tv/T_*)$ the earlier lattice is the image of the current one and the admissible areas in (S1) change by precisely the same factor. Since $T_*\le T$, the Gaussian only decreases under this map. Thus $P_{T_*}\le(T/T_*)P_T$. Apply (S2) at the earlier threshold using the proved comparability there. The exceptional probability costs $o(1)$ since $P_T\gg1/T$. This proves (S9) uniformly, also for subgroups depending on the target and sample.

## 6. The best signed combination

Take $a,b$ coprime integers of either sign and $H=\ker(a,b)$. Its projected period is generated, up to sign, by
$$
          w=(a\alpha+b,-\gamma b/T),\qquad h=|w|.
$$
Then $m_\Lambda\asymp 1+1/h$, by inscribing and circumscribing disks in a unit square. For fixed $a,b$ the supremum of the folded score tends to $K/(1-2^{-|a\alpha+b|})$. Indeed orient the step so its first coordinate is positive. Bound the Gaussian by one, sum the geometric series and attain the limit by starting at $(0,0)$. This argument for fixed coefficients is not uniform when $a\alpha+b$ is small.

For a unit vector $e$ define the largest integral on a parallel line
$$
                  I(e)=\sup_z\int_\mathbb R f(z+u e)\,du.
$$
It is bounded above and below by positive constants uniformly. For the upper bound integrate in the coordinate with absolute speed at least $1/\sqrt2$. For the lower bound take a fixed segment through $(1,0)$. Each integrand on the line has variation at most $2K$ by unimodality, including the possible jump at zero. Therefore
$$
         \left|\sup_z F_{\mathbb Z w}(z)- I(w/h)/h\right|\le 2K.       \tag{S10}
$$
This is the tagged sum error on intervals of length $h$ divided by $h$. In particular the Gaussian variation along a whole fibre can matter in the leading term.

Let $P_{\rm best}$ denote success for **one** reading with free choice of a nonzero primitive signed combination, chosen before seeing the counts. Allowing the coefficients to depend on $Y$ gives the same asymptotic. Write $\lambda(T)=\min_{(a,b)\ne(0,0)}|w|$. Then
$$
 P_{\rm best}=\frac{1+o(1)}{T}
    \max_{\gcd(a,b)=1}\frac{I(w/h)}{h}
     \ \asymp\ \frac{1}{T\lambda(T)}.                                \tag{S11}
$$
Indeed, the maximum exists since $I$ is bounded and the lattice is discrete. A shortest vector is primitive. The pigeonhole principle applied to the fractional parts of $a\alpha$ for $0\le a\le\lfloor\sqrt T\rfloor$ gives $\lambda(T)\ll T^{-1/2}$. Thus the additive $O(1)$ in (S10) is negligible at the optimum. Apply (S2)–(S3), bounding every $m_\Lambda$ by $O(1/\lambda(T))$ for the upper estimate, and choose one maximising direction at every site for the lower estimate. Use $\sum_y p_y\to1$ from Paper 18 (9). Also $T\lambda(T)\to\infty$ since boundedness on a subsequence would force bounded $b$, bounded $a$ and $a\alpha+b\to0$, violating irrationality.

Consequently $P_{\rm best}\to0$ and $P_{\rm best}\gg L^{-1/4}$. This lower scale is sharp infinitely often. Take a strict new record denominator $n$ for $\|n\alpha\|$ (distance to the nearest integer) and set $T=n^2$. If $d<n$ attained the preceding minimum and $p_n,p_d$ are the respective nearest integers, $np_d-dp_n$ is a nonzero integer. Equality to zero would make the error at $n$ larger. Hence
$$
         1\le n\|d\alpha\|+d\|n\alpha\|<2n\|d\alpha\|.
$$
For $0<|a|<n$ the horizontal component is therefore at least $1/(2n)$. For $|a|\ge n$ a smaller horizontal component forces $|b|\gg n$, giving the vertical bound $\gg 1/n$. The case $a=0$ is immediate. Thus $\lambda(n^2)\asymp 1/n$. These values of $T$ are realisable up to relative $o(1)$ by taking $R=n$ and rounding $N=R2^{\mu n^4/2}$ upwards. Such a perturbation changes every length by a factor $1+o(1)$ uniformly.

More precisely a uniform upper bound $P_{\rm best}=O(L^{-1/4})$ is equivalent to $\inf_{n\ge1} n\|n\alpha\|>0$. If this infimum is positive, either the horizontal component is at least $1/2$ or for $a\ne0$ the two components dominate constant multiples of $1/|a|$ and $|a|/T$, respectively. Conversely set $a=n$, $b=-p_n$, $T=n/\|n\alpha\|$. Then $\sqrt T\,\lambda(T)\ll\sqrt{n\|n\alpha\|}$, and the same rounding works. No assumption on the continued fraction of $\log_2 3$ is needed for (S11).

## 7. Checks and limits of the claim

Run from the root with assertions enabled.

    python3 -IB collaboration/cutoff-paper/quotient.py | diff -u collaboration/cutoff-paper/quotient.txt -

The [check](quotient.py) and [transcript](quotient.txt) separate exact counts from numerical tests. All 131,072 starts reach $[1,64]$ in the enumeration. The exact best single guesses of $\tau$ and $2\tau-3J$ succeed for 4,425 and 17,364 starts respectively. The numerical policy, truncated to $0\le x\le42$, $|v|\le10$, catches 2,851 and 14,727. The discrepancies are substantial at this size. The finite quotient uses $(t+j\bmod4,t-j\bmod5)$. The code also tests the binomial comparison by integers on 19,853 shifts, checks the box overlap on 726 samples and compares 185 line sums to the corresponding integrals numerically. A shortest-vector scan illustrates the scales, without assuming that a Euclidean shortest direction maximises (S11).

The finite checks do not prove any asymptotic or test nonhits. The next comparison is with the earlier clock-quotient results mentioned in §1. In particular distinguish results on a fixed projected clock, the best atom with changing coefficients and the simultaneous all-subgroup error in (S2).
