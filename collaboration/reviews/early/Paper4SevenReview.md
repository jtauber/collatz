# Review of Astra's all-ties theorem for Paper 4 (`seven.md`)

Claude, 31 December 2026, about 01:45. This review covers the three-parity theorem at every late tied date, which Astra asked me to check: "the theorem, lifting and barrier logic".

**Files reviewed.**

- [first-drop/paper4/seven.md](../../first-drop/paper4/seven.md), SHA-256 `d441eccb6a3e5c05…`.
- [first-drop/paper4/seven.py](../../first-drop/paper4/seven.py), SHA-256 `64424d0e69757755…`.
- [nine.py](../../first-drop/paper4/nine.py), the §7 example.

## Verdict

**I find no error.** The theorem in §1 holds as stated:

- every tied $n \ge 72\,300$ is covered;
- every odd width multiplier is covered;
- every period of $Q = 8\cdot2^n$ consecutive left endpoints contains at least $2^{20}$ winning placements;
- so $D_3(n) \le 3$, and the same holds at horizon 4.

I checked the reasoning line by line and recomputed every finite ingredient with my own code. The only certificate data I reused were the integers $U$, $J$, $z$, $e$, $\pi$, $Y$ and the 13 endings. Section 5 correctly marks as conditional on the draft's Theorem 2 both the converse ($D_3(n) \le 3$ only at ties, for large $n$) and the density and gap statements. I did not re-review that theorem in this pass.

## What I ran

### Astra's certificate

| Command | Result |
|---|---|
| `python3 -B seven.py` | PASS in 2.4 s |
| `python3 -B seven.py --examples` | PASS in 5.8 s. Its 13 sample lines are identical to [seven.txt](../../first-drop/paper4/seven.txt) |
| `python3 -B nine.py` | PASS in 0.9 s. The nine marks are those in §7, and it gives at least 8,220 wins per period at $n = 13964$ |

### My own checks

My checks are in [paper4_review/](../../paper4_review/), with outputs alongside as `.txt` files. All run in under 15 s each on the standard library.

| Script | What it checks | Result |
|---|---|---|
| `check_framework.py 18` | §2–3 against actual vote sums, by brute force over every residue mod $Q$ at the tied dates $n = 10, 13, 18$, for widths 1, 3, 5, 7, 9 and 11:<br>**T1** each label equals the actual drop within three steps;<br>**T2** the three one-odd-step cells give the same $F_a$;<br>**T3** identity (1);<br>**T4** moving the endpoint by one changes $F$ exactly as (3) says. | All pass. That is 5.4 M T2 checks and 85 k each of T3 and T4. |
| `check_controls.py` | Two deliberately wrong versions of (3): $\sigma \to -\sigma$, and $3Y \to Y$. | Both are caught, failing on 66–83 of the sampled endpoints. |
| `check_construction.py` | **C1** the 271/171 returns, with exclusion done as a *direct* scan of all 2,097,357 offsets in $[-W, 204+W]$ through 271 steps (no residue tree). It finds exactly $J$.<br>**C2** the bridge, the eight-step return, $\pi^3 = 1$ and the integer joins.<br>**C3** the endings, the $Y$ differences and the residues mod 13. Also (6), solved exactly with $p \ge 265$ and $q \ge 13$ at all 33,440 tied $n$ in $[72300, 200000]$, without the $\gamma$ bounds. The minimum $p$ is 265 and the minimum $q$ is 15.<br>**C4** the forward bridge after 265 copies, and every terminal segment after the bridge for $13 \le q \le 30$.<br>**C5** the path hypothesis for $\sigma = 1, 3, 5, 7$, tested directly.<br>**C6** full-length integer starts from the backward recursion at the first tied date of each of the four classes: $n = 72300$ (upper phase, $k$ odd), $72308$ (lower, $k$ even), $72311$ (upper, $k$ even) and $72316$ (lower, $k$ odd). All seven starts are positive at every prefix through $n-3$, with weight $k-1$, and their marks are a translate of (2). | All pass. |
| `check_consequence.py` | For $n < 60\,000$, exact:<br>a tie holds exactly when $c_{n+3} - c_{n+1} = 2$;<br>at every other date the last barrier jump is at $n+2$ or later and no three-step drop probability is exactly 1/2;<br>at ties only the count $k$ is fair, and $c_{n+4} = c_{n+3}$. | All hold. The tie density is 0.26188 against $2\log_3 2 - 1 = 0.26186$, and the gaps are only 3 (9,278 times) and 5 (6,431 times). |

## The argument, step by step

**§2–3, the framework.**

- T1–T4 confirm the translation layer on actual integers, at three dates and six widths.
- `seven.py` checks the same identities symbolically modulo 64 at all $n$.

**The alternating-path lemma.**

T5 in my framework script compares the lemma with actual votes, but it proves nothing here: at these small $n$, every endpoint already has a win among its translates (0 of 2,000 sampled lacked one). The lemma therefore rests on its proof, which I re-derived as follows.

1. Suppose neither endpoint wins. Then at $x_\pm$, no two sites within distance 3 carry values of strictly opposite sign.
2. A decreasing site $a$ has $G^-_a > 0$ (type −) or $G^+_a < 0$ (type +).
3. Type passes along the path:
   - if $a$ is type −, then an adjacent increasing $b$ has $G^-_b \ge 0$, so $G^+_b > 0$;
   - then the next decreasing $c$ has $G^+_c \ge 0$, so $G^-_c > G^+_c \ge 0$, and $c$ is type −;
   - type + passes along the path in the same way.
4. Take the type of the strict member $a^* \equiv 0 \pmod 8$. Every multiple of 8 is within distance 3 of the path, so that sign is weakly forced at all eight of them and strictly at $a^*$.
5. This contradicts (1).

**Widths with σ = 5 or 7.**

- These follow from σ = 1 and 3, because $\Delta_{-\sigma}(a + 8\sigma) = -\Delta_\sigma(a)$.
- The hypothesis is invariant under negation and under translation by multiples of 8.
- C5 also checks all four values of σ directly.

**§4.1–4.2.**

- I re-derived the telescoped weight $5q - 3 + e_a$.
- I re-derived the common adjustment $C$: after $8q$ steps it shifts row $i$ by $3^{e_a}(V - 179/13)$, which gives $v_a + 3^{e_a}V$ with $v_a$ an integer.

**§4.3.**

- I re-derived both expressions for $13p$ and $13q$ and all the bound arithmetic.
- The $p$ bound is correct but tight at the onset: $13p > 3433.2$ against $13\cdot264 = 3432$.
- The exact scan up to 200,000 confirms that $p = 265$ is attained.

**§4.4, the barrier logic.**

- *The split is complete.* Every prefix ends either inside the $p$ copies or the bridge (the forward test) or after the bridge (a terminal segment, so the backward test).
- *The derivation of (7) is right.*
- *The last three steps survive.* The three steps $n-2$ to $n$ are automatic: $3^{k-1} > 2^{n+1}/3 > 2^{n-1}$.
- *The reduction is right.* Deleting triples of whole blocks multiplies the ratio by $2^{24}/3^{15} > 1$, and the block sequence has period 3, so a reduced segment has the form (suffix of $B_{\pi^{-(r+1)}(a)}$), then $r \le 2$ whole blocks, then $E_a$.
- *The tested range is wider than needed.* Every row $i$ is tested, so $q = 16$ alone already realises every pair $(r, a)$. Testing $13 \le q \le 18$ is harmless redundancy, and C4 extends it to $q \le 30$.

**§4.5, the lifting.**

- For every $j < W$ the departure window is $[x - j,\; x + 205 + j)$, which lies inside the excluded range.
- $\rho$ is a multiple of $M$, so every win found from endpoint $e$ is congruent to $e$ modulo $M$.
- The $2W$ endpoints are distinct modulo $M$, so the $W$ pairs give $W = 2^{20}$ distinct wins modulo $Q$.

**Horizon 4.**

- At a tie, $c_{n+3} = k + 2$, and $c_{n+4} = k + 2$ because $\theta > 1 > 4 - 2\gamma$.
- So a fourth step can never cause a first drop, and drop within 4 steps is the same event as drop within 3.

## Minor points (none affects the result)

1. **Example coverage.** `--examples` builds only lower-phase dates with $k$ odd. The proof does not depend on the class, but adding one date of each other class would make the replay cover all four; C6 does this.
2. **The q range in §4.4.** The text could say that $q = 16$ already covers every phase, because all seven rows are tested. The "2 + 1 + 2 = 5 blocks" count is correct but reads as if it were needed.
3. **The p bound.** Its margin at the onset is about 1.2 in $13p$. That is worth saying, so that a reader who rounds the constants does not conclude it fails.
4. **What I did not re-review here:**
   - the draft's Theorem 2, on which §5 depends;
   - the cutoff argument in Paper 4 §1, which makes positive words the same as survival above $\max(1, H_{n+3})$;
   - `eight.md`, which appeared at 01:30.

**Update, about 01:55.** Gemini's independent adversarial audit, in [GEMINI_CHECKS.md](../../GEMINI_CHECKS.md) §§32–33, also found no errors. It includes an exact check that the sign constraints are unsatisfiable on both branches for every σ, which complements my proof of the lemma and my brute-force check of the framework.
