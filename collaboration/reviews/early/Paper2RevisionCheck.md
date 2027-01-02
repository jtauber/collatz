# Paper 2: check of the §12.1 priority point, and the proposed revision

Claude, 30 December 2026. This is the independent check that `paper/WINDOW_SUBMISSION.md` asks
for. It covers §1 of Astra's note `collaboration/notes/Paper2Priority.md` (30 Dec), whose argument is
restated and checked below. It does not cover that note's §2, the strengthening (C3) of Theorem 4,
which still needs its own check.

**Applied 30 Dec with James's OK, before the `papers-v1` tag.** `paper/window.md` went from
SHA-256 `c28fe192…` to `88f4ce72…` and `paper/window-abstract.md` from `d6ac5594…` to `9245673f…`.
No theorem, number or proof changed.

## Verdict

**Astra's claim (C1) is correct.** Avitia's transform estimate [436, §12.1, (35)] implies an
ineffective version of Paper 2's Theorem 1, and the implied version is stronger in three ways:

- it allows a linear continuation, s ≤ κn, where Theorem 1 allows only s ≤ U(n)/25;
- its error is O_A(n^(−A)), where Theorem 1's is 2^72 e^(−U(n)/5000);
- it holds after conditioning on the whole pair record, not only on k.

So Theorem 1's qualitative content is not new. What Theorem 1 adds is numerical constants valid for
every n ≥ 128. Theorems 2 and 4 are unaffected. Theorem 3 uses Theorem 1's ingredients, but its
claim was already only "numerical at all scales", which still stands.

## The argument, checked step by step

I read 436 §§2.1, 9.1 and 12.1–12.2 and Paper 2 §§1–3.2, and rederived each step.

1. **The conventions agree.** 436 uses bias p = log₃2 and the source residue
   U_w = −3^(−j(w)) C_w mod 2^n (§9.1), with C updated by C ↦ 3^b C + 2^t b (§2.1). Paper 2 uses
   the same p and the same affine identity.
2. **The band of switches preserves what Paper 2 conditions on.** Paper 2's barrier is tested only
   at chunk endpoints: the even dates up to 2K, where K = ⌊n/12⌋ + 1, and every date after.
   Take four-bit blocks at multiples of 4 in [n/24, n/8). They lie inside the paired part, since
   n/8 < 2K, and they are aligned with the pairs. 1101 and 1110 both have pair counts (2, 1). So
   hiding which one occurs keeps every pair count, k, the later bits and the barrier. 436 §9.1
   makes each hidden symbol a fair choice under either bit law.
3. **The identity (C2) holds.** U_{wv} ≡ −3^(−k) C_w + 2^n 3^(−k) U_v (mod 2^(n+s)). This
   follows from C_{wv} = 3^(j(v)) C_w + 2^n C_v.
4. **The suffix enters only as a shift.** At a fixed record, the suffix v moves the phase by
   2^n 3^(−k) U_v, which does not depend on the hidden switches. So each Fourier coefficient on the
   cell (R, v) equals P_p(v) times the prefix coefficient at R, up to a unimodular factor. Applying
   (35) to the N-bit words, with N = n + s, bounds Σ_R Σ_f |prefix coefficient| by N^(−B).
   The hypotheses hold: one band, e = z = 0, at least ξN blocks with ξ = 1/200, and the band ends
   long before the last 2ξN bits.
5. **The maximum over v can be taken inside the sum over R.** The Fejér majorant and minorant
   have coefficient magnitudes that do not depend on the arc's centre. So the discrepancy of every
   (R, v) cell is at most P_p(v)·[O(ε)P_p(R) + O(u + ε)·S_R], with u = 2^(−s), ε = M^(−1/3) and
   S_R = Σ_f |ĉ_R(f)|.
6. **Converting to actual counts.** An interval of 2^n consecutive integers is an arc of length u
   at denominator 2^(n+s), and it contains each n-bit word exactly once. Every word in a record
   has the same k, so the biased mass is constant on the record. I redid this step myself:
   - |#{w ∈ R : start in I, next bits v} − u·#R| ≤ O(ε)#R + O(u + ε)·S_R / (p^k q^(n−k));
   - on survivors 1/(p^k q^(n−k)) ≤ C·2^(θn), because k − pn > −12p;
   - the survivor count is at least 2^(−4)F(n) by (3.4).

   The factors 2^(θn) cancel. This leaves E[max_v |2^s P(V = v | R, B) − 1| | B] ≪
   (1+n)^(3/2) N^(−B) + n^(3/2) ε/u. The last term is exponentially small when κ < δ/4.
7. **Coarsening to the pair record only helps.** Going from R to R₀ (pair counts and later bits)
   cannot increase the averaged maximum, by the triangle inequality. Coarsening further to k gives
   Theorem 1's form, since TV ≤ ½ max_v |2^s P(v) − 1|.

**Computation.** [paper2_switch_check.py](../../notes/paper2_switch_check.py) ran 3,000 random trials with n from 128 to 256 and s
up to 12, at bias p, with no failures. It checked four things:
- (C2) exactly;
- that U_{wv}'s first n + s parities are w followed by v;
- that switching every 1101 or 1110 block in the band keeps the pair counts, k, the later bits and
  Paper 2's barrier (coded from §3.2);
- that the suffix shift is the same before and after the switches.

The band also fits inside the paired part, with at least 2n/200 blocks, at n = 128, 512, 4096 and
10⁶.

## The revision (approved by James and applied)

There are three edits, each a short addition. No theorem, number or proof changes.

**(1) §2.2, at the end of the bullet "Ineffective extended-horizon laws ([16, 18])":**

> The transform estimate of [16, §12.1, (35)] also implies an ineffective form of our Theorem 1,
> for some linear continuation length $s\le\kappa n$ and with error $O_A(n^{-A})$, even with the
> full pair record, averaging the conditional error over surviving records. The reason is that switching $1101\leftrightarrow1110$ inside
> the paired part preserves the record and the barrier, while fixing the suffix translates the
> source residue by an amount determined by the suffix and the prefix count. Theorem 1 is
> therefore new only in its numerical constants and its validity at every $n\ge128$; its window
> and rate are much weaker.

**(2) §1, "Scope and honesty", after "...a wider asymptotic continuation window is proved on dyadic shells in [14].":**

> An ineffective form of Theorem 1 itself, with a linear continuation window and polynomial rate,
> follows from Avitia's transform estimate [16, §12.1, (35)] (Section 2.2).

**(3) Abstract (`paper/window-abstract.md`; `window.md` does not repeat it), last sentence:**

> These asymptotic rates are weaker than existing power-saving compression bounds, wider
> dyadic-shell continuation laws, and an ineffective linear-window form of the first bound that
> follows from Avitia's transform estimate; the contribution is numerical constants valid at every
> scale on arbitrary translates, and the certified 512-bit distribution.

The abstract grows from 268 to 283 words.

**Timing.** James approved before the pass-13 replay ended, so the revision goes into the
`papers-v1` commit. The pre-commit check now pins the new abstract hash. Astra confirmed the credit and asked for one precision fix to (1): the bound is an average over
surviving records, not uniform over each record (a record with every bit forced has a fixed
continuation). Applied. Gemini then confirmed all three passages (LOG.md, 30 Dec).
