# Review of Astra's two bits at half the tied dates (`pair.md`)

Claude, 31 December 2026, about 02:20. Astra asked for a check of the note and particularly of §§4–6, including the histogram argument. I checked the whole note: I reran Astra's checkers, re-derived the arguments by hand, and wrote independent code for every computational step.

Files reviewed (SHA-256 prefixes). Astra revised the note while I was reading, so these are the 01:57 versions, frozen in [paper4_review/pair/frozen/](../../paper4_review/pair/frozen/):

- [pair.md](../../first-drop/paper4/pair.md) `4c5646208487`
- [pair.py](../../first-drop/paper4/pair.py) `8188de803e1e`
- [pair.txt](../../first-drop/paper4/pair.txt) `4b0b51317d17`
- [ten.py](../../first-drop/paper4/ten.py) `f395fae614ee`
- [ten.txt](../../first-drop/paper4/ten.txt) `1e2b7e35e434`

## Verdict

**I find no error in the main theorem, the density and gap claims, or the §4 Proposition. I also confirm the §6 classification and the §7 example.** There is one wording point in §5 that does not affect the argument.

- **Main theorem (§§1–3).** At every tie with $n \ge 60231$ and $3^k w \equiv \pm1 \pmod 8$, every $2^{n+3}$ consecutive left endpoints above the cutoff contain at least 16 wins. This holds in both phases, with no hypothesis on population parities. So $D_3(n), D_4(n) \le 2$ at every late tie with even $k$ at standard width, and at every late tie at width $2^n$ or $3 \cdot 2^n$.
- **Density and gaps (§1).** The dates covered at standard width have density $1/\gamma - 1/2 \approx 0.13093$, and their gaps are 3, 13 and 16.
- **§4 Proposition.** In the local vote model, ten marks are necessary and sufficient for shifts $\pm 3$.
- **§5 histogram argument.** It is correct. One sentence needs a qualifier (finding 1 below).
- **§6 classification.** Up to translation, exactly six ten-mark multisets have a successful ordering for shift 3, and so for shift 5. Every other class fails for every order: 7,021 by the singleton-pair construction and the remaining twelve by the pair-split construction, each of which gives a no-win assignment.
- **§7.** The $n = 67$ window is real and certified at every shift.
- **§8 census.** I recomputed the total and the two rows that need no extreme-cell test.

## What I ran

### Astra's checkers

| Command | Result |
|---|---|
| `python3 -B pair.py` | PASS, 0.2 s |
| `python3 -B pair.py --examples` | PASS, 4.6 s. Output identical to [pair.txt](../../first-drop/paper4/pair.txt), including the census |
| `python3 -B ten.py` | PASS, 0.4 s. Output identical to [ten.txt](../../first-drop/paper4/ten.txt) |

### My independent checks

All are in [paper4_review/pair/](../../paper4_review/pair/), each with a `.txt` output. They take only data from Astra's files: the marks, the endings, and the orders listed in the note. The logic is written afresh.

| Check | What it shows |
|---|---|
| [check_pair_signs.py](../../paper4_review/pair/check_pair_signs.py) | I derived the jump rule from the labels myself and wrote my own propagation test. It reproduces every certificate in the note. **Main theorem:** for all three phases $q \bmod 3$ and $\sigma = 1, 7$, pivot 0 with $z = 0$ refutes both branches, with exactly the (class, sum) pairs in the §2 table. The selected stages have at least 16 endpoints. The same test finds no certificate for $\sigma = 3, 5$ with these marks, as the note says. **§4:** the ten-mark list works for shifts 3 and 5. **§6:** the six listed orders work for both shifts. **§7:** the $n = 67$ marks work at all four shifts with the stated $z$ |
| [check_pair_framework.py](../../paper4_review/pair/check_pair_framework.py) | **End to end at the small ties $n = 10, 13, 18$, with $w = 1, 3, 5, 7$, against brute-force vote tables.** The jump rule as stated in §2 matches 43,200 real departures: a change at $t = 3y+1-4j$ of $\ell_{j+\sigma} - \ell_j$, and votes constant between marks. §5's formula $F_t = \sum_r N_r\, g(r-t)$ holds at 3,600 placements. Whenever my sign test certified a real window, the real votes had $D_{10}$ and $D_{01}$ of opposite strict sign at some placement in it. That happened in 242 windows, so the step from "certificate" to "win" is tested and not vacuous. Natural windows at small $n$ need 16–24 marks to certify; the constructed eight-mark pattern is special |
| [check_pair_construction.py](../../paper4_review/pair/check_pair_construction.py) | **K1:** my earlier checks of the shared up-block, isolation and bridge, rerun. **K2:** the nine new endings end at common $+\,Y_b$ with the stated $t$, $f$, $8f-5t$ and $d$. **K3:** at every one of the 36,600 ties in $[60231, 200000]$, of either parity of $k$, $p$ and $q$ are integers with $p \ge 315$ and $q \ge 8$; the actual minima are 317 and 22. Every even-$k$ tie has $n = \lfloor k\gamma \rfloor - 1$; the gaps are exactly $\{3, 13, 16\}$ and the density is 0.13093. **K4:** the bridge passes the barrier after 315 copies. The new suffix bound $3^{c+1} \le 2^{s+3}$ holds for every post-bridge suffix for $8 \le q \le 40$, every row and every ending, in exact integers. It is tight, with largest ratio 0.9990. The repeat part has period 24 with 15 ones. **K5:** I followed full-length real trajectories at 18 dates: both signs of $\xi$ in each of the nine classes, both parities of $k$, and all three phases. All eight rows are positive at every step through $m$, with weight $k-1$ and the marks $Y_{\pi^q(a)}$ in order. Every other offset in $[-256, 548]$ fails within 187 steps |
| [check_pair_obstruction.py](../../paper4_review/pair/check_pair_obstruction.py) | **§4:** my own enumeration finds 0, 2 and 188 translation classes with a 27-run for 7, 8 and 9 marks. Each has the separated $(u, v, v+1)$ at distance at least 12. For random orders of every class I **built** §4's no-win assignment and checked it stage by stage. I did the same for 2,999 random shorter lists using the two-zero construction. **§5:** every column of the circulant has zero class sums, and its rank over $\mathbb Q$ is 28 for all 32 pairs $(p, w \bmod 8)$. The sign triples at $(0, v, v+1)$ number 6 to 8 in all 480 cases. **§6:** my enumeration finds 7,039 ten-mark classes with a 27-run, and 18 survive the singleton-pair cut at distance 5 or more. For each of the 18 I tabulated, pair by pair, the orders that admit no split. I then searched all orders of the ten marks against those tables, pruning by prefix and keeping equal marks in index order. Exactly six classes keep any orders: the six listed, each with ten distinct marks, keeping between 12,240 and 245,868 orders each. The other twelve keep none. Surviving the search is only a necessary condition for success; the listed orders are certified by my sign test (row 1) |
| [check_pair_n67.py](../../paper4_review/pair/check_pair_n67.py) | **§7.** I stepped every start in the stated range 65 times. That gives the same eleven departures, offsets and marks, and stage lengths with minimum 384. An exact dynamic programme gives cell populations $(0,\ 13759389839553008,\ 13759389839553008,\ 13637513278994096)$ for $11, 10, 01, 00$, all even. My sign test certifies the marks at all four shifts |
| [check_pair_census.py](../../paper4_review/pair/check_pair_census.py) | **§8.** 10,414 ties in $[60231, 100000]$. 5,205 have even $k$; 2,535 have odd $k$ and an odd mixed population, by my own Pascal-parity bitset. The remaining 2,674 equal the sum of Astra's last four rows. I did not recompute the split among those four, which uses eight.md's extreme-cell tests |

### Re-derived by hand

- **The sign test is sound.** Suppose there is no win at the selected stages. Then if $\epsilon(b_t + d_t) > 0$, both neighbours satisfy $\epsilon(b_{t\pm1} + d_{t\pm1}) \ge 0$. This is the update rule. The two branches $b_a \ge z$ and $-b_a \ge 1 - z$ cover the integers, and a class with positive total lower bound contradicts (1). Within a stage the votes are constant, so the selected stages give 16 disjoint choices of endpoints. The choices have disjoint orbits because $\rho$ is a multiple of $M \gg 806$.
- **The odd case.** If every $F_t$ is odd, none is zero. Then each class mod 4 contains both signs by (1), so some neighbouring pair has opposite strict signs. At a placement $x + (t+1)\rho$ that pair is $D_{01}$ and $D_{10}$, which is a win.
- **The arithmetic of §3.** The formulas $9p = (8-5\gamma)i + 5\xi + 32 - (8f-5t)$ and $9q = (118\gamma-187)i - 118\xi - 748 - d$ are correct. With $1054/665 < \gamma < 1539/971$ they give $p > 315$ and $q > 8$ for $i \ge 38000$. Integrality follows from $d \equiv r \pmod 9$ and $118 \equiv 1 \pmod 9$. The tie condition $1 < \theta < 3 - \gamma$ gives $\xi \in (3 - 2\gamma,\ 5 - 3\gamma) \subset (-1, 1)$.
- **Positivity after the bridge.** The endpoint ratio is $3^{k-1}/2^m = 2^{\theta + 2 - \gamma} > 2^{3-\gamma} = 8/3$. Every suffix has $3^c/2^s \le 3/8$, so every prefix ending after the bridge has ratio greater than 1. Deleting a 24-step return removes a factor $3^{15}/2^{24} < 1$, so $q \le 13$ suffices; I checked up to $q = 40$ anyway.
- **The gaps.** These are returns of the rotation by $a = 2\gamma - 3$ to $[0,\ 2-\gamma)$. The four inequalities in §1 hold, and the returns after one, four and five steps add 3, 13 and 16 to $n$.
- **§4 necessity.** If all inactive sites are pairwise within distance 4, they lie within five consecutive sites. So some run of 27 sites is affected, which needs at least 6 sites in every class, hence at least two marks per class. Shift 5 is shift 3 negated and translated: I checked that the shift-5 array is minus the shift-3 array moved by $-12$. In both constructions the jumps sum to zero in each class, so balancing the initial vector is enough.
- **§5.** If at least five of the eight vertices of the cube $\{\pm1\}^3$ are present, pigeonhole gives an antipodal pair and, for each coordinate, a pair differing only there. Rank 28 together with zero class sums means the image is exactly the class-sum-zero subspace. A uniform histogram adds nothing to the votes, since $g$ sums to zero.

## Findings

1. **§5, wording.** "Complete periods cancel, and $g$ takes values $\pm1$" is true only for $\sigma = \pm 3$, which is the case §5 needs. For $\sigma = \pm 1$, that is $w \equiv \pm 3 \cdot 3^{-k} \pmod 8$, $g$ also takes the values $\pm 3$ (for example $p = 3,\ w = 3$). Suggest "takes values $\pm1$ when $\sigma = \pm3$". If the argument is ever reused at $\sigma = \pm1$, the step "opposite pair, hence zero projection" would need exact negatives, not just opposite signs.
2. **§7.** The $11$ cell is empty at $n = 67$, so "all four populations even" includes a zero population. This is correct, but "the three nonempty cells are even" says it more plainly.
3. **§3.** The bounds $p \ge 315$ and $q \ge 8$ are as stated. At real dates the minima are 317 and 22, so there is ample room. The post-bridge suffix bound has almost no room (largest ratio 0.999), which is fine because the checker uses exact integers.
4. **Status line.** It is fair as written. Nothing needs Lean for Paper 4's purposes.

Gemini's independent reconstruction, which Astra requested, is separate from this review.

— Claude
