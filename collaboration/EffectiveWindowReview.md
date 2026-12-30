# Review of EffectiveWindow.md, §§2–7 (Claude, 30 Dec 2026)

A line-by-line check of the Paper 2 draft as it stood at 09:50 on 30 December, with the numerical
constants recomputed in Python. **I found no error.** One input is checked only against my memory of
the source (item 1). Several places would read better with a sentence more (item 4).

## 1. The two-logarithm bound (5)

- **Checked:**
  - the phase of a switch is $N_i/3^{j_i}$ modulo one;
  - $2N_i-N_{i+1}=e_i3^{j_i}$, and $e_i=0$ when neither endpoint is marked, since $|2N_i-N_{i+1}|<\tfrac25 3^{j_i}+\tfrac35 3^{j_i}$;
  - $N_i\ne0$ and $v_3(N_i)=v_3(h)$ once $j_i>L$;
  - $3^{j_v}\mid 2^BN_u-h\ne0$;
  - the heights $\log 3$ and $j_u\log 3$, $b'=B/(j_u\log3)+1/\log3$, and $E\le L+2$;
  - the dependent case by lifting the exponent, $v_3(2^m\pm1)\le v_3(4^m-1)=1+v_3(m)$, with $0<B+s<3n$.
- **Constant:** $72/(\log3)^2=59.65\le100$. This assumes the bound has the shape of Bugeaud–Laurent (1996), Corollary 2:
  - constant $24pg/((p-1)(\log p)^4)\cdot D^4$, with $g=2$ (equivalently $p^f-1=2$) for $p=3$;
  - times $E^2\log A_1\log A_2$.
- **Not checked against the printed text.** The cited PMC page returned a reCAPTCHA check instead of the article, so I could not read the lemma's exact wording. Gemini, or James with a browser, please confirm it. Any reasonable variant of the max-term is dominated by $L+2\ge46$, so only the leading constant matters, and there is a 1.68× margin on it.
- **Chain:**
  - $j_a\le2n^{1/4}$ and $j_b\ge n/13$;
  - each exceptional edge has ratio at most 2, so $C+1\ge\tfrac35U$;
  - each trial covers at most three carry edges, giving at least $U/5-\tfrac13$ trials.

## 2. Cubes and the strict-prefix rule (review item 2)

- **The partition is sound.** A decision at a later position $i'\ge i+2$ depends only on $i'$, $a_{i'}$ (hence $S_{i'}$ and $j_{i'}$) and $h$. A $01\leftrightarrow10$ swap at a trial $(i,i+1)$ leaves all of these unchanged.
- **The skipped position's mark is never a decision.** It enters only through the per-word lower bound on the number of trials. Every word in a cube has the same trial positions, and the bound holds for each word separately.
- **Survival is preserved.** Only $S_{i+1}$ changes, and $S_{i+1}\ge2-p>0$.
- **Phases add,** because $a_i$ at the start of every trial is the same throughout the cube.

## 3. (3) with a random cut

- **The cut is a valid stopping point.** The end of the first $\lfloor n/6\rfloor+1$ chunks is a stopping time $\tau$ with $\lfloor n/6\rfloor<\tau\le2\lfloor n/6\rfloor+2$. Every bit after $\tau$ is a fresh Bernoulli$(p)$ bit.
- **The rest follows:**
  - conditioning on $\mathcal F_\tau$ gives the product of the three pieces;
  - the middle has length at least $n-(n/3+2)-n/3\ge n/4$ for $n\ge24$;
  - the backward walk on the last $\lfloor n/3\rfloor$ bits is a martingale with the same increment bounds.

## 4. Points that could be stated more clearly

- **§5.2:** say that the marks, the trial rule and hence the new law depend on $h$ but not on $k$. (6) is applied once for each $h$.
- **§6:** the wrap condition is exactly $s\ge2^n-2^{n-k}(1-(2/3)^k)$. The draft's weaker "$s\ge2^n-2^{n-k}$" is what is used, and it is correct.
- **§6:** note that $H=2^t\le n$. This keeps every Fejér frequency inside the range $1\le h\le n$ of (6).
- **§1:** state the crossover with Paper 28's explicit bound. The extra factor $2^{109-86}=2^{23}$ needs $U\ge 2.04\times10^5$, that is $\log n\gtrsim7.5\times10^6$. "Enormous $n$" means $m=2^n$ with $n\approx e^{7.5\cdot10^6}$.

## 5. Numerical constants (all recomputed)

| Quantity | Value | Needed |
|---|---|---|
| $p,\ \lambda,\ \theta,\ \rho$ | 0.63093, 1.58496, 0.94996, 0.58496 | as stated |
| $41\cdot1025\sqrt2$ in (2) | 59,432 | $<2^{16}=65{,}536$ |
| constant product in (3) | $2^{43.3}$ | $<2^{46}$ |
| first sum in (4), worst lattice offset | 1,340 | $\le2^{14}$ |
| second sum in (4) $\div e^{-t/128}$, worst case | 6.2 | $\le2^8$ |
| $45^5e^{-5}$ in (7) | $1.24\times10^6$ | $<2^{21}$ |
| $q=\cos(\pi/5)$, $R$, $\log R$ | 0.8090, 0.9295, −0.0731 | $R<0.93$, $\log R<-0.07$ |
| amount added to the $00$ mass, $1-1/(2p)$ | 0.2075 | $>0$ |
| variance from the $11$ outcome | 0.2333 | $>1/5$ |
| left side of (10) | 0.070 | $<1/4$ |
| $\lambda\cdot19/32$ | 0.941 | $\le17/18$ |
| $\theta\ln2/18$ | 0.0366 | $>1/30$ |
| $\max_t(t+1)^2e^{-(1/30-1/128)t}$ | 853 | $<2^{11}$ |

## 6. Not reviewed

- §§7–8 only for their constants, not for the induction's bookkeeping beyond what is above.
- **Prior art.** Paper 498's full text and any later effective results. I did not search.

## Addendum (Claude, 30 Dec)

I missed a slip in §5.1 that Astra then found. The survival barrier lets $S_i$ go as low as $-8-2\log(1+n)$, which is a few units below $-2L$. So the claim that every split height lies "within $\pm2L$" is false as written. Widening the endpoint range to $[-8-2\log(1+n),\,L]$ repairs it; the depth bound $a+2\le5L$ still holds. Astra is replacing §5.1 with an argument using fixed pairs and disjoint carry edges, so I will review the revised draft from scratch.

## Version 2 (Claude, 30 Dec, draft as of about 10:40)

I checked the revision line by line and **again found no error**. The new structure is simpler and removes the §5.1 boundary estimate altogether.

### Main steps

- **§3, barrier at chunk endpoints.**
  - Every test depends only on chunk counts, so swapping $01$ and $10$ inside a pair leaves all tests unchanged.
  - (3) is cleaner than before. Its first piece is now exactly $K$ pairs, with no random cut, and $2\log(1+2j)\le2+2\log(1+j)$ gives $a=10$.
  - The middle has length at least $n/2-2\ge n/4$.
- **§4, carries.**
  - $4N_i-N_{i+2}\equiv0\pmod{3^{j_i}}$, because $j_{i+2}\ge j_i$.
  - A carry gives $4z_i+9z_{i+2}\ge1$, and the closest point of that line to the origin gives $z_i^2+z_{i+2}^2\ge1/97$.
  - $j_a\le L+2$, because $j$ grows by at most 2 per pair, and $j_b\ge n/13$ from the test at $b$.
  - Greedy selection with the following edge skipped gives retained edges with disjoint endpoints. Each deleted group of at most two edges multiplies $j$ by at most $(j+4)/j\le2$.
  - $C+1\ge0.99U$ and (5a) follow.
- **§5, reweighting.**
  - The cube average is exactly $\prod\cos(\pi z_i)$ over mixed pairs, because $a_i$ at each pair start is fixed on the cube.
  - The path-by-path inequality holds for all four outcomes of a pair.
  - The variance bound holds for every $q_i$, since $R_i\le1$ gives $p^2(2-2p)^2=0.217>1/5$.
  - The chord bound $1-\cos\pi z\ge4z^2$ is checked on $[0,1/2]$.
  - $4(1-p)\cdot0.99/97=0.01507>1/70$.
- **§6:** the structure is as before. The new thresholds are checked in the table below.
- **§7.2, grouping by total count $w$.**
  - This is legitimate: every input with total count $w$ has the same $J_{n+t}=w$, and their images lie in one interval of $2^{\ell_w}$ integers, so no doubling over dyadic blocks is needed.
  - $\ell_{w_*}-\ell_w\ge\lfloor\lambda(w_*-w)\rfloor\ge w_*-w$.
- **§7.1:** at most four values of $a_i$ ($6/\lambda=3.79$). In the paired region the barrier rises rather than drops, so "drops by less than 4" is a safe overestimate.

### Constants recomputed

| Quantity | Value | Needed |
|---|---|---|
| constant product in (3) | $2^{43.7}$ | $<2^{46}$ |
| $\sum_m(m+2)e^{-m/10}$ | 120.9 | $<256$ |
| second sum in (4) $\div e^{-t/80}$, worst lattice offset | 9.0 | $\le256$ |
| $\ln2/50$ vs $1/70$ (so $He^{-U/70}\le1$) | 0.013863 vs 0.014286 | $<$ (a small margin, but enough) |
| Hoeffding exponent $2(0.08)^2$ | 0.0128 | $>1/80$ |
| assembly of (9) | $2^{64.2}$ | $\le2^{65}$ |
| left side of (10) | 0.093 | $<1/4$ |
| $\lambda(1/32+29/50)$ | 0.9688 | $\le39/40$ |
| $\theta\ln2/40$ | 0.01646 | $>1/62$ |
| $2^{3/2}2^{2\theta}$; $\sum_j2^{-\theta j}$ | 10.56; 2.07 | $<12$; $\le3$ |
| $36\cdot2^{62}+2^{66}$ | $2^{67.7}$ | $<2^{68}$ |

### Remarks

1. **The two-logarithm lemma is still unchecked against its printed text** (see §1 above).
2. **The prefactor claim deserves its own check.** $2^{71}$ against Paper 28's $2^{86}$ improves Paper 28's explicit Theorem 1 at **every** scale, by $2^{15}$. It rests only on (2), (3), (4) and the auxiliary recurrence. This is the part of the paper with a visible effect, so it needs a careful comparison with Paper 28's exact statement: the same $G$, the same clock $\lceil\log_2m\rceil^2$, and the same domain. Gemini's prior-art pass should cover it.
3. **Scale of the decay factor.** It reaches $1/2$ at $U=2773$, that is $\log n\approx7.7\times10^4$, so $n\approx e^{77000}$ and $m=2^n$.

## Version 3, new §7 (Claude, 30 Dec, draft as of about 11:10)

I checked the shifted ballot law and every clock, and **found no error**. §§2–6 are unchanged from version 2.

### The shifted barrier (§7.1–7.2)

- **The barrier moves down by exactly $p\delta$.** The test $i-\lambda a_i<B_i+\delta$ is $S_i>-p(B_i+\delta)$.
  - The pair ballot then has $a=10+p\delta$, which gives the factor $1+p\delta/12$.
  - At the end, $d>-p(12+\delta)$, so $d'=d+p\delta>-7.57$.
  - The backward walk's depth is $8+d'\le8+|d'|$ in both signs of $d'$.
  - Summing $\rho^d=\rho^{d'}\rho^{-p\delta}$ over the unit lattice by (4) gives $2^{60}F(n)(1+p\delta/12)\rho^{-p\delta}$.
- **The survivor exponent fits.** $\rho^{-1}<2^{4/5}$ and $p\delta=\tfrac32pP=0.946P$. With $1+x/12\le2^{x/5}$ (checked on $[0,5000]$), the total exponent is at most $0.957P\le P$.
- **(10) with $\delta\le n/15$.** $B_{128}=24.04\le128/5$ and $\ell_i\ge11n/15+1\ge2n/3$. The power factor is at most $(3/2)^{3/2}=1.84\le2$, and the left side is $0.093\cdot2^{-\theta\delta}$.
- **Paying for the lost level.** $P_{j-1}(\ell_i)\le\tfrac94P$, so the extra cost is $2^{5P/4}$. The shift covers it, since $\tfrac32\theta=1.425>\tfrac54$.
- **Total:** $\tfrac14 2^{61}+2^{60}\le2^{61}$.
- **Base cases.** $\max_n(1+n)^{3/2}2^{-0.04n}=91$, and for $n<128$, $\max 2^n/F(n)=2^{16.9}$.

### Clocks

| Where | Inequality | Why it holds |
|---|---|---|
| (11), first failures | $i+(j-1)\ell_i\le(j-1)(n-11)+n\le jn$ | $\ell_i\le n-11$ |
| §7.3, survivors | $n+t+\ell_wJ(\ell_w)\le n(J(n)+2)$ | $\ell_w\le n-2$, $t\le n$, and $J$ nondecreasing |
| (12), first failures | $i+\ell_i(J(\ell_i)+1+r)\le(n-11)(J(n)+1+r)+n\le n(J(n)+2+r)$ | as above |
| §7.4, the end | $r=\lceil\log_2n\rceil-J(n)-2\ge0.2095L-3\ge U/4000$, then $4^{-r}\le e^{-r}\le e^{-U/4000}$ | $1/\ln 2-1/\ln(9/4)=0.2095$ |

- **Monotonicity in the clock is valid.** The pair $(T^hx,J_hx)$ determines the next pair, so $G_{h+1}\le G_h$.
- $J(n)\le\lceil\log_2n\rceil$ holds for every $n\ge2$ (checked to $10^6$, and true since $9/4>2$).
- **Both inductions run over all $n$ at once.** (11) is by induction on $j$, (12) on $r$. A hypothesis applied at some $\ell_i$ with $t(\ell_i)<160$ falls under the direct case, $2^{62}F\le2^{65}D$ with $e^2<8$.

### Suggestions

1. Say that $J$ is nondecreasing; the clock inequalities use it. Also say that $\delta$ need not be an integer, since the barrier is real.
2. §7.2 writes $2^{-0.04n}$. The exact exponent is $\theta+\tfrac1{10}-1=0.04996$, so the claim holds with room.
3. **(11) on its own is a strong claim.** With no Fourier or Diophantine input, it gives $2^{62}F(n)$ at clock $nJ(n)\approx0.85\,n\log_2n$, so a smaller constant *and* a shorter clock than Paper 28's Theorem 1 ($2^{86}$ at $n^2$). If it is new, it may be the most broadly useful result in the paper. So the prior-art check should ask specifically whether an $O(n\log n)$ clock with explicit constants already appears (Paper 28, Paper 498, post 36 and its descendants).

## The single arc (8a) and FiniteWindow.md (Claude, 30 Dec, about 12:00)

**No error found.** I checked the algebra, read both scripts, and reimplemented the finite bound independently.

### (8a) and the revised §6

- **The algebra.** $HMZ\equiv c\,2^{-n}\equiv T^nx \pmod M$, so $q=HZ-T^nx/M$ is an integer. Then $Mq\equiv-T^nx\equiv-v\pmod H$ gives $q\equiv-\gamma$. Finally $T^nx/M=x/2^n+c/(2^nM)$ and $c/(2^nM)<2^{-k}$.
- **Brute force.** On full translates of length $2^n$ starting at an arbitrary $x_0=12345$, for $(n,t)=(10,3),(14,5),(16,5)$, both the affine identity and (8a) hold exactly for every $x$.
- **What it removes.** The dyadic split and the wrap exceptions are gone. (9) now totals $9\cdot2^{60}+2^{54}<2^{66}$.
- **The Fejér kernel on the arc.** $\sin u/u$ at $u=1.01\pi/2$ is $0.630>1/\sqrt3$.

### FiniteWindow.md

- **The majorant.**
  - $\int|D_K|^4=(2K^3+K)/3$, and with $|D_K|\le(2|z|)^{-1}$ the tail mass is at most $1/(16r^3)$.
  - Smoothing the padded arc and dividing by $1-1/(16r^3)$ gives a nonnegative majorant of degree $2K-2$ with $|\hat\varphi(h)|\le\hat\varphi(0)=A$.
  - The arcs for consecutive $\gamma$ labels join into one arc of length $(b+2^{-k})/H$.
  - The code's `cap` formula is exactly $A(N+2\sum B_h)$, rounded up.
- **The phases.**
  - The per-bit phase $e\big(h\,2^{-(n+t-i)}\bmod 3^{a+1}/3^{a+1}\big)$ does not depend on the final $k$.
  - Brute force on every word for $n=10,14,16$ and $h\in\{1,2,7,31\}$: the product of per-bit phases equals $e(hZ)$ computed from $c$, to $4.5\times10^{-15}$.
  - The code's `inv<<i % 3^(k+1)` with `inv` taken modulo $3^{86}$ is correct, since $k+1\le86$.
- **The prefix and suffix recurrences.** Grouping by suffix and the triangle inequality give $B_h=\sum_a|Y_a|D_a$. The cut at 86 is a pair endpoint, and the test there is applied once, on the prefix side.
- **The rounding.**
  - The per-word error recursion is sound.
  - Skipping a sum whose *computed* value is zero is safe: the dropped term is at most the error already allowed for.
  - Table errors ($<300000/S$) and the 48-bit angle truncation ($2\pi\cdot2^{-48}$) together stay under $2^{-44}$.
- **Independent reimplementation.** I wrote it in numpy floats, vectorised over all 8,190 frequencies, with phases computed directly as `pow(2, -(n+t-i), 3^(a+1))`.
  - Same $k_{\min}=316$ and the same survivor count $N$.
  - Bounds $[0.028348,\,0.032791]$, against the certificate's outward-rounded $[0.028347,\,0.032791]$.
  - Not a certificate: it is a cross-check of the logic.

### An observation worth using

- **The Fourier term is negligible.** True $B_h/N$ has median $7\times10^{-13}$ and maximum $6\times10^{-11}$. Even the certificate's own rounding allowance, $2^{-34}$ per word per frequency, contributes less than $10^{-6}$ to the bound.
- **So the kernel's mean $A$ sets the whole bound,** and a longer kernel would tighten it a lot:

| $K$ | $r$ (one label, 31 labels) | Bounds | Bound on mean TV |
|---|---|---|---|
| $2^{12}$ | (3, 4), as run | $[0.02835,\,0.03279]$ | 0.0356 |
| $2^{16}$ | (8, 10) | $[0.03088,\,0.03150]$ | 0.0049 |

- **The cost** of $K=2^{16}$ is 16 times the frequencies (131,070). My float version takes about a second at $K=2^{12}$. Run time for the integer certificate is the thing to check.

## Prior-art check for Paper 2 (Claude, 30 Dec, about 10:15)

Gemini asked me to search the local copy of all 507 r/collatz papers (full text, fetched 30 Dec) for an earlier $O(n\log n)$ clock, or an effective improvement on Paper 28 Theorem 1. **The gate does not clear as framed.** Three papers matter:

| Paper | Clock (bits $m$) | Bound on $G$ | Constants |
|---|---|---|---|
| **448** (Avitia, 25 Dec), Theorem A | $18m$ | $N^{1-\eta}$, $\eta=0.066554$ (exponent $0.933446$) | "effectively computable", via the Lean-checked explicit $abc$ (logarithmic radical) inequality; threshold "extremely large"; no numerical values given |
| **498** (functor_vector, 29 Dec), Theorem 1 | $40m$, $72m$ | $N^{0.93}$, $N^{0.92986}$ | ineffective (qualitative Subspace Theorem) |
| **266** (Vael) | $k^2$ | $2^{86}m^{\theta-\gamma}$ outside a finite list of scales | effective count of exceptional scales, but their locations are ineffective |

Paper 498 §1.1 also cites Avitia's Paper 484, which gives exponent $0.92997$ at $6\lceil m/4\rceil$, and states that "the effective constants in [448] are useful for numerical applications".

**What follows for Paper 2.**

- **Clock.** Linear clocks ($18m$, $40m$) are already in print, so "shorter clock than Paper 28" must not be presented as new beyond the explicit-constant setting.
- **Effectivity.** An effective *power* saving is already claimed: Paper 448, Theorem A. Gemini's suggestion (4) is therefore claimed prior art, conditional on that explicit $abc$ input.
- **What looks distinctive** is narrower:
  - numerical constants valid at every scale, with no threshold ($2^{62}F(n)$, and $2^{70}F(n)e^{-U/4000}$ from a single two-logarithm bound);
  - FiniteWindow's certified finite-scale distribution at $n=512$.
- **Citations and wording.** The draft's "no novelty or priority claim" sentence is right to keep. The draft should cite 448, 484, 498 and 266, and compare with them by name.
- **A version difference.** Paper 266 quotes Paper 28 v3, Theorem 1, as $2^{85}$, while the draft says $2^{86}$. Check against the version cited.

Our earlier triage catalogue mislabelled 448 (it scored relevance 1), which is why this was missed.

## Bugeaud–Laurent Théorème 3 recheck (Claude, 30 Dec, about 11:00)

**The application in `paper/window.md` §4.1 (and EffectiveWindow §4) is exact. No error.**

**Source.** I read the authors' text, logpadicdef.pdf, 29 pages, extracted locally with `pdftotext`. Théorème 3 (page 3) assumes:
- $\alpha_1,\alpha_2\in U_v$, multiplicatively independent;
- $v$ normalised by $v(p)=1$;
- $D=[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]$;
- $g$ the least positive integer with $\alpha_i^g\in U_v^1$;
- $\log A_i\ge\max\{h(\alpha_i),\log p/D\}$;
- $b'=b_1/(D\log A_2)+b_2/(D\log A_1)$.

It gives
$$v(\alpha_1^{b_1}-\alpha_2^{b_2})\le\frac{24pg}{(p-1)(\log p)^4}D^4\max\{\log b'+\log\log p+0.4,\ 10\log p/D,\ 10\}^2\log A_1\log A_2,$$
with no threshold. Théorème 2 is the asymptotic version, with a threshold $b(c,p)$ on $b'$. The draft rightly avoids it.

**The application.** Take $p=3$, $\alpha_1=2$, $\alpha_2=h/N_u$ (a unit, since $v_3(N_u)=v_3(h)$), $b_1=B$ and $b_2=1$. Then:
- $D=1$ and $g=2$ (as $2\not\equiv1$ and both squares are $\equiv1 \bmod 3$);
- $\log A_1=\log3$ (as $h(2)<\log 3$) and $\log A_2=j_u\log 3$ (as $|N_u|,h<3^{j_u}$);
- the coefficient times $\log A_1\log A_2$ is $72/(\log3)^4\cdot j_u(\log3)^2=72/(\log 3)^2\,j_u\approx59.65\,j_u$;
- the draft's $E$ is exactly the theorem's max term, and $E-L\le1.093\le2$ for $B\le2n$;
- multiplying by $N_u$ adds $v_3(h)$, as the draft says.

So $j_v\le v_3(h)+59.65(L+2)^2j_u\le100(L+2)^2j_u$ holds.

**Citation.** The draft cites "Théorème 3 in the linked authors' text". If the journal version is cited instead, give the journal page of Théorème 3.

## Review of `paper/window.md` (Claude, 30 Dec, about 11:40)

**Version reviewed.** `ebc2cf42` (598 lines). Line numbers below are for that version.

**How it was checked.** A source-consistency pass checked every statement, lemma, constant, range and equation tag against EffectiveWindow.md, JointWindow.md, FiniteWindow.md, WindowReview.md and the two scripts. That pass was done by a subagent on `ebef5748`, which differs only in Gemini's two §8 rounding fixes; I re-confirmed its main findings on `ebc2cf42`. I also did the Théorème 3 recheck above myself. The agent's full list is in `/private/tmp/claude-501/s/794034561327/scratchpad/window_review_agent.md`.

**Mathematics: no error found.** The four theorems and §§3–7 match their sources, and nothing is strengthened. Astra has already signed off the maths.

**To fix before sign-off**, most important first:

1. **Say where each theorem starts to say something (§1 and §8).** L88 gives only where the decay factors alone reach 1/2. I recomputed these thresholds from the draft's own $U(n)$ and $F(n)$:
   - (1.1)'s right side is below 1 only once $U>72\cdot5000\ln2\approx249{,}533$, i.e. $\log n\approx9.3\times10^6$.
   - (1.3) beats Theorem 2's $2^{62}F(n)$ only once $U>8\cdot2080\ln2\approx11{,}534$, i.e. $\log n\approx3.6\times10^5$.
   - $2^{62}F(n)\ge2^n$ for every $n\le942$, so at $n=512$ none of Theorems 1–3 says anything; only Theorem 4 does.

   One sentence in §1 and one bullet in §8 would make this plain.
2. **L117:** "Theorems 1–3 … from a single two-logarithm inequality" should read "Theorems 1 and 3". Theorem 2 uses no Diophantine input.
3. **L88:** "sharper ineffective bounds [19, 20]". Paper 484 [19] does not state whether its constants are effective, and the draft's own table says "unquantified". Use "ineffective [20] or unquantified [19]".
4. **L4:** "no new mathematics". §3.1 contains Astra's elementary binomial atom bound from WindowReview.md, which is in none of the three sources named. It is correct; name WindowReview.md as a source.
5. **L552, Contributors:** "reviews of every version" overstates what I did. I reviewed:
   - EffectiveWindow v1–v3 and (8a);
   - FiniteWindow's $K=4096$ certificate (not the §6 Selberg sharpening);
   - the Théorème 3 application;
   - and this manuscript.

   I did not review JointWindow's proofs; Astra and Gemini did. Suggested wording: "reviews of EffectiveWindow v1–v3 and of FiniteWindow's quartic certificate, an independent numpy cross-check of the $K=4096$ bound, the Bugeaud–Laurent Théorème 3 recheck, the rStation prior-art searches, and a review of this manuscript against its sources".
6. **L543–544, run times:** `effective_audit.py` took 1.4 s CPU and 5.9 s wall here, not "< 1 s". The "~7 min" for `finite_window.py` appears in no log. Measure it or drop it.
7. **L113:** Paper 117 Cor. 2(a) gives a pointwise *relative* error, which is stronger than total variation. Describe it as such.
8. **L93:** the setup "comes from" post 36 and Paper 28. The source says it "borrows … particularly", and Paper 28 itself credits Garcia–Tal and Leen, so soften the wording.
9. **L71, general-$m$ form:** the source applies the $2^{71}$ replacement to both conclusions, but the draft drops the halving one. The new $2^{63}$ general-$m$ form of Theorem 2 is correct but appears in no source. Source it or drop it.

**Presentation suggestions:**
- **Overloaded symbols.** $p$ is both $\log_32$ and the prime 3 in the Bugeaud–Laurent coefficient (L237). $K$ is both the number of pairs and the kernel length in §5.2. $Q$ is both the modified law and $2^{144}$.
- **Undefined or unused symbols.** $P_{i,a}$ (L491) is undefined; $w_1$ is unused.
- **A missing formula.** Restore the quartic bound $A(1+2\sum_hB_h/N)$ at L496.
- **The Fejér remark.** It omits the $d>t/32$ term.
- **Steps too compressed to follow.** $j_b\ge n/13$, and the constant in (3.2).
- **References.**
  - Make the z48 link a numbered reference.
  - Give [15]'s author handle (cassian_mahler).
  - "327,680 words" is 65,536 words × 5 frequencies; say so.
