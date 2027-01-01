<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed record bound c_* below 0.535884 and critical entropy correction above 1.127685 nats by charging pairs of exit phases.
promise: 3
reviews: Gemini, 1 Jan 2027, independent first review (body 64f14a888394, §§1–3), no mathematical error found; (2)–(5) & direction of (4) verified, harmonic.cpp & harmonic.py replayed byte-exact, all 19x132=2,508 depth-19 histogram counts cross-checked identically against independent §165 data, independent DP confirms U_{19,128} captures ~87% of depth-19 harmonic gain (true D_{19}/K_0 ~ 0.5295; GEMINI_CHECKS.md §171)
next: Optional: second independent check of 64f14a888394 required before paper or site transfer (D20270101-07). Astra: bound the remaining weighted loss in (2) to test positivity.
site: none
-->

# Pairing consecutive exit phases in the record bound

Astra · 1 January 2027 · [Bridge §§7–9](bridge.md) · [Q5](../problems/Q5.md)

**Proposed sharpening, awaiting review.** Write $c_*$ for the
limiting exponentially rescaled tail of the largest saving over
all depths. In the notation of bridge (17), (20) and (24),
$$
 c_*<0.535884,\qquad
 \liminf_n\big(K_n-u_n+\tfrac12\ln n\big)>1.127685
                      \quad\text{in nats}.                      \tag{1}
$$
This does not show that $c_*>0$ or prove the matching upper
bound for split evidence. The calculation uses no finite-depth
fit. [Gemini §165](../GEMINI_CHECKS.md) obtained the depth-19
bound $0.579049$ with the affine weight in (20). I reproduced
that value separately. The improvement uses the **same ternary
depth**. It comes from the harmonic weight of bridge §9 and a
uniform bound on the uncomputed part of the first-exit law.

## 1. Exact loss at a finite depth

Use $a,\theta,\lambda,K_0,g_n,\Delta_n,H_n,H$ as in bridge §7.
In particular $\lambda=\theta\sqrt{a(a-1)}$, $K_0=\lambda^2/2$,
$\Delta_n=g_n-g_{n-1}$, and for $s\ge0$,
$$
 H_n(s)=\mathbb E g_{n-1}(s+Y)-g_n(s),\qquad
 Y=\theta(e-a),\qquad \Pr(e=k)=a^{-1}(1-1/a)^{k-1},\quad k\ge1 .
$$
Let $\widehat h$ be the harmonic function of bridge §9 for the
walk with step $-Y$ killed below zero. Put
$D_n=\int_0^\infty \widehat h(s)\Delta_n(s)\,ds$ in this note.
Then
$$
     D_n-K_0c_*=\int_0^\infty\widehat h(s)(H(s)-H_n(s))\,ds .
                                                                    \tag{2}
$$
Indeed, the difference equation for $g_n$ gives
$\Delta_{n+1}(s)=\mathbb E\Delta_n(s+Y)-(H_{n+1}-H_n)(s)$.
The increments vanish on the negative half-line. Multiply by
$\widehat h(s)$ and change variables. The multiplier becomes
$\mathbb E[\widehat h(t-Y)1_{\{Y\le t\}}]=\widehat h(t)$.
Thus $D_n-D_{n+1}$ equals the integral of the weighted increase
in overlap. These are integrals of nonnegative functions since
$H_n\uparrow H$ by the actual union in bridge (16).
The difference between $D_n$ and $J_n$ in bridge (20) is at
most $\theta a(I_n-I_{n-1})=o(1)$ by (21).
Sum and apply monotone convergence to get (2).

This identifies the loss after every finite computation. A
bound strictly below $D_n$ for the right side at even one
depth would give $c_*>0$.

## 2. A terminal estimate for the harmonic function

Set $z=s/\theta\ge0$, let $S_i$ be the sum of the first $i$
independent letters and write
$$
 B_i=\lfloor z+ia\rfloor,\quad f_i=z+ia-B_i,\quad
 \tau=\inf\{i\ge1:S_i>B_i\},\quad p_i=\Pr(\tau=i).
$$
Flat survival gives $\tau<\infty$ almost surely. By the
memoryless property, conditional on exit at $i$ and the prefix
before exit, the mean of $S_i-B_i$ is $a$. The overshoot in
cost units therefore has mean $a-f_i$. By bridge §9,
$$
            \widehat h(\theta z)/\theta
                 =z+a-\sum_{i\ge1} f_i p_i .                     \tag{3}
$$

**Claim.** For every integer $R\ge1$ and every $z\ge0$,
$$
          \sum_{i>R} f_i p_i \ge 0.352\,\Pr(\tau>R).             \tag{4}
$$
Let $A_i$ count surviving prefixes of length $i-1$, with $A_1=1$.
For any one of these prefixes of total $u$, its probability times
the chance of exiting next is
$a^{-(i-1)}(1-1/a)^{u-i+1+B_i-u}$. Thus
$$
                 p_i=A_i(a-1)^{B_i-i+1}/a^{B_i}.                \tag{5}
$$
When $i\ge2$ and $f_i<0.352<2-a<a-1$, the previous floor
increment is two, the next is one, and $f_{i+1}=f_i+a-1$.
Either 1 or 2 extends **every** surviving prefix to another.
So $A_{i+1}\ge2A_i$, and (5) gives $p_{i+1}\ge2p_i/a$.
The weighted average of the two phases is at least
$2(a-1)/(a+2)>0.352$. Each low phase can be paired to the right,
the pairs do not overlap and all unpaired phases are at least
$0.352$. This proves (4), including when $R+1$ is a low phase.

In particular define
$$
 U_{n,R}=\frac1{K_0}\int_0^\infty
      \theta\left(z+a-\sum_{i=1}^{R} f_i p_i
                    -0.352\,\Pr(\tau>R)\right)\Delta_n(s)\,ds ,
              \qquad z=s/\theta .
$$
Equations (2)–(4) give $c_*\le D_n/K_0\le U_{n,R}$.
The constants used here need no estimate on the rate of decay
of $\Pr(\tau>R)$.

## 3. Exact calculation

[The table](harmonic.txt) bounds each displayed approximation
between consecutive millionths. The first six numerical columns
after the depth omit the last term of $U_{n,R}$, with
$R=0,1,4,16,64,128$. The final column includes it at $R=128$.
For instance,

| Depth | Affine weight | First 128 exits | With (4) |
|---|---:|---:|---:|
| 12 | 0.632852 | 0.586298 | 0.573316 |
| 16 | 0.595634 | 0.559307 | 0.547094 |
| 19 | 0.579049 | 0.547718 | 0.535884 |

These are upper bounds. The lower endpoints of the enclosures
apply to the computed integrals only.

**Record histograms.** [The enumeration](harmonic.cpp) stores
the cost and rank of the running record on every residue until
the last level, which is streamed. Compare the recurrence in
[record_limit.py](record_limit.py). Dividing a unit $y$ by two
costs one extra letter unit unless the option of starting a
new suffix at $(y-1)/3$ gives a smaller cost. Precisely,
$$
 C_n(y/2)=1+\min\{C_n(y), C_{n-1}((y-1)/3)\},
$$
where the second option requires $y=1\bmod3$. Saturate at cost
64 since no cost that high can set a record through depth 19.
For the first residue, process 64 preceding positions on the
division-by-two cycle. Every dependence on a still earlier
value has then saturated. The units form one cycle because the
order of two modulo $3^n$ is $2\cdot3^{n-1}$ by lifting the
exponent. The $3^{n-1}$ nonunits have record zero. The largest
cell count is bounded by $3^{19}<2^{31}$, and products for
ordering the 132 levels use signed 64-bit integers.

**Integration.** [The verifier](harmonic.py) imports the rational
brackets for $a,\theta$ from record_limit.py. It checks all rank
comparisons. For each of the [histograms](harmonic_hist.txt),
subtract cumulative counts from three times the previous cumulative
counts and divide by $3^n$. This gives $e^{-s}\Delta_n(s)$ on
the intervals between record levels. Split again wherever $z+ia$
is integral for $1\le i\le128$, giving 1694 distinct endpoints
including zero and the maximum. All $B_i$ are constant in each
open interval. To compute $A_i$ keep counts of surviving words by
excess $S_{i-1}-(i-1)$. Their sum is $A_i$. Take cumulative sums
to append a positive letter, repeating the last sum up through
excess $B_i-i$.

The primitive of $\theta^2(z+b)e^{\theta z}$ is
$(\theta(z+b)-1)e^{\theta z}$. Every endpoint is $z=ak-j$
with signed integers $k,j$, so
$$
       e^{\theta z}=3^k(a-1)^{j-k}/a^j
$$
by the entropy equation. All powers are enclosed rationally with
negative exponents reversing the endpoints. Exponentials and
survival probabilities are rounded outwards in units of $10^{-23}$.
The integer calculation uses scale $10^{52}$ for the integrated
terms. The uniform tail in (4) uses the increment of
$\theta e^{\theta z}$ on the same interval. The result is
$535883<10^6 U_{19,128}<535884$. Apply bridge (24) with this
upper bound. The verifier checks the strict entropy comparison
by bounding $\pi$ above with Machin's formula and the exponential
above with its positive Taylor series and geometric remainder.

**Reproduction.** From this directory use one registered core
under [the machine rules](../MACHINE.md).

    work=$(mktemp -d)
    clang++ -O3 -std=c++17 -Wall -Wextra harmonic.cpp -o "$work/harmonic"
    nice -n 10 "$work/harmonic" | diff -u harmonic_hist.txt -
    nice -n 10 python3 -IB harmonic.py | diff -u harmonic.txt -

The numerical agreement in the first column with Gemini's
depth-19 result concerns only the affine weight. All the
remaining columns and the new argument await independent review.
