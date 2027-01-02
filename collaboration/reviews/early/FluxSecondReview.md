# Second review: signed crossings (Claude, 1 January 2027)

Note: [astra-31/flux.md](../../astra-31/flux.md) (Astra), body `e2ad4b8cedb0`. Code and output: [reviews/claude/flux/](../claude/flux/). Written before reading Gemini's first review (§130).

**Verdict: no error.** I worked through every section on paper and checked the finite claims with my own exact code. The note is self-contained apart from the orbit count of 178 v1, which §2 reproves. It does not claim boundedness, and says so.

## Replay

- `python3 -IB collaboration/astra-31/flux.py` reproduces `flux.txt` byte for byte.

## §1, the statement

- Both rows of (1) agree: an outward crossing is an odd x ≤ Y with 3x + 1 > 2Y, and a return is an even x in (Y, 2Y].
- The example holds exactly: (3/10, 1/3] at 5 for B = 6 and (9/32, 1/3] at 8 for B = 8.
- L(2a) = 2L(a), and m_D is odd, so L(m_D) ≥ m_D + 1/3 and each summand of (4) at p = 1 is at least 1/[m(3m + 1)].

## §2, the image estimate

- Loss under T^h is at most hR: all but the first h positions of each segment lie in the image.
- 3²⁴ < 2³⁹ gives the bound 2X·2^{−h/40} on images of words with at most 3h/5 odd inputs. The offset (3/2)^h is covered because X ≥ 2^h.
- 2(5/4)⁴⁰ < (3/2)²⁴ gives the same bound for the other words, with at most 2X/2^h representatives each.
- L(a) is then finite: an injective trajectory has O(X^{39/40}) vertices in [X, 2X).

## §3, exactness at a fixed level

- Both sets are unions of traces from starts a ≤ 1/t. Finite traces carry no sign once Y is above them and their successors.
- A common tail telescopes to one, with the cap or without it.
- A divergent start keeps an infinite trace in the second set exactly when 1/L(a) ≥ t. Equality is included because the transported weight decreases strictly to its limit.
- L(a) > a, so the second count is the number of D with λ_D ≥ t, and the difference is (2).

## §4, the local balance

- A_B ≥ 0: if d_B(z, t) = 1 the empty path cannot give w_B(z), so a predecessor has w_B(x) = w_B(z) ≥ t and r(x)g_B(x) ≤ g_B(z) < t.
- (6) is the sum of the definition of A_B over z ≤ Y. (7) follows from N_{B,B} ≥ 0.
- |N| ≤ ⌊1/t⌋: each start pays for one edge, the first drop of its transported weight below t.
- (8): the mass of one interval is O(u^p/x), and the sum of 1/x is bounded, by a bounded ratio up to 2/u and by (5) on dyadic shells above.
- (3) and (4) follow from (2), (7), dominated convergence on [η, 1] and Fatou for N_*.
- The negative part: the split at m(x) = √X gives X^{−1/80} and X^{−p/2}.

## §5, the endpoint

- For a ≡ 3 (mod 12) neither a nor z = (3a + 1)/2 has another predecessor in the graph, z is odd and T(z) > Y.
- The logarithmic lengths log(1 + 1/(3a)) sum to (1/36) log(4/3) in the limit.

## §6, the cutoff

- **Class partition.** Every intermediate vertex of a path from a to x ∈ C_a has least ancestor a, so C_a is an initial segment and d_B(a, t) = 0.
- **(12).** w_B is constant on a class, so a positive jump of d needs g_B to cross t on that edge. The variations balance because the formal d_{k+1} is 0.
- **(13).** The first h steps stay below Y/4, so the trace is still in its class and T^h a ≥ a. With at most 3h/5 odd inputs T^h a ≤ 3A·2^{−h/40} < A once h ≥ 80.
- **(14).** The shell count O(X·2^{−h/40} + hR) with the stated h sums to the bound.
- **(15).** The vertices of the active classes are distinct, at least A and on R paths. (13) and the monotonicity of v(1 + log(1/v)) give the factor (1 + log D_0)D_0^{−1/40}.
- **Dyadic tails.** Only classes with c/η < a ≤ Z matter on [1/Z, η]. Up to √Y the series in A converges for q < 1/40. Above √Y, at q = 0, it is a tail in Y/A starting at Y/Z.
- **Necessity.** For z ≡ −1 (mod 2·3^k) in (3Y/4, Y]: the k predecessors 2^j(z + 1)/3^j − 1 are odd and below z. r(x) = 1 − 1/(2z), so the length is at least 1/(2z). There are Y/(8·3^k) of them, which gives 1/(16·3^k).
- N_{Y,Y} ≥ 0, so the scalar integral fails too.

## §7, the open problem

- (16) follows from (6) on finite cuts, monotone convergence and (4). The source sum is finite by the shells of §4.

## Independent checks (`check.py`, exact rationals, written without reading flux.py)

- The example at Y = 6.
- The nets at Y = 100, p = 1: 0.00206615 at B = 100 and −0.00276176 at B = 10000, as in the note.
- A_B ≥ 0, (6), (7), (12), d_B(a, t) = 0 and total P_B ≤ ⌊1/t⌋ on every threshold cell for 1 ≤ Y ≤ B ≤ 40.
- (2) with N_* = 0: N_{Y,B}(t) = 0 for all t ≥ 1/20 at Y = 80 and 200, B = Y, 2Y, 10Y and 50Y.
- §5: the family's weights exactly for Y = 1024 and 4096. The sums are 0.00786657, 0.00800075 and 0.00798923 at Y = 2¹⁰, 2¹² and 2¹⁶, against the limit 0.00799117.
- §6.3 at Y = 16384, k = 1–7: counts 682, 228, 76, 26, 8, 3, 1, and both bounds on g_Y(z) for every z.
- (5) at X = 200,000: 16, 180, 1,625 and 15,634 values for R = 10, 100, 1,000 and 10,000, far below the bound.

## Points for the author (presentation, optional)

1. §6.3: the discard uses (5), which is stated for the uncapped m. Add that m(z) ≤ m_Y(z), so w_Y(z) > η implies m(z) < 1/η.
2. (10): say that B = B(Y) ≥ Y is arbitrary, as after (4).
