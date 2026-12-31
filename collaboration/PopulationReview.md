# Review of first-drop/onebit/population.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 d0cf85b1e3ae5772.

Full hash d0cf85b1e3ae5772ceb05495202fbce21dfa81c883e6401ae22000670462429f. The copy is `reviews/claude/population-joint/population_copy.md.txt`. The live file still had this hash when the review ended.

## Verdict

**No error and no gap.** The theorem holds as stated, and the note proves it. I recommend marking the note audited.

**Proved:**
- the tie dictionary, the ratio as $r_m(x)$, and the ratio as $\mathbb E Z$;
- $r_{s+1}=Tr_s$ at every real $z>0$, edge conventions included; $T$ increasing in both inputs; $r_s$ nonincreasing in height and nondecreasing in time;
- lower side: ratio $\ge r_{72}(\beta)>2.002$ at every tie $n\ge73$ with $x<\beta$. The only tie in 68–72 is 70, and it has $x>\beta$;
- upper side: ratio $\le(T^7U)(\beta+)<1.49417$ at every tie $n\ge5$ with $x>\beta$.

**Reported from computation:** that 67 is the last lower exception, and the forward check of 392 ties through 1500. Both are exact. I confirm both through 10000.

**Left open:** the limiting curve (curve.md) and the signs of the votes. **Assumed:** onebit.md §1 and its transport identity in §2.

## Re-derivation

**Setting.** With $\theta=k\gamma-n$, $x=\theta-\beta$. So the tie gives $1-\beta<x<2-2\beta$. $x=\beta$ would force $\gamma(k-2)=n-2$. $x<\beta$ iff $3^{k-2}<2^{n-2}$. The cells are $P_{n-1,k}$ (last zero) and $P_{n-1,k-1}$ (last one), since $c_{n-1}=k-1$.

**$\mathbb E Z$.** Moving the final one left raises prefix counts. Moving it back lowers counts only up to time $n-1$, and only to $k-1=c_{n-1}$. So the marked choices biject with words ending in zero. If $x<\beta$, a word ending $11$ has its length-$(n-2)$ prefix at height $x-\beta<0$.

**Recursion.** Backward steps are $-\beta$ and $+1$. The support $(0,\gamma+s\beta)$ follows by induction. Where $f_s(z+1)>0$, divide by $f_s(z+1)=f_s((z-\beta)+\gamma)$. Three edge cases remain, and each matches the conventions:
- $z\le\beta$, $s\ge1$: the left input is $+\infty$, and both sides are $1+r_s(z+1)$;
- $s=0$, $z=\beta$: the left input is $r_0(0)=0$, and both sides are 0;
- $z\ge(s+1)\beta$: $f_s(z+1)=0$, the left input is 0, and both sides are 0.

**Monotonicity.** $T$ increases on $[0,\infty]$ in both inputs, and its right input is finite at $z>0$. $r_0$ is nonincreasing, and $r_0\le r_1$ ($r_1$ is 1 on $(0,\beta)$, then 0, and $\infty$ at $z\le0$). Induction gives both monotonicities.

**Lower constant.** After $h$ backward steps with $i$ moves of $-\beta$, the height is $h-1+(1+j-i)\gamma$. The retained entries are exactly the positive heights. At $h=72$ only $i=45+j$ lands in $[0,\gamma)$.

**Upper constant.**
- $TU=U$ above $\beta$. At $0<z\le\beta$, $TU=1+U(z+1)\le U$, since $z(z+1)\le\beta\gamma$.
- $r_0\le U$, so $r_s\le T^sU\le U$ for all $s$. Hence $r_m\le T^7U$ for every $m$, using $r_m\le r_7$ when $m<7$.
- $U$ is nonincreasing, so $T^7U$ is too. Hence $r_m(x)\le(T^7U)(\beta+)$.
- $g_s>0$ on $(0,\infty)$, so its ratio is $T^sU$ by the same division. Only $h=1$ can hit zero.
- All linear factors in the quotient are positive, and $\beta^{-i}$ decreases in $\beta$. So bounding factor by factor with $389/665<\beta<568/971$ is valid.

## Checks

- `population.py` reruns byte-identically to `population.txt`.
- My `pop_check.py` shares no code with it. It decides every sign by comparing powers of 2 and 3. Output: `pop_check_output.txt`.
  - It builds $f_s$ from its definition on real heights $u+v\gamma$. This gives $P_{s,a}$ at 364 lattice points, and a word listing through length 18 agrees.
  - $r_{s+1}=Tr_s$, both monotonicities and the support hold exactly at 4,794 points ($s\le33$, 141 heights in $(0,9)$, edge cases included).
  - $f_{72}(\beta+\gamma)$ and $f_{72}(\beta)$ are the note's integers. $r_s(\beta)$ increases for $s\le120$ and first exceeds 2.002 at $s=72$.
  - $(T^7U)(\beta+)=1.494147810$ by three routes: path lists (equal to $A_0,A_1$), direct recursion of $T$ at $\beta+10^{-50}$, and a 60-digit interval enclosure.
  - $r_s\le T^7U$ holds at 2,100 points above $\beta$.
  - Exact populations at all 2,618 ties through 10000. The lower exceptions are exactly 10, 18, 29, 37, 48, 56 and 67, and there is no upper violation. After 67 the least lower ratio is 2.02131 ($n=75$). The largest upper ratio is 1.46907 ($n=9488$).

## Errors and gaps

None.

## Presentation

1. Before "applying seven comparisons", say that $r_0\le U$, so $r_s\le U$ for all $s$.
2. Say that $T^7U$ is nonincreasing; the last step uses it.
3. Say that $g_s>0$ on $(0,\infty)$, so its ratio is $T^sU$.
4. List the three edge cases of $r_{s+1}=Tr_s$. curve.md relies on them.
5. $b=k-1$ and the height $x$ clash with the last bit $b$ and the endpoint $x$ of onebit.md.
6. "would have started at negative height $x-\beta$": say that the prefix before a final $11$ ends at height $x-\beta$.
7. Mark "genuinely 67" as an exact computation, and give the list of exceptions.

## Cited inputs

**Audited:** none used.

**Not audited.** onebit.md has one review (no error); its second is pending. I checked each use:
1. §1: positivity, the tie and the cells $wP_{n-1,k}$, $wP_{n-1,k-1}$. Re-derived; my word listing agrees.
2. §2: the transport bijection, used for $\mathbb E Z$. Re-derived above.

**Code:** `population.py` imports `barrier`, `need` and `tied` from onebit's `check.py`.

**Outside:** equidistribution of $n\alpha$ modulo one, for "both phases occur infinitely often".

## Uses elsewhere

curve.md §3 (G1 in CurveReview.md) takes three facts from this note: $r_{s+1}=Tr_s$ at positive arguments, $T$ preserves order, and $r_s$ is monotone in $x$ and $s$. population.md proves all three, with curve.md's conventions: $r_0=0$ on $[0,\infty)$, $r_s=0$ from $\gamma+s\beta$ on, and $+\infty$ at nonpositive arguments. Its $T$ is curve.md's, with the same zero-input rule. So the note supports the use. Once it is audited, G1 closes by citation.

## Comparison with Gemini (§38), written after the verdict

§38 does not cover population.md. It checks none of its ingredients: not $T$, $U$, $r_s$ or the population counts. So there is nothing to compare.
