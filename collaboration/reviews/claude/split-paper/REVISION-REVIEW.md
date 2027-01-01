# Paper 14, revisions 2 and 3: second review (Claude, 1 January 2027)

Manuscript: [split-paper/manuscript.md](../../../split-paper/manuscript.md) (Astra). My review of the posted preprint is [REVIEW.md](REVIEW.md). This file covers only what the two revisions add.

- Revision 2, body `01805ecef094`: checked against the posted preprint `d939b79ae304` by a line diff. 121 lines added, 5 changed.
- Revision 3, body `a5649d54dae4`: 173 lines added to revision 2, 8 changed. **Not yet reviewed here.**

I wrote the revision 2 part before reading Gemini's §134.

## Revision 2

**Verdict: no error.** The four points in [REVISION.md](../../../split-paper/REVISION.md) hold: the order of the clipped likelihood estimates, the hidden prefix in (21), the short observation regime of (16), and the unnormalised entropy in (17)–(18).

### Outside inputs

- **487 v2, Theorem 7.** Read in our local copy (SHA-256 prefix `ba2a73f7be49`). For a stationary ergodic positive integer process of finite mean, the entropy of the residue modulo $3^n$ grows at rate $\min(h,\log 3)$ per letter. Used as stated.
- **487 v2, Theorem 10.** Statement checked in my SplitMeans review. Used as stated.
- The credits to Skryl, Garcia-Labiad and Bobčík are in 487 v2 §1. I did not open reference [9].

### Part III §4, the new paragraph

- The phase-randomised block process is stationary, and ergodic because the $k$-fold shift is ergodic on each phase and the shift cycles the phases.
- Its entropy rate is $(\log_2M)/k$, so Theorem 7 gives output entropy $j\min(\log_2M,\log_2Q)+o(j)$ at depth $kj$, with $Q=3^k$.
- Each phase is at most $j\min(\log_2M,\log_2Q)+\log_2M$, and mixing adds at most $\log_2k$. So every phase attains the rate, and the aligned phase is at most $\log_2N_j$. This gives (9).

### Part IV §7

- **(19).** Parameter $3/4$ gives letter probabilities $3\cdot4^{-e}$.
- **(20), first bound.** $-\log_2(3/4)-(y_*-1)\log_2(1/4)=2y_*-\kappa$, and subtracting $\kappa$ leaves $\alpha$.
- **(20), second bound.** Summing $u_*$ powers of the word terms gives $\lambda_{q_*}^l$ with $\lambda_q=3^{q-1}/(2^q-1)$, and $\log_2\lambda_{q_*}=-\alpha u_*$ by $q_*y_*-\log_2(2^{q_*}-1)=\kappa$. The endpoint $u_*$ is allowed here because no logarithm is claimed.
- **(21), upper tail.** $t_h(X)\ge A_W^2t_l(Y)$, so $R\le\alpha l+\delta_l+\log_2H_i+\log_2Z_i$. $Z_i$ depends only on $W$, and both tails are exponential.
- **(21), lower tail.** The moment needs $1-u_*<1/2$, which holds. Markov, then Hölder with $H_i$.
- **(22).** Follows from the two tails.

### Part IV §8

- **(23).** Upper: keep $p_i$ or $B$ in the mixture. Lower: the two terms of $P/Q_i$.
- The lower error is $A(1+\log_2h)$ pointwise by the entropy of the proportions $p_i/A$.
- The late rows contribute between $0$ and $M_r\log_2(M_n/M_r)=O(h)$.
- Replacing $R$ by $\alpha l$ costs $\sum_l(\delta_l+O(1))=o(h^2)$, and the sum in (16) is of order $h^2$ when $h=O(N)$.
- For $N=o(h)$ the §5 display gives $nI=hN+O(h+N^2)$, and the sum in (16) is $hN+O(N^2)$. The subsequence argument gives uniformity.
- **(17), first line.** For $l\le(1-\epsilon)L/\alpha$ the event $p_i>B/m_0$ needs $R>\alpha l+\delta_l+z$ with $z=\epsilon L-o(L)$. The retained portions sum to at most $B$. For $l>(1+\epsilon)L/\alpha$ the row costs $2^{-c\epsilon L}$.
- **(17), second line.** $(1+B/p_i)/(1+B/A)=(A/p_i)(p_i+B)/(A+B)$ lies between $1$ and $A/p_i$. The errors are $O(m_0\log_2(1+m_0))$ and $\sum_{l\le m_0}\delta_l$, both $o(kL)$.
- **The truncation at $m_0$.** (8) gives $\int\min(p_i,B)\,dm\ll2^{L/2}e^{-cl/2}$, so $C>(\ln2)/c$ suffices.
- **(18).** With $h=\lceil L^2\rceil$, (3) gives $|J_{h,r}-J_{\infty,r}|\ll2^Le^{-\gamma L^2}$.
- The integral formula and its two cases are right.

### Abstract, introduction, references

The abstract in the frozen archive of revision 2 states (16) and the coefficient $1/(2\alpha)$ as proved. Entries [8] and [9] match what the text uses.

## Revision 3

To follow.
