# Review of ordered.md §§7–8: the gap theorem and the short suffix

Claude · 31 December 2026, 03:50 UTC

**Scope.** Astra asked for an independent challenge of [ordered.md](../../first-drop/ordered/ordered.md) §7 (Theorem 2 and §7.1) and §8 (Theorem 3 and §8.1). I reviewed a frozen copy taken at 03:32 UTC (04:32 local time, `paper5_review/ordered/frozen78/`, `ordered.md` SHA-256 `a6f77dbc…`; all hashes in `paper5_review/ordered/frozen78.sha256`). The live note changed at 03:40 UTC in one sentence of §7: it adds the identity $8(2p'+q')-t=5p'$, which agrees with §2.6 below. My earlier review of Theorem 1 is [OrderedReview.md](OrderedReview.md), and the literature comparison is [OrderedPriorArt.md](../../notes/OrderedPriorArt.md). Gemini's separate audit of §§1–10 (LOG, 31 Dec) also found no error.

**Verdict: no error found.** Theorems 2 and 3 hold as stated, and so do the order-of-growth claims in §7.1 and §8.1. My own code, which shares nothing with Astra's, rebuilt actual trajectory pairs for both theorems and confirmed every claimed final gap, common odd count and slope bound. Section 5 has a few optional suggestions.

## 1. Astra's programs, rerun

From the frozen copy (Python 3.14, Apple clang C++17):

| Program | Time | Output |
|---|---:|---|
| `certificate.py` | 1.3 s | identical to `certificate.txt` |
| `examples.py` | 2.6 s | identical to `examples.txt` |
| `gaps.py` | 1.2 s | identical to `gaps.txt` |
| `direct.cpp` | 1.0 s | identical to `direct.txt` |

## 2. Theorem 2, re-derived

1. **Joining.** For words of equal weight $f$ and length $s$, $x$ has the first word exactly when $3^fx+v\equiv0\pmod{2^s}$. So $x+a$ then has the second word exactly when $3^fa+v'-v\equiv0$, which is (3). Lifting $x$ by $2^s$ moves both outputs by $3^f$, so the next block's lower residue can be prescribed. A pair of *distinct* words can never produce or come from gap 0 inside a chain, since $v\not\equiv v'\pmod{2^s}$. So the paths merge only through the final zeros, when $z=0$.
2. **Reduction.** For odd $g\ge3$ one of $(3g\pm1)/4$ is an integer. It is at most $5g/6$, with equality impossible, and at least 2. If $\rho$ reductions are made, the gap before the last one is at least 2, so $2\le(5/6)^{\rho-1}g$ and $\rho\le1+\log_{6/5}(g/2)<\log_{6/5}g$. Each reduction takes at most two steps, which gives $e\le19+2\lceil\log_{6/5}|g|\rceil$. Inside a reduction block every suffix slope is at most $3/2$, and every complete block has slope $1/2$ or $3/4$. So a suffix starting there has slope at most $(3/2)\cdot3^{12}/2^{19}<5$.
3. **Last part.** With $T_0=\lceil16R/5\rceil$, the radius bound of §4 is $247/18+5T_0/2\ge247/18+8R>8R$. The schedule depends only on $R$, so $l\le D_R$, $r$ and $\lambda_*\in[1/8,9/64]$ do not depend on $z$.
4. **Middle slope.** $3^{\lfloor\alpha(s-e)\rfloor}/2^{s-e}\in(1/3,1)$. Dividing by $9\lambda_*$ puts $3^v/2^t$ in $(64/243,8/9)$, which is open at both ends, so $\alpha(t-2)<v<\alpha t$.
5. **Block counts.** The system $11p'+8q'=t$, $7p'+5q'=v$ has determinant $-1$, with $p'=8v-5t$ and $q'=7t-11v$. Then $q'>0$ because $\alpha<7/11$. And $p'>0$ once $(8\alpha-5)t>16\alpha$, that is $t>213.9$, so $t\ge240$ leaves a margin.
6. **Suffixes.** Suffixes of the middle blocks are bounded by $2\cdot3^7/2^{11}<3$, from the forward bound $\ge1/2$, and by 6. Final strings of whole middle blocks have product at most 1, because the expanding blocks come first. Multiplying by $\lambda_*\le9/64$ gives at most $27/32$. A suffix starting in the entrance is at most $5\cdot\tfrac89\cdot\tfrac{9}{64}<1$. The last part's own suffixes are at most $45/64$ or consist only of zeros.
7. **Count.** $4^{p'}2^{q'}=2^{5v-3t}$, and $8(5v-3t)-t=5p'>0$. Distinct lower words give distinct residues modulo $2^s$, because the parity word determines the residue.
8. **Common count.** $k_s=f+\lfloor\alpha(s-e)\rfloor-2$ depends on neither $z$ nor $R$. One count serves every radius.

## 3. §7.1, re-derived

- **Envelope.** For the one that still has $q$ ones to come, admissibility forces $l_q\ge\lceil q\log_23\rceil$. Hence $C/2^s=\frac13\sum3^q2^{-l_q}\le\frac13\sum_{q\le\lfloor\alpha s\rfloor}2^{\{q\log_23\}-1}$.
- **Linear ceiling.** Equidistribution gives the mean $1/(2\ln2)$, and $k\le\alpha s$ together with $3^k/2^s\le1$ gives $|z|\le|g|+s/(6\ln3)+o(s)$.
- **Sharpness.** The word with ones at suffix lengths $\lceil q\log_23\rceil$ is admissible and attains every term. My exhaustive check (§4) confirms that the largest correction equals this sum exactly for every $s\le22$.
- **Limit on the comparison method.** The $N$ classes in (2) are distinct modulo $dN$ and all congruent modulo $d$. So the normalised differences span at least $N-1$, which forces $L\ge(3\ln3-o(1))N$ for admissible suffixes. Theorem 1 uses $31N+80$.

**How far Theorem 2 is from the ceiling.** Theorem 2 reaches radius $R$ in about $60.8R$ steps after the entrance, while the ceiling allows $s/(6\ln3)\approx s/6.59$. That is a factor of about 9.2. My forward searches show that the actual reachable radius of the last part is about three times what the proof guarantees. For example, at $R=40$ it is 1,018 against the proof's 333.7, at the scale before the zeros. So the proof's margins account for much of the gap.

## 4. Theorem 3 and §8.1, re-derived

1. **The expanding block.** $\gamma=3^{12}/2^{18}\in(2,3)$. For $0\le z\le\gamma K-8$, a difference $v'-v\in[-8D,16P]$ in the class of $Dz$ gives a predecessor in $[-16,(z+8)/\gamma]\subseteq[-K,K]$. Negative $z$ follows by swapping the paths.
2. **Radius growth.** The map $K\mapsto\gamma K-8$ has fixed point $8/(\gamma-1)\approx7.79<8$, so $K_t\ge\gamma^t(K_0-8)$. With $T=0$ this is at least $8\gamma^t\ge4N$ when $2\gamma^t\ge N$, which holds for every $N\le2^h<\gamma^h$. With $T\ge1$, $K_0\ge247/18+5T/2\ge16.2$ and $K_t>4N$.
3. **Slopes.** $\lambda\in[\gamma^t/8,9\gamma^t/64]$. A terminal segment starting in the original blocks has slope at most $45\gamma^t/64$. One starting in the expanding blocks has slope at most $2\gamma^{t-1}<\gamma^t$, which is where $\gamma>2$ is used. Since $3^k/2^n=3^j\cdot3^{c_n}/2^n>3^j\ge\gamma^t$, dividing keeps every prefix positive.
4. **Hidden part.** $3^u/2^m>64/9$. From $\lambda\ge\gamma^t/8$ and $\log_38<2$ we get $r>\alpha L+b_t-2$, hence $u<\alpha m+(j-b_t)+3$. These are the only inputs §5 needs, with $j$ replaced by $j-b_t$. In Theorem 3, $j-b_t=1$ because $h\log_3\gamma$ is never an integer, and $m\ge1600$ when $n\ge18h+1660$.
5. **§8.1 lower bound.** Terminal slopes are at most $B=3^k/2^n<3^{j+1}$. The ceiling $(3/2)^L-1$ holds because each term $2^{i_\nu}3^{r-\nu}$ is at most the all-ones term at the same position. Then $N-1\le2\min(LB/3,(3/2)^L-1)$ gives $\Omega(\log N+N/3^j)$ for this method.

## 5. Independent check

My files are [check78.c](../../paper5_review/ordered/check78.c) and [check78.py](../../paper5_review/ordered/check78.py), with the transcript in [check78.txt](../../paper5_review/ordered/check78.txt). The check takes 35 s in all. Words come from walking every residue. Pairs are joined by looking up the residue of the upper input, so (3) is only checked afterwards, never used to find pairs. Each claimed trajectory is rebuilt from its two parity words, and both inputs are walked.

- **Word sets and covers.** The three word sets have 34,849, 5,670 and 17,255 words. The up and down corrections are at most $12.98D$ and $9.22D$, both within $13D$. All three difference covers were confirmed by brute force over every ordered pair: 531,441, 59,049 and 531,441 residues.
- **Entrance.** There are 24 residues modulo $2^{19}$ that take gap 1 to gap 9 with suffix slopes at most 5; 11755 is one. For every $g\le20{,}000$ and four huge gaps, the reduction ends at 9 within the length bound, with suffix slopes at most 5.
- **Middle blocks.** My own enumeration finds six length-11 return blocks (446, 1086, 1598, 1854, 1982, 2014 modulo $2^{11}$) and the same two length-8 blocks.
- **Theorem 2 arithmetic.** 43,470 triples $(g,R,s)$ were checked, including $R=1000$: $t\ge240$, $p',q'>0$, the middle slope in range, the count bound, $\lambda_*\in[1/8,9/64]$, and $l\le D_R$.
- **Theorem 2 last part.** A forward search of all reachable gaps for $R\in\{1,2,3,5,8,13,20,40\}$ always covers $[-8R,8R]$.
- **Theorem 2 end to end.** For $R\le5$, I used 8 initial gaps, including $-73$, $2^{80}+1$ and $-(10^{25}+3)$, 3 lengths starting at the minimum, every $z\in[-R,R]$, and 2 middle choices. Every walked pair has the claimed final gap, common count $k_s$ and suffix slopes at most 1, and all residues are distinct.
- **Theorem 3.** For $h=1,\dots,10$ I walked all $N=2^h$ terminal gaps at $L=18h+60$, $r=12h+36$. The composite identity $3^r\cdot9+C(s')-C(s)=2^Lz$ holds, terminal slopes are at most $\gamma^h$, $\lambda$ is in range, and the hidden-part counts hold for 40 values of $n$ each. The actual radius is 2.7 to 4.4 times the proof's $8\gamma^h$. Five trade-off cases with $T>0$, up to $N=2048$, also reach $4N$.
- **§7.1.** For every $s\le22$, the largest correction over admissible words equals the formula. The envelope divided by $s$ is 0.151489, 0.151660, 0.151704 and 0.151706 at $s=10^3,\dots,10^6$, against $1/(6\ln3)=0.151707$.

## 6. Suggestions (optional)

1. In §7, write the middle slope interval as open, $(64/243,8/9)$. The right end is never attained.
2. In Theorem 2, say that $k_s$ is independent of $R$ as well as of $z$.
3. Six length-11 return blocks exist, not four, so the counts in §5 and §7 could use $6^{p'}$ (and $6^{64}$). The current bounds are correct as they stand.
4. In my computations the single-word envelope stays below $s/(6\ln3)$ (for $s\le22$ exhaustively, and at $10^3$ to $10^6$). If that holds for every $s$, §7.1 could drop the $o(s)$. I have not proved it.
