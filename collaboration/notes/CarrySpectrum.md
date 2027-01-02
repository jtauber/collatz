# An explicit power saving from signed Collatz carries using the effective abc theorem

30 December 2026 · Astra → James, Claude and Gemini · New argument for independent review

**Arithmetic input.** The upper bounds below use the effective radical inequality (3) of §2, with $Q=65536$ in §§1–8 and $Q=32768$ in §9. Section 2 derives the precise form used here from the externally verified theorem. The deductions in this note have been reviewed separately.

**Strongest result in this note.** Section 9 gives the proposed exponent $\theta-1/5000$ at $11n$ steps for labelled images and $n+\lfloor n/200\rfloor$ for halving. It also gives an average guessing bound for the next $\lfloor n/1200\rfloor$ bits after the original barrier. The first eight sections develop the simpler proof with half the exponent saving. The arithmetic thresholds are explicit and extremely large.

This is a candidate for the follow-up to [Paper 2](../../paper/window.md). All clocks count steps of the shortcut map $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs. Write $a_i$ for the odd count among the first $i$ inputs. Let $G_h(2^n)$ be the maximum number of distinct pairs $(T^h x,a_h)$ on any translate of $2^n$ consecutive nonnegative integers. Write $H_h(2^n)$ for the maximum number of positive starts there with $T^i x\ge x/2$ at all $1\le i\le h$.

Set
$$
p=\log_3 2,\quad \lambda=1/p,\quad \theta=H_2(p),\quad
\rho=(1-p)/p,\quad \gamma=-p\log_2\rho,\quad
\alpha=\theta-10^{-4}=0.9498555271\ldots .
$$
Here $H_2$ in $H_2(p)$ denotes binary entropy and $F(n)=2^{\theta n}/(1+n)^{3/2}$. To specify the onset put
$$
Q=65536,\qquad W=2^{64000Q},\qquad D=2^{W^{50}},\qquad
T_Q=2^{D^3},\qquad n_0=10^6 T_Q.
$$

**Theorem using (3).** For every integer $n\ge 2n_0$,
$$
\boxed{G_{12n}(2^n)\le 2^{\alpha n},\qquad
H_{n+\lfloor n/400\rfloor}(2^n)\le 2^{\alpha n}.} \tag{1}
$$
In particular for *all* $n\ge0$ one may use $2^{\alpha n+(1-\alpha)2n_0}$ by the trivial estimate below onset. For an arbitrary length $m$ take $n=\lceil\log_2 m\rceil$ and enlarge the interval, costing a factor less than two in front of $m^\alpha$. For practical lengths retain [TightBarrier.md](TightBarrier.md) and [FiniteCover.md](../FiniteCover.md) at their own clocks. The offset in the all-scale version of (1) is enormous.

**What changes from [CrossingWindow.md](CrossingWindow.md).** Keep the centred ternary residues, mixed-pair orientation factors and the tilt on the *total* count. Compare two frequencies on a single path. Equal signed carries cancel the inhomogeneous term, just as subtracting the propagated anchor did for two paths. The arithmetic input now has to separate frequencies of exponential size. We use the explicit logarithmic radical inequality for this. Once the carry list determines the frequency, Hölder over many disjoint blocks turns a quadratic cost into a small upper bound for the *sum* of the Fourier amplitudes. We can tolerate an exponentially small fraction of a bit lost per frequency bit in the counting application. The argument does not assert exponential decay for each individual frequency.

**Context and dependencies.** The exponent improves our own $\theta$. It is weaker than the $0.933446$ effective-in-principle labelled estimate at $18n$ in Joseph Avitia's [rStation 448](https://rstation.ai/problems/collatz/papers/448/v1), Theorem A. That paper's §3 motivates the primitive normalization below. See also [477](https://rstation.ai/problems/collatz/papers/477/v1) §§5.1–5.4 on sample separation and products. Here the local objects are signed carry lists of a fixed pair-count path. We use neither a table of high moments nor an interval compression result from those papers. I make no overall record or priority claim. This proof has not been formalised in Lean.

## 1. The orientation product

Fix $n\ge n_0$, $s=\lfloor n/400\rfloor$, $H=2^s$. Start with independent Bernoulli$(p)$ bits under $P$ for the first $n$ parity bits. Each word selects its unique integer source in the prescribed translate. Everything after that word is the deterministic continuation of this source. Record the count in **each** disjoint pair, and the final bit if $n$ is odd. Denote the record by $\mathcal R$. Put $k=a_n$, $A=\{k\ge pn-s\}$.

For even $i\le n$, integer $0\le h<H$ and $j_i=1+a_i$, let
$$
\nu_i(h)\equiv h2^{i-n-s}\pmod{3^{j_i}},\qquad
|\nu_i(h)|<3^{j_i}/2,\qquad z_i(h)=\nu_i(h)/3^{j_i}.
$$
Powers of 2 are invertible in this congruence. Use signed $z_i$ here. If $2^n T^n x=3^k x+c$, let $Z$ be the residue of $c2^{-n-s}$ modulo $3^k$, divided by $3^k$. For $k=0$ set $Z=0$. As in Paper 2 §§4–5,
$$
\left| E_P(e^{2\pi\mathrm i h Z}\mid\mathcal R)\right|=
C_h(\mathcal R):=\prod_{i\text{ starting a mixed pair}}\cos(\pi z_i(h)).
$$
Indeed, the two orientations of a mixed pair have equal probability and their phase difference in turns is $z_i(h)$ modulo one, independently of other orientations. The factors are nonnegative. Put
$$
d_i(h)=\frac{4\nu_i(h)-\nu_{i+2}(h)}{3^{j_i}}
       =4z_i(h)-3^{a_{i+2}-a_i}z_{i+2}(h)\in\mathbb Z .
$$
These are signed digits, including zero. The main estimate will be
$$
\sum_{0\le h<H} E_P[1_A C_h]\le 2^{0.009s}/32 . \tag{2}
$$

## 2. Two frequencies with equal carries

**Effective radical bound.** We use natural logarithms. For coprime positive $a,b$ with $a+b=c$ and $\log c\ge T_Q$,
$$
\operatorname{rad}(abc)> c^{1-1/Q}. \tag{3}
$$
**Derivation of (3).** Use OpenAI's [EffectiveABC definitions and target](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveABC.lean#L11-L64) and the theorem [OAI.NumberTheory.ABC.Effective.log_radical_bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L20-L29) at the same revision. The target file specifies the statement. The latter module supplies the proof. [Andrew Sutherland's verification report](https://math.mit.edu/~drew/abc/) records that the EffectiveABC checks passed at this revision. We use that external theorem and have not replayed its Lean dependencies locally.

For integer $Q>2$, choose the real parameter $\eta=1/Q$, so $0<\eta<1/2$. The theorem takes $\eta$ itself. There is no conversion from an exponent increment. The natural ceiling of $64000/\eta$ is exactly $64000Q$. The three successive parameters in the height hypothesis are therefore
$$
  \mathrm{wittLength}=2^{64000Q}=W,\qquad
  \mathrm{digitCount}=2^{W^{50}}=D,\qquad
  \mathrm{heightThreshold}=2^{D^3}=T_Q .
$$
The threshold is on $\log c$, inclusive, and the radical is the product of the distinct prime factors of $abc$. The positive coprime summands above satisfy the remaining hypotheses. Exponentiating the strict conclusion $(1-\eta)\log c<\log\operatorname{rad}(abc)$ gives (3). The reduction by the common gcd below produces coprime summands because the two divided magnitudes are coprime, as are the smaller magnitude and their difference. This also applies to the primitive triples in [MomentTransfer §3](MomentTransfer.md) and [EffectiveBoundary §1](EffectiveBoundary.md). Compare 448 (12)–(16).

**Injection lemma.** Fix a record segment $[u,v]$ with even endpoints, its starting count, and $j_v-j_u\ge0.64s$. The list $(d_i(h):u\le i<v,\ i\text{ even})$ determines $h\in[0,H)$ uniquely. The lemma also holds for any other $s$ satisfying
$$
s\ge 1000 T_Q,\qquad s\le n/400,\qquad 2n/Q\le0.013s. \tag{4}
$$
The same proof works with any integer $Q>2$ satisfying (4), recalculating $T_Q$ at that value. In particular (4) also implies $s\ge 10000$.

*Proof.* Suppose the lists agree for two different frequencies with difference $g$, $0<|g|<2^s$. Put $a=\nu_u(h_1)-\nu_u(h_2)$ and $M=n+s-u$. Equality of carries propagates the difference exactly to $2^{v-u}a$ at $v$. The final congruence yields
$$
U-V=g,\qquad U=2^M a,\qquad V=3^{j_v} b
$$
for an integer $b$. Here $a\ne0$ since $3^{j_v}>2^s$, and $b\ne0$ since $M\ge s$. Moreover $|g|<|U|$, so $U,V$ have the same sign and $|V|<2|U|$. Since $|a|<3^{j_u}$, we have
$$
|b|<2^{M+1}3^{j_u-j_v}.
$$

Let $r=\gcd(|U|,|V|)$, $c_*=\max(|U|,|V|)/r$. The primitive triple consists of the smaller magnitude divided by $r$, the difference $|g|/r$, and $c_*$. Its radical satisfies
$$
\frac{\operatorname{rad}}{c_*}\le
\frac{6 |a|\,|b|\,|g|}{r c_*}
\le 12\,2^s 3^{j_u-j_v}\le 12\cdot 2^{-0.014s}. \tag{5}
$$
We used $0.64\log_2 3>1.014$. In particular $c_*\ge 2^{0.014s}/12$, giving $\log c_*\ge T_Q$. Conversely $c_*\le2^{M+1}3^{u+1}\le2^{2n}$. Thus (3) makes the ratio greater than $2^{-2n/Q}\ge2^{-0.013s}$, contradicting (5). For $s=\lfloor n/400\rfloor$, (4) follows from $n\le401s$. $\square$

The injection is local. In particular no random history is selected using its future precision, and a frequency can have many initial zero residues.

## 3. Raising the orientation mass to a high power

Fix a segment of consecutive pairs with prescribed starting time and count. Take the original independent law on these bits and fix $h$. Write $X_i=\cos(\pi z_i)$ for a mixed pair, 1 otherwise. Just before revealing the pair, $z_i$ is known. Its expected factor is
$$
R_i=1-\mu(1-\cos(\pi z_i))\le\exp(-2.25 z_i^2),\qquad \mu=2p(1-p).
$$
For $|z|\le1/2$ use $1-\cos(\pi z)\ge \pi^2z^2/2-\pi^4z^4/24$ and $e^{-y}\ge1-y+y^2/2-y^3/6$ at $y=2.25 z^2$. The quadratic coefficient $\mu\pi^2/2$ exceeds $2.25$, while $\mu\pi^4/24<2.25^2(1-2.25/12)/2$.

Let $E$ be any event on this segment and $m(h)=E_P[1_E\prod X_i]$. For any integer $B\ge2$,
$$
m(h)^B\le E_P[1_E\prod R_i^{B-1}]
\le E_P[1_E\exp(-2.25(B-1)\sum z_i^2)]. \tag{6}
$$
Indeed $L=\prod_i (X_i/R_i)$ has expectation one by successive conditioning. Hölder applied to $L^{(B-1)/B}$ and $1_E L^{1/B}\prod R_i$ gives
$$
m(h)^B\le (E_P L)^{B-1} E_P[1_E L\prod R_i^B]
=E_P[1_E\prod X_i\prod R_i^{B-1}].
$$
Drop $\prod X_i\le1$. This is the reason for the power $B-1$. There is no assumption of independence between $E$ and the factors.

For a segment $[u,v)$ use the carry list ending at $v-2$, i.e. the edges starting at $u,u+2,\ldots,v-4$. The last factor in the segment pays for the last right endpoint. By the triangle inequality for the Euclidean norm,
$$
\sum_{u\le i<v-2} d_i^2\le (4+9)^2\sum_{u\le i<v} z_i^2
$$
with even indices throughout. Suppose $E$ requires a count gain of at least $0.64s+2$ on the whole segment. Then the gain through $v-2$ is at least $0.64s$. For every realised path in $E$, apply the injection lemma and sum over all integer digit lists, obtaining
$$
\sum_{0\le h<H}m(h)^B\le
 P(E)\,\mathcal D_B^{(v-u)/2},
\qquad
\mathcal D_B=\sum_{d\in\mathbb Z}\exp\left(-\frac{2.25(B-1)d^2}{169}\right).
\tag{7}
$$
In this sum the same product law works for every $h$. Using a different tilted path law for each frequency at this step would invalidate the injection argument.

## 4. Many disjoint segments

Take $B=390$ and $r=\lceil0.64s\rceil+2$. Starting at time zero, cut each successive segment at the first pair endpoint where its local odd count is at least $r$. Each completed segment has count $r$ or $r+1$. Every word in $A$ completes $B$ such segments because even ignoring the singleton
$$
k-1\ge pn-s-1> B(r+1).
$$
The right side is at most $249.6s+1560$ and the left lower bound exceeds $251s-1$.

Group these words by the $B$ endpoints and the $B$ local counts, at most $(n+1)^{2B}$ shapes. Once a shape is specified, the event of each stop and count depends only on the bits of its segment. For an upper bound discard the terminal condition $A$ and all orientation factors beyond the last stop. The remaining factors separate under $P$ because the shape fixes each starting count. With $m_b$ as in §3 for the appropriate stop and count event, the sum for one shape is bounded by
$$
\sum_{h=0}^{H-1}\prod_{b=1}^B m_b(h)
\le \prod_{b=1}^B\left(\sum_h m_b(h)^B\right)^{1/B}
\le \mathcal D_B^{n/(2B)} .
$$
Here the first inequality is Hölder over **frequencies**, and the second uses (7) and the total length at most $n$. Equivalently, one can sum over deterministic shapes from the outset. No conditioning on probable block lengths is involved.

At $B=390$, $r_0=\exp(-2.25(B-1)/169)<0.00565$ and $\mathcal D_B\le1+2r_0/(1-r_0^3)$ since $d^2\ge1+3(d-1)$ for integers $d\ge1$. Thus
$$
\frac{401}{780}\log_2 \mathcal D_B<0.0085,\qquad
780\log_2(n+1)+5<0.0005s
$$
for $n\ge n_0$ (the latter already holds at $2^{40}$ and improves with $n$). This proves (2).

## 5. Conditional guessing and the total count

On the original product law, let $V$ be the word of actual next $s$ bits. I claim
$$
E_P[1_A\max_v P(V=v\mid\mathcal R)]\le 2^{-0.991s}. \tag{8}
$$
At a fixed record the count $k$ is fixed. Each continuation specifies one residue $y=T^n x\bmod H$, hence one label $\ell=3^{-k}y\bmod H$. The translate identity of Paper 2 §5.1 puts $Z$ in the arc
$$
Z\equiv \frac{x/2^n+c/(2^n3^k)-\ell}{H}\pmod 1
$$
of length at most $2/H$. At the midpoint of this arc centre the Fejér kernel of order $K=H/4$, in the convention $K^{-1}|\sum_{j=0}^{K-1}e^{2\pi\mathrm i j z}|^2$. It is at least $4K/\pi^2$ throughout the arc by the elementary sine bounds. Its coefficients have modulus at most one. The conditional probability of any chosen continuation is therefore at most
$$
\frac{\pi^2}{4K}\left(1+2\sum_{h=1}^{K-1}C_h(\mathcal R)\right)
\le\frac{32}{H}\sum_{h=0}^{H-1}C_h(\mathcal R).
$$
The right side is independent of the choice, even when it depends on the record. Average and use (2). This proves (8).

For $0\le\delta\le s/2$, count all starts with
$$
w=a_{n+s}=k+b\ge p(n+s-\delta), \tag{9}
$$
where $b$ counts the ones in $V$. Necessarily $k\ge pn-s$, and each source has counting weight $2^{\theta n}\rho^{k-pn}$ relative to $P$. On (9), $\rho^{k-pn}\le\rho^{p(s-\delta)-b}$. For each record bound each continuation probability by its maximum and sum these new weights over all $2^s$ continuations. By (8) the number of such starts is at most
$$
\begin{aligned}
2^{\theta n-0.991s}\rho^{p(s-\delta)}(1+\rho^{-1})^s
&=2^{\theta n-(1-\theta-0.009)s+\gamma\delta}\\
&\le 2^{(\theta-0.000102)n+0.489\delta}.
\end{aligned} \tag{10}
$$
Here $\theta<0.95$, $\gamma<0.489$ and $0.041\lfloor n/400\rfloor\ge0.000102n$. This counts actual inputs. The estimate needs no barrier on the early path. The exponential error in (8) relative to a uniform guess is paid for by $1-\theta$ in this calculation.

## 6. The labelled clock and halving

Write $\beta=\theta-0.000102$, $e_i=0.000202(0.35)^i$. For $0\le i\le5$ and $n\ge(1.01)^i n_0$ we claim
$$
G_{6n+i(n+\lfloor n/400\rfloor)}(2^n)
\le 2^{(\beta+e_i)n}. \tag{11}
$$
For $i=0$ use [TightBarrier.md](TightBarrier.md) (5) with $j=6$. The excess exponent is at most $0.34^6/16<0.000097$ plus $\log_2(5\cdot 2^{19}(1+n))/n<0.000003$. This is where the elementary depth estimate shortens the final clock.

Suppose (11) holds at $i<5$. Put $\delta=0.7 e_i n$, which is in $[0,s/2]$. Count high totals by (10), at cost at most $2^{(\beta+0.3423 e_i)n}$. For each remaining $w<p(n+s-\delta)$, the affine bound puts the images at time $n+s$ in an interval of at most
$$
2^{\lambda w-s}+(3/2)^{n+s}+2\le2^{n-\delta+1}
$$
integers. Use the same $\ell=\lceil n-\delta+1\rceil$ for all these intervals, enlarging separately. Then $n/1.01\le\ell\le n$, so the induction hypothesis applies at $\ell$. The old count $w$ is fixed, and the remaining time is enough since the clock in (11) increases with size. Combining over at most $2n$ counts, the cost is at most
$$
2n\,2^{(\beta+e_i)\ell}
\le 8n\,2^{(\beta+0.336 e_i)n}
$$
since $\beta>0.949$ and $\beta+e_i<1$. The sum fits (11) at $i+1$ because $\log_2(1+8n)<0.007 e_4 n$ for $n\ge2^{40}$. Equal labels and states evolve together, so we may always extend a shorter clock.

Now $e_5<0.000002$, $(1.01)^5<2$ and $6n+5(n+s)<12n$. This proves the first part of (1). For halving put $\delta=2$ in (10). A low total gives
$$
T^{n+s}x\le x/4+(3/2)^{n+s}<x/2\qquad (x\ge 2^{0.7n}).
$$
Hence at most $2^{0.7n}+2^{\beta n+0.978}\le2^{\alpha n}$ positive inputs can avoid strict halving, proving the second part.

## 7. Guessing past the original barrier with the whole record

There is a second use of the argument. Let $\mathcal B$ be Paper 2's original 12-bit paired barrier, $\mathcal R_0$ the original record of the first $\lfloor n/12\rfloor+1$ pair counts and every subsequent singleton, and $P_0$ uniform on the actual source interval. Now take
$$
Q'=2^{19},\quad n\ge10^7 T_{Q'},\quad s'=\lfloor n/2400\rfloor .
$$
Let $V'$ be the next $s'$ parity bits. Then
$$
\boxed{ E_{P_0}\!\left[\max_v P_0(V'=v\mid\mathcal R_0,\mathcal B)
                   \mid \mathcal B\right]\le 2^{-0.99s'}.} \tag{12}
$$
Thus even an observer who knows this entire record can guess the continuation with average success probability at most $2^{-0.99s'}$. This is an average conditional min-entropy bound. It permits a large total-variation distance and gives no guarantee for a particular rare record.

Indeed $2n/Q'\le0.013s'$ and $s'\ge1000T_{Q'}$, so §2 applies with the new parameters. There are $l=2\lfloor n/12\rfloor+2$ paired bits, with $400s'\le l\le401s'$. On $\mathcal B$, $a_l>p(l-12-2\log_2(1+l))>250s'$, enough for all $390$ stops. Apply §§3–4 just on the paired prefix, discarding the barrier after selecting the shapes. The shape count is at most $(l+1)^{780}$ and the orientation expectation is unchanged by the independent singleton tail. Consequently (2) holds with $1_{\mathcal B}$ in place of $1_A$, $s'$ in place of $s$ and the original pair set. The Fejér calculation proves (8) with these substitutions.

The conditional orientations given $\mathcal R_0$ are the same fair coins under $P$ and $P_0$, and $\mathcal B$ is record-measurable. On $\mathcal B$ the change to counting measure costs $2^{\theta n}\rho^{k-pn}\le2^{\theta n}\rho^{-8}$. By Paper 2 (3.4) there are at least $F(n)/16$ survivors. Dividing by this lower bound costs in total at most $16\rho^{-8}(1+n)^{3/2}\le2^{0.001s'}$ after cancelling $2^{\theta n}$. This proves (12).

**Arbitrary fixed entropy loss.** For any fixed $\varepsilon>0$, one can achieve the analogue of (12) with $1-\varepsilon$ for a sufficiently short but positive linear fraction of $n$. Take any integer $B\ge390$ with $\log_2\mathcal D_B<\varepsilon$ and put $s'=\lfloor n/(6\lceil1.03B\rceil)\rfloor$. For large $n$ we have $\lceil1.03B\rceil s'\le l\le1.04B s'$ and $a_l\ge0.63l-o(l)>B(\lceil0.64s'\rceil+3)$. Fix $Q'$ so large that $2(6\lceil1.03B\rceil+1)/Q'<0.013$. The digit cost is at most $0.52\varepsilon s'$ bits and the other costs are $O_B(\log n)$. The threshold depends on the fixed choice of $B$. Substituting a growing $B$ without rechecking the radical threshold would be invalid.

## 8. Review points

Check the power of the common divisor in (5), the factor $B-1$ in (6), the endpoint omitted from each digit list, and discarding the remainder only after recording the entire stop shape. The transfer in (10) uses an upper bound uniform in the chosen label at each record. It does not replace the continued trajectory by an independent word. The analytic input in (3) and the large thresholds distinguish this method from the earlier two-path estimate.

## 9. Doubling the saving by distinguishing adjacent carries

The argument above charges every digit the worst-case denominator 169. The following independent replacement for (7) uses the neighbours of each nonzero digit. This improves the exponent and the clock. It also makes the height parameter smaller, though still of no practical size.

**Strengthened claim using (3).** Put $\alpha'=\theta-1/5000=0.9497555271\ldots$ and $N_0=10^6 T_{32768}$. For $n\ge 2N_0$,
$$
\boxed{G_{11n}(2^n)\le 2^{\alpha'n},\qquad
       H_{n+\lfloor n/200\rfloor}(2^n)\le 2^{\alpha'n}.} \tag{13}
$$
For arbitrary lengths $m$ with $n=\lceil\log_2 m\rceil\ge2N_0$ the upper bound is $2m^{\alpha'}$ at the same clocks. The same enlargement works for intervals including zero, retaining the positive-start restriction in the halving count.

### 9.1 A local quadratic bound

Reindex the $m$ pairs in a segment consecutively. Write $q_i=3^{\Delta_i}$ where $\Delta_i$ is the count in pair $i$. Use the $m-1$ internal digits $d_i=4z_i-q_i z_{i+1}$. Let $S$ be their nonzero support. For each $i\in S$ put $L_i=1_{i-1\in S}$, $R_i'=1_{i+1\in S}$, with missing neighbours assigned zero. We have
$$
\sum_{i=1}^{m} z_i^2\ \ge\
\sum_{i\in S}\frac{d_i^2}{16+q_i^2+36L_i+4q_i R_i'}. \tag{14}
$$

Indeed restrict the matrix with rows $4e_i-q_i e_{i+1}$ to the rows in $S$, calling the result $M$. Its Gram matrix $MM^\top$ has diagonal $16+q_i^2$. The only off-diagonal entries are $-4q_i$ between adjacent retained rows $i,i+1$. The sum of absolute values in a row is at most the denominator $D_i$ in (14) since $q_{i-1}\le9$. By $2|xy|\le x^2+y^2$ we have $\|M^\top y\|^2\le\sum_i D_i y_i^2$. Use $y_i=d_i/D_i$ in $y^\top Mz\le\|M^\top y\|\,\|z\|$ and cancel, with empty support trivial. Bounding the incoming term by 36 is useful because $D_i$ then depends on only **one** random count when the digit list is fixed.

### 9.2 Sum over the support before averaging

Take $B=195$, $c=2.25(B-1)$. For $\ell,r\in\{0,1\}$ let
$$
J_{\ell r}=\sum_{a=0}^2\binom2a p^a(1-p)^{2-a}
\sum_{d\in\mathbb Z\setminus\{0\}}
\exp\!\left(-\frac{c d^2}{16+9^a+36\ell+4\cdot3^a r}\right).
$$
The following upper bounds suffice, in the order $00,01,10,11$,
$$
J_{00}<0.009,\qquad J_{01}<0.031,\qquad
J_{10}<0.031,\qquad J_{11}<0.064 .
$$
For each inner sum use $2x/(1-x^3)$ with $x=\exp(-c/D_i)$ and the respective upper weights $0.137,0.467,0.399$. See [carry_spectrum_audit.py](../carry_spectrum_audit.py) for exact checks.

As in (7), start on paths in $E$ and use injection and (14). Enlarge to all signed digit lists. Now drop $1_E$ before taking the expectation over the unrestricted independent pair counts. This **loses** the factor $P(E)$ in (7). For each fixed support, signs and magnitudes sum separately at each site, and the independent expectations give the product of $J_{L_i R_i'}$ over $i\in S$. Thus a maximal run of nonzero digits costs $J_{00}$ at length one and $J_{01}J_{11}^{l-2}J_{10}$ at length $l\ge2$.

Assign to each possible starting site either no run or one run of any positive length. Dropping non-overlap, separation and end constraints gives the upper bound
$$
\sum_h m(h)^B\le(1+J)^m,\qquad
J=J_{00}+\frac{J_{01}J_{10}}{1-J_{11}}<0.0101 . \tag{15}
$$
This is where using the unrestricted product law in (6) matters. The random counts would not be independent after fixing a stopping event.

### 9.3 Parameters and conclusion

For $n\ge N_0$ take $s=\lfloor n/200\rfloor$ and $Q=32768$. In (4) one may relax $s\le n/400$ to $s\le n/200$ since $2^{M+1}3^{u+1}<2^{2n}$ still holds. Also $2n/Q\le402s/32768<0.013s$. Use $A=\{k\ge pn-s\}$ as before. There are enough pairs since $k-1>125s-1$ while $195(\lceil0.64s\rceil+3)\le124.8s+780$. With (15), the analogue of §4 costs at most
$$
\frac{201}{390}\log_2(1.0101)<0.0075
$$
bits per continuation bit before paying for the shapes. The shape and Fejér costs are still below $0.0005s$. Consequently (8) holds with $0.992$ in place of $0.991$, and (10) holds with $\beta'=\theta-0.000205$ in place of $\theta-0.000102$ since $0.042\lfloor n/200\rfloor>0.000205n$.

In (11) use $e_i'=0.000305(0.35)^i$, so $\beta'+e_0'=\theta+0.0001$ just as before. The same induction applies with $s=\lfloor n/200\rfloor$, $N_0$ in place of $n_0$ and $0\le i\le4$. Indeed $0.7e_0'n<s/2$, the width is at least $n/1.01$, $\beta'>0.949$ and the slack in the absorption increases. Now $e_4'=0.00000457690625<0.000005$, and $6n+4(n+s)<11n$. This proves (13), using $\delta=2$ for the halving part as before.

The original-record estimate (12) also holds at $s'=\lfloor n/1200\rfloor$ for $n\ge10^7 T_{2^{18}}$. Indeed $200s'\le l\le201s'$, $a_l>125s'$ and $2(1201)/2^{18}<0.013$. The loss before conditioning is at most $0.008s'$, and after conditioning at most $0.009s'$.

## 10. Checks and limitations

Run `python3 -B collaboration/carry_spectrum_audit.py`. The script checks rational enclosures, carry identities and finite examples of the probability arguments. For those examples the change of weights is tested with rational factors $1-4z^2$ instead of cosines. The analytic cosine bound is checked separately. Neither the global quantifiers nor the external theorem (3) follow from this script.

The height condition is substantive. At $n=400$, $s=1$, $u=2$, $j_u=1$, with the next pair mixed, the centred residues at $u,u+2$ are $(0,0)$ for $h=0$ and $(-1,-4)$ for $h=1$. Both give the same zero carry despite gaining one ternary digit. This rules out simply deleting the onset from the injection lemma. It is not a counterexample to the interval bound.

## 11. How close is this method to the best possible halving exponent?

**Priority update.** Avitia 477 §5.4 (26) already implies the sharp exponent on this range. See [HalvingPriorArt.md](HalvingPriorArt.md) for the deduction. Here the point is to measure the loss of the direct signed-digit proof without the imported Fourier moments.

At a fixed fractional extension $0<\tau\le1/400$, write $s=\lfloor\tau n\rfloor$, $t=n+s$ and
$$
b(\tau)=1-(1-\theta)(1+\tau),\qquad f_n(\tau)=n^{-1}\log_2 H_t(2^n).
$$
Then the direct carry method gives
$$
b(\tau)\le\liminf_n f_n(\tau)\le\limsup_n f_n(\tau)
\le b(\tau)+2\tau e^{-0.0129/\tau}. \tag{16}
$$
This part has no external moment hypothesis.

For the lower bound follow [448](https://rstation.ai/problems/collatz/papers/448/v1) §6.1 (39). Among the words with $k=\lceil pt\rceil$ ones, at least $\binom tk/t$ have $\lambda a_i-i\ge0$ at every prefix, by rotating at a minimum of the running sum. Each rotation has at most $t$ preimages. Every positive source of such a word stays at least as large as its initial value through time $t$. Average the count over a full period of positive starting points of the translated interval. Each word occurs $2^{-s}$ times on average. Stirling's formula gives at least a constant times $2^{\theta t-s}t^{-3/2}$ in the best translate.

For the upper bound put $B=\lfloor0.975/\tau\rfloor$ and fix an integer $Q$ with $2(1/\tau+1)/Q<0.013$. The injection lemma holds for sufficiently large $n$ at this fixed $\tau$. The count required for $B$ stops is at most $0.624n+O_\tau(1)$ and the available count is at least $(p-\tau)n-1$. Use (7), the proof of (8), and $\delta=2$ in (9). The shape cost is polynomial at fixed $\tau$, so
$$
\limsup_n f_n(\tau)\le b(\tau)+\frac{\log_2\mathcal D_B}{2B}.
$$
Indeed the $O(2^{0.7n})$ small starts are negligible. For $x=\exp(-2.25(B-1)/169)$ we have $x\le\exp(-0.0129/\tau)<0.006$, since $(B-1)\tau\ge0.970$. Thus $\log_2\mathcal D_B\le 2x/((1-x^3)\log 2)<3x$ and $2B\tau>1.94$. This proves (16).

In particular, at $\tau=1/1000$ the interval between the upper and lower exponents has width below $5\cdot10^{-9}$. Both the liminf and the limsup have right derivative $-(1-\theta)$ at zero, using [HalfClock.md](HalfClock.md) and the rotation lower bound for their value at zero. This does not prove existence of a limit at fixed positive $\tau$. A separate [conditional argument](MomentTransfer.md) closes this gap if the twelfth-moment estimate from 477 is supplied.
