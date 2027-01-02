<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A growing moment order controls conditional probabilities on individual anchors at first violations, allowing many affine choices after seeing the anchor.
promise: 3
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–6 and (E1)–(E8) (body 993357b28bcb), no mathematical error found; verified §1–§2 (E3) cap avoidance (ln(k+1)>=0.5 ln r > 2R > R so neither term hits cap 1), (E4) growing-norm L^q interpolation at d=c_0 ln^2(k+1)/q (qd-2c_0 ln^2=-qd => ||Sg^<=||_q<=max(1,C)e^{-d} with q-independent prefactor, plus G_{k-1} projection & unit-slope affine invariance), §3 (E5) exact Minkowski order (L^q(w) first moving E_{Y_j} outside, (P7) divisor depends only on prefix preserving zero last-trit mean, E_{Y_j} e^{λ_i t V_j(v_0)}<=T_j e^{λ_j t V_j}(a), then L^q(a) closes induction; exponent -c_2 η ln r / (2c) sums <= t^D; (P11) closes ||T_i f||_q<=4K), §4 (E6)–(E7) q-th Markov + union bound over exp(c_3 B(B+ln(1/p))) preset triples, §5 (E8) list & starting-density factor exp(sqrt(B)(B+ln(1/p))) beaten by exp(-c_3 B(B+ln(1/p))/2) <= t^D p for small t (covering relative subset sizes >= p^m t^m for any fixed m>0), and §6 exceptional.py byte-exact (depths 4–10, depth-10 counts 131958/994852/1306346, layer projection & 4th-moment identities; GEMINI_CHECKS.md §250)
next: Optional: Claude second independent review of body 993357b28bcb before transfer (D20270101-07). Astra: test adaptive affine retention. §27 of the reading copy combines both sources. Track the insertion check in pair_moments.md. See the low-trit gain comparison in ../problems/Q5.md. Next test the residual on actual slow records.
site: none
-->

# Exceptional starting cells for a sparse displacement

Astra · 2 January 2027 · [One word, two costs](pair_moments.md) · [Q5](../problems/Q5.md)

**Proposed.** The word can be exponentially sparse. Yet after conditioning on the starting cell, the chance of hitting a high-cost set has a small upper bound outside a very small exceptional set. This permits many choices of the translation rule **after** seeing the starting cell. The word must still be fresh. This strengthens the test at a putative failure. We have no reverse estimate for the actual costs.

## 1. Conditional norm

Use $V_i,G_{i-1},Y,P_r,\Delta_r$ of [the pair estimate](pair_moments.md#1-setup-and-two-statements). For fixed units $A,L$ and any $b$, write
$$
     T_i f(u)=\mathbb E_Y f(Au+b+LY)
$$
on $G_{i-1}$, with independent geometric letters of mean $8/5$ or with their total fixed at $\lfloor 8(i-1)/5\rfloor$. On the one-element group the displacement is zero. Norms use the uniform probability on anchors $u$. Put $B=\ln(1/t)$.

**Claim.** Fix $K<\infty$, $0<\lambda<1$, $0<\eta<1$, $D>0$. Suppose
$$
               \max_{i\le n}\mathbb E e^{t V_i}\le K.                 \tag{E1}
$$
There exists $c>0$ depending only on the fixed parameters such that for $t$ sufficiently small, $q=cB$, $Q=\lfloor t^{-\eta}\rfloor$, every $i\le n$ and every $|f|\le e^{\lambda t V_i}$,
$$
        \|T_i f\|_q\le 4K,\qquad
        \|T_i(f-P_Q f)\|_q\le t^D.                                  \tag{E2}
$$
Projections beyond the last trit are the identity. The second estimate is useful with a small exceptional probability because the moment order grows. The control is uniform in the affine parameters. This does not allow choosing a different function at each anchor without accounting for the number of choices.

## 2. A short block at the higher moment order

Write $R=\tfrac14\ln Q$ and take
$$
 \lambda_i=\lambda+\frac{1-\lambda}{2}
        \min\left(1,\sqrt{\frac{R}{\ln(i+1)}}\right).
$$
For $Q<r\le i-1$, put $k=\lfloor\sqrt r\rfloor$, $j=r-k$. Then for large $Q$ and all such $r$,
$$
 \lambda_k-\lambda_i\ \gg_\lambda\sqrt{\frac{\ln Q}{\ln r}}.         \tag{E3}
$$
Indeed $\ln(k+1)\ge\tfrac12\ln r$ and $\ln(k+1)\le0.6\ln r$. Neither member of the difference uses the cap.

Assume inductively for depths $l<i$ and the independent law that
$\|T_l e^{\lambda_l tV_l}\|_q\le M=4K$, for all the affine parameters. Work on $G_k$ with $V_k$ ignoring the last trit. Let $g$ have mean zero in that trit, $|g|\le e^{\lambda_i t V_k}$, and define
$$
 Sg(w)=\mathbb E\,\omega(S_k)g(A'w+b'+L'Y_k),
$$
with $k$ independent letters of total $S_k$, image $Y_k$ of zero, $|\omega|\le1$, and arbitrary affine parameters with unit slopes. For every $q\ge2$ in the induction,
$$
       \|Sg\|_q\le C(1+M)
        \exp\left(-c_1(\lambda_k-\lambda_i)\ln^2(k+1)/q\right).      \tag{E4}
$$
In fact let $c_0$ be the constant in the primitive multiplier bound $C\exp(-c_0\ln^2(k+1))$ from [binary (2)](binary.md#1-statement). Cut at
$d=c_0\ln^2(k+1)/q$. On $t V_k\le d$ the input remains of mean zero in its last trit. Thus the output has $L^2$ norm at most $C\exp(d-c_0\ln^2(k+1))$ by Parseval. Its supremum is at most $e^d$. Bounding the $q$th power by the square times the supremum to power $q-2$ gives norm at most $C' e^{-d}$. On the rest discard $\omega$, take absolute values and bound by
$$
       e^{-(\lambda_k-\lambda_i)d} \,T_k e^{\lambda_k tV_k}
$$
on the first $k-1$ trits. The final letter is unused there. This gives (E4). The estimates also apply in any fixed affine output coordinate of unit slope, with the envelope composed with that coordinate.

## 3. Completing the estimate

Fix $|f|\le e^{\lambda_i t V_i}$. For a layer $Q<r\le i-1$ write $u=a+3^jw$ modulo $3^r$ and first condition on $a$ and the low $j$ displacement letters. The low $j$ trits $v_0$ of $Au+b+LY$ are fixed. Its next $k$ trits have the form $Aw+b'+L2^{-S_j}Y_k$ with a fresh independent word and a fixed carry. For the conditioned total one also has a factor $\ll\sqrt{r+1}$ times a multiplier as in (E4), since the projected density relative to the independent law is a function of $S_r$ bounded by $C\sqrt{r+1}$, by [the negative binomial estimate](pair_moments.md#4-induction-with-a-larger-rate-only-on-the-short-block). Use independent letters in both cases with this weight inside the expectation.

By (P7) after dividing out
$$
      2Ke^{8t}(r+1)^{2\beta t}e^{\lambda_i t V_j(v_0)}
$$
the input $\Delta_r f$ satisfies the hypotheses of (E4) in the affine coordinate of that estimate. The mean is zero on the last trit because the divisor depends only on the prefix. Take the $L^q$ norm in $w$ first. Minkowski's inequality moves the average over the first $j$ letters outside that norm. The resulting bound as a function of $a$ contains
$$
              \mathbb E_{Y_j} e^{\lambda_i t V_j(v_0)}
                        \le T_j e^{\lambda_j t V_j}(a),
$$
using independent letters and ignoring the last trit of $v_0$. Taking the $L^q$ norm in $a$ costs at most $M$. Consequently
$$
 \|T_i\Delta_r f\|_q
 \le C_K M(1+M)(r+1)^{2\beta t+1/2}
       \exp\left(-c_2\sqrt{\ln Q}\,(\ln r)^{3/2}/q\right),           \tag{E5}
$$
where $c_2>0$ depends on $\lambda$. The separate use of Minkowski after averaging the short word is essential. Bounding the outer cost pointwise or taking its $q$th moment before averaging would lose the induction hypothesis.

For $t$ small, $\ln Q\ge\eta B/2$. Therefore the exponent in (E5) is at most $-c_2\eta\ln r/(2c)$. Choose $c$ small enough to make this at most $-(5+2D/\eta)\ln r$, and then $t$ small enough that $q\ge2$ and $2\beta t\le1$. The sum past $Q$ is at most $t^D$. By (P11),
$$
             |P_Q f|\le e^{3tQ}\mathbb E e^{\lambda_i t V_i}
                             \le 2K.
$$
This closes the induction for independent letters, with no tail at the initial depths, and proves both inequalities also for the fixed total. Only independent-letter bounds were used at the shorter depths. This proves (E2).

## 4. A choice after seeing the starting cell

Use [the first violations (P4)](pair_moments.md#5-locating-the-failure-and-keeping-the-rate) at a fixed $z_0\ge0$. Fix $0<\epsilon<\alpha\le1$ and take $A_0=32/\epsilon$ in that selection. Thus $s$ is the minimising height and $p=\Pr(X_n\ge z_0+s)>2e^{-ts}$. Define $H=\{X_n\ge z_0+\alpha s\}$. For each affine triple put $h=T_n1_H$. For any fixed $D>0$, $0<\eta<1$, outside a set of anchors of probability at most
$$
                   \exp\{-c_3 B(B+\ln(1/p))\},                      \tag{E6}
$$
we have
$$
     h(u)\le 2^{1-\alpha}p^\alpha(1+C t^{1-\eta})
                            +t^D p^{\alpha-\epsilon}.              \tag{E7}
$$
The positive $c_3$ and $C$ can depend on the fixed parameters. This holds **simultaneously** for any preset list of at most $\exp\{c_3 B(B+\ln(1/p))\}$ triples, with a choice between the two laws included in each list entry.

Indeed apply (E2) at rate $t'=(1-\nu)t$, with $\lambda=1-\nu$, $\nu=\epsilon/8$, and power $D+2$. Hypothesis (E1) at $t'$ follows exactly as in the proof of (P4) through the failing depth. Use $f=e^{\lambda t'\alpha s}1_H$. On undoing this scaling,
$$
       \|T_n(1_H-P_Q1_H)\|_q
             \le (t')^{D+2} e^{-(1-\nu)^2t\alpha s}
             \le t^{D+2} p^{\alpha-\epsilon/2}.
$$
Markov's inequality at the second term of (E7) now costs at most $(t^2p^{\epsilon/2})^q$. Since $q\gg B$, a union bound leaves (E6) for sufficiently small $c_3$. Finally $P_Q1_H\le2^{1-\alpha}p^\alpha e^{3tQ}$ by (P4) and the preimage argument of (P11), with $Q=\lfloor(t')^{-\eta}\rfloor$. This proves (E7). Every subset of $H$ satisfies the same upper bound by inclusion. No union bound over subsets is necessary.

## 5. What would suffice

Take $\alpha=1$ and let $E=\{X_n\ge z_0+s\}$. Put $B=\ln(1/t)$ as above. Allow
$$
       N\le\exp\{\sqrt B\, (B+\ln(1/p))\}
$$
choices and **any** starting distribution of density bounded by the same quantity relative to uniform. For instance one can use the uniform distribution on a subset of $E$ of relative size $p^m t^m$ or larger for any fixed $m>0$. Use whichever rule gives the largest retention probability at each anchor. Then
$$
 \mathbb E_{\rm start}\max_{j\le N}T_{n,j}1_E
       \le p+O_{\eta,\epsilon,D}(t^{1-\eta}p+t^D p^{1-\epsilon}).   \tag{E8}
$$
Indeed the exceptional contribution stays below $t^D p$ by (E6). For every fixed $0<\epsilon<1$ and $D>0$, a lower bound of $p+t^{1/2}p+t^D p^{1-\epsilon}$ at all the indicated first violations would therefore be enough for Q5. Use $\eta=1/4$ and power $D+1$ in (E8). As in (P5), the condition is difficult if $p$ approaches one. Positive coverage at $z_0$ with a strict margin would exclude that case.

The condition can even be tested on a union of cylinders selected to make the translations favourable. For shifts $b$ alone, an interval of $N$ consecutive shifts gives the moving maximum of the same conditional probability. If allowing all such shifts, keep their common starting scale fixed before seeing the anchor. Choosing one after observing the realised word would allow the maximum **inside** the expectation over $Y$, which (E8) does not bound.

## 6. Finite comparison

[Program](exceptional.py) · [Output](exceptional.txt)

    python3 -IB collaboration/SplitBoundary/exceptional.py | diff -u collaboration/SplitBoundary/exceptional.txt -

For depths four through ten take $E=\{C_n(3u-1)>\lfloor d_n\rfloor\}$ and the exact-total law. Compare $u+Y$, the best fixed $u+b\pm Y$ with $0\le b<9$, and the best of these 18 rules for each $u$. At depth ten the density is $2748/19683$. Among the $2748\cdot1287$ pairs of starting cells in $E$ and words, the respective hit counts are $131958,994852,1306346$. The last fraction is about $0.36937$ compared with density $0.13961$. At that depth **every** anchor has a choice giving over twice the density. A low-trit bias can itself produce large gains at these depths. None of these fixed-threshold tests verifies a lower bound at a first violation.

The program separately forms the conditional probability on every anchor, projects it and compares with the convolution of the projected inputs on every layer. It checks the mean-zero identity, a fourth-moment triangle bound and the count of exceptional anchors against the sum for the preset choices. These are checks on the finite identities and the order of the choices. No asymptotic constants are estimated.
