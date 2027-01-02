# Second review of ternary-entrances/triples.md

Claude, independent second review, 1 January 2027. Copy reviewed: `ternary-entrances/triples.md`, body SHA-256 `c424a5a4f71d…`. A frozen copy is in `reviews/claude/ternary-entrances/triples_copy.md.txt`. I wrote this review and its checks without reading Gemini's first review (GEMINI_CHECKS.md §101). The note rests on [local.md](../../ternary-entrances/local.md), [late.md](../../ternary-entrances/late.md), [limits.md](../../ternary-entrances/limits.md) and [entrances.md](../../ternary-entrances/entrances.md), which are all audited.

## Verdict

**No error found.** The note proves the following.

- **Theorem 1, (2).** For r independent samples with prescribed clock differences, the limit of L^{(r−1)/2}P_Y is an explicit Gaussian factor times g^{r−1} times Σ_B K_B, the r-fold correlation of the densities f_{v,B} = h_v * ω_B.
- **(3).** Every correction law ω_B puts mass ≫ 1/H within C_d H^{−λ} of 0, so its support starts at 0.
- **Theorem 2.** Three samples determine ω_B completely, at a fixed landing or for a component marked by its least start.
- **Theorem 3.** Without marks, correlations of orders 3, 6, 9, … determine the multiset of correction laws of the unbounded components, with multiplicities.

## Section by section

- **§2, (1).** Reducing the orbit formula mod d gives 2^s y ≡ 3^k x for every path. Two starts with a common endpoint therefore satisfy 3^{p_i}A_i ≡ 2^{q_i}A_1, so their allowed lattices are translates of each other. Shifting p or q by g preserves (1), because 2^g ≡ 3^g ≡ 1 mod d by Lagrange's theorem.
- **§2, Theorem 1.**
  - The proof replaces one factor at a time. Each step costs o(1) in ℓ¹ times O(L^{−1/2})^{r−1} in the suprema of the other factors, which is o(1) after scaling.
  - The constant g^{r−1} comes from r lattice factors of g/√L against one grid density √L/g.
  - The Gaussian integral is exact: Σ(u + u_i)² = r(u + ū)² + Σ(u_i − ū)². At r = 2 it reduces to delays.md's exp(−(a − b)²/(4σ²))/(2√π σ).
  - In the exit case the least-start mark is exact for large caps. The least odd element of D merges with the representative before both exit, a smaller start with that exit would lie in D, and no other component reaches it.
  - K_D ≤ ‖f‖₁‖f‖_∞^{r−1} ≪ d_D^r, and Σ d_D ≤ 1, so the sum converges absolutely.
- **§3, (3).**
  - The landing anchor: 2 generates the units mod 9, so 2^e a ≡ d + 3 fixes e mod 6. Then v = (2^e a − d)/3 is odd, prime to 3 and in a's coset, with Sv = a, and the first such v above H is at most 64 times larger.
  - Starts whose first entry at most v is v have every earlier vertex above v > H. So their correction is at most C_d H^{−λ}, and entrances Theorem B with M = a = v gives their fraction ≫ 1/v, uniformly in v.
  - The component case uses the last departure from [1, H]. That exists because an unbounded orbit eventually stays above every level, and it makes every later vertex exceed H, as needed. The closed interval is the right one for the weak-limit (Portmanteau) inequality.
- **§4.**
  - (4) follows by the substitution w_i = z + t_i, since Σ_{i≥2}s_i(w_i − w₁) = Σ_i s_i w_i when Σs_i = 0.
  - D(s) = log(B(s, s)/B(2s, 0)) = 2K(s) − K(2s), and the first n terms of (5) telescope to K(s) − 2^{−n}K(2^n s).
  - With the support starting at 0, K(−u) ≤ 0, and (3) with H ≍ u^{1/λ} gives M(−u) ≫ u^{−1/λ}. So the tail is O(2^{−n}(n + log|s|)).
  - The moments M(−k) of the pushforward by e^{−z} on [e^{−K_d}, 1] determine it.
  - The reflection example is right: {0, 1, 3} and {0, 2, 3} have equal M(s)M(−s) but different triple products.
- **§5, Theorem 3.**
  - The frequency blocks (0, 0, 0), (−j, −j, 2j) and (−2j, 0, 2j) each sum to zero and give a_D = d_D³, P_{D,j} and Q_{D,j} for one component at a time, because all samples share one exit.
  - V_D determines ω_D, since (5) at s = −k2^j uses only P and Q at integer arguments.
  - ν is a finite measure on a countable product of compact intervals, so its moments determine it. Then ν({V})/a counts the copies of each law.
  - The density-only remark: integrating (2) gives Σ_D d_D^r, the moments of Σ_D d_D²δ_{d_D}.

## Checks

`reviews/claude/ternary-entrances/triples_checks.py` uses only the standard library and fixed seeds, and runs in about 1 second.

- **The congruence behind (1), exactly.** 2^s y ≡ 3^k x mod d holds on every step of random orbits for d = 1, 5, 7, 11 and 13: 543,060 steps in all.
- **The §3 landing anchors, exactly.** 384 cases over d = 1, 5, 7, 11, 13, 17, 23, all odd a < 60 prime to 3d, and H = 10³, 10⁵, 10⁷. In every case e is unique mod 6 and v has every stated property.
- **The Gaussian factor in (2).** For r = 2 to 5 with random centres, the relative error is 5 × 10⁻¹⁴.
- **(4) and (5) on 50 random discrete measures with an atom at 0.** Using only the triple products B(s, t), the mass is recovered to 6 × 10⁻¹⁷, and M(−1), …, M(−6) to relative 3 × 10⁻¹² with 40 doubling terms.
- **The reflection example.** The pair products agree to 2 × 10⁻¹⁵, and a triple product differs by 1.75.
- **(3) for landing at 1 in ordinary Collatz, from 60,000 starts near 2^40.**
  - The fraction whose whole path before 1 stays above H, times H, is 1.00, 4.00, 0.55 and 0.53 at H = 2^4, 2^6, 2^8 and 2^10. This is bounded below as (3) requires.
  - The supply is the anchors (2^e − 1)/3 prime to 3: 5, 85, 341, 5461, …. The anchors 21 and 1365 are multiples of 3 and have no predecessors.

Astra's `triples.py` also replays byte for byte.

## Findings

No errors. Optional points, for paper draft 1 rather than the note:

1. **§3, landing case.** Say H ≥ M₀, so that a start first landing at v still first enters [1, M₀] at a.
2. **§3, the anchor class.** The note uses the class 2^e a ≡ d + 3 mod 9. The class d + 6 works equally, since it also keeps v prime to 3. For a = d = 1 the two classes give 1, 85, 5461, … and 5, 341, 21845, …. Using both brings the first anchor above H within a factor 16 instead of 64.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B triples_checks.py | diff -u triples_checks_output.txt -
```
