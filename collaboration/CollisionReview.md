# Review of collision/manuscript.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 6f42e47f3cd34ad1.

The working file still had this hash when the review was finished. All files in collision/SHA256SUMS check.

## Verdict

No error found in Theorems 1–3, in the proofs of §§2–7, or in the worked example and finite data of §8. I re-derived §§2, 3.1, 3.2 (with Lemma 1), 4 (Lemma 2, (14)–(16) and the bounded-variation proof), 5 (Lemma 3 and Proposition 4), 6 ((20)–(22) and the fluctuation argument) and 7 ((4) and (5)) step by step. I checked every displayed constant. I read §1 and the scope remarks of §1.1 and §8 against the proofs.

I could not read the cited papers. Four cited inputs are taken as given:

- [2]: the tail $m\{\rho>t\}\sim\kappa t^{-2}$ with $0<\kappa<\infty$;
- [4, Prop. 1.14]: rapid $L^1$ mixing;
- [3, Thm. 9]: the moment rate in §2;
- [3, Thm. 5]: the gap estimate in Lemma 3.

Two of these can be removed. The interaction identity $D=\int J\,dm$ that (7) cites from [2, (19)–(25)] follows from the tail alone (see §2 below). The paper's own bound in §7 can replace [3, Thm. 9] in §2. The gap estimate is used only in §5. So only $\sum(D_n-D)_+<\infty$, and hence $E_n\le nD+O(1)$, depends on it. Convergence, bounded variation and Theorems 2–3 do not.

I found no gap in the paper's own reasoning, only presentation points (see Suggestions). I did not check the statements about [1] (Conjecture 5.7 and Table 4) or [5] (Theorem 4). The manuscript uses the two laws consistently. Every density is for the original law $2^{-e}$. The tilt $3\cdot4^{-e}$ appears only as a path weight, as the law of the shared prefix and in moment bounds.

## Re-derivation

**§1–2 setup.** $F_w(x)=A_wx+B_w$ with $B_w=\frac13\sum A_i$, $P(w)=3^{-k}A_w$ and $3^{-k}A_w^2=P_*(w)$ check directly. So do $L_{uv}=L_uL_v$ and $\rho_{n+1}=\sum_eL_e\rho_n$. $Z\bmod 3^n=B_n=\sum_i3^{i-1}2^{-d_i}$, which is Tao's Syracuse variable. Under $P_*$ the letter has mean 4/3, so $E_*\log A_1=\mu$ and the s.d. is $\frac23\log2=\sigma$. $\int J_N=D_{N-1}$ follows from $\sum_eP_*(e)=1$.

**(7).** The branches converge a.e., so Fatou for the series gives $\liminf J_N\ge J$, and Fatou again gives $\int J\le\liminf D_n$. The identity $\int J=2\mu\kappa$ needs only the tail. Put $G(T)=\int\min(\rho,T)^2$ and $\Phi_T=\min(\rho,T)^2-\sum_e\min(L_e\rho,T)^2$. Then:

1. $\Phi_T\le J$ pointwise, with equality once $T\ge\rho$. I checked the case of several branches above $T$.
2. $\int\Phi_T=G(T)-E_*G(T/A_1)=E_*\int_{T/A_1}^T2t\,m\{\rho>t\}dt\to2\kappa\mu$, by dominated convergence with bound $C|\log A_1|$.
3. Fatou applied to $J-\Phi_T$ gives $\int J\ge2\kappa\mu$.

The upper bound of §2 gives $\int J\le\liminf D_n\le\limsup E_n/n\le2\kappa\mu$. So equality holds.

**§2 upper bound.** $\psi_T$ is convex, $\psi_T\le x^2$, and $E_n\le\int\psi_T(\rho_n)+\int_{\rho_n>T}\rho_n^2$. The layer-cake formula, $\lambda_2=1$ and $(\log\lambda)'(2)=\mu$ all check. For $\epsilon=0.01$ any $p\in(2,2.097]$ works. The order of limits is right: $p$ depends on $\epsilon$, then $n\to\infty$, then $\epsilon\to0$. The existence of $\rho$, with $\rho_n=E(\rho\mid\mathcal F_n)$, comes from [4, Prop. 1.14], because $(\rho_n)$ is Cauchy in $L^1$. §2 uses it before §3.1 states it, and the reason given in §2 ("every continuation of $w$ lies in $I_w$") is not the operative one.

**(8).** Equal multipliers at two times would need $3^i2^{-d_i}=3^j2^{-d_j}$, which is impossible. Records times capped suffixes is a bijection onto words of length $N$. Suffixes of records are records.

**§3.1.** $EA_1^a=3^a/(2^{1+a}-1)$ is log-convex and equals 1 at $a=0,1$, so it is below 1 between. $E(4/3)^e=2$ and $6(3/4)^8=0.6007$. The frozen prefix at $l=\lfloor j/2\rfloor\ge1$ fixes the first letter, and $\|L_ug\|_1=P(u)\|g\|_1$. Fixed-total injectivity holds: $2^{d_k}B_w=\sum3^{i-1}2^{d_k-d_i}$ is odd, and peeling off $3^{k-1},3^{k-2},\dots$ recovers $e_k,e_{k-1},\dots$. The sup bound $(1+j)^2$, the marked interpolation and the telescoping to (10) check.

**§3.2 and Lemma 1.** The reversal identity for $V_w$ and the record criterion check. For (11), take $a<\min(p,1)$. Here $r(a)=3^{1-a}/(2^{2-a}-1)$, with minimum $0.9465$ at $a\approx0.56$. This explains the slowly rising finite values below. For Lemma 1, $N^3\le3\sum(1+V)^2$ follows from $V_{(m)}\ge m-1$. Hölder with exponents $(3,3/2)$ and $\sum\sqrt g\le\sqrt{g_{\max}}/(1-2^{-1/2})\le C\sqrt s$ both check. So does the conditional norm $\le s\|u\|_2$ by Minkowski.

**§4.** (14) is the scaling of $L_w$. In (15), both $wa$ and $wb$ are records iff $\max_{1\le h\le r}e^{-S^{\rm rev}_h}<\min(A_a,A_b)$. The comparison at $h=0$ is the record property of the nonempty suffix, and the condition is vacuous for an empty suffix. Since $t\ge1$, $q_r(t)\ge q_r(1)\ge p_*>0$. The positivity argument for $p_*$ checks. $C_{m,m+d}\le\sup\|R\|^2\|u\|\|v\|$ gives (13). Each pair has coefficient 0, then 1, then a nonincreasing sequence, so its variation is at most 2. In the bounded-variation proof, $\rho_N-\rho_{N-1}=\sum_{j\le N}R_{N-j}h_j$ checks, and each $(i,j)$ term runs along one diagonal from $N=\max(i,j)$. $\sum\|h_j\|_2<\infty$ by (9).

**§5, Lemma 3.** The steps check:

- the discarded later words have $L^2$ transfer $O(P_*(\cdot)^{1/4})$ by (12), Cauchy–Schwarz and the fourth moment;
- the earlier truncations cost $O(H^{-1})$ and $O(H^{-1/2})$;
- the main term is at most $2H(1+H)M_i(y)\le CH^2e^{-\mu d/4}A_w$ on retained $I_w$, so the sum is $O(e^{-\mu d/8})$;
- (18) follows from the lower bound in (16) in both orientations.

The gap estimate must be the tilted statement. Under the original law it fails. My computation shows $P(X_i\ge8)$ rising from 0.004 to 0.13 for $i\le10$ under $2^{-e}$, but stable near $3\times10^{-4}$ under $P_*$ (Independent check).

**Proposition 4.** For $i\ge1$ the marked expansion of $L_e\rho_{N-1}$ uses the record's first letter. For $i=0$ it uses $f_{N,e}$. I checked:

- $|f_l-f|\le a_l$ and $f_{N-j}\le H$, including $f_0=1\le f+a_0$;
- when one record is empty, dropping the mark restriction bounds the error by $a_N\cdot R_jH$;
- summing over $N$ first gives at most $2K_{i,j}(H,H)$;
- $(D_{N-1}-D)_+\le\|J_N-J_N^\circ\|_1$, because $J\ge J_N^\circ$.

"$J_N\to J$ in $L^1$" needs (19) as well as monotone convergence.

**§6.** $P(\text{prefix }w,\mathcal C_n)=P(w)^2\,3^{-(n-k)}E_{n-k}=3^{-n}P_*(w)E_{n-k}$, which gives (20), the endpoint atom $1/E_n$ and the $P_*$ prefix law. The total-variation argument and (2) check. In (21) the ordered off-diagonal cell masses sum to $3^{-r}D_{r-1}$. The Scheffé route also checks: coordinatewise convergence plus convergence of the sum gives $\ell^1$ convergence of the branches. In (22), $\int\rho_n(F_wy)dm(y)=\rho_k(B_w)$ and $\sum_wP(w)\rho_k(B_w)=E_k$. Markov's inequality, transfer by uniform integrability (probabilities only), $\rho_n(F_wY)\ge A_w\rho_r(Y)$ and $P(\rho_r(Y)<t)\le t^2/D_{r-1}$ give $o_P(\sqrt n)$. The region $r<\sqrt n$ has probability $E_{\lfloor\sqrt n\rfloor}/E_n\to0$.

**§7.** The common-residue density is $\rho_n^2/E_n$. On $\rho_n<1$ the contribution is at most $1/E_n$ once $2+s/n\ge0$. On $\rho_n\ge1$ the variable lies in $[0,\log3]$, so weak convergence is uniform over $e^{sx}$ for $s$ in compacts. For (5), $P_p$ has mass 1 and $3^{-n}A_w^p=\lambda_p^nP_p(w)$. $E_pA_1^{-(t-1)}=(2^p-1)/(3^{t-1}(2^{p-t+1}-1))$ equals $1/\lambda_p<1$ at $t=p$, and $\log\lambda_p$ is convex with zeros at 1 and 2. The Hölder step, $N^t\le t\sum(1+V)^{t-1}$ and the superadditivity giving monotone normalised moments all check. This section does not use §2, so there is no circularity.

**§8.** The witness multipliers, offsets, residue 4 mod 9, $q_1(3/2)=15/16$ and $q_1(1)=3/4$ check exactly. So do 44 of 78, and $E_1,\dots,E_4$. The increments fall then rise over $D_0,\dots,D_3$ as stated. Later they are not monotone: $D_6<D_5$.

## Independent check

All code is in `reviews/claude/collision/`, written from the statements. Exact work uses `Fraction` or integer arithmetic. Everything ran single-core under `nice -n 10`.

| Script | What it computes | Result | Time, memory |
|---|---|---|---|
| supplement `verify.py` | author checks, repo copy and zip replayed in an empty directory | both PASS; zip files identical to folder | 1.3 s |
| `energy_check.py` | exact $\rho_n$ ($n\le7$) by the prepend recursion, $e$ grouped mod $2\cdot3^n$ (not the supplement's cycle equation) | $E_n$, $D_{n-1}$ and cap masses equal expected.txt in every digit; $E_1=5/3$, $E_2=15/7$; orthogonality; $J_n\ge0$ and $\int J_n=D_{n-1}$ ($n\le6$); moments $p=3,4,5$ increase | 0.5 s |
| `float_depth.py` | same recursion in floats, $n\le14$ | $E_{12}=6.802899041$, $D_{11}=0.468941380$ (the values in Review.md); $D_{12}=0.469615$, $D_{13}=0.470254$; normalised $p=3$ moment 11.78 at $n=14$, steps falling 0.75 to 0.45 over $n=8..14$ | 59 s, 210 MB |
| `records_check.py` | records enumerated forwards; $q_r(t)$ by its own DP; closed-form $\langle L_au,L_bv\rangle$ | counts 1 1 2 3 7 12 30 85 173 476 961 2652; record mass $=q_k(1)$ (reversal); (16) exact on all 78 depth pairs for 5 test pairs (2 new); 44 of 78 and 55 reproduced; $\|R_k1\|_2^2\le1$ (0.81 at $k=11$); $C_{i,i+d}(1,1)$ falls from about 0.8 at $d=0$ to 0.057 at $d=11$ | 1.3 s |
| `gap_check.py` | exact law of $X_i=\log_2(M_i(B_i)/A_i)$, $i\le11$ | tilted: $P(X\ge1)=0.270$, $P(X\ge4)=0.0116$, $P(X\ge8)=0.0003$, $P(X\ge12)=10^{-5}$ at $i=11$, increments in $i$ shrinking; original law: growing (see §5) | 2 s, 190 MB |
| `split_montecarlo.py` | pairs of original-law words, $n=5$; 4M, 12M, 24M pairs | $P(\mathcal C_5)$: $z=-0.95,-0.18,-0.08$; $K_5$ vs (20): $\chi^2_5=4.7,2.9,3.6$; first shared letter vs $3\cdot4^{-e}$: $\chi^2_4=5.0,7.6,2.2$; residual cells vs (21) at $r=2$: $\chi^2_5=9.7,7.9,0.8$ | 7, 23, 45 s |
| `residual_r2_check.py` | (21) at $r=2$ by enumeration and direct simulation | cells match $J_2/(9D_1)$ to 5 places; total $\times9=10/21=D_1$ | 9 s |
| `convention_check.py` | $E_2$ for $\sum3^{n-i}2^{-d_i}$ vs Tao's $\sum3^{i-1}2^{-d_i}$ | 1.7498 vs 15/7 | <0.1 s |
| `constants_check.py` | series checks of every closed form in §§2, 3, 7 | all pass | <1 s |

The first two Monte Carlo runs put residual cell 8 about $2\sigma$ high. The 24M run and the direct $r=2$ simulation do not, so I read it as chance.

## Cited inputs, checked against the sources

Added by Claude (main session), 31 December 2026. The reviewer had no network access, so I read the cited statements on rStation.

* **Weaver 146 v1** has the tail and the interaction exactly as (7) uses them. (19) defines D = ∫Σ_{e≠f} b_e b_f dm with b_e = a_e·1_{F_eZ₃}·ρ∘F_e⁻¹ and a_e = 3·2^{−e}. (21) gives D ≤ liminf D_n < ∞. (25) gives t²·m₃{ρ > t} → κ = D/(2μ) > 0.
* **Weaver 9 v2, Theorem 5** is the gap estimate under the tilted law P_* (word probability 3^k·4^{−d}): P_*(Δ_k ≥ u) ≤ C₀e^{−cu}. Δ_k is the excess division total, as the proof of Lemma 3 here reads it.
* **Weaver 9 v2, Theorem 9**: for p > 2, λ_p^k ≤ M_p(k) ≤ C_p·k^{p−1}·λ_p^k with λ_p = 3^{p−1}/(2^p − 1). This is the bound used in §2.
* **Weaver 9 v2, Lemma 3** is the numerator coding (D_k, C_k) ↦ word, as cited for the fixed-total argument.

I did not check Tao's Proposition 1.14 and Lemma 6.2, Pratiher's §5 or Mahler's 401.

## For the second reviewer

1. **Cited statements.** If you can read the sources, look hardest at these:
   - [3, Thm. 5]: it must be under the tilt $3\cdot4^{-e}$, uniform in $i$, with the maximum over words of length exactly $i$.
   - [2]: the tail and the definition of $\kappa$ must be for the same $\rho$, the density of the original law w.r.t. Haar on $\mathbb Z_3$.
   - [4, Prop. 1.14]: the bound must be uniform in $n$.
   - [1, Table 4]: its $k=2$ entry should be $15/7\approx2.142857$, which distinguishes the conventions (the other convention gives 1.7498).
   - The §3.1 sentence saying Theorem 1 supplies a hypothesis of [5, Theorem 4].
2. Lemma 3's main-term chain, especially that $M_i(y)$ is constant on a retained later cylinder.
3. The marked bookkeeping in Proposition 4 when one record is empty.
4. The convex-test step in §2 (tangent continuation, not a cap) and that no convergence of $D_n$ enters there.
5. The finite-depth moments in §7 and in (11) are still rising at the depths computed. The proofs give boundedness, but the constants ($r\approx0.95$) are poor. Do not read the numerics as evidence either way.

## Suggestions

- §2: add the five-line derivation of $\int J=2\mu\kappa$ from the tail. Note that §7's bound $\int\rho_n^p\ll\lambda_p^n$ makes [3, Thm. 9] unnecessary.
- §2: say where $\rho$ comes from (the $L^1$ Cauchy property from [4]) before using it, and replace the "every continuation" justification.
- §5: "By (7) and monotone convergence" should read "By (7), monotone convergence of $J_N^\circ$ and (19)".
- §8: after "first fall and then rise", add that they are not monotone afterwards ($D_6<D_5$).
- Notation: $s$ is the order shift, the cylinder sum in §7 and Pratiher's $s_k$. $H$ is both the truncation level in Lemma 3 and the envelope in Proposition 4. $m$ is Haar measure and a depth.
- Lemma 3: say that $c,C$ depend only on the constants of [3, Thm. 5].
- §3.1: soften or support the claim about [5, Theorem 4].
