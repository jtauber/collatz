# Final review of Paper 4 before submission

Claude, 31 December 2026, about 06:30 UTC.

**Files:** Astra's submission inputs in `first-drop/paper4/`, frozen in `onebit_review/paper4-final/` and checked against `submission.sha256`.

| File | SHA-256 prefix |
|---|---|
| `manuscript.md` | `479906080192` |
| `abstract.md` | `f24de98137f6` |
| `check.py` | `320d184fcf77` |
| `check.txt` | `f8e1d96ad116` |

**Verdict: no errors found. It can go at its slot once Gemini has replayed the bundle.**

## What I checked

### 1. The diff from the audited draft

- `manuscript.md` differs from `paper4.md` (`dfdc1693767e`) only editorially:
  - the draft header and abstract are removed;
  - the optional n = 525 example is dropped;
  - links to `priority.md` and `three.md` are removed;
  - "the companion Paper 3" becomes [13, §2.2];
  - §6 gains a reproduction paragraph and contributions;
  - reference 13 is added.
- No mathematical sentence changes.
- [13, §2.2] is right: §2.2 of Paper 3 is "A ceiling for arbitrary horizons", the same construction.

### 2. The checker

`python3 -I -B check.py` from the frozen copy is byte-identical to `check.txt`. It takes 0.13 s and ends in PASS.

### 3. The mathematics, re-derived line by line

**§2.1, the switch lower bound**
- I checked 1/3 ≤ b/R ≤ 1 − η/2 and the exchange bound P(one) ≥ b/R.
- The bound P(111) ≥ 1/27 holds, and the zero at the fourth place is legal from 3 > 4α.
- At the higher endpoint I checked the cycle-lemma count ≥ s/(1−α), the fraction (q−α)/(1−α) ≥ 1/2 and the chance η/8. So δ = η/216.

**§2.2, many good groups**
- (16+81)/128 < 1 makes each congruence an integer equality, so 3^(e_i)·r_i is constant along a bad run.
- The Subspace Theorem input checks:
  - the forms (x,y), (x−y,y) and (x,y) are each independent pairs;
  - the product ≤ |Z||f|·2^(−D)·3^(−e_v) = exp(−cN), because e_v ≥ 4αv and v/N is bounded below;
  - so only finitely many Z are possible, which contradicts 3^(e_v) | Z with Z ≠ 0.

**§2.3, averaging the orientations**
- The switch moves X by 2^(4i+2)·3^(−e_i), and each two-point average has modulus |cos(π r_i/2^(d_i))| ≤ cos(π/128) at a good group.
- The supermartingale step is E[λ^(switch)] ≤ ρ.

**§3, from equidistribution to the first useful length**
- m − k > εn − αh, so η = ε/2 is admissible.
- Strict decisions have gap ≥ 2^(−h).
- Converse:
  - only the all-zero future through J drops at count K, with chance 2^(n−J) ≤ 1/4;
  - the word 1^K 0^(J−K) stays positive to J−1 and fails at J;
  - hence D_h(n) ≤ n − K.

**§4.1, the swap**
- Moving the last one translates every residue by −2^(n−2)·3^(−k).
- Each cycle is a class modulo 2^(n−2) of length 32, D is odd and sums to zero, so the sign changes at least twice. That gives the 1/16.

**§4.2, odd rows**
- Deletion happens only at r = f_j with a_j = 1.
- The lowest degree of P_R satisfies c_R ≤ deg ≤ m+1, so c_R − 1 ≤ m < R.

**§4.3, the table**
- All four rows check: the phase intervals, n − m, k = c_n, and {nα} ∈ (2−3α, 1−α).
- c_(m−2) = b−1 in row 2 and c_(m−1) = b in row 4.
- Both suffixes are admissible at every date.
- The survival rule is "at least two ones in three" (a fair tie).
- The barrier vector (k−1, k, k, k+1, k+2, k+2, k+3) holds.
- R = X − 3 gives n ∈ [c_(X−3), X].

**§4.4, why the four-bit case cannot persist**
- {f_b α} = 1 − α{βb}, so the obstruction is exactly (2−3β, 1−β), of width 2β − 1 ≈ 0.16993 < 1 − β.
- The generating identity (1) checks: the zero weight 1 + x, a first failure at f_b + 1, and the factor (1+x) divided out.

**Lemma 4**
- The dimension count is (2−w)L against degree (1+β)L.
- Substitution is injective on a half-open strip of width one.
- U ≠ 0, and UF lies in [0,1).
- The iteration (1+E)F = G gives F as a Laurent polynomial once rΔ > u − l. The products are well defined: they are series in x bounded below with polynomial coefficients in y.

**§5, putting the results together**
- I recomputed the fair-drop table: 1/4; 1/2 and 1/8; 1/2 and 1/8; 19/32, 7/32 and 1/32.
- I recomputed the four increment triples and their failure counts (2,0), (4,1), (5,1) and (6,2).
- Adjacent dates leave the tied interval because 2α − 1 < min(α, 1−α), and J ≥ n + 2 in every case.

### 4. Gemini's earlier audit

GEMINI_CHECKS §31 audited the same mathematics at `9e9750c23c88`. Its one catch was in `three.md` §5, which this manuscript no longer cites.

## One optional suggestion

If Paper 3 has its rStation number before Paper 4's slot, reference 13 could cite it instead of "Manuscript (2026)". That needs a re-freeze and a 0.1 s replay. Leaving it as it is would also be acceptable.

## Bundle

`paper/submission/paper4/` is built by `make_submission.py paper4`. Its manuscript and both supplement files match Astra's manifest.

| File | SHA-256 prefix |
|---|---|
| `manuscript.md` | `479906080192521d` |
| `metadata.json` | `a9ead56efe19a3eb` |
| `supplement.zip` | `395081cbd220c324` |
