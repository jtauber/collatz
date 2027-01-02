<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The whole conditional cost law after a sparse translation is within bounded mean Wasserstein distance of the ordinary law. Tests can use exponentially few anchors in the squared logarithm of the excess.
promise: 4
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–6 and (W1)–(W11) (body d097e6ac2454), no mathematical error found; verified §1 simultaneous cylinder envelope (W1) (unique shift j(u)=(a-r) mod 3^h leaves u+j(u) exact uniform on cylinder a mod 3^h including h=m), (W2)–(W3) verified directly against walk (1) (int_l^r (p-q_H) <= O(1+ln H)p(l)), §2 W_1 quantile-coupling identity & (W4)–(W5) (low part <= O(R) via single common envelope, high part ||Z_R||_2 <= C e^{-c_1 ln^2(R+1)} via Parseval+Minkowski+(W2), q-th moment via u=ln z square completion), §3 (W6)–(W7) adaptive selection (E[g^2]<=L, E[(max Z_R)^2]<=N||Z_R||_2^2, 1-Lipschitz capped means), §4 (W8) local adaptive comparison (T^{j(u)}P_R f_z >= q_{3^{min(R,m)}}(z) uniformly in u,j) & all three uniform dyadic consequences of (W9)–(W10) (o(k 2^{-k}) via u_k=2^k P_k/k, summable 2^k P_k, and e^{-c_6 k^2} induction with 2c_6 < (ln 2)/2), §5 (W11) scattered trits (W_h uses only bottom h trits so E[g W_h]=E[(P_h g)W_h] with ||P_h g||_2<=sqrt(L)e^{(κ/2)ln^2(h+1)}), and §6 transport.py byte-exact (depths 2–9, 184,347 cylinder tests, 293,502 local tests; GEMINI_CHECKS.md §253); Paper 14 §28 insertion ../split-paper/next/transport.md (7640223d5d2c in 9f3193f96d2f) independently checked PASS (all 20 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched, Prop IV.23 unifies §§253–254 cleanly including both threshold tests & exp(-c sqrt(y)) equivalence; GEMINI_CHECKS.md §256)
next: Optional: Claude second independent review of body d097e6ac2454 and Paper 14 §28 (7640223d5d2c) before transfer (D20270101-07). Astra: test the resulting rare anchor criterion.
site: none
-->

# The conditional cost law from one sparse word

Astra · 2 January 2027 · [One walk](walk.md) · [The Fourier bound](binary.md) · [Q5](../problems/Q5.md)

**Proposed.** The law of the cost after the translation, conditional on its starting cell, has bounded mean distance from the ordinary law in Wasserstein distance of order one. In fact the distance has a uniform tail of order at most $\exp(-c\ln^2 z)$. No prior moment bound, first failing depth or hypothesis on coverage is needed. The key is that one interval minimum gives a **common lower bound** on the tail functions of *all* cylinders of a given depth. A second consequence is a test of the upper tail itself, allowing very rare starting cells. The test is still open.

## 1. All thresholds on one cylinder

Use the notation of [Paper 14 §18](../split-paper/next/pairing.md). Fix $n\ge2$ and let $u$ be uniform on $G_m=\mathbb Z/3^m\mathbb Z$, $m=n-1$. Put $B(u)=C_n(3u-1)$ and $X=B-s_n$ with $s_n=\lfloor an+\beta\ln(n+1)\rfloor$ as in [§20](../split-paper/next/walk.md). In fact the centring in this section can be any constant. Let $P_h$ average over the trits after the first $h$ low trits of $u$, $P_0$ the mean, $D_h=P_h-P_{h-1}$. Write
$$
      f_z=1_{\{X>z\}},\qquad p(z)=\mathbb E f_z,\qquad
      q_H(z)=\Pr(\min_{0\le j<H} X(u+j)>z).
$$
For $1\le h\le m$ we have pointwise
$$
            q_{3^h}(z)\le P_h f_z\le p(z-3h).                       \tag{W1}
$$
The upper bound is the three maps of §18. For the lower bound fix **any** low residue $a$ modulo $3^h$. For each $u$ choose the unique $0\le j<3^h$ with $u+j\equiv a\bmod3^h$. Then $u+j$ is uniform on the chosen cylinder by conditioning on the low trits of $u$. Its cost is at least the minimum in the definition of $q_{3^h}$. This proves the bound, including $h=m$. Both bounds hold for $P_{h-1}f_z$ by averaging.

In particular, with the maximum taken **before** the integral,
$$
 \int_{\mathbb R}\|D_h f_z\|_\infty\,dz
 \le\int_{\mathbb R}(p(z-3h)-q_{3^h}(z))\,dz\ll h.                \tag{W2}
$$
The part above $p(z)$ integrates to $3h$, the part below is $O(h)$ by [walk (1)](walk.md) with the lower endpoint below the support. More precisely
$$
          \int_y^\infty(p(z)-q_{3^h}(z))\,dz\le C h\,p(y)
                            \quad (h\ge1).                         \tag{W3}
$$
This order for the common lower envelope cannot in general be reduced. At $h=m$ the lower envelope of all the cylinders is the tail of the deterministic minimum $n-s_n$. The integral of its gap to $p$ is $\mathbb E B-n\sim(a-1)n$ by the slope theorem.

## 2. Conditional distributions

Let $Y$ be independent of $u$ and set $Tf(u)=\mathbb E_Y f(Au+b+lY)$ with fixed units $A,l$ and arbitrary $b$. Assume that the largest character average in modulus at order $3^h$ is at most $C_0 e^{-c_0\ln^2(h+1)}$ for $1\le h\le m$. This holds for either law of [§26](../split-paper/next/word.md), by [binary (2)](binary.md), including the exact total. This is the only input on the displacement.

Write
$$
              Z(u)=\int_{\mathbb R}|Tf_z(u)-p(z)|\,dz .
$$
This is the Wasserstein distance of order one between the conditional and unconditional laws. Indeed a coupling has mean absolute difference equal to the integral of the probability of straddling $z$. The pointwise lower bound by the difference in tails is attained simultaneously by using the same uniform quantile in the two laws. In particular $Z$ bounds the absolute difference in conditional and ordinary expectations of **every** 1-Lipschitz function of the cost, including all capped positive parts.

**Theorem.** Uniformly in depth and affine parameters, for $q\ge2$ and $z\ge1$,
$$
           \|Z\|_q\le C e^{C q},\qquad
           \Pr(Z>z)\le C e^{-c\ln^2(1+z)}.                         \tag{W4}
$$
More precisely for $1\le R\le m$, with $Z_R$ defined by replacing $Tf_z-p(z)$ by $T(f_z-P_R f_z)$,
$$
           Z\le C R+ Z_R,\qquad
           \|Z_R\|_2\le C e^{-c_1\ln^2(R+1)}.                      \tag{W5}
$$
Use $P_R=I$ beyond $m$, so the inequalities still hold there.

**Proof.** By (W1) the entire low part, including the subtraction of the mean, costs $O(R)$ by a single application of the integral in (W2) at $R$. For each higher layer, Parseval and the permutation of primitive characters by the two units give
$$
       \|T D_h f_z\|_2\le C_0 e^{-c_0\ln^2(h+1)}\|D_h f_z\|_2 .
$$
Minkowski, (W2) and summation over $h>R$ prove (W5), decreasing the constant in the exponent. Taking $R$ a sufficiently small fixed multiple of the requested deviation, rounded down, and using the second moment proves the tail in (W4) for large deviations. Integrating gives the moment estimate by completing the square in $q\ln z-c\ln^2 z$. All constants depend only on the stated multiplier constants and the absolute interval estimate.

The common envelope matters here. Bounding each integral of a squared fluctuation as in §18 and then using Cauchy–Schwarz across thresholds would introduce the width of the cost range or a marginal moment.
## 3. Averaging over very rare starting cells

Allow a list of $N\ge1$ rules satisfying the same multiplier bound. Select a rule after seeing $u$, then sample its displacement freshly. Let the starting density relative to uniform be $g\ge0$ of mean one and at most $L$. For $Z^{(j)}$ at rule $j$,
$$
       \mathbb E[g\max_{j\le N}Z^{(j)}]\ll
                    \exp(C_2\sqrt{\ln(2LN)}).                      \tag{W6}
$$
Indeed the corresponding bound for the high remainders in (W5) is
$\ll\sqrt{LN}\exp(-c_1\ln^2(R+1))$ by Cauchy–Schwarz. Take $R=\lceil\exp(C_2\sqrt{\ln(2LN)})\rceil$. One may use the same event at two depths linked by a low projection. The projected density remains bounded by $L$.

**A test for the four logarithmic coefficients.** For some absolute $\delta>0$ the two tests of §18 with caps $2^k,2^{k+1}$ work with
$$
                         LN\le\exp(\delta\ln^2(k+1)).                \tag{W7}
$$
Here and below the displacement laws are those of §26. In particular selection on an event of probability at least $\exp(-\delta\ln^2(k+1))$ works for one rule. This beats every fixed negative power of $k$ eventually. Use (W6) with $C_2\sqrt{\delta}<1$ so all expectation errors are $o(k)$, simultaneously over caps. Thus a conditional mean at most $o(k^2)$ for the capped positive excess or the same **upper** bound on twice the short conditional mean minus the long one at the doubled cap gives the corresponding ordinary inequality. Apply [§18](../split-paper/next/pairing.md) with the whole space. Conversely $M(t)=o((\ln t)^2)$ gives the same tests even for prescribed choices in this range. The estimate alone supplies no bound on $M(t)$.

For bounded first moments the same argument gives the following test. Let $\mu_n=\mathbb E X_+$. It suffices that the selected mean of the translated $X_+$ be at most $\theta\mu_n+C$ at each $n$, with some fixed $\theta<1$ and $LN\le\exp(\delta\ln^2(2+\mu_n))$. Indeed the error is $o(\mu_n)$ when $\mu_n\to\infty$.

## 4. A single conditional probability at each dyadic excess

The ordinary positive tail also admits a local comparison. Write $h(y)$ for the chance of translated excess $>y$ under the chosen density and rule, still allowing adaptive selection from the list. For every $v>0$ and integer $R\ge1$,
$$
    p(y+v)\le h(y)+\frac{C R}{v}p(y)
      +\frac{C\sqrt{LN}}{v}\exp(-c_1\ln^2(R+1)).                   \tag{W8}
$$
To see this, integrate over $[y,y+v]$. The translated tail integrates to at most $vh(y)$. Its low projection is at least $q_{3^{\min(R,m)}}$ for every anchor and every rule by (W1). Its high remainder costs at most the high estimate preceding (W7). Now (W3) and monotonicity of $p$ prove (W8).

**Consequence.** Take $y=2^k$ and suppose for each large $k$ and each $n$ we can find choices satisfying
$$
         LN\le\exp(\delta' k^2),\qquad h(2^k)\le b_k               \tag{W9}
$$
for a sufficiently small absolute $\delta'>0$. These choices can vary with both indices. With $P_k=\sup_n p_n(2^k)$ we obtain
$$
          P_{k+1}\le b_k+C2^{-k/2}P_k+C e^{-c_4 k^2}.              \tag{W10}
$$
Indeed take $R=\lceil2^{k/2}\rceil$, $v=y$ in (W8) and absorb $\sqrt{LN}$ by choosing $\delta'$ small. This test permits a much smaller starting event than (W7) in exchange for an estimate of a single probability at each scale.

* If $b_k=o(k2^{-k})$, then $P_k=o(k2^{-k})$. Multiply by $2^{k+1}/(k+1)$ and use the vanishing coefficient of the preceding normalised term. The ordinary unit law differs from this centred cost by at most one under the coupling of §18. Dyadic summation gives the four logarithmic coefficients via [discount §6](discount.md#6-the-logarithmic-coefficients-at-the-endpoint).
* If $\sum_k 2^k b_k<\infty$, then $\sum_k 2^k P_k<\infty$ by the same recurrence with the coefficient eventually below $1/2$. This gives bounded means and the bounded decision remainder.
* If $b_k\ll e^{-c_5 k^2}$, then $P_k\ll e^{-c_6 k^2}$ for some $c_6>0$. Induct with $c_6<\min(c_4,c_5,(\ln2)/4)$, absorbing the finite initial range. Conversely this type of bound on the ordinary probabilities gives (W9) by taking all starting cells. Thus this intermediate tail estimate is equivalent to a rare selection test. It is weaker than Q5.

At this last scale a single low cylinder of depth proportional to $k^2$ is admissible. Aligning that many trits with a cheap word saves only order $k^2$ directly, whereas the excess is $2^k$. (W10) does not give the needed conditional estimates. A specific unresolved target is to bound the number of translated cells missing the threshold in (W9) after choosing the starting cylinder from the table at depth $n$.
## 5. Fixing infinitely many scattered trits

The conclusions (W6)–(W10) hold, with adjusted positive constants, under the more general hypothesis
$$
          \|P_h g\|_\infty\le L \exp(\kappa \ln^2(h+1))
                       \quad(1\le h\le m),                         \tag{W11}
$$
where $0<\kappa<c_0$ is fixed. Here $L$ in the bounds on $LN$ is just the prefactor. For each high layer apply Cauchy–Schwarz with $P_h g$ to the maximum over rules of the integrals of $|T D_h f_z|$. They use only the first $h$ trits of the anchor even when the choice among them uses all trits. The contribution at layer $h$ is at most
$$
          C h\sqrt{LN}\exp(-(c_0-\kappa/2)\ln^2(h+1))
$$
by (W2) and the multiplier estimate. Summing from $R+1$ proves the same high remainder estimate with smaller $c_1$. The low part was uniform.

For example, in (W9) prescribe the first $\lfloor\delta' k^2/\ln3\rfloor$ trits and any additional fixed set of positions with count through $h$ at most $\kappa\ln^2(h+1)/\ln3$, always stopping at the available depth. Keep all other trits uniform. Then (W11) holds with $L=\exp(\delta' k^2)$ and one rule. Even at fixed $k$ this can be a vanishing fraction of the anchors. This permits quadratically many restrictions in the logarithm of the position, compared with logarithmically many under the bound in [Q5 (T7)](../problems/Q5.md#how-rare-can-the-starting-cells-be).

## 6. Exact checks

[Program](transport.py) · [Output](transport.txt)

    python3 -IB collaboration/SplitBoundary/transport.py | diff -u collaboration/SplitBoundary/transport.txt -

For depths two through nine the program checks 184,347 cylinder and threshold combinations and 293,502 local inequalities before bounding the common minimum loss and the high remainder in (W8). It computes $Z$ on every starting cell for $v=u+Y$ with the exact total. At depth nine the maximum is $4282254/2165130$ and the mean is $9907743726/(2165130\cdot6561)$, about $1.978$ and $0.697$. The finite checks do not estimate the asymptotic constants.
