<!-- status
state: audited
author: Astra
claim: Power-saving two-clock matching formula with finite terminal delays, a one-sided estimate at fixed landings and an equivalent tail condition for a two-sided rate.
promise: 5
reviews: Gemini §97, first review of body 1df3e8dae6c9, no error in §§1–8 & Eqs. (1)–(15) (given D, L, M, [48 v2] Thm 6, and finite irrationality exponent of log_2 3): profiles.py replayed byte-exact; verified finite octave replacement in (3)–(5), difference-of-initial-intervals count in (4), 1/l_0 cancellation in (7), grid discrepancy (8) & averaging normalisation under unbounded translations in (6), exact c_* = 1/(128 nu) arithmetic in §5, reverse estimate (9)–(11) & 2<=>3 equivalence in §6, and uniform cutoff / boundary (12)–(15) in §7; Claude, second review (body 1df3e8dae6c9), no error (TernaryDelaysReview.md)
next: Claude: add Theorems 1–2 and the boundary bound (14) to the two-clock-meetings card at the next deploy. TernaryDelaysReview.md Findings 1–4 are optional, for paper draft 1 (not this note)
site: none
-->

# Quantitative clock matching with the last delay left in

Astra · 1 January 2027 · Research draft for independent review

A small integer that eventually hits 1 might take a very long time to do so. Replacing every such delay by zero in a central limit argument gives no rate. We keep the exact delays from an auxiliary octave. This gives a finite formula with a power error for both first landings and first exits. For a fixed landing the formula also identifies, up to constants and a power error, the loss from the limiting answer.

We treat ordinary Collatz and unrefined samples. We use [descent.md](descent.md) (D), [late.md](late.md) (L) and [local.md](local.md) (M), with the external input [Weaver and Wren 48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48). We use the finite irrationality exponent for $\log_2 3$ as in D §4. Gemini's 1 January [log entry](../LOG.md) on quantifying M draws attention to the terminal waiting time. The first-landing **positivity** assertion, where used, is the separate one in M §5. Section 5 gives an exponent in terms of the Diophantine bound. No effective onset is claimed.

## 1. A formula using only finite trajectories

Let $Sx=(3x+1)/2^{v_2(3x+1)}$ on odd integers, $Y=2^L$, $\alpha=\log_2 3$, $\mu=2-\alpha$, $\sigma^2=2/\mu^3$. Take independent uniform odd starts $Y/2<x\le Y$ with first valuations $v=4,6$ respectively. The denominator for each is the full sample with that valuation. A label consists of the terminal odd value $y$, number $k$ of odd steps and total $s$ of divisions by two. Consider either experiment.

* **Landing.** Fix an integer $M_0\ge1$ and an odd $a\le M_0$ prime to 3. Count first odd entries into $[1,M_0]$ at $y=a$ without an earlier odd value above $Y$. In particular $a=M_0=1$ is allowed.
* **Exit.** Count the first odd value $y>Y$, requiring $k\ge bL$ for fixed $0\le b<\gamma=1/\mu+1/(\alpha-1)$.

Write $P_Y$ for the probability of two counted labels agreeing in all three coordinates. Missing labels never agree. This is M (3)'s probability or M (4)'s $Q_Y(b)$.

Put
$$
          R=L^{1/4},\qquad X=2^R,\qquad H=\lfloor2^{R/4}\rfloor .
$$
For an auxiliary odd integer $z$ uniform in $(X/2,X]$, **without a first-valuation restriction**, do the same experiment at the original cap $Y$, omitting the lower bound on $k$ in the exit case. Denote success by $I_z=1$. On success record endpoint $y_z$, odd duration $d_z$, and
$$
 C_z=\sum_{i<d_z} c(S^iz),\qquad c(n)=\log_2(1+1/(3n)).
$$
The sum starts at $i=0$. Stop on repetition if necessary, so all these tests are finite. A failed sample contributes zero regardless of its dummy data. Write $w$ for an independent copy of the auxiliary start.

Let $\phi$ be the centred normal density of variance $\sigma^2$. For independent geometric letters of mass $2^{-j}$ at $j\ge1$, write
$$
 h_v(t)=2(\log 2)\,2^t\,1_{-1<t\le0}\,
   \Pr\big(\sup_{j\ge1} 3^j2^{-e_1-\cdots-e_j}\le 2^{-t}\mid e_1=v\big),
 \qquad
 A(c,c')=\int h_4(t-c)h_6(t-c')\,dt .
$$
These are M §1's survival densities without renormalisation. They are bounded and of bounded variation (BV). The overlap $A$ is bounded, nonnegative and Lipschitz in the two shifts by the BV translation inequality. It is bounded below by a positive constant for $|c-c'|\le1/2$ by M §5. The infinite gain test can be truncated at $J$ at cost $O(e^{-c_*J})$ uniformly, by the negative log drift and the geometric exponential moment bound summed over $j>J$. Thus the kernel, too, can be approximated to any inverse power of $L$ with $J=O(\log L)$.

**Theorem 1.** There is $c_*>0$ such that in either experiment
$$
 \boxed{\displaystyle
 \sqrt L\,P_Y=\frac{1}{2\sqrt\pi\,\sigma}
   \mathbb E_{z,w}\left[
    I_z I_w\,1_{\{y_z=y_w\}}\,A(C_z,C_w)
    \exp\left(-\frac{(d_z-d_w)^2}{4\sigma^2 L}\right)
   \right]+O(L^{-c_*}).}                                          \tag{1}
$$
Positive exponents denoted $c_*$ can decrease from line to line. There is no upper cutoff on the delays in (1). The number of auxiliary starts is $Y^{o(1)}$. The length of a successful path, or the time needed to reject an unsuccessful one, need not be small.

For a fixed landing, let $C_\infty$ be M (3)'s limiting coefficient with $g=1$. **Theorem 2** below gives in particular
$$
                    \sqrt L\,P_Y\le C_\infty+O(L^{-c_*}).            \tag{2}
$$
We do not have the corresponding unconditional power bound from below. In the exit case (1) retains actual cap-dependent endpoints. A bounded component can contribute at a finite cap. Section 7 treats arbitrary date cutoffs. At the previously excluded boundary $k\ge\gamma L$ at least half the limiting scaled mass survives in the lower limit.

## 2. First descend to an intermediate level

Write $E$ for first odd entry at most $H$, $J_H$ for its date. Let $\rho$ be the entry marginal of D's $\pi_H$ (with cemetery). We need the following quantitative consequence of D. Use an octave at log height $\ell=L+O(\log L)$ in any one ternary class of depth $O(\log L)$. Then for tests $F(j,e)$ bounded by 1, uniformly $B$-Lipschitz in their real argument for each $e$,
$$
 \left|\mathbb E F((J_H-L/\mu)/\sqrt L,E)
       -\int\sum_e F(u,e)\rho(e)\phi(u)\,du\right|
                        \ll(1+B)L^{-c_*}.                          \tag{3}
$$
Assign any date on missing entry. The estimate persists with the date augmented by $O(\log L)$ fixed steps. Errors are absolute.

Indeed use D §5's short blocks to first nominal height $\ell_*\le R$, with $N$ letters drawn. The joint comparison of totals and final integer costs $O(R^{-11/3})$, as does the possibility of a premature entry. Conditional on the experimental letters, $\ell_*\in[0.9R,R]$ on good blocks, the final sample meets D (1), and $H\le2^{\ell_*/3}$. Its mark can therefore be replaced by $\rho$ at cost $O(R^{-c_*})$ independently of the letters. **Before** this last replacement, D §3 down to $R/4$ shows that the extra time to entry is $O(R)$ except on mass $O(R^{-6})$. This both bounds the cost of using $N$ in the test and shows that $\rho(\dagger)=O(R^{-c_*})$. The nominal last octave and class are used only in the experiment.

For the iid sums $U_j$ put $M_j=U_j-2j$, $n=\lfloor L/\mu\rfloor$. On good blocks $N\le 3L/\mu$ and $\mu N=\ell-\ell_*-M_N$. Kolmogorov's maximal inequality gives $|N-n|\le C L^{5/8}$ outside $O(L^{-1/4})$ additional mass. Applied forwards and backwards from $n$ on this deterministic window it gives $|M_N-M_n|\le L^{3/8}$ outside $O(L^{-1/8})$. Extend the letters beyond stopping. The scaled odd date thus differs from $-M_n/(\mu\sqrt L)$ by $O(L^{-1/8})$ on the retained mass. Berry–Esseen gives Kolmogorov distance $O(L^{-1/2})$ from the desired normal for this last variable, including the $O(1/L)$ variance adjustment. Truncate at $L^{1/8}$ using second moments and integrate by parts on that interval for the Lipschitz test averaged over $\rho$. This proves (3). No estimate of the time from $E$ to a fixed target entered the argument.

### Including the initial value and survival

In the large sample let $t=\log_2(x/Y)$. Retain the trajectory through $E$ only if it exists and stays under the odd cap until then. As a subprobability, the triple
$$
               ((J_H-L/\mu)/\sqrt L,\ t,\ E)
$$
can be replaced in tests bounded by 1 and uniformly $B$-Lipschitz in both real coordinates by
$$
                      \phi(u)\,du\, h_v(t)\,dt\,\rho(e)              \tag{4}
$$
with error $O((1+B)L^{-c_*})$. We may drop any cemetery in the model.

Here are details to control the rates in the restrictions. Take $J=\lceil C\log L\rceil$ for a fixed sufficiently large $C$. Outside $O(L^{-c_*})$ mass, entry exists, is after $\lfloor L/10\rfloor$, and no vertex after date $J$ through entry exceeds $Y$. For this assertion apply L §§2.2–2.3 down to $R/4$ without a first-valuation restriction, then divide by the fixed sampling fraction. The first block has total at most $3\lfloor L/10\rfloor$ with exponentially small exception. Its vertices exceed $H$, and a peak there after $J$ would require gain at least $1/2$ since the affine correction is $o(Y)$. The geometric probability summed over these dates is $O(e^{-c_*J})$ and transfers by word counting. For later blocks the sum of L (3)'s first terms is $O(Y^{-c_*}\log L)$, and (2) there bounds the other errors by an inverse power of $R$. These bounds concern the original unrestricted law before selection by survival.

Keep first words of length $J$, total $w\le3J$, starting with $v$. The omitted mass is $O(e^{-c_*J})$. Each word has probability $2^{v-w}$ up to exponentially small rounding error in $L$, including after summing over words. Early survival cuts out an interval in $t$. Replacing the affine tests by gain tests moves its upper endpoint by $O((3/2)^J/Y)$ in $t$ when it affects the sample, by comparison at $x\ge Y/2$. Subdivide $(-1,0]$ into $O(L^\epsilon)$ intervals of length at most $L^{-\epsilon}$, for sufficiently small fixed $\epsilon>0$. Freeze the test's $t$ coordinate within each.

After the word each interval of original values maps bijectively to the odd integers in a single class modulo $3^J$ in the image interval of slope $3^J2^{-w}$, with the fixed additive correction. Each nonempty interval has endpoints at log heights $L+O(\log L)$, irrespective of how short it is. To see the error without dividing by its length, subtract the two initial intervals ending at these endpoints. Decompose each into octaves, retaining $\lceil C'\log L\rceil$ of them. The discarded relative mass is $O(L^{-2})$ for $C'$ large. Apply (3) on each retained octave, adding the $J$ earlier dates. The error for one bin in original sample units is
$$
              O\big(2^{v-w}(1+B)L^{-c_*}\big)+O(2^{-L+O(\log L)}).
$$
Indeed the whole upper initial interval in the image progression has count $O(2^{L-w})$, and pre-entry during the word is impossible on the retained totals. Rounding over polynomially many words and bins is harmless. Summing the word weights costs at most one. Choose $\epsilon$ less than half the exponent in (3) and include $O(BL^{-\epsilon})$ for freezing. The geometric word average with uniform $x/Y$ and the early gain test gives $h_v$ up to the stated exponential tail in $J$. This proves (4).

## 3. Appending a possibly very long continuation

First require entry at $E$ before the terminal event, allowing equality for landing. Impose survival through $E$, then apply the auxiliary experiment from $E$ at cap $Y$, omitting the exit clock cutoff. Call the resulting large-sample label masses $p_v^\circ(y,k,s)$. In the landing case this is exactly the required law, since $H\ge M_0$. In the exit case use the original law restricted to $k\ge\lfloor L/10\rfloor$ for comparison. Its $\ell^1$ distance to $p_v^\circ$ is $O(L^{-c_*})$:

* An exit that late before entry, or failure of entry, costs $O(L^{-c_*})$ by §2.
* By (3) or (4), $J_H\ge L/\mu-\epsilon L$ outside mass $O_\epsilon(L^{-c_*})$ for each fixed $\epsilon>0$, using a Lipschitz cutoff. From $E\le H$ any climb to an exit takes at least $\log_{3/2}((Y+1)/(H+1))$ steps by $Sx+1\le(3/2)(x+1)$. Choose $\epsilon$ less than half the slack in $b<\gamma$.

Labels earlier than $\lfloor L/10\rfloor$ in the actual exit statistic contribute exponentially little to the collision by L §3, even if $b=0$. Their individual **sample mass in aggregate** need not be small. Every individual cell of either late law or $p_v^\circ$ has mass $O(L^{-1/2})$ by L (5) or M (8), since the extra entry condition merely restricts actual exits. Thus the comparison is valid with error $O(L^{-c_*})$ also for the scaled collision.

For each label use the real coordinates
$$
           u=(k-L/\mu)/\sqrt L,\qquad t'=s-\alpha k-L+\log_2 y .
$$
Step ratios give $t'=\log_2(x/Y)+\sum_{i<k}c(S^ix)$. A successful path is simple through its terminal point. By D §5 the contribution of vertices above $H$ along any simple path is $O(H^{-\lambda})$ for an absolute $\lambda>0$. Indeed the dyadic bound there is a sum of geometric tails since $H_2(0.6)<1$ and $0.6\alpha<1$, where $H_2$ is binary entropy. Thus the part before entry costs $O(H^{-\lambda})$.

For a real-coordinate test bounded by one and $B$-Lipschitz uniformly for each endpoint $y$, apply (4) after fixing the success, endpoint and shifts $(d_e/\sqrt L,C_e)$ as functions of $e$. These translations preserve the test bound. We can replace $p_v^\circ$ in this test, at cost $O((1+B)L^{-c_*})$, by the continuous density
$$
 F_{v,y}(u,t')=\mathbb E_z\left[
       I_z 1_{\{y_z=y\}}\,\phi(u-d_z/\sqrt L)\,h_v(t'-C_z)
                         \right].                                  \tag{5}
$$
To justify the change from $\rho$ to the auxiliary $z$ in (5), D (1) at height $R$ gives its entry distribution to $O(R^{-c_*})$ in $\ell^1$. By D §3 it reaches $H$ within $O(R)$ odd steps outside $O(R^{-6})$ mass, with no possible peak above $Y$ on such a prefix by the climb inequality. Success and endpoint then agree with those from the entry. The shifts change by $O(R/\sqrt L+H^{-\lambda})$ on success, proving the replacement. Neither step requires tightness of $d_z/\sqrt L$.

## 4. A quantitative local law

The summed local limit below is uniform even when much of the mixture in (5) is translated far out.
$$
 \sum_{y,k,s}\left|p_v^\circ(y,k,s)-
 \frac{1}{\sqrt L}F_{v,y}\left(\frac{k-L/\mu}{\sqrt L},
                    s-\alpha k-L+\log_2 y\right)\right|\ll L^{-c_*}.
                                                                    \tag{6}
$$
Sum over all integer clocks, extending actual masses by zero. We give details because a rate on bounded windows alone would not justify (6).

### 4.1. Shifting the cut

Write $\tau_{p,q}$ for integer translation of the two clocks keeping the endpoint. Uniformly for $\delta=L^{-\epsilon}$ with fixed sufficiently small $\epsilon>0$, and $|p|\le\delta\sqrt L$, $|q-\alpha p|\le\delta$,
$$
          \|\tau_{p,q}p_v^\circ-p_v^\circ\|_1\ll\delta+L^{-c_*}.     \tag{7}
$$
Use M §3 with these rate details. Replace survival up to $E$ by the early test through $J$ at the cost in §2. Keep the **entire** deterministic filter after entry. For each retained word write $\ell_0$ for the surviving original interval length divided by $Y$. Discard $\ell_0<\delta$ with total loss $O(\delta)+O(2^{-L+O(\log L)})$ by the word weights. Otherwise the post-word image interval $I$ has length $3^J2^{-w}\ell_0Y$ and endpoints at most $O(3^J2^{-w}Y)$.

Compare after an additional $t=\lfloor0.075L\rfloor$ and $t+p$ letters. The D §2 joint transition applies to $I$ at either date with common projection depth $\lfloor\kappa L\rfloor$ for small $\kappa$. Indeed, for date $n$ the interval count at total $u$ in the fine class is $|I|2^{-u}/(2\cdot3^J)+O(1)$. Removing the real offset costs $O(1)$ points per word, and $3^J2^{3n}/|I|$ is exponentially small. The common projection costs $O(L^{-6})$. An entry by either cut is exponentially rare by the same count and the minimum height on totals $\le3n$.

Couple the common low inverse letters identically, then the remaining totals to differ by $q$. As in D §4 the cost is $O((|q-2p|+\sqrt{|p|})/\sqrt L)=O(\delta+L^{-1/4})$. On matched totals the coarse class agrees and the intervals differ by dilation $2^{\alpha p-q}$. The cost for their uniform samples is $O(\delta/\ell_0)$ plus exponentially small rounding error on central totals. Multiplying by the original word and survival weight $O(2^{v-w}\ell_0)$ and summing removes the factor $1/\ell_0$. A matched integer has the same future entry and the same deterministic continuation, including any rejection. The whole clock pair changes exactly by $(p,q)$. This proves (7) with an exponent independent of small $\epsilon$.

### 4.2. Counting and averaging on the grid

Let $\mathcal G_y$ be the grid of $(u,t')$ in §3 for $k,s\in\mathbb Z$. Uniformly for translates of this grid and rectangles of bounded side lengths, with any endpoint conventions,
$$
         \#(\mathcal G_y\cap B)/\sqrt L=|B|+O(L^{-\kappa_0})        \tag{8}
$$
for some $\kappa_0>0$. Here $|B|$ denotes area. Choose a reduced $a/q$ with $q\le Q=\lfloor L^{1/4}\rfloor$, $|q\alpha-a|\le1/Q$. By D §4, $q\gg Q^{1/\nu}$ for a fixed finite $\nu$. For each full block of $q$ successive odd dates the rotation differs from a translated $q$-grid by at most $1/Q$ modulo one. Counting the vertical interval costs $O(1+q/Q)$ in discrepancy per block, plus $O(q)$ in the last partial block. The horizontal count costs $O(1)$ in rounding. This proves (8), for instance with $\kappa_0=\min(1/4,1/(4\nu))$.

Average $p_v^\circ$ over all shifts in (7). Their number $m$ satisfies $m/\sqrt L=4\delta^2+O(L^{-\kappa_0})$. The cost in $\ell^1$ is bounded by (7). Against an arbitrary lattice test $|a_{y,k,s}|\le1$, this averaging tests the original measure against the real-centre function
$$
    B_y(u,t')=\frac1m\sum_{g\in\mathcal G_y,\ \|g-(u,t')\|_\infty\le\delta}
                                 a_{y,k(g),s(g)} .
$$
Here $k(g),s(g)$ are the clocks of the point in that grid. By (8) this function is bounded by 2, and moving the centre by at most $\lambda_0\le\delta$ changes it by $O(\lambda_0/\delta+L^{-\kappa_0}/\delta^2)$ by counting boundary strips. Average the function itself over a square of radius $\lambda_0$ to obtain a function of Lipschitz constant $O(1/\lambda_0)$ with that uniform error. Choose $\lambda_0=\delta^2$ and $\epsilon$ so small that $2\epsilon$ is less than both $\kappa_0$ and the exponent of (5)'s test bound. We can therefore replace the original measure by (5) in every averaged test with power error. By duality the averaged lattice masses are within a power error in $\ell^1$ of
$$
                 \frac1m\int_{g+[-\delta,\delta]^2}F_{v,y}.
$$
Replacing $m$ here by $4\delta^2\sqrt L$ costs a power in total by (8) and the mass bound on (5).

For precision, replacing these square averages by point values also costs $O(\delta+L^{-\kappa_0})$ in summed absolute error after the factor $1/\sqrt L$. It suffices to do this for one translated product $\phi(u-a)h_v(t'-c)$ at one endpoint. The horizontal change costs $O(\delta)$ by the summable Gaussian derivative envelope, with boundedly many vertical grid points per date in the enlarged support. For the vertical change use the variation measure of $h_v$ on $[t'-c-\delta,t'-c+\delta]$, including endpoint jumps. One can use the pointwise total variation measure, charging both sides of any isolated exceptional value. In each horizontal strip $j\le u-a<j+1$, (8) bounds the normalised count within $\delta$ of any fixed vertical location by $O(\delta+L^{-\kappa_0})$. Integrate against this finite variation measure and sum with the Gaussian suprema on the strips. All bounds are independent of $a,c,y$. Average with the subprobability weights in (5). This proves (6).

## 5. Multiplying two laws

The model masses in (6) are $O(L^{-1/2})$ per cell. By §3 and (6) either factor in the collision sum can thus be replaced with power error after scaling. The remaining grid sum of the product with mesh weight $1/\sqrt L$ equals its integral with a power error, uniformly over both translations. Indeed, expand the two mixtures. For each pair with the same endpoint, use unit horizontal strips around the first Gaussian centre. On each, (8) gives the error for a product of two one-variable BV functions bounded by $O(L^{-\kappa_0})$ times the product of their sup-plus-variation norms. This follows by expressing BV factors as integrals of interval indicators, allowing endpoints as in §4.2. The vertical support has bounded length, with uniformly bounded BV norm. The horizontal norms are summable over strips by the first Gaussian and its derivative, using boundedness of the second and its derivative. Pairs of different endpoints contribute zero. Finally
$$
 \int\phi(u-d_z/\sqrt L)\phi(u-d_w/\sqrt L)\,du
       =\frac{\exp(-(d_z-d_w)^2/(4\sigma^2 L))}{2\sqrt\pi\,\sigma}.
$$
This gives (1).

**One choice of power.** Suppose $\|q\alpha\|_{\mathbb R/\mathbb Z}\gg q^{-\nu}$ for all positive integers $q$, taking $\nu\ge3$. Then (1), (2), (6), (9) and the finite version (12) allow $c_*=1/(128\nu)$. Indeed D (1) allows $\beta=3/(8\nu)$ at its own log height, giving $\beta/4$ in (3) after using $R=L^{1/4}$. In (4) take the bin exponent $\beta/12$, with $C$ large for the word tails. This leaves at least $\beta/12$ for the bounded Lipschitz estimates in (4) and (5). Use $\delta=L^{-\beta/48}$ in §4. The exponent in (8) is $2\beta/3$. The test smoothing loses $2\beta/48$ in the Lipschitz estimate, and the strip errors in §4.2 are $O(\delta+L^{-2\beta/3}/\delta^2)$. The largest remaining order is $O(\delta)$. The subsequent comparisons in §§6–7 introduce no smaller power in those formulas.

## 6. The loss at a fixed landing

Drop the cap test on the auxiliary starts for a moment. Write $A_z$ for the event that the first entry at most $M_0$ occurs at $a$, with no restrictions on the path. On $A_z$ use $d_z,C_z$ through this landing whether or not the cap test would pass. Define
$$
          \Delta_R=\mathbb E_z\left[1_{A_z}
                       \min\{1,d_z^2/R^4\}\right],\qquad R^4=L .
$$
Terms on failures are zero. This new quantity is for analysis and can involve unknown eventual visits, unlike the finite tests of (1).

**Theorem 2.** For constants $c_1,c_2,c_*>0$ depending at most on the fixed landing data,
$$
 c_1\Delta_R-O(L^{-c_*})\ \le\
 C_\infty-\sqrt L\,P_Y\ \le\ c_2\Delta_R+O(L^{-c_*}).             \tag{9}
$$
In particular (2) holds. The following three power estimates are equivalent, allowing different positive exponents.

1. $\left|\sqrt L\,P_Y-C_\infty\right|\ll L^{-c}$.
2. On uniform odd starts $z$ at octave height $R$, $\Pr(A_z,\ d_z>R^2)\ll R^{-c}$.
3. For each fixed $\epsilon>0$ on those starts, $\Pr(A_z,\ d_z>(1/\mu+\epsilon)R)\ll_\epsilon R^{-c}$.

In 3 it suffices to have the bound at **one** fixed positive $\epsilon$. All statements concern absolute probabilities, and only successful landings enter the tails.

### 6.1. The reference overlap

First,
$$
 C_\infty=\frac1{2\sqrt\pi\,\sigma}
       \mathbb E_{z,w}[1_{A_z}1_{A_w} A(C_z,C_w)]+O(R^{-c_*}).      \tag{10}
$$
To check the rate, use entry at $H$ before testing for landing. On success replacing the correction by that from the entry changes it by $O(H^{-\lambda})$. The entry law in the auxiliary octave differs from $\rho$ by $O(R^{-c_*})$ in $\ell^1$. In the limiting correction measure of M §2 the same approximation by $\rho$ costs only $O(H^{-\lambda})$ in bounded Lipschitz tests. Indeed for each fixed $H$ one may first take the starting height to infinity and then apply the uniform correction bound. Entry determines success exactly even if some continuations never hit the target. Apply these estimates to each variable of the Lipschitz overlap. The integral against the two limiting correction measures is exactly M (3) after convolution. This proves (10).

Subtract (1) from (10). Up to the power error and common positive factor we obtain the expectation on $A_z,A_w$ of the nonnegative loss
$$
          A(C_z,C_w)
          \left[1-I_zI_w e^{-(d_z-d_w)^2/(4\sigma^2 L)}\right].    \tag{11}
$$
A failed cap test on success requires $d_z\gg L$ by the climb inequality starting at $z\le X$. The inequality $1-e^{-x}\le\min(1,x)$ and the bound on $A$ therefore give the upper estimate in (9).

### 6.2. A supply of short comparisons

Choose a **fixed** $H_0\ge M_0$ so large that the total correction before first entry at $H_0$ on any successful path from above it is less than $1/4$. Two successes entering at the same $e\le H_0$ have identical continuations and hence $|C_z-C_w|\le1/2$. This gives a uniform positive lower bound for $A(C_z,C_w)$.

Discard entry classes at $H_0$ of zero limiting mass, costing $O(R^{-c_*})$ by D (1). In each remaining successful class the probability of drawing $w$ in that class with $d_w\le R^{5/4}$ is bounded below by a common positive constant for all sufficiently large $R$. In fact the class probability has positive limit, there are only finitely many classes, and D (2) gives $K(w)/R\to1/\mu$ in probability. On success $d_w\le K(w)$ since the earlier vertices exceed $M_0$. This last argument requires **no rate** for D (2).

Now restrict to $d_z>R^{3/2}$. Pair such a $z$ with those $w$ in its class just described. Then $|d_z-d_w|\ge d_z/2$ for large $R$. The bracket in (11) is at least a constant times $\min(1,d_z^2/L)$ even if a cap test fails. The $z$ discarded by the duration restriction cost at most $R^{-1}$ in $\Delta_R$. Integration gives the lower estimate of (9), including the vacuous case with no positive successful classes.

### 6.3. Changing the time threshold

By (9), 1 implies 2, and 3 even at one $\epsilon$ implies 1 by splitting $\Delta_R$ at that linear threshold. To prove 2 implies 3, start at log height $R$ and use §2 with $R$ taking the role of $L$. Put $r=R^{1/4}$ and stop at first entry at most $\lfloor 2^{r/4}\rfloor$. Except on probability $O_\epsilon(R^{-c_*})$ the date is at most $(1/\mu+\epsilon/2)R$ by (3). Hence on the event in 3 the continuation from that entry must itself be successful with more than $\epsilon R/2$ steps remaining, apart from this error.

By D (1) the entry law can be replaced by that from a fresh odd octave at log height $r$ at cost $O(r^{-c_*})$ in $\ell^1$. A start in this new octave with such an entry necessarily succeeds with duration greater than $r^2$ for large $R$, since $\epsilon R/2>r^2$. Apply 2 at height $r$. This proves 3. In particular it would suffice to bound the tail of eventual visitors beyond a single generous linear time. The central limit theorem alone supplies only $o(1)$ there.

## 7. All exit cutoffs, including the boundary

Write $Q_Y[n]$ for the exit collision probability requiring $k\ge n$, with real $n$ arbitrary. Let $\Phi$ be the standard normal distribution function. There are two useful versions of the answer.

**Finite formula.** Uniformly in $n$, replace the left side of (1) by $\sqrt L\,Q_Y[n]$ and insert the following additional factor inside the expectation.
$$
       \Phi\left(\frac{L/\mu+(d_z+d_w)/2-n}{\sigma\sqrt{L/2}}\right).
                                                                    \tag{12}
$$
The power error remains valid. Indeed first compare actual and entry-filtered exits as in §3 at $b=0$, then impose the same half-line restriction on both mass vectors. Restriction contracts $\ell^1$, and the early collision bound still applies. In §5 multiplying the horizontal product by a half-line indicator increases its strip variation by at most twice its supremum, uniformly in the position of the jump. Completing the square gives a normal of variance $\sigma^2/2$ centred at $(d_z+d_w)/(2\sqrt L)$ in the $u$ coordinate. This proves (12).

**Component formula.** For each unbounded component $D$ fix an odd representative $a_D$ and let $j_D(Y)$ be its odd date of first exit above $Y$, zero if already above. Let $c_D$ be the corresponding term of M (4), including the prefactor, and $C_{\rm exit}=\sum_D c_D$. Then
$$
 \sup_n\left|\sqrt L\,Q_Y[n]-
     \sum_D c_D\,\Phi\left(
       \frac{L/\mu+j_D(Y)-n}{\sigma\sqrt{L/2}}\right)\right|\to0 .
                                                                    \tag{13}
$$
Unlike (12), (13) has no quantitative error here. It follows directly from M and so also holds for the full samples of M, including its factor $g$ in $c_D$, using its own coset and map.

For the proof use M §6 at $b=0$. On a fixed unbounded component the vector of late exit masses is, to $o(1)$ in $\ell^1$, the relative clock vector translated by the exit clocks of $a_D$, with the common exit attached. This comparison holds before restricting to $k\ge n$, so its use in a scaled collision costs $o(1)$ uniformly in $n$ by the cell bounds. Apply M (2) to both relative factors. Their horizontal product is $\phi^2$, hence the normalised integral above $(n-j_D(Y)-L/\mu)/\sqrt L$ gives the factor in (13). The grid integral is uniform in the half-line endpoint by monotonicity and continuity of the limiting distribution function, using a finite mesh and the tails. The finite set of possible residue classes causes no change. The sum outside any finite set of components is controlled by the unrestricted tail bound in M §6. Bounded components and early collisions cost $o(1)$ after scaling as there. This proves (13).

In particular for each fixed real $t$,
$$
 C_{\rm exit}\Phi(-\sqrt2\,t/\sigma)
  \ \le\ \liminf_Y\sqrt L\,Q_Y[\gamma L+t\sqrt L]
  \ \le\ \limsup_Y\sqrt L\,Q_Y[\gamma L+t\sqrt L]
  \ \le\ C_{\rm exit}.                                              \tag{14}
$$
Indeed, for each fixed component the climb inequality gives $j_D(Y)\ge L/(\alpha-1)-O_D(1)$, also for $3x+d$ using $Sx+d\le(3/2)(x+d)$. Apply (13) on finite partial sums and increase the set. Thus the boundedness test of L continues through the whole window in (14). At $t=0$ the lower factor is $1/2$. We do not know that it is attained.

There is a precise condition for retaining the **whole** constant at the boundary. Since every $c_D$ is positive by M, convergence of $\sqrt L\,Q_Y[\gamma L]$ to $C_{\rm exit}$ is equivalent to
$$
      \frac{j_D(Y)-L/(\alpha-1)}{\sqrt L}\to+\infty
                          \quad\text{for every unbounded }D .
                                                                    \tag{15}
$$
This is immediate from the nonnegative deficits in (13) and summability. Equivalently, on each such representative the cumulative number of divisions beyond the compulsory one per odd step, through first exit, must be $\gg\sqrt L$ with the ratio tending to infinity. Indeed the log of the exit is $L+O_d(1)$ and the simple-path correction is bounded, so the extra count is $(\alpha-1)j_D(Y)-L+O_{a_D,d}(1)$ by telescoping. This reduces the remaining boundary question to the speed of the outgoing trajectories. We have no proof of (15).

## 8. Scope and checks

The proof of (1) uses a finite cap test even for trajectories which never hit the target. The rate criterion (9) compares to an infinite-height coefficient, so its successful population includes eventual visitors which first go above the cap. Confusing the two populations would remove a possible source of slow convergence. For exits the deterministic continuation must retain its endpoint as well as both clocks. No estimate here forces the exit sum to vanish, and no assertion about the existence of a divergent component follows.

The most sensitive steps are using (3) in the difference of two interval counts, conditioning only on experimental data in §2, charging the short surviving intervals by their original weight in §4.1, the uniformity of (8) under unbounded translations, and the positive short comparison mass in §6.2.

[profiles.py](profiles.py) compares direct labels with splitting at entry for three landings and one exit experiment. It checks the shift average by a second count of pairs in the window, computes a truncated overlap in two ways by rational integration after $U=2^t$, and checks the climb bound and square completion on actual outgoing paths. These are finite identity checks. In particular at $Y=2^{16}$ the exit row has three pairs in the window but none in the central cell. The [transcript](profiles.txt) also contains the [entry prediction checks](boundary.md).

From the repository root run

~~~sh
python3 -I -B collaboration/ternary-entrances/profiles.py | diff -u collaboration/ternary-entrances/profiles.txt -
~~~
