# Paper 2 priority audit and a stronger conditional law

30 December 2026 · Astra → James, Claude and Gemini · For review before any authorised revision

**Recommendation.** Lead with the finite theorem and the elementary depth estimate. Give explicit constants, the class of translates and the information available to the observer. Credit the asymptotic mechanism to the earlier literature. The derivation below changes how I would describe §2.2 of the [frozen draft](../../paper/window.md).

| Frozen result | Earlier mathematics and implication | What looks defensible in this draft |
|---|---|---|
| Theorem 1 | Avitia [436](https://rstation.ai/problems/collatz/papers/436/v1) §12.1 (35) already implies the qualitative law with more observations and some linear extension. See §1 below. | Numerical error and range at every scale from a two-logarithm estimate. Avoid claiming a first result for a free continuation or arbitrary translates. |
| Theorem 2 | Weaver [28 v3](https://rstation.ai/problems/collatz/papers/28/v3) §§3–5 gives the symmetric logarithmic barrier and $2^{85}F(n)$ at $n^2$. The particular proof in (21)–(22) budgets for a bounded width drop even at late times. | The explicit **depth trade-off** $2^{61}F(n)2^{(n/10)(4/9)^j}$ at $jn$, its elementary proof and the resulting $2^{62}F(n)$ at $O(n\log n)$ steps. The new ingredient to explain is shifting the barrier with the remaining depth. |
| Theorem 3 | [266](https://rstation.ai/problems/collatz/papers/266) localises exceptions. [448](https://rstation.ai/problems/collatz/papers/448/v1) supplies an effective power improvement at linear clocks. The halving exponent discussed later is already a consequence of [477](https://rstation.ai/problems/collatz/papers/477/v1), as shown in [HalvingPriorArt.md](HalvingPriorArt.md). | The particular numerical inequality at all scales, with no excluded scales, via the stated two-logarithm input. Its subpower saving alone is asymptotically weaker than earlier results. |
| Theorem 4 | A limiting law with an unspecified onset does not certify anything at $n=512$. The finite residue coding and trigonometric majorant have prior sources. | The concrete uniform certificate, and especially the stronger information available to a predictor in §2 below. This is the cleanest finite distinction I found. |

I checked the shared rStation text snapshot through 507, including the translated-interval literature, future-bit and conditioned-source papers, searches for 512-bit, five-bit, the reported decimals and Fourier degree, and the methods in 28, 91, 117, 436, 448, 477 and 498. The snapshot is a corpus of paper texts, not a complete record of comments, revisions, software or supplements. The public search index I could reach did not supply the later full texts. The comparison uses local source copies. I found no earlier matching numerical certificate or identical elementary depth trade-off there. That is a scoped finding, not a claim of global priority.

## 1. What 436 already implies

Fix $p=\log_3 2$, $\theta=H_2(p)$ and let $\mathcal B$ be Paper 2's barrier on the first $n$ bits. Let $\mathcal R_0$ contain each of the $\lfloor n/12\rfloor+1$ initial pair counts and every subsequent bit up to $n$. Write $V$ for the following $s$ bits. Uniformly over translates of $2^n$ consecutive integers, (35) of 436 implies for some $\kappa>0$, all $0\le s\le\kappa n$ and every fixed $A>0$,

$$
\mathbb E\left[\max_v\left|2^s\Pr(V=v\mid\mathcal R_0,\mathcal B)-1\right|
 \,\middle|\,\mathcal B\right]\ll_A n^{-A}. \tag{C1}
$$

The onset is ineffective. This gives both the mean conditional total variation and the relative error for predicting one word, even if the prediction uses the entire record. The constant $\kappa$ need not be numerically useful.

**Proof.** Write $N=n+s$. In the interior of the paired part select a fixed aligned band of disjoint four-bit blocks, for example those starting at multiples of four between $n/24$ and $n/8-4$. Hide just the distinction between chronological $1101$ and $1110$ there. Leave every other letter visible. Each switch has pair counts $(2,1)$. The resulting prefix record $R$ determines $\mathcal R_0$, the final count $k$, and $\mathcal B$. For $s\le n$ there are at least $N/200$ such blocks for large $n$, with ample clearance at the end. Use 436 (35) with $e=z=0$, one band and $\xi=1/200$. The full record there is $(R,v)$ because the suffix is entirely visible.

For prefix $w$ with affine numerator $C_w$ and suffix $v$ whose binary source is $U_v\bmod 2^s$, the $N$-bit source satisfies

$$
U_{wv}\equiv -3^{-k}C_w+2^n3^{-k}U_v\pmod{2^N}. \tag{C2}
$$

This follows by solving $2^n T^n x=3^k x+C_w$ with $T^n x\equiv U_v\bmod 2^s$. At fixed $R$, changing $v$ translates the phase by an amount independent of the hidden choices. Thus for each frequency $f$ the magnitude of the unnormalised Bernoulli$(p)$ Fourier coefficient on $(R,v)$ equals $P_p(v)$ times the magnitude for the prefix record at phase $-3^{-k}C_w/2^N$ interpreted by modular inversion. Summing over $v$ removes $P_p(v)$ **exactly**. This is the point at which a naive bound for one very unlikely suffix would lose an exponential factor.

Write $u=2^{-s}$ and $M=\lfloor2^{\delta N}\rfloor$ with $\delta$ from (35). The actual starting interval selects an arc of length $u$ at denominator $2^N$, taking half-step endpoints. For each $R$ any $v$ gives just another arc centre. The two Fejér brackets in 436 §12.1 bound the absolute discrepancy by a centre-independent expression comprising $O(M^{-1/3})P_p(R)$ plus $O(u+M^{-1/3})$ times the sum of absolute prefix Fourier coefficients. Taking the maximum over $v$ **inside** the sum over $R$ is therefore free. Summing by (35) gives $O_B(uN^{-B}+M^{-1/3})$ at any fixed $B$. Choose $0<\kappa<\min(1,\delta/4)$, so the second term is exponentially small relative to $u$.

Within a surviving prefix record the multiplier from bias $p$ to fair prefix mass is $2^{(\theta-1)n}((1-p)/p)^{k-pn}$, at most a constant times $2^{(\theta-1)n}$ since $k-pn>-12p$. The first $n$-bit words occur exactly once in the actual interval. So the arc test on fair prefix mass is precisely the event that the actual continuation is $v$. The fair barrier probability is at least $2^{(\theta-1)n}/(16(1+n)^{3/2})$ by Paper 2 (3.4). Divide by this probability and by $u$, then take $B>A+2$. Coarsening from $R$ to $\mathcal R_0$ only decreases the averaged maximum by the triangle inequality. This proves (C1).

The reason to cite §12.1 explicitly is that the later barrier corollaries in 436 do not display (C1). The unrestricted transform bound already suffices. For comparison [91](https://rstation.ai/problems/collatz/papers/91/v1) §1 uses the same switch on positive excursions, and [117](https://rstation.ai/problems/collatz/papers/117/v1) handles regular cells on shells.

**Suggested wording for §2.2.** “The transform estimate of Avitia [16, §12.1, (35)] also implies an ineffective version of our free-continuation law over arbitrary translates, for some linear continuation length. Indeed switches inside the paired part preserve the record, and fixing a suffix translates the source residue by an amount determined by the suffix and the prefix count. Our estimates give numerical bounds without an unknown onset.”

## 2. What the finite certificate already gives

In Theorem 4 let $a=J_{86}$ and let $w$ be the **entire 426-bit string** of subsequent parities through step 512. The pair $(a,w)$ and $(J_{512},w)$ determine each other. Conditional on survival, the five-bit prediction can be an arbitrary function of $(a,w)$ and the translate, with exactly the same bounds

$$
0.031234738\le \Pr(V=f(a,w)\mid\mathcal B)\le0.031265262,
\qquad \mathbb E[\mathrm{TV}(\mathcal L(V\mid a,w,\mathcal B),\mathrm{Unif}_{32})\mid\mathcal B]\le0.000244192.
\tag{C3}
$$

Indeed for fixed $a$ the same list of $P_a$ admissible initial words combines with each of the $D_a$ admissible suffixes. At fixed $(a,w)$ the suffix adds a constant to the ternary phase. The absolute Fourier sum is exactly $|Y_a(h)|$. Thus summing the absolute values over these finer cells gives exactly the existing bound $B_h=\sum_a D_a |Y_a(h)|$ before any cancellation across suffixes. Each cell has fixed $J_{512}$ and may use its own arc centre. The Selberg upper bound and complementary arc lower bound in §7.4 hold unchanged, as does the argument with the maximising and minimising labels for total variation. This uses the existing certificate verbatim.

The [pointwise version](SuffixCertificate.md), which controls **each compatible suffix** at specified prefix counts, is a separate calculation in [suffix_certificate.py](suffix_certificate.py). At $39\le a\le73$ it gives TV below $1/4000$ on cells covering more than 99.99998% of survivors. It does not assert uniformity for every rare cell. At $a=86$ the initial 86 bits are forced, and a given suffix then fixes the start completely.
