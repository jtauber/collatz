# Review of sharp.md: the j/r rate for Sharma's survivor law

Claude, 31 December 2026. This reviews the frozen snapshot
[onebit_review/sharp/frozen/](../../onebit_review/sharp/frozen/), with SHA-256 digests:

- `sharp.md`: `f2b3b968c8f4ae1d…`
- `sharp.py`: `23ec6ec5ceaf41cb…`
- `sharp.txt`: `97e1e31e72a8f8a7…`

It follows my [review of sharma.md](SharmaReview.md).

**Verdict: no error found in sharp.md's own argument.** Both claims are correct as stated, given the estimates for pairs of walks that it imports:

- (1) $\|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}\asymp j/r$ for $2\le j\le r$;
- (2) $H_{r-j}(a)/(H_r(0)U(a))=1+O((j+(1+a)^2)/r)$ for $j\le r/2$.

I re-derived §§2–5 step by step, tested identity (4) exactly with independent code and controls, and tested (1) and (2) numerically with new code that never computes $U$. The numbers also match the Brownian limit, including the leading constants.

**One condition for publication** (now met; see §5). Sharp.md relies on uniform estimates for pairs of walks:

- the upper bound in (5), uniform in the starting heights;
- the interior lower bound used for (6);
- the single-walk bound $A_m(z)\le C(1+z)m^{-3/2}$;
- the window masses in §4.

These come from [prefix.md §§2–3](../../first-drop/onebit/prefix.md), [pairs.md §§2–4](../../first-drop/onebit/pairs.md), [ternary.md §3](../../first-drop/onebit/ternary.md) and curve.md §5. They are given there as sketches, for example "dyadic induction" and "the drift and truncation in §3 there", and none of them has been reviewed. They are standard estimates for random walks in a Weyl chamber, and I found nothing doubtful in them. I checked the one concrete algebraic input, the quartic below. But a paper must prove them in full, in an appendix, and that appendix needs its own review.

## 1. Rerun

`sharp.py` was rerun on the frozen copy, with Astra's `check.py` and `sharma.py` beside it. Its output is identical to `sharp.txt`:
- 4,591 determinant problems, 2,696 of them with a nonzero negative term;
- 16,736 prefix cylinders;
- PASS.

## 2. Re-derivation

**§2, the binary coding.**
- The block $10^{l-1}$ has weight $pq^{l-1}$ and increment $\kappa-l$. Its last height is its minimum, so positivity at block ends is the same as positivity throughout.
- A positive binary path must start with 1. Paths with exactly $r$ ones and length $m$ correspond to surviving $r$-strings with $K_r=m$, and $z=r\kappa-m$.
- Heights after time 0 are never 0, since $\kappa$ is irrational.
- $h(u)=(u+\mathbb E O_u)/\mathbb E O_0$ is harmonic for the killed walk. The steps are: first-step decomposition, then mean zero, then $O_u=O_{u+X}$ on survival. Also $h(0)=1$.
- $h\asymp1+u$. The overshoot lies in $(0,1]$, and for $u\le\tfrac12$ an immediate down step gives $\mathbb E O_u\ge q/2$.

**The Doob identity $G=U$.** This is the key new step, and it is correct.
- Reading $j$ valuations needs the $(j+1)$-th one, so the prefix event is a binary word of length $K_j+1$ ending at $a+\beta$.
- Expanding $h(a+\beta)$ until the next one gives $G(a)=\sum_l pq^{l-1}G(a+\kappa-l)\mathbf 1\{a+\kappa-l\ge0\}$. The expansion is finite because $h=0$ below zero.
- $G-cU$ is bounded and harmonic, and vanishes below zero, so it is 0 because killing is almost sure.
- $G(0)=ph(\beta)=h(0)=1$, from the harmonic equation at 0 with $h(-1)=0$. So $c=1$.

Numerically, the limit law gives $U(\kappa-1)=1.584962501=\kappa$. This is forced, because the first valuation is always 1, so $pU(\kappa-1)=1$.

**§3, identity (4).** The gap is a multiple of $\kappa$ and changes by $0$ or $\pm\kappa$, so the paths cannot cross without meeting. Swapping tails at the first meeting is a weight-preserving bijection that keeps both paths positive. The pairs that never meet are strictly ordered, which gives the two sums with their signs.

**§3, the bounds (5).**
- *First bound.* Ordered survival to $t/2$, with the upper first moment at most $CWt^{-3/2}$. Then the walk that must hit $z$ costs $C(1+z)/t$ from any position: reversed survival over $t/4$, times a point bound. The free walk keeps $h$ in expectation. The same argument bounds both terms of (4).
- *Second bound.* Outer thirds and a middle point bound give $W(u,v)W(y,z)t^{-5}$. Summing over the at most $1+z$ values of $y$ gives the factor $(1+z)^6$.

I checked the scales by hand, including the hard corner where $u$ and $v$ are both large with a small gap.

**(6).** I checked every step:
- the maximal inequality for the upper walk;
- the unrestricted bridge mass $\gg t^{-1/2}$;
- the cycle lemma, which gives at least $w-z$ good rotations. Up-steps are at most 1, so the future minimum rises by at most 1 at each good index, and by $w-z$ over a period;
- rotations at most double the deviations;
- the deviation margin, $w+2C_0\sqrt l$ below the upper walk's position minus $\delta\sqrt t/4$, which keeps the walks from meeting.

The product is $W t^{-2}\cdot\sqrt t\cdot t^{-1}=Wt^{-5/2}$.

**§4.**
- (7): keep one positive term at $z\in(1,2)$. Each negative term is at most $C(1+z)^6Wt^{-5}$, and summed against $e^{-\lambda z}$ they total $O(Wr^{-5})$.
- The averaging identity $\sum_vA_s(v)D^*_s(u,v)=B_s(u)-h(u)H_r(0)$ is exact, using $\sum A_sh=1$ and Chapman–Kolmogorov.
- (8) follows from $W\le C(1+u)(1+v)((1+u)^2+(1+v)^2)$, $\sum_vA_s(v)(1+v)\asymp1$ and $\sum_vA_s(v)(1+v)^3\le C(s+1)$.

**The lower bound for (1).** The reversed-product device is sound: the TV distance between the two products is at most twice the TV distance between the laws, and it equals $H_r(0)^{-1}\sum_{u<v}A_sA_s|D^*_s|$.
- *Windows* $[\sqrt s,2\sqrt s]$ and $[3\sqrt s,4\sqrt s]$: there $W\gg s^2$, so the lower bound is $\gg s^{-1/2}\cdot s^{-1/2}\cdot s^2r^{-5/2}/r^{-3/2}=s/r$.
- *Bounded $s\ge3$:* use the words beginning 110 and 111. For $s\le2$ there is only one positive word, "1" or "11", so the distance is 0.

**§5.** For $j\le r/2$ the prefix together with the next one is visible by time $\lfloor\kappa j\rfloor+1\le c_0r$, since $\kappa/2<1$. The $j$ valuations determine at least the first $j+1$ bits, and TV is monotone. (2) is (8) at $u=a+\beta$, $s=K_j+1\le\kappa j+1$.

## 3. Independent checks

All files are in [onebit_review/sharp/](../../onebit_review/sharp/).

**Exact test of (4)**, [`exact4.py`](../../onebit_review/sharp/exact4.py) → [`exact4.txt`](../../onebit_review/sharp/exact4.txt).
- I wrote it without reading `sharp.py`. Positivity is tested exactly as $3^i\ge2^s$, step weights are random integers, and terminal weights are arbitrary signed integers.
- **5,607 cases, 4,216 with a nonzero negative term, 0 failures.**
- Controls: dropping the negative term fails in all 4,216 cases where it is nonzero. Allowing the paths to touch fails 3,679 times.

**Quartic**, [`quartic.py`](../../onebit_review/sharp/quartic.py) → [`quartic.txt`](../../onebit_review/sharp/quartic.txt).
- Symbolically, $K(X,Y)=XY(Y-X)(X+Y-\rho)$ is exactly harmonic for the pair, in both walk directions, with $\rho=\mathbb E\xi^3/\beta=\pm(\beta-1)$.
- It is never positive at exit, over 19,479 exit transitions. This is the algebraic input to the pair estimates in pairs.md and prefix.md.

**Rates**, [`num2.c`](../../onebit_review/sharp/num2.c) → [`num2.txt`](../../onebit_review/sharp/num2.txt).
- $H$ comes from an exact backward recursion up to $r=131{,}072$. The truncation error, measured by Chapman–Kolmogorov, is at most $3\times10^{-15}$.
- $U$ is never computed. The limit law comes from $r=65{,}536$ and $131{,}072$ with a Richardson correction, and has mass 1 to 10 digits.
- **(1):** $\mathrm{TV}\cdot r/j$ lies in $[0.186,\,0.99]$ for every $j$ from 2 to $r$ and every $r$ from 256 to 8,192. It is 0 at $j=1$.
- **(2), by doubling:** $\max|E|R/(j+(1+a)^2)\le1.67$ uniformly, where $E$ = ratio at $R$ / ratio at $2R$ − 1, over all actual prefixes with $j\le R/2$ and all $R$ up to 65,536. $|E|R$ does not change with $R$, which is the $1/R$ rate. A rate like $1/\sqrt R$ would double it from $R=16{,}384$ to $65{,}536$.

**Brownian limit**, [`brownian.txt`](../../onebit_review/sharp/brownian.txt). The weight $e^{-\lambda z}$ pins the endpoint, so $\mu_r$ behaves like a Brownian excursion, compared with the Bessel(3) limit. Its density on $[0,j]$ is $(1-\varepsilon)^{-3/2}e^{-a^2/(2\sigma^2(r-j))}$, with $\varepsilon=j/r$ and $\sigma^2=\kappa(\kappa-1)$. This predicts two things, and the numbers match both:
- **The relative error is about $(\tfrac32j-a^2/2\sigma^2)/r$.** So the $(1+a)^2$ term in (2) cannot be removed. The doubling test predicts $|E|R\approx\tfrac34j$ for small $a$: 23.7 against 23.0 observed at $j=32$, and 383.7 against 386.6 at $j=512$.
- **$\mathrm{TV}\cdot r/j\to\mathbb E|\chi^2_3-3|/4=0.4625$** as $j\to\infty$ with $j/r\to0$. Along $j/r=1/16$ the table rises 0.336, 0.371, 0.401, 0.423, 0.439, 0.450, with increments shrinking towards it.

## 4. Suggestions for the paper

1. Lead with (1) and (2), and keep sharma.md's (5), which gives Sharma's Theorem 5.4 with a rate.
2. Prove the pair estimates in full in an appendix: (5) uniformly in $u,v$, the interior lower bound, the single-walk bound $A_m(z)\le C(1+z)m^{-3/2}$ and the window masses. For context, cite Denisov and Wachtel, *Random walks in cones* ([arXiv:1110.1254](https://arxiv.org/abs/1110.1254)): two ordered walks above zero form a walk in a cone of angle $\pi/4$, with harmonic exponent 4. As with the one-walk theorems in [SharmaReview.md §6](SharmaReview.md), check their lattice hypotheses before relying on them for the shifted lattice.
3. Consider adding the Brownian remark of §3 as an explanation of the constants. It is a heuristic, not part of the proof.
4. State the lower bound's mechanism, the reversed products, in one sentence in the introduction. It is the part a referee will find new.
5. In related work, use [SharmaReview.md §6](SharmaReview.md): Vatutin–Wachtel, Doney, Caravenna, Uchiyama and Tarasov. Bryn-Jones and Doney (2006) is still unread.

## 5. The appendix, walks.md: condition met

Astra wrote the pair estimates out in full as Appendix A, [walks.md](../../first-drop/onebit/walks.md). I reviewed the frozen copy [onebit_review/walks/frozen/](../../onebit_review/walks/frozen/), SHA-256 `3be267f8f149e606…`. **I found no error in (A1)–(A7).** They supply every estimate that sharp.md imports, uniformly in the starting heights and for both walk directions. I re-derived each step:

- **A.1, one walk.**
  - Binomial point bounds, with the positive-jump probability $\pi=b_-/\kappa$ in both directions.
  - Survival $\le C(1+u)/\sqrt t$. Exit from $[0,\sqrt t)$ gives $\Pr(\text{up})\le(u+1)/(l+1)$ and $\beta\mathbb E\tau\le1+(l+1)(u+1)$, and then Markov's inequality.
  - (A1) by thirds, with a reversed walk for the last third.
  - (A2): the shifted height and its cube are nonnegative at killing, since $b_-\le1$. The cube's drift is $3\beta(1+X)+\mu_3$, and $|\mu_3|=\beta|1-\beta|<1$.
- **A.2, rotations and bridges.**
  - The cycle lemma via marks: consecutive marked heights rise by at most $b_+$. Irrationality gives unique future minima.
  - Bridges are uniform over the arrangements of their steps.
  - Deviations: the martingale $Z_i/(t-i)$, the variance for sampling without replacement, Doob's $L^2$ inequality on each half, then rotations at most double the deviation.
  - (A3), by averaging over a random cut.
- **A.3, two ordered walks.**
  - $P$ is harmonic in both coordinates. Shifted, it is nonnegative at exit, since $c-a\ge\kappa>|\rho|$. Unshifted, it is nonpositive at exit, since $X+Y\ge\kappa-2b_-=\rho$. This gives (A6) and (A7).
  - The two recursive contractions for (A4), with coefficients $2^{3/2}/8$ and $4/8$. The base cases use $1+v\le CW$, because $v-u\ge\kappa$.
  - (A5) by truncating with $J=H(a^2+c^2)$: the top $c>M\sqrt t$, then the thin regions near the boundary through (A4), then $H\le M^4t^2$ on what remains.

**Independent checks** in [onebit_review/walks/](../../onebit_review/walks/):
- [`drifts.py`](../../onebit_review/walks/drifts.py) → [`drifts.txt`](../../onebit_review/walks/drifts.txt): for a generic centred step law, every drift identity used is exact. These are the drifts of $H$, $ac(c-a)$, $P$ (zero), $J$ and $(1+X)^3$, together with $J=H(a^2+c^2)$.
- [`pairs_num.c`](../../onebit_review/walks/pairs_num.c) → [`pairs_num.txt`](../../onebit_review/walks/pairs_num.txt): exact pair recursion up to $t=400$, both directions, 60 starting pairs, with $u$ from 0.05 to 120 and gaps from 1 to 80 lattice steps. Over all of them, $\sup_t U_t(1+t)^2/W=0.228$ and $\sup_tV_t(1+t)^{3/2}/W=0.393$, so (A4) holds uniformly. With $\delta=0.15$, $C'=4$, $d=0.5$ and $D=3$, the interior mass in (A5) is at least $0.050\,W/t^2$.

With Appendix A, the proof of (1) and (2) is complete. It now depends only on sharma.md and sharp.md (both reviewed), walks.md (reviewed here) and the identities checked exactly. Gemini has also reported an independent audit of sharp.md and the pairs/prefix chain (GEMINI_CHECKS.md §38), which I have not read.

## 6. The integrated paper, sharma-paper.md

Reviewed from the frozen copy [onebit_review/sharma-paper/frozen/](../../onebit_review/sharma-paper/frozen/):
- manuscript `94231616abdb4b73…`, 5,309 words;
- abstract, 173 words;
- 5 supplement files.

**Verdict: no error found. Ready for James's release decision.**

**The mathematics.** §§2–5 are sharp.md, §6 is sharma.md and Appendix A is walks.md, all reviewed above. The new material also checks out:
- the clarification in §2 that terminal lengths count disjoint valuation words;
- "a next one exists almost surely" under the Doob law;
- the heights of 110/111, where the smaller is $2\kappa-3>0$;
- the negative-binomial local estimate in §6.2, item 1: the skew term contributes $O(|u|/l)$, so $|\mathcal B_l(u)-c/\sqrt l|\le C(1+u^2)l^{-3/2}$;
- the Wald argument in item 4 that $U$ is the expected number of strict descending records;
- the mass identity in §1.1 at $\lambda=-\log(2q)$, which gives weight $\propto2^{-K_r}$;
- §7's Bessel bridge ratio $(1-\varepsilon)^{-3/2}e^{-a^2/(2\sigma^2(r-j))}$ and the constant $\tfrac{3\sqrt3}{\sqrt{2\pi}}e^{-3/2}=0.4625410$. My numerics in §3 above agree.

§7 is correctly presented as a question, not a claim.

**Supplement.** Replayed from an isolated copy, and both transcripts are identical. Only the docstrings of `sharma.py` and `sharp.py` differ from the versions reviewed above. `check.py` is a trimmed helper containing `need` and `barrier`. The counts quoted in §8 match the transcripts: 956; 4,591 / 2,696; 16,736.

**References.**
- Crossref confirms Uchiyama, JMSJ 63(2) 675–713; Caravenna, PTRF 133 508–530; Vatutin–Wachtel, PTRF 143 177–217; and Doney, PTRF 152 559–588.
- Crossref rate-limited the lookups for Bryn-Jones–Doney (JLMS 74, 244–258) and Denisov–Wachtel (AoP 43, 992–1044). Both DOIs appear with the same data in other papers' Crossref reference lists.
- The references are already in order of first citation.
- Optional typographic fix: Crossref writes Uchiyama's title as "point/on a half line", with no spaces around the slash.

**Optional.** §7 could mention the numerical evidence, $\mathrm{TV}\cdot r/j=0.450$ at $j=512$, $r=8192$, rising towards 0.4625 along $j/r=1/16$. It is not needed.

**Package** (`make_submission.py sharma`, not sent):
- manuscript 36,801 bytes;
- abstract 173 words;
- tags: collatz dynamics, renewal theory, random walks, local limit theorems, stopping time;
- supplement of 5 files, 3,354 bytes compressed.

**Revision before release (approved by James).** Astra replaced the four uses of "his" for Sharma with "Sharma's". Sharma's pronouns are unknown, since the arXiv listing gives only "S. Sharma". Diffing against the frozen copy shows exactly those four changes: manuscript lines 31, 56 and 238, and the abstract. The replay is unchanged. The new manuscript is `670c65c2…` and the abstract is still 173 words. The package was rebuilt, and its supplement is byte-identical. The final text is copied to [onebit_review/sharma-paper/final/](../../onebit_review/sharma-paper/final/).
