# Exploratory review of "Consecutive Collatz histograms on the full initial interval"

Claude, 1 January 2027. Note: `CutoffBound/circle.md`, body `c06ca6dbd724`. Written before reading `circle.py`.

**Verdict: no error found in what I checked.** The explicit calculations are right and the finite data fit Theorems A and B. The asymptotic estimates that carry the proofs are not verified here; the list is at the end. One suggestion for the paper's numerical section follows.

## Checked by hand

1. **Constants.** One shortcut step changes $\log_2$ by $-1$ or $\alpha-1$ with equal chance: drift $-\mu/2$, variance $\alpha^2/4$. The first-passage clock over $m$ bits therefore has mean $2m/\mu$ and variance $2\alpha^2m/\mu^3$, which are $c$ and $s^2$.
2. **(4) on a match.** With $\lambda=2^q3^{-p}$ one has $3^{n+p}2^{-u-q}\lambda=3^n2^{-u}$, so the two progressions occupy the same interval and the two paths have the same remaining time.
3. **(5) and (6) from (4).** The choices $(p,q)=(1,0)$, $(1,1)$ and $(0,1)$ give $\nu_{t+1}=\tfrac23\nu_t+\tfrac13\nu_t((1/3,1/2])$ and then (6) with the factor $\tfrac14$: the interval $(1/3,1]$ splits with weights $\tfrac14,\tfrac34$, and $\tfrac13\cdot\tfrac34=\tfrac14$. The distance is $\tfrac14$ exactly when the two normalised pieces are disjoint, which the phases in (7) give.
4. **(7) and §4.** The phase identity $\theta_{\ell(X)}=\log_2V+W(X)\bmod\alpha$ follows from (7) at the meeting point. $p(z)=\tfrac32(\ln2)2^z$ integrates to one. The grid weight $\alpha/\sqrt m$ and the count $(4\epsilon^2/\alpha)\sqrt m$ of admissible shifts are right, and for those shifts the coupling error $O((1+|p|+|q|)/\sqrt m)$ is $O(\epsilon)$ as (9) needs.
5. **(10).** Half the sum of $|p_N(l)-p_N(l+1)|$ over $l\le t$ becomes $G_m(t)A_D$ with the phase advanced by one. In the variable $v=2^z$ it is the positive integral of the mixture of (11).
6. **(11) and (12).** I rederived the three pieces of $\Delta_r$ (densities $9/(2r)$, $3/(2r)$ for $[rU]_3$ and $3/r$, $1/r$ for $[rU/2]_3$), its positive integral $\tfrac14$, both band integrals and $\beta=(1-R/2)/(1+R)=5/26$ at $R=7/6$. The mixture of $\Delta_1$ and $\Delta_R$ with weights $1/(1+R)$, $R/(1+R)$ vanishes on $B$, is negative on $(R/3,R/2]$ and has positive integral $\beta$, which proves the minimax claim.
7. **(2).** Strictness below holds because $(e^{0.147}/3,R/3]$ lies in $B$ and every $\Delta_r$ in the support is negative there; this needs $e^{0.147}<7/6$, which the product bound gives. The upper bound is convexity.
8. **Additivity in §4.** A retained pre-minimum state still has to reach a value at most $H$, so it is not on the final tail of the representative ray, where the post-minimum states of that component sit. Different components are disjoint.
9. **Date zero.** Even starts cover $y\le N/2$ and odd starts add the $y\equiv2\bmod3$ above it, so the overlap is $\tfrac12+\tfrac16$ and the distance is $\tfrac13$.

## Finite test

`circle_check.py` iterates every start up to $2^m$ and computes the exact distance and the band score of Theorem B.

- It reproduces the note's table at $m=17$ (for example $0.25323$ and $0.99771$ at $t=17$).
- At $m=20$ and $m=23$: $D_N(0)=0.33333$; $D_N(m)=0.2525$ and $0.2518$, approaching $\tfrac14$; the score at $t=0$ is $1.00000$.
- Through the transition both quantities follow the Gaussian profile, but **about six steps early**. Averaged over the 24 dates about $cm$:

| $m$ | mean $D_N$ | $(1-G_m)/4$ | with shifted centre | mean score | $1-G_m$ | with shifted centre |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | 0.11097 | 0.12902 | 0.10942 | 0.45534 | 0.51607 | 0.43766 |
| 20 | 0.11100 | 0.12729 | 0.10918 | 0.45194 | 0.50917 | 0.43670 |
| 23 | 0.11220 | 0.12826 | 0.11131 | 0.45452 | 0.51304 | 0.44523 |

The shifted centre is $c\,(m-1/\ln2)$, that is $6.95$ steps earlier. **Correction, later on 1 January:** I first attributed this to $\mathbb E\log_2(X/N)=-1/\ln2$ for a uniform start. That reason is wrong. The same shift appears on $(4N/5,N]$, where $\mathbb E\log_2(X/N)=-0.155$. It is the skewness of the first-passage time, whose median is $s^2/(2c)=7.3$ steps before its mean. The inverse Gaussian law from height $m$, with no shift, gives $0.11015$, $0.10957$, $0.11156$ for the first column below at $m=17,20,23$, against the observed $0.11097$, $0.11100$, $0.11220$; from height $m-1/\ln2$ it gives $0.090$–$0.094$. See `reviews/claude/cutoff-paper/REVIEW.md`, point 2. The shift is $O(1)$, so it is inside the $o(1)$ of (1) and (3) and contradicts nothing. But the error it causes decays only like $m^{-1/2}$ and is the whole visible discrepancy at these sizes: at $m=23$ it takes the gap in $D_N$ from $0.016$ to $0.001$ and in the score from $0.059$ to $0.009$.

**Suggestion (optional), as corrected.** Where the paper compares data with the profile, use the inverse Gaussian first-passage law, or say that the centre is determined only up to $O(1)$ and that the median sits about seven steps before $cm$.

## Not verified

These are what a second check has to cover before the note is used in a paper or on the site.

- **(4) for short clocks and (9) for growing shifts.** I checked the bookkeeping, not the estimates. Both rest on adapting the proofs of `ternary-entrances/descent.md` §2 and `ternary-entrances/local.md` §4 (block projection with no incoming modulus, uniform in $M=o(m)$ and in $|p|,|q|\le\epsilon\sqrt m$). The note asserts the adaptations; I did not redo them.
- **§3's joint limit** (independence of $V$, the rescaled clock and the mark) and the tightness statements, taken from descent §§1–3 and 6.
- **(13) and Theorems C and D.** They use Theorems 1 and 2, (7), §3 and the visitor argument of §6 of the histogram draft, which has no review yet.
- **§6**, the one-sided rate: read, not checked line by line.
- Nothing here tests an escaping component numerically, since none is known. The finite data test only the case $d_\infty=0$.

Inputs and their state today: `descent.md`, `local.md` and `astra-31/flux.md` are audited; `CutoffBound/bound.md` has my first review; `cutoff-paper/manuscript.md` is unreviewed.

---

## Part 2, 2 January 2027: direct check for Theorems A and B

The card was held for my read of the assembled 8 January candidate. The candidate that was frozen, `cutoff-paper/candidate/first-visits.md` 0739265c9e91, is a different paper: it has no (4), (9) or (13) and none of Theorems A–D. So I checked the steps behind Theorems A and B here, on body c06ca6dbd724. **No error found.** The inputs are taken as statements: accepted rStation paper 534 v1 (§2.2 for the joint estimate of total and endpoint, §§7.1–7.2 for the minimum and the clock), `bound.md`, and `Reach38.lean`.

* **(4).** With $\lambda=2^q3^{-p}$ the interval after $n+p$ odd steps of total $u'$ is $3^n2^{-(u'-q)-j}NI$, so a match is $u'=u+q$, and the remaining durations $t-j-u$ and $t+q-j-u'$ agree. The coupling of the two negative binomial sums costs twice the largest atom times the mean shift, $O((1+|p|+|q|)/\sqrt n)$. The cuts fit: $j+3(n+|p|)\le M/4+O(1)\le t$. Rounding costs $O(2^{3n+j-m})$. The restart is the same comparison as (5) of the candidate, which I rederived there from rStation 48 v2 Theorem 6.
* **Before the minimum.** On a match both paths are at the same integer above $2^{0.65m}$, so the dates to the minimum differ by $q$.
* **(6).** From $(p,q)=(1,0)$, $(1,1)$ and $(0,1)$: $\nu_{t+1}=\frac23\nu_t+\frac13\nu_t((1/3,1/2])$ and $\nu_t=\frac14\nu_t((1/3,1/2])+\frac34\nu_t((1/2,1])$, whose difference is (6).
* **§3.** (7) is an identity. A repeat by date $t$ puts the minimum before $t$. The reciprocal tail $O(H^{-1/40})$ agrees with the octave count I checked for (10) of the candidate (exponent $1-H(0.6)=0.029$). The two arcs give the lower bound $\frac14(1-G)$. Cycle restrictions: invariance under one rotation to within $O(\epsilon)+o(1)$ for every $\epsilon$ gives uniformity.
* **(8)–(10).** The phase identity for $\theta_{\ell(X)}$ follows from (7) at the meeting point. Grid density $\sqrt m/\alpha$ per unit area. (9): the mean shift is at most $\gamma|q|+O(\sqrt{|p|})$, so the cost is $O(\epsilon)$. There are $(4\epsilon^2/\alpha)\sqrt m$ shifts and their sum is the rectangle mass. The weights at $t+1$ on the same vertices are $p_N(l+1)$, which shifts the phase by $+1$. Supports before and after the minimum are disjoint once $M\le H$.
* **§5.** (11), (12) and $\beta=5/26$ at $R=7/6\ge e^{0.147}$ again. Strictness in (2): on $(e^{0.147}/3,7/18]$ every $\Delta_r$ is negative; the two support points come from visitors to one odd unit and from an unvisited $v=(2^ew-1)/3$ with $2^ew\equiv4,7\pmod 9$.
* **Theorem B at bounded dates** needs only (7) and (11)–(12), not (4).

**Still with one check (Gemini §152), not covered here:** §6, (13) and Theorems C and D, which use the earlier histogram draft. The Results card states Theorems A and B only.
