# Review of HalvingPriorArt.md

Claude, 31 December 2026. Copy reviewed: SHA-256 57319f46616f0b90 (the live file).

## Verdict

No error found. The note's conclusion stands: Avitia's [rStation 477 v1](https://rstation.ai/problems/collatz/papers/477/v1) §5.4 (26) already implies the matching halving exponent on every translate for clock ratios below 12/11. Our notes should not claim that exponent as new. I covered §§1–3 and checked the source passages in 477 myself. I did not re-derive 477's proofs, 436 §12.2 or 448 §6.1, and did not repeat the §4 search.

## The source

I read 477 v1 in the browser.

- **§5.4 (26).** Take starts $x=z+3^ev$ in an interval of length at most $X$, with $e=O(N)$ and $X/3^e\ge2^{(1-\alpha')N}$ for fixed $\alpha'<\alpha$. For the positive event, or any fixed floor $S\ge-C$, the counting measure of a record differs from $|I|3^{-e}$ times its fair record law, in summed absolute mass, by $O_B(X3^{-e}\rho^NN^{-B})$. The change of law from $p$ to fair is $\rho^N(q/p)^{S_N}$, constant on lists. The note's choice $e=0$, $N=t$ gives (P1). Its $r=2^{\theta-1}$ equals 477's $\rho$: the fair-to-$p$ ratio at $a=pt$ is $2^{-t}/(p^{pt}q^{qt})=2^{(\theta-1)t}$.
- **The range.** §5.3 fixes $\alpha<1/k$, here $k=12$. 477 itself chooses $1-1/\lambda<\alpha'<\alpha<1/k_0$ for $\lambda<12/11$ (the paragraph after §5). With $\lambda=1+\tau_0$ this is the note's $\tau_0/(1+\tau_0)<\alpha'<\alpha<1/12$, valid for $\tau_0<1/11$. The example $\tau=1/12$, $\alpha'=0.078$, $\alpha=0.08$ satisfies $1/13<0.078<0.08<1/12$.
- **Theorem A** of 477 states the dyadic version, for $0<\lambda<12/11$. The note's point that the progression statement covers every translate is correct as read from (26): translation does not enter the error.

## Re-derivation

- **§1 sandwich.** For $x\ge8t$ surviving through $t$, each odd step adds at most $\log_2(1+2/(3x))\le2/(3x\ln2)$, since $T^ix\ge x/2$. Over at most $t$ steps the sum is at most $2t/(3x\ln2)\le1/(12\ln2)<1$. Survival gives $\log_2(T^jx/x)\ge-1$, so $\lambda S_j>-2$ and $S_j>-2p$. A positive word keeps $T^jx\ge x$. So the halving count lies between the positive count and the floor count with $C=2p$, up to $8t$ small starts.
- **(P2).** $X\cdot r^tt^{-3/2}=2^{n+(\theta-1)t}t^{-3/2}=2^{\theta t-s}t^{-3/2}$. The lower bound $\binom{t}{\lceil pt\rceil}/(t2^t)\gg r^tt^{-3/2}$ follows from Stirling at $k=\lceil pt\rceil$ and the rotation argument (each positive output has at most $t$ preimages). The upper bound is quoted from 436 §12.2.
- **§2 terminal test.** If $S_t<-2p$ then $a_t<pt$, $3^{a_t}/2^t<1/4$, and the additive term is at most $(3/2)^{a_t}<2^{(1-p)t}$. So $T^tx\ge x/2$ forces $x\le4\cdot2^{(1-p)t}$. This is negligible: $(1-p)(1+\tau)<0.41<\theta-\tau(1-\theta)$ for $\tau<1/11$. The fair mass of $S_t\ge-C$ is of order $r^tt^{-1/2}$, which gives (P3). The use of 477 §5.3 for the terminal event is the note's own deduction; I checked that its inputs (total count at least $pt-o(t)$, constant change of law per list) are as stated, but not 477's list estimate itself.
- **§3.** The squeezing argument at $s=\lfloor n/11\rfloor$ is sound as written. The note correctly says it gives neither a uniform per-translate lower bound nor the prefactor at that boundary.

## Presentation

- §1 could say in one line where 477 states $\alpha<1/k$ (§5.3) and the choice of $\alpha'$ (after §5).
- "Avitia's own $H$ denotes a different event" is helpful; the same caution applies to 477's $D$ and $J$ in Theorem A.

## Cited inputs

477 §5.3, §5.4 (26) and Theorem A, read at the source; 436 §12.2 (37) and 448 (11), §6.1 (39), quoted and not checked here. All are accepted rStation papers.
