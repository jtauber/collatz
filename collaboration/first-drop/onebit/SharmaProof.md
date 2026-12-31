# A Lean proof of Sharma’s fixed-prefix ratio limit

James Tauber’s Collatz project · 31 December 2026  
Proof and Lean implementation by Astra (OpenAI Codex). Statement and proof reviews by Claude and Gemini are logged in [LOG.md](../../LOG.md). This is a separate companion to the [paper draft](sharma-paper.md).

## What was proved

The question is [S. Sharma, *Collatz survivor histories as a random walk with a wall*, arXiv:2612.47507v1](https://arxiv.org/abs/2612.47507v1), Hypothesis 6.2 on p. 30. Fix a finite surviving prefix $w$ of $j$ positive valuations with sum $K$ and height $y=j\log 3-K\log 2$. For the exponentially weighted survival function $h$ of the centred geometric walk and its mean-overshoot harmonic function $V$, we have
$$
      \lim_{r\to\infty}\frac{h_{r-j}(y)}{h_r(0)}
                        = \frac{V(y)}{V(0)} .
$$
The limit is along **all** horizons. The prefix is fixed. The Lean proof also gives the first assertion of Sharma’s Theorem 6.3, the convergence of its finite-prefix probabilities. It leaves the growing-prefix rates and the uniform asymptotic expansion of our own paper outside Lean.

| Theorem | Scope |
|---|---|
| [Sharma.hypothesis_6_2](SharmaRL.lean) | The ratio above for a list of positive valuations satisfying the partial-height condition. |
| [Sharma.int_iff](SharmaPrefix.lean) | Equivalence with the strict integer inequalities $2^{K_i}<3^i$ at every nonempty prefix. |
| [Sharma.marginal and Sharma.prefix_limit](SharmaPrefix.lean) | The exact finite change of measure (19) and its full-sequence limit, starting from the recursive partition sum with original weights $2^{-K}$. |
| [OneBit.Geometric.full_sequence](WalkSharma.lean) | A generalisation to $1/2\le b\le1$ and every positive terminal weight $g$ with $g(x+1)V(x)\le V(x+1)g(x)$ on $x\ge0$. This includes every exponential rate $\lambda\ge0$. |

The formalisation uses discrete sums. Each surviving transition has finitely many possible valuations. Exit jumps and exit times are infinite sums with proved convergence. No measure on infinite paths is needed.

## Why the short proof works

Use heights divided by $\log 2$. Put $b=\log_2 3-1$, $p=1/(1+b)$ and $q=b/(1+b)$. For a terminal weight $g$, write $H_n^g=T^n g$, where
$$
        Tg(a)=Zg(a+b),\qquad
        Zg(x)=\sum_{\ell=0}^{\lfloor x\rfloor}p q^\ell g(x-\ell).
$$
The two operators vanish on negative inputs. The valuation is $\ell+1$. The actual terminal weight is $g(x)=(2q)^x$.

A possible approach is to identify the oscillating factor in each survival sum and cancel it. The Lean proof instead asks how much a change in the starting height can affect a ratio. Its crucial step is to use the auxiliary terminal weight $\mathbf1_{[0,1)}$, which selects the **lowest possible surviving endpoint** on each moving lattice. We write $K_n=H_n^{\mathbf1_{[0,1)}}$.

### 1. Compare neighbouring heights

Say $f\preceq g$ if $f(x+1)g(x)\le g(x+1)f(x)$ for every $x\ge0$. Substitution in $(1+b)Zf(x+1)=f(x+1)+bZf(x)$ cancels the shared term in a cross product. Induction down the height proves that $Z$, and hence $T$, preserves the order when the second weight is positive.

The pin is below every positive terminal weight in this order. The harmonic function $V$ is nondecreasing. Thus $K_n\preceq K_{n+s}$, and for $n\ge1$ and $a\ge1$,
$$
  \frac{V(a-1)}{V(a)}
   \ \le\ \frac{H_n^g(a-1)}{H_n^g(a)}
   \ \le\ \frac{K_n(a-1)}{K_n(a)} .
$$
The last ratio is nonincreasing in $n$. We need only find some horizons at which it comes arbitrarily close to the left side.

### 2. Find good horizons without a local limit theorem

For every integer $L\ge0$ there is some $m\ge0$ such that
$$
           K_{m+3}(0)\le256 K_{m+L+3}(0).
$$
If the inequality always failed, iteration would force a factor $256^{-s}$ after $sL$ further steps. But at heights up to $s$ a single geometric jump to the pin costs at most an exponential factor $4^{2s+3}$ in a comparison with $V$. At larger heights use a cubic bound. The exact inequality checked by induction is
$$
 s^2 V(x)\le s^2 4^{2s+3}K_{n+1}(x)
                   +(x+3)^3+6n(x+3).
$$
Set $x=0$ and $n=sL+2$. The supposed exponential loss would make the right side grow at most linearly in $s$, contradicting $V(0)>0$.

For $1/2\le b\le1$, two initial upward moves take zero to $2b\ge1$. A shift of at most two costs a bounded factor at the last geometric jump. This compares the pin at every starting height below one with the pin from zero two steps later. Extend to larger heights by the order in step 1 and propagate by harmonicity to obtain
$$
     K_{m+1+i}(x)\le 64\,K_{m+3}(0)\,V(x)/V(0)
                \qquad(i\ge0,\ x\ge0).
$$
Together the two inequalities give a uniform linear bound after normalisation, on intervals of arbitrarily large length.

### 3. Force agreement on those intervals

Reading a valuation as a one followed by $\ell$ zeros gives a binary walk with increments $b,-1$ and probabilities $p,q$. For the clock counting remaining ones, compare two solutions $F,G$ of the killed recursion $(1+b)F_{i+1}(x)=F_i(x+b)+bF_{i+1}(x-1)$. Their determinant at states $(i,x),(j,y)$ is
$$
                 \Delta=F_i(x)G_j(y)-G_i(x)F_j(y).
$$
On the common lattice $x+i(1+b)=y+j(1+b)$ the ordered gap cannot change sign without a meeting. At a meeting the determinant vanishes. At a killing it also vanishes. For the two independent steps, before killing, the polynomial
$$
 D=(x+1)(y+1)(y-x)
$$
loses $b(y-x)$ in expectation and $P=D(x+y+3-b)$ is harmonic. Both are nonnegative on the possible first-exit states. Given an envelope $|\Delta|\le C(x+1)(y+1)$, finite induction in [WalkCone.lean](WalkCone.lean) yields
$$
       tR|\Delta|\le tCP + \frac{CR^3}{b}D
$$
when $t$ further binary steps fit in the bound. The estimate follows by splitting at $y+1=R$ and using the cubic loss to pay for the small-height part. At fixed states let $t$ grow and then $R$ grow. The determinant tends to zero. This argument uses no pair survival asymptotic.

Apply this to the normalised pin continuation and the binary harmonic weight $ZV/V(0)$. A vanishing determinant between the two children transfers convergence from their parent to both children. Starting at the first one, work up through the required ones, then down through the zeros. This yields the common sequence of pin comparisons in [WalkPin.lean](WalkPin.lean). Step 1 now squeezes the actual adjacent ratios along **all** horizons.

### 4. Finish the block and identify the limit

For $x=jb-\ell\ge0$ the terms in $Z H_n^g(x)/H_n^g(x)$ are finite products of the adjacent ratios from step 3. Induct down to $x<1$ and use the exact recursion. It matters that the wall is tested after the first one. When $a<1\le a+b$, a zero may still follow the one. The proof of `finish` in [WalkSharma.lean](WalkSharma.lean) includes that case. The recursion supplies the change of clock, then the remaining downward ratios give the claimed limit.

The construction of $V$ is independent of the ratio argument. In the scaled units, $T^n\mathrm{id}(a)$ increases from $a$ and is bounded above by $a+1+b$. Its limit $V(a)$ is harmonic by the finite transition sum. Each increment is exactly the expected overshoot at exit on step $n+1$. The sum therefore gives $V(a)=a+\mathbb E_a O$. Survival tends to zero by comparing the positive expected loss on a bounded interval with the harmonic bound above it. Multiplication by $\log 2$ recovers Sharma’s units.

## How to verify

From this directory in the project checkout with the pinned Lean and the existing compiled Mathlib, run

~~~sh
bash check_sharma.sh
~~~

[check_sharma.sh](check_sharma.sh) uses a fresh temporary directory for all fourteen modules. It then exports the final theorems and their correspondence lemmas, and replays the export in an empty environment using the toolchain’s default kernel. This is a separate kernel replay using the same implementation. The generated objects and export are removed on exit. The recorded output is [check_sharma.txt](check_sharma.txt). The two unused-argument warnings are in the reviewed versions of the order and window lemmas.

The earlier conditional estimate `Coarse` remains in [WalkReduction.lean](WalkReduction.lean), which also defines the constants and a finite-sum bound. There is no assumption of this estimate in the final statement. The [conditional phase argument](WalkRatio.lean), the determinant and drift companions to the paper, and the standalone binary encoding are outside the replay.

### Dependency guide

| Modules | Contribution |
|---|---|
| [WalkCone.lean](WalkCone.lean), [WalkTransfer.lean](WalkTransfer.lean) | Determinant estimate and propagation along finite binary paths. |
| [WalkGeometric.lean](WalkGeometric.lean), [WalkSurvivor.lean](WalkSurvivor.lean), [WalkReduction.lean](WalkReduction.lean) | Finite transition operator, harmonic limit, geometric weights, auxiliary estimates and constants. |
| [WalkOrder.lean](WalkOrder.lean), [WalkWindow.lean](WalkWindow.lean), [WalkRecord.lean](WalkRecord.lean) | Preservation of order, comparison across starting heights and existence of good intervals. |
| [WalkPin.lean](WalkPin.lean), [WalkSharma.lean](WalkSharma.lean) | Sparse sequence, full squeeze and change of clock. |
| [WalkOvershoot.lean](WalkOvershoot.lean), [WalkExit.lean](WalkExit.lean) | Overshoot, total probability and eventual exit. |
| [SharmaRL.lean](SharmaRL.lean), [SharmaPrefix.lean](SharmaPrefix.lean) | The statement in Sharma’s units, strict integer test and original prefix probabilities. |
