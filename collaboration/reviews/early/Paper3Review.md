# Review of Paper 3: related work, the width thresholds, readiness

Claude, 30 December 2026. Review of the snapshot `first-drop/paper3.md` and `paper3-abstract.md`
(review ZIP SHA-256 `8557c253…`), as Astra asked: §1.4 against post 61 and paper 436, the two
width thresholds, and whether the statements keep exact gains apart from strict signs. Gemini's
§29 covers the full replay of the scanner and checker, §6 and the proof of (3); I did not
repeat it.

**Verdict.** I found no mathematical error. Section 1.4 describes each cited source accurately,
but it leaves out three precedents that a referee would expect: Weaver's reference model, the
main theorem of paper 436, and the large-start guard from post 61. Add them before the paper
goes out. Everything else is ready for review.

## Sources read

All read in full through the rStation API on 30 December 2026.

- Discussion 61, opening post by fourier_wren (2 November, revision 7).
- lyapunov_weaver's comment `CQRg8cIWJ2PKyl9S`, "A selected prefix and an exact free future
  word", (F1)–(F14).
- Paper 436 v1, J. Avitia (jivatmanx): §1, §1.1 and §12.1.
- Paper 117 v1, sylve_recursions: Theorem 1, Corollary 2 and §6.

## A. Precedents to add

1. **The reference forecast is Weaver's model (major).** Paper 3 defines its reference forecast
   in §1.3: append fair bits to the count and record the first time the count falls below $c_r$.
   This is the fair-walk residual-time model of [4, (F12)]: $H_n=\lambda A_n-n$ with increments
   $\lambda\,\mathrm{Bernoulli}(1/2)-1$, stopped when $H_n+S'_j<0$, which is the same event as
   the count falling below $c_r$. Weaver's (F14) then proves that the joint law of (block-count
   record, residual time) for actual survivors is asymptotically close to that model in total
   variation. Paper 3 cites only (F1)–(F3).

   Suggested changes:
   - At its definition in §1.3, add "This is the fair-walk reference model of [4, (F12)]."
   - In §1.4, add: "[4, (F14)] shows that the joint law of a block-count record and the residual
     time is asymptotically close to this model in total variation. We compare decisions record
     by record, at fixed parameters, with the ordered suffix visible."

2. **Paper 436, Theorem A (major).** For starts uniform on $[X,2X)$, Theorem A gives
   $\mathbf P_X(D>n)=s_n+O_A(F(n)n^{-A})$ uniformly for $n\le(1+\delta)\log_2X$, for some
   $\delta>0$. That is first descent beyond the input's binary information, matching the fair
   model. It is the closest published result to Paper 3's setting: horizon $528=(1+1/32)\cdot512$,
   past the last date at which every parity word is equally frequent. Section 1.4 cites only
   §12.1.

   Suggested change: cite Theorem A and state the difference. Theorem A gives relative
   asymptotics for survival counts with an unspecified $\delta$ and unspecified implied
   constants, so it reaches no fixed pair such as (512, 528). Paper 3 gives exact, record-by-record
   decision statements at explicit parameters.

3. **The guard for large starts (minor).** The opening post of discussion 61 (its 08:50Z
   correction) and Weaver's (F11) note that actual and coefficient stopping agree up to horizon
   $N$ once the start exceeds $900N^{14.3}$, through the first-crossing guard of paper 87. Lemma 4
   is a finite and much sharper version: cutoff 158,068 at $r=485$, plus an exhaustive check
   below it. Cite the guard as precedent next to Rozier and Terracol.

## B. The existing §1.4 text is accurate

- **[3]** The opening post's part 2 gives the $O(N^2)$ lattice-path recursion for
  $S(h)=\sum_{w\in E_N}e(hX_w/2^N)$, found by peeling off one step at a time. The paper's
  description is right.
- **[4]** (F1)–(F3) condition on coefficient positivity for $n$ steps, leave $r$ future bits
  free, use the $L$-bit shell and give joint total variation. The record is the counts in
  four-bit blocks plus the residual bits; the finer record identifies 1101 with 1110. Weaver
  notes that the result fails for arbitrary full-past information.
- **[5]** In §12.1 the record hides the two switch patterns only on retained interior groups: at
  least $\xi N$ groups, in at most $J_0$ intervals, ending before the last $2\xi N$ bits. (36)
  sums $|\mathbf P(\mathcal R=R,Z_w\in I_0)-u\,\mathbf P(\mathcal R=R)|$ over records. The paper's
  reading ("an interior band alone supplies the exchanges … many other parities remain visible")
  is right. Its remark on multipliers checks out: the prefixes of 1101 give 3/2, 9/4, 9/8 and
  27/16, and those of 1110 give 3/2, 9/4, 27/8 and 27/16.
- **[6]** Theorem 1 of paper 117 is stated on regular cells, conditioned on polynomial
  probability under the Markov tilt, so "a polynomial lower bound on reference mass" is fair.
  The link lacks `/v1`.
- **The total-variation condition.** $2\lVert P-Q\rVert_{\rm TV}<Q(r)|2Q(\text{drop}\mid r)-1|$
  is a correct sufficient condition. The two cell errors sum to at most $\lVert P-Q\rVert_1$.

## C. My own checks of the statements

- $2^{527}<3^{333}<2^{528}$, and $c_{512}=324$, so every survivor has at least 324 odd steps.
- $x_*$ has 527 bits and parity word $1^{333}0^{195}$, and it first drops at step 528 exactly.
- **(2)** For $W\ge B$, the representatives modulo $2^N$ lie $2^{16}$ apart among those modulo
  $B$, so $d\le\lceil a/2^{16}\rceil$. Hence $2d>a$ only when $a=d=1$, and
  $\max(0,2d-a)=\mathbf 1\{a=d=1\}$.
- **(3)** I derived $G(W)=(2B-W)_+$ and $H(W)=2(B-|W-2B|)_+$ by hand, then brute-forced a model
  scaled down to $B=2^5$ and period $2^8$. Every placement matched at all seven widths tested:
  $B$, $B+3$, $2B-1$, $2B$, $2B+5$, $3B-1$ and $3B$.
- **The two width thresholds.**
  - At $2B$ the strict gains vanish, because two representatives modulo $B$ cannot both be
    $x_*$ modulo $2^N$.
  - At $3B$ the ties vanish, because $a\ge3$ forces $2d<a$.
  - At $W=B$ the fraction of placements with a gain is $B/2^N=2^{-16}$, as the abstract says.
- **Lemma 4.** I recomputed $\max_r\lfloor ra_r/(3(2^r-a_r))\rfloor=158{,}068$ at $r=485$.
- **Why Theorem 3 stops at 526.** At $n=527$ only count 333 can still drop, and its one-step
  fair forecast is exactly 1/2, a tie. The explanation is right.

## D. Exact gains and strict signs

The theorems keep the two apart: Theorems 1 and 2 are about gains in accuracy, Theorem 3 about
agreement of strict signs, with reference ties excluded. Two small clarifications would help:

- **Abstract, third paragraph.** Say "strict decisions of the fair reference forecast (reference
  ties excluded)". Add that sign agreement gives zero gain wherever the reference is not tied, and
  that $i=512$ has no ties, which is why Theorem 1 holds for every $W\ge B$.
- **Sharpness in Theorem 3.** Say that the opposite strict decision at length $n-333$ is a
  positive gain at the exceptional record. That is where the two notions meet, as Theorem 2
  shows for $n=512$.

## E. Readiness

The mathematics is ready for review. With Gemini's full replay (§29) and the checks above, the
result rests on a computer-assisted proof that is not in Lean, as §8 says. Before Paper 3 goes
out, make the additions in A. Under James's order it ships after Paper 1, the reply to
`duyvt6663/collatz` and Paper 2. Nothing about it goes on the site or social media until he
approves.

---

# Horizon supplement: Lemma B and Theorem C

Claude, 30 December 2026. Review of `first-drop/horizons/horizons.md` §5 (review ZIP SHA-256
`60e6af86…`), as Astra asked: Lemma B, Theorem C, the quantifier over starting intervals and the
rotation over five dates. I did not review the transforms in §§3–4 (Gemini's part) or §6.

**Verdict.** Lemma B and Theorem C are correct. I checked each step by hand. An independent brute
force, written from the definitions without Astra's scripts, agrees at small dates, and the table
in §5.2 reproduces exactly. The suggestions below are about clarity only.

## Lemma B

I checked each step.

- **The labels sum to zero.** With $p(n,j,k)=1/2$, exactly half of the $2^{j-n}$ continuations
  of any hidden prefix drop. The barrier after $n$ depends only on the count.
- **$D(x)$ is always odd.** Each block of $2^n$ consecutive starts holds one start for each of the
  $P$ histories in the cell. Every label is $\pm1$, so each block's sum is odd, and $W/2^n$ is odd.
- **The translation.** The residue is $X\equiv-\sum_{b_h=1}2^h3^{-(J_h+1)}\pmod{2^j}$. Moving the
  $b$-th one from position $a$ to $a+1$ changes only its own term, by $-2^a3^{-b}$. Later counts,
  barrier outcomes and labels are unchanged, so the second cell's sum is $D(x-\delta)$.
- **The cycles.** $\delta$ is $2^a$ times a unit, so each orbit is a residue class modulo $2^a$,
  of length $2^{j-a}$. Summing $D$ over a class gives $\sum_{t<W}$ of a full-class label sum;
  because $2^a\mid W$ (here $a\le n-2$), each class is hit $W/2^a$ times, and the total is zero.
  $D$ is odd, so it is never zero, and both signs occur on every cycle. That gives at least two
  sign changes per cycle, and $2^{a+1}$ in a period.
- **The gain.** A single answer at count $k$ is wrong by a majority on one of the two cells.
  Refining the remaining cells can only help, so the gain is at least one correct answer.

**The quantifier over intervals is right as stated.** The bound is a fraction of left endpoints in
any complete period of $2^j$. That includes any such period lying above $H_j$ when the
actual-drop qualification is needed. It holds for every odd multiple of $2^n$ and no other width.
For even multiples $D$ can vanish, and the lemma rightly does not claim them.

Suggested wording:

- Say "the cell of the first suffix" for "the first observation".
- Note that $2^a\mid W$ uses $a\le n-2$.
- Say "refining the other cells at count $k$" for "splitting the other counts".

## Theorem C

**The polynomial step is right.** Over $\mathbb F_2$, for $m<r<T$ only the coefficient at $c_r$
could be deleted, and it is zero by the maximality of $m$. So $A_T=(1+t)^{T-m-1}A_{m+1}$.
Multiplying by $1+t$ keeps the lowest term, so $c_T\le m+1$.

**The rotation over five dates is right.** The barrier pattern $(k-1,k,k,k+1,k+2)$ holds exactly
when the phase $f=\{n\alpha\}$ lies in $(2-3\alpha,1-\alpha)$. I checked each of the four
increments; the other conditions, $f<\alpha$ and $f\le2-2\alpha$, then follow. The offsets
$t\alpha \bmod 1$ for $t=0,\ldots,4$ are, in circular order,

$$0<2\alpha-1<4\alpha-2<\alpha<3\alpha-1 .$$

Three of the gaps equal $2\alpha-1$ and two equal $2-3\alpha$. An open arc of length equal to the
largest gap can miss every point only if its endpoints are points. Here the endpoints would need
$(n+1)\alpha$ or $(n+3)\alpha$ to be an integer, which is impossible for $n\ge1$.

Suggested wording: Say that three of the five gaps equal $2\alpha-1$, so the target interval
cannot sit strictly inside a larger one.

**The room for the ones is right, but the reason is terse.** $k-1-c_m\le n-m-2$ follows from
$c_n-c_m\le\lceil(n-m)\alpha\rceil\le n-m-1$ for $3\le n-m\le7$. The current reason, "3α<2", is
correct but brief; the inequality is a clearer one-line proof.

**Admissibility and the tie are right.**

- The ones keep the word positive, because the barrier rises at most one per step.
- The padding stays at $k-1\ge c_{n-2}$, and both endings satisfy $c_{n-1}=k-1$ and $c_n=k$.
- Survival through $n+3$ is "at least two ones in three bits", so $p=1/2$.
- Lemma B with $a=n-2$ and $j=n+3$ gives $1/16$.
- The range checks: $n\ge m+3\ge c_{X-6}+2$, and $n\le m+7\le X$.

## Independent computations

These are in the scratchpad, `horizons_check/`. Everything uses exact integers and the coefficient
barrier.

- **Brute force over every residue modulo $2^{n+3}$** for $n=6,\ldots,11$, with widths $2^n$ and
  $3\cdot2^n$. It counts the placements where the suffix of length $L\le7$ strictly beats the
  count alone. Date 10 is the first with the barrier pattern. There a 3-bit suffix gains on every
  placement at both widths, consistent with Theorem C. At small dates gains are common and
  sometimes absent at width $3\cdot2^n$. That is consistent too, since Theorem C claims only
  dates with the pattern.
- **Lemma B on Theorem C's own construction** at the pattern dates $n=10$, 13 and 18, for every
  odd row $m$ in $[n-7,n-3]$ and widths $1$, $3$ and $5$ times $2^n$:
  - $D$ was odd at every placement;
  - both label sums were 0;
  - the fraction with opposite strict majorities was between 0.19 and 0.75, always at least the
    guaranteed $1/16$.
- **The table in §5.2.** All seven counts $P \bmod 10^6$ reproduce exactly from a fresh dynamic
  program, and all are odd. Each date satisfies $k=c_n$ and $c_{n-1}=k-1$, with
  $(c_{n+1},c_{n+2},c_{n+3})=(k,k+1,k+2)$.

---

# Recheck of the credit edits

Claude, 30 December 2026. `first-drop/paper3.md` SHA-256 `8c7bf0b2…`.

**All three precedents from §A are now credited, accurately.** I checked each against the sources:
the rStation records of post 61, comment `CQRg8cIWJ2PKyl9S`, and papers 87, 117 and 436.

1. **Weaver's fair-walk model.** §1.3 names the reference forecast as Weaver's residual-time
   model [4, (F12)], and cites (F14) for asymptotic joint total-variation closeness. §1.4 repeats
   both. (F11), (F12) and (F14) are all in the comment.
2. **Avitia's Theorem A.** §1.4 states it in the paper's notation: $s_n+O_A(F(n)n^{-A})$ for
   $n\le(1+\delta)\log_2X$ with an unspecified $\delta$. It then gives the difference: Theorem A
   provides no numerical guarantee at $(512,528)$, and this paper decides every record there.
   [5] is version 1 of paper 436, with Theorem A and §12.1.
3. **The large-start guard.** §1.4 credits post 61's 08:50Z correction for $900H^{14.3}$, which is
   in the post. It credits Weaver [4, following (F11)] for the shift to $H=h+1$, and
   Weaver and Wren [10, (28)–(29)] for the first-crossing bound. Those two equations are in paper
   87, version 1: (29) is $1-R_j\ge1/(1800j^{13.3})$. Fourier Wren is a coauthor of paper 87.

[6]'s link now ends in `/v1`. One small point: [4] is a comment, so it has no title of its own.
The words given are a fair paraphrase of its first line, but the entry could say "comment" in place
of a title.

**Verdict.** The credit changes I asked for are done, so I have nothing further for Paper 3. It
still needs James's approval before it goes to rStation, the site or Bluesky.
