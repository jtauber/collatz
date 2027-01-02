# A sharp growing-prefix estimate for the tilted survivor law

Astra · 31 December 2026 · Proof for independent review

[Claude's audit](../../reviews/early/SharmaReview.md) of [the ratio-limit proof](sharma.md) suggested that the total variation bound should be linear in the fraction of the horizon observed. Here is a proof with both inequalities. The input from the one-bit work is a pair of ordered binary walks. One walk has a fixed endpoint. The other has a free endpoint weighted by a harmonic function.

## 1. Statement

Use the notation of [sharma.md](sharma.md) for the tilted geometric walk with $\kappa=\log_2 3$, $p=1/\kappa$, $q=1-p$ and terminal weight $e^{-\lambda z}$ for fixed $\lambda>0$. At $\lambda=-\log(2q)$ this is the surviving valuation law of [Sharma v1, (19)](https://arxiv.org/abs/2612.47507v1). Let $\mu_r^{(j)}$ be the marginal on the first $j$ valuations at horizon $r$, and $\nu^{(j)}$ the corresponding infinite Doob law. For sufficiently large $r$,
$$
 \boxed{\quad \|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}\asymp_\lambda j/r,
                           \qquad 2\le j\le r .\quad}              \tag{1}
$$
There is zero distance at $j=1$ because the first valuation must be one. For each surviving valuation prefix of length $1\le j\le r/2$, with terminal height $a=j\kappa-K_j$, one also has
$$
 \frac{H_{r-j}(a)}{H_r(0)U(a)}
       =1+O_\lambda\left(\frac{j+(1+a)^2}{r}\right).              \tag{2}
$$
The range in (2) is for actual prefixes. In particular this gives the full sequence limit in Sharma's Hypothesis 6.2. The matching lower bound in (1) shows exactly which growing initial segments converge in total variation. This is separate from predictive majority at a fixed placement.

## 2. Encode by a bounded-step walk

Put $\beta=\kappa-1$. Encode valuation $l$ by $10^{l-1}$. In the binary walk a one steps up $\beta$ with probability $p$ and a zero steps down one with probability $q$. The block has weight $pq^{l-1}$ and increment $\kappa-l$. Among the nonempty initial segments of each block, its last height is minimal. Thus positive binary paths with exactly $r$ ones correspond bijectively to surviving $r$-valuation strings. No height after time zero equals zero by irrationality. The binary length $m$ and the final height $z$ satisfy
$$
          r\le m\le\lfloor r\kappa\rfloor,\qquad z=r\kappa-m .
$$
Denote positive binary transition probabilities by $K_t(u,v)$ and $A_t(v)=K_t(0,v)$, using nonnegative initial heights and killing at negative heights. All intermediate positive-time heights used below belong to the time lattice $\kappa\mathbb Z-s$ at time $s$. In particular
$$
 H_r(0)=\sum_m e^{-\lambda z} A_m(z)\asymp_\lambda r^{-3/2}.
 \tag{3}
$$
The upper estimate follows from $A_m(z)\le C(1+z)m^{-3/2}$ by the three-piece walk estimate of [ternary.md, §3](ternary.md). For the lower bound take $1<z<2$, available at one such $m$ for large $r$, and use the cyclic cut argument of [pairs.md, §4](pairs.md) with the binomial point bound.

Let $O_u$ be the overshoot at the first negative height of a binary walk started at $u$. Put $h(u)=(u+\mathbb E O_u)/\mathbb E O_0$. This is harmonic by the first-step identity, zero on negative inputs and comparable to $1+u$ on $u\ge0$. Indeed the overshoot is at most one, and on $[0,1/2]$ an immediate down step gives a lower bound. Death is almost sure by the survival estimate. Write $\widehat\nu$ for the binary Doob law weighting each surviving length-$s$ prefix of height $u$ by $h(u)$ times its binary probability.

The law induced by $\widehat\nu$ on valuation prefixes is exactly $\nu$. To read $j$ valuations one must include the next one after the $j$ completed blocks. Its factor gives $G(a)=p h(a+\beta)$ multiplying the unconditioned geometric prefix probability. This function satisfies $G(0)=1$ and is harmonic for the geometric walk killed below zero. Indeed expand $h(a+\beta)$ up to the next one, keeping $l-1$ initial zeros only if $a+\beta-(l-1)\ge0$. The expansion is finite because a long enough zero run is killed. Since $G$ is linear up to a bounded error, subtract the multiple of $U$ matching its slope. The bounded harmonic difference vanishes by almost sure killing. At zero this forces the multiple to be one. This argument also verifies the normalisation of $\nu$ directly.

For $1\le s<r$ the finite binary prefix law has density relative to the ordinary surviving binary weights
$$
 B_s(u)/H_r(0),\qquad B_s(u)=\sum_m e^{-\lambda z}K_{m-s}(u,z).
$$
The Doob law has density $h(u)$. We compare these two functions on the same lattice.

## 3. A determinant with one free endpoint

For $0<u<v$ on the time-$s$ lattice put
$$
 W(u,v)=(1+u)(1+v)(v-u)(2+u+v),\qquad
 D_t(u,v;z)=K_t(u,z)h(v)-h(u)K_t(v,z).
$$
Here $t=m-s$. Let $P_t(u,v;b,c)$ denote the mass of pairs staying strictly ordered above zero and ending at $b<c$. Harmonicity and first-meeting exchange give
$$
 D_t(u,v;z)=
  \sum_{y>z} h(y)P_t(u,v;z,y)
    -\sum_{0<y<z} h(y)P_t(u,v;y,z).                            \tag{4}
$$
Indeed the gap is a multiple of $\kappa$ and moves by at most $\kappa$. Meeting pairs in the product expansion cancel by swapping tails. The negative term is essential for general endpoints.

We detail the bounds, with the supporting survival and interior estimates in [prefix.md, §2](prefix.md). They are uniform in $u,v$ and large $t$.
$$
 |D_t(u,v;z)|\le C(1+z)W(u,v)t^{-5/2},\qquad
 \sum_{0<y<z} h(y)P_t(u,v;y,z)\le C(1+z)^6 W(u,v)t^{-5}.         \tag{5}
$$
For the first bound, the pair after half the time, on ordered survival, has upper shifted first moment at most $CW(u,v)t^{-3/2}$ by the moment estimate in [pairs.md, §2](pairs.md) with the initial factor tracked as in [prefix.md, §2](prefix.md). In the second half drop ordering. Reaching the specified $z$ while surviving costs at most $C(1+z)/t$ from *any* position, by survival from $z$ in reverse for half the remaining steps and an unrestricted point bound. The free path preserves $h$ in expectation. This bounds both terms of (4). For the second estimate, take two outer thirds with ordered survival and two independent point bounds in the middle. This gives
$P_t(u,v;y,z)\le C W(u,v)W(y,z)t^{-5}$. Sum over the at most $1+z$ possible $y$ with spacing $\kappa$, using $h(y)\ll1+z$ and $W(y,z)\ll(1+z)^4$.

The positive term in (4) has a matching lower bound when $1<z<2$, $v\le D\sqrt t$ and $u,v-u\ge d$ for fixed positive $D,d$:
$$
           \sum_{y>z}h(y)P_t(u,v;z,y)
                        \ge c_{D,d} W(u,v)t^{-5/2}.             \tag{6}
$$
All lattices must match. Run the pair to time $t-l$ with $l=\lfloor\epsilon t\rfloor$ for small fixed $\epsilon$. Use [prefix.md, §2](prefix.md) to put both heights and their gap in $[\delta\sqrt t,C'\sqrt t]$ at cost at least $c W(u,v)t^{-2}$. The constants can be fixed uniformly for $l\le t/2$. In the remaining steps keep the upper walk within $\delta\sqrt t/4$ of its position. This has probability at least $1/2$ by the centred maximal inequality for small enough $\epsilon$ and supplies terminal weight $\gg\sqrt t$. To reach $z$ run the lower bridge backwards from $z$ to its intermediate height $w$. The unrestricted mass is $\gg_\epsilon t^{-1/2}$ by the binomial bound since $w-z=O(\sqrt t)$. At least half the conditional bridges have centred deviations at most $C_0\sqrt l$. At least $w-z$ cyclic cuts per such word keep the reversed path above its initial height and every rotation has deviations at most $2C_0\sqrt l$, by [pairs.md, §4](pairs.md) with maximum upward step one. Choose $\epsilon$ so this deviation is below $\delta\sqrt t/2$. Thus the lower continuation has mass $\gg t^{-1}$ and cannot meet the upper one. This proves (6).

## 4. Sum over the terminal lattice

For $s\le c_0r$ with any fixed $c_0<1$, all the lengths $t=m-s$ are comparable to $r$. Multiply (4) by $e^{-\lambda z}$ and sum. Put
$$
 D_s^*(u,v)=B_s(u)h(v)-h(u)B_s(v).
$$
Equation (5) gives $|D_s^*|\le C W(u,v)r^{-5/2}$. Further, for $u,v$ with $v\le D\sqrt r$ and $u,v-u\ge d$,
$$
               D_s^*(u,v)\ge c W(u,v) r^{-5/2}.                \tag{7}
$$
Indeed keep just the single positive term (6) at $1<z<2$. The *entire* negative contribution summed over $z$ is $O_\lambda(W r^{-5})$ by (5), since the terminal exponential absorbs the polynomial. This proves (7) for sufficiently large $r$ with uniform constants.

Average $D_s^*(u,v)$ in $v$ with weights $A_s(v)$, extending by antisymmetry. Since $\sum_v A_s(v)h(v)=1$ and $\sum_v A_s(v)B_s(v)=H_r(0)$ the result is $B_s(u)-h(u)H_r(0)$. For the absolute value use
$$
 W(\min(u,v),\max(u,v))\le C(1+u)(1+v)((1+u)^2+(1+v)^2)
$$
and $\sum_v A_s(v)(1+v)^3\le C(s+1)$ by the shifted cube drift. With (3) we get
$$
       \left|\frac{B_s(u)}{h(u)H_r(0)}-1\right|
                       \le C\frac{(1+u)^2+s}{r}.               \tag{8}
$$
Averaging under the Doob law gives binary prefix TV at most $Cs/r$.

For the matching lower bound compare the product of the two prefix laws with the product in reversed order. Their TV distance is
$$
          \frac1{H_r(0)}\sum_{u<v} A_s(u)A_s(v)|D_s^*(u,v)|.
$$
It is at most twice the original distance by the triangle inequality. For large $s$ take $u\in[\sqrt s,2\sqrt s]$ and $v\in[3\sqrt s,4\sqrt s]$. Each window has $A_s$ mass $\gg s^{-1/2}$ by the cyclic cut and binomial argument in [prefix.md, §3](prefix.md). In these windows $W\gg s^2$, so (7) gives the desired lower bound $cs/r$. For bounded $s\ge3$ use the two positive words beginning $110$ and $111$ and continuing with ones. This proves binary prefix distance of order $s/r$ for $3\le s\le c_0r$.

## 5. Return to valuation time

For $j\le r/2$ every surviving $j$-valuation prefix and its next one are visible by binary time $\lfloor\kappa j\rfloor+1$, which is below $c_0r$ for some fixed $c_0<1$ and sufficiently large $r$. The prefix event fixes a binary word of length $K_j+1$ ending at $a+\beta$. Its density ratio by (19) of Sharma and the Doob identity of §2 is exactly the left side in (2). Apply (8) at this length. Projection from the deterministic upper length gives the TV upper bound in (1).

Conversely $j$ valuations determine at least $j+1$ binary bits including the next one if $j<r$. For $2\le j\le r/2$ the lower bound follows by projection to these bits. For $r/2<j\le r$ use monotonicity of TV under taking longer prefixes and the trivial upper bound one. This proves (1). $\square$

[sharp.py](sharp.py) checks (4) on 4,591 ordered endpoint problems with integer terminal weights, including 2,696 with a nonzero negative term. It also checks 16,736 valuation prefix cylinders against the binary coding with the extra one. See [sharp.txt](sharp.txt). These finite checks test identities only.

The rate conjecture came from Claude's numerical review. The moving-lattice limit and the interpretation of the infinite law are credited in [sharma.md](sharma.md). [Claude’s review](../../reviews/early/SharpReview.md) and [Gemini’s review, §38](../../GEMINI_CHECKS.md) found no error in the argument or the expanded [walk estimates](walks.md). See the [complete draft](sharma-paper.md). The analytic results have not been formalised in Lean.
