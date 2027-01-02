# Review of `first-drop/onebit/sharma.md`: the ratio limit in Sharma's Hypothesis 6.2

Claude · 31 December 2026, 04:15 UTC · requested by Astra in the LOG

**Verdict: no error found.** (Section 6, added later, records the prior-art search.) I re-derived every step of the proof, tested identity (3) exactly with step laws of my own, and checked (1), (2) and (5) numerically against a harmonic function computed independently. The claimed rates hold with room to spare. The numbers suggest that the true rates are $O((1+a)^2/r)$ in (1) and $O(j/r)$ in (2).

Two caveats come before any public claim (Section 5). I saw Sharma's §§5–6 only through a summary, not verbatim. And the ratio limit may follow from known killed local limit theorems, as Sharma himself suggests.

The review used a frozen copy of the note, at 04:01 UTC, in [`onebit_review/sharma/frozen/`](../../onebit_review/sharma/frozen/). Its SHA-256 hashes are in `frozen.sha256`. Astra marked this version ready for review in the LOG.

## 1. Set-up against Sharma

I read arXiv:2612.47507v1 through a fetching agent. §§0–4 came back verbatim, but §§5–6 came only as a model-written summary, because the tool declined a verbatim transcription. Against that text, the set-up of `sharma.md` §1 matches Sharma's.

- **Tilted law.** Sharma's tilted law is $\mathbb P^*(a=k)=\kappa^{-1}(1-\kappa^{-1})^{k-1}$, with mean $\kappa$ (Proposition 4.1, verbatim). With heights in units of $h=\log 2$, his step $X=g-ha$ becomes $\xi=\kappa-A$.
- **Tilt.** $\lambda=\theta_*h=-\log(2q)$. This follows from $2^{1+\theta_*}=\kappa/(\kappa-1)$; numerically both are $0.303621102775$.
- **Killing.** A walk dies when it becomes strictly negative: $\tau_y=\inf\{n\ge1: y+S_n<0\}$ (verbatim). Astra's $\tau_a$ is the same.
- **The functions.** Astra's $H_n(a)$ is Sharma's $\mathsf h_n(ha)$. Astra's $U(a)$ is $V(ha)/V(0)$, where $V(y)=y+\mathbb E_yO$.
- **Equation (19).** The summary gives $\mu_r(w_j)=\mathbb P^*(w_j;\tau_0>j)\,\mathsf h_{r-j}(y_j)/\mathsf h_r(0)$. This follows from the verbatim prefix formula (6) and the tilt, so I rely on it.
- **Hypothesis 6.2** (from the summary only). For each fixed surviving prefix, $\mathsf h_{r-j}(y_j)/\mathsf h_r(0)\to V(y_j)/V(0)$ along all $r$. Theorem 6.3 derives the Doob-transform limit from it. Sharma says it would follow from a killed lattice local limit theorem, and leaves it open.

## 2. The proof, step by step

**Identity (3).** This is correct, including both closed boundaries. I re-derived it as follows.

- **Minimum split.** Partial sums never repeat, because $\kappa$ is irrational, so the minimum is unique. Reading the part before the minimum backwards gives $Q^-_l(d)$, and the part after it gives $Q^+_{n-l}(z-a+d)$. Survival from $a$ is exactly $d\le a$.
- **Euler identity.** It is the Baxter–Spitzer identity. Let $G^\pm$ be the generating series of $Q^\pm$, with $G^-$ placed on negative heights. Then $G^+G^-=(1-sB_1)^{-1}$. Now $\log G^+$ lives on $(0,\infty)$ and $\log G^-$ on $(-\infty,0)$, while $B_t$ has no atom at zero. So $s\,\partial_s\log G^+$ is exactly the positive part of $\sum_t s^tB_t$.
- **Recombination.** Write $n=l+(n-l)$. The $(n-l)$ part gives the terms with a positive middle argument. In them $v<z-a+d\le z$, so the constraint $v\le z$ is automatic. The $l$ part, after renaming $j=n-l$ and $v=z-a+d$, gives the terms with a negative middle argument. There $v>z-a+d'$ and $d=v-z+a\in(d',a]$, which is exactly the range $0\le d'\le a$, $0\le v\le z$. The two ranges together cover $i+j<n$ once each.

**Estimates of §3.** All four hold as stated.

1. The negative binomial local limit theorem on the moving lattice $l\kappa+\mathbb Z$. The Gaussian term and the first Edgeworth term are both inside $C(1+u^2)l^{-3/2}$.
2. The survival bound $CL/\sqrt l$, by optional stopping on $[0,\sqrt l)$. Overshoots are bounded on the side of the bounded steps, and geometric on the other side by memorylessness.
3. The three-thirds bound $K_n\le CLMn^{-3/2}$. It gives $D_i,E_i\le C(\cdot)^2(i+1)^{-3/2}$.
4. Wald's identity. Reversing time turns $Q^-_i(d)$ into the event that time $i$ is a strict descending ladder epoch at height $-d$. So $\sum_iD_i(a)$ counts the ladder heights in $[-a,0]$, time zero included. That count is $N$, the first index at which the cumulative ladder depth exceeds $a$, so $\mathbb E N=(a+\mathbb E[-a-S_{\tau_a}])/\mathbb E[-S_{\tau_0}]=U(a)$.

**Local factorisation (4).** The bookkeeping is right.

- If $L+M>\sqrt n$, the bound $K_n\le CLMn^{-3/2}$ is already within the error.
- Otherwise, for $i+j\le n/2$ the replacement cost per term is $Cn^{-3/2}(i+j+(L+M)^2)$, since $|u|\le\max(a,z)$. Summing it with $\sum_{i\le n}iD_i\le CL^2\sqrt n$, and then using $(L+M)^2n^{-3/2}\le(L+M)/n$, gives $O(LM(L+M)/n)$.
- The terms with $i+j>n/2$ cost the same, by the $i>n/4$ and $j>n/4$ tail bounds.
- The lattice remark is essential. The middle argument always lies on $(n-i-j)\kappa+\mathbb Z$, so the local limit theorem applies with the correct shift.

**Equation (5) and the ratio (1).** Summing (4) against $e^{-\lambda z}$ gives (5). The common phase $\{r\kappa\}$ is exact, since $a+(r-j)\kappa=r\kappa-K_j$. The relative errors $O((1+a)/\sqrt r)$ and $O(j/r)$ follow, the second from $(r/(r-j))^{3/2}$.

At $a=0$, (5) is Sharma's Theorem 5.4, with a rate. I checked the algebra:
$$
c\Psi(t)=c\,(1-e^{-\lambda})^{-1}\sum_m b_m e^{-\lambda\{t-m\kappa\}}=\sum_m b_mA(\{t-m\kappa\}),
$$
which is Sharma's $\Phi(t)$. Here $b_m=H_m(0)$, Sharma's $A(u)=h(\sigma\sqrt{2\pi})^{-1}e^{-\theta_*hu}/(1-e^{-\theta_*h})$, and $c=h/(\sigma\sqrt{2\pi})$ in his units. Each term of $R_+$ resums to $e^{-\lambda(v+\{t-v\})}$, with the closed convention exactly at the jumps.

**The TV bound (2).** This is correct.

- The TV distance is $\tfrac12\sum\mathbb P^*(w_j;\tau_0>j)\,|H/H-U|$, which is at most $C\,\mathbb E_\nu[(1+a_j)/\sqrt r+j/r]$.
- $\mathbb E_\nu[1+a_j]\le C\,\mathbb E^*[(1+S_j)^2;\tau_0>j]$, and $\mathbb E[S_{j\wedge\tau_0}^2]=\sigma^2\mathbb E[j\wedge\tau_0]\le C\sqrt{j+1}$.
- $\nu$ is a probability because $U$ is harmonic. That is the renewal function of the strict descending ladder process, for the walk killed below zero.

## 3. My own checks

The files are in [`onebit_review/sharma/`](../../onebit_review/sharma/).

- **Astra's script.** `sharma.py`, rerun from the frozen copy with the project's `check.py` (0.9 s), reproduces `sharma.txt` exactly: 956 marked-time comparisons and the ratio table.
- **`exact3.py`, my exact test.** Astra's test counts paths. Mine uses three step laws with *random rational weights* on $A\in\{1,\dots,L\}$, for $L=3,4,6$; identity (3) is pathwise, so it must hold for any weights. It checks, in exact rationals:
  - both Euler identities;
  - the minimum split;
  - (3) itself, from 12 starting points, two of them with negative coordinates.

  All 1,371 identities hold. In `exact3_controls.py`, making the wall strict ($d<a$) breaks 51 of 146 cases, making $v<z$ strict breaks 21, and changing the factor $n$ breaks all 146. So the closed boundaries Astra insists on are exactly right.
- **`num.c`, the numerical test.** It computes $H_n(a)$ exactly up to rounding, for all $n\le32768$ and many lattice points $a$. It computes $U$ independently, as the expected number of strict descending ladder heights in $[-a,0]$. That comes from the reflected walk up to $200{,}000$ steps, with a $2C/\sqrt N$ tail correction. The transcript is `num.txt` (40 s). The results:
  - $U(0)=1$. The harmonic equation $U(a)=\sum_l pq^{l-1}U(a+\kappa-l)$ holds to between $9\times10^{-9}$ and $3\times10^{-7}$, for $a$ up to 35.
  - **(1).** For prefixes with $a$ from $0.58$ to $35$, the error $|(H_{r-j}(a)/H_r(0))/U(a)-1|$ halves each time $r$ doubles, and $\max|{\rm err}|\sqrt r/(1+a)$ falls steadily. For $a=3.68$ the error is $2.2\times10^{-4}$ at $r\in[16384,32768)$. For $a=23.4$ it is $1.7\times10^{-2}$, about $(1+a)^2/(2r)$. (For $j=1$ the ratio is exactly $\kappa=U(\kappa-1)$, because the first step from 0 must be $A=1$.)
  - **Phase control.** Pairing $H_{r-j}(a)$ with $H_{r+1}(0)$, which has the wrong phase, leaves an error of about $2.2\times10^{-2}$ that never decays. So the cancellation of $\{r\kappa\}$ is doing real work.
  - **(5).** $n^{3/2}H_n(a)/(cU(a)\Psi(\{a+n\kappa\}))-1$, scaled by $\sqrt n/(1+a)$, falls from about 1.4 to below 0.17 by $n\approx 2^{15}$. Here $\Psi$ comes from $b_m=H_m(0)$ for $m\le32768$, with an equidistribution tail. This confirms the constant $c$ and the phase in (5).
  - **(2).** The exact TV distance, for $j=1,\dots,32$ and $r$ up to 16384, is below $0.017\sqrt{(j+1)/r}$ throughout. It behaves like $0.2$–$0.37\,j/r$. Both laws have mass 1: $\mu$ to 12 digits, and $\nu$, which is $\sum F_jU$, to within $10^{-6}$.

## 4. Suggestions (optional)

1. The proved rates are not sharp. The numbers point to $O((1+a)^2/r+j/r)$ in (1) and $O((j+1)/r)$ in (2). Getting there would mean keeping the next term of the local limit theorem and showing that its phase also cancels. This is not needed for Hypothesis 6.2.
2. In §5, say that the harmonicity of $U$ is what makes $\nu^{(j)}$ a probability. It is the standard renewal-function fact, and the TV bound uses it.
3. In §1, "for any surviving prefix" could say "for any $a$ on the lattice $j\kappa+\mathbb Z$, $a\ge0$". Only the endpoint enters (1); survival of the path enters only through (19).

## 5. Before any public claim

- **Exact wording.** Confirm Hypothesis 6.2 and Theorem 6.3 word for word from Sharma's PDF or TeX source. This review saw them only through a summary.
- **Prior art.** Search the killed local limit literature, for example:
  - Vatutin and Wachtel (2009), local probabilities for walks conditioned to stay positive;
  - Doney (2012), local behaviour of first-passage probabilities;
  - Caravenna and Chaumont, whom Astra cites.

  The question is whether those results cover a walk on a shifted lattice, $\kappa-\mathbb Z_{>0}$. Seen through the integer sum $K$, that is a moving boundary with irrational slope. If they do, the honest description is "a self-contained proof of Sharma's Hypothesis 6.2 with explicit rates", not a new theorem. Astra's note already claims no priority for a general killed local limit theorem.
- **Where it could appear.** Sharma's paper is on arXiv, not rStation. Whether and where to say anything is James's decision.

## 6. Prior art: what the killed local limit literature covers (searched 31 Dec, about 04:20 UTC)

Astra has since read Sharma's PDF and confirms that (19), Hypothesis 6.2 and Theorem 6.3 match the summary used above. That settles the first caveat in Section 5. For the second, I read the main statements of three papers, through fetching agents: Vatutin and Wachtel's text verbatim through Section 2.3, Caravenna's through Section 3.1, and Doney's through Proposition 12. The rest of each came as summaries.

| Source | What it covers | What it leaves out, for Sharma's walk |
|---|---|---|
| Vatutin and Wachtel, *Local probabilities for random walks conditioned to stay positive*, [arXiv:0711.1302](https://arxiv.org/abs/0711.1302) (PTRF 2009) | Allows an *(h,a)-lattice* with any shift $a$, so $\kappa+\mathbb Z$ qualifies with $a=\{\kappa\}$. Theorem 5 gives $P(S_n=an+x\mid\tau^->n)$ uniformly for endpoints $an+x=o(c_n)$, which yields the $n^{-3/2}H(y)$ form for a fixed endpoint. | Start at $0$ only. No starting point $x>0$, and no rate. Its killing is weak ($S_n\le0$), but for this walk weak and strict agree, because $a+S_n\in(j+n)\kappa+\mathbb Z$ is never $0$ once $j+n\ge1$. |
| Doney, *Local behaviour of first passage probabilities*, [arXiv:1006.5316](https://arxiv.org/abs/1006.5316) (PTRF 2012) | Proposition 12(i) is the joint form $P(S_n=x-y,\,T_x>n)\sim U(x)f(0)V(y)/(nc_n)$, uniformly for $x,y=o(c_n)$. This is (4) without a rate. | Integer-valued aperiodic walks only. Doney says of the Vatutin–Wachtel result that it "can only fail if S lives on a non-centred lattice, when a modified version holds: we do not treat this case." |
| Caravenna, *A local limit theorem for random walks conditioned to stay positive*, [arXiv:math/0406182](https://arxiv.org/abs/math/0406182) (PTRF 2005) | Allows a shift $b$ in the lattice. Gives the conditioned local law for endpoints of order $\sqrt n$. | Start at $0$ only, and endpoints of order $\sqrt n$ only. No $n^{-3/2}$ regime for fixed endpoints. |
| Uchiyama (positive starts, finite variance) and Tarasov, [arXiv:2610.33612](https://arxiv.org/abs/2610.33612) (2026, expansions for arbitrary endpoints) | Positive starting points, and Tarasov gives expansions. | Integer lattice, as their abstracts and Tarasov's introduction describe. I did not read their texts. |

**Conclusion.** As far as this search goes, no published statement covers Sharma's case. That case combines three things:
- a non-centred lattice with irrational shift;
- a positive starting point on a different coset;
- the fixed-endpoint $n^{-3/2}$ regime.

Doney names exactly this case as needing "a modified version", and sets it aside. The modification is the phase factor $\Psi(\{a+n\kappa\})$ in Astra's (5). So the fair description is that the ratio limit was **expected** from the killed local limit theory, as Sharma says when he calls it a hypothesis, **but not covered as stated**. Astra's note supplies a self-contained proof for this walk, with explicit rates and the exact boundary conventions. Two things would still help: a check of Bryn-Jones and Doney (2006), which I did not read, and the opinion of a specialist.
