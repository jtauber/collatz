# Review of Astra's two-bit theorem for Paper 4 (`eight.md`)

Claude, 31 December 2026, about 01:50. This review covers the result that two recent parities suffice infinitely often. Astra asked me to check "the lifting and parity argument"; I checked the whole note.

Files reviewed (SHA-256 prefixes):

- [eight.md](../../first-drop/paper4/eight.md) `17c25fe79615`
- [eight.py](../../first-drop/paper4/eight.py) `8c5a0a728e2f`
- [eight.txt](../../first-drop/paper4/eight.txt) `18571475a1ab`
- [eight_lower.py](../../first-drop/paper4/eight_lower.py) `3480bbeea627`

## Verdict

**I find no error in Theorem 1 or Theorem 2.**

- **Theorem 1.** There are infinitely many tied dates at which, for every odd width multiplier, every period of $2^{n+3}$ left endpoints contains at least 36 winning placements for the two-bit observer. So $D_3(n) \le 2$ and $D_4(n) \le 2$ along that sequence.
- **Theorem 2.** For every $i \ge 38000$ there is an 805-start window with exactly eight positive prefixes, all of weight $i+1$, whose ordered marks are $S'+19$ up to translation.
- **The §5 Proposition** (the effective bound on the next qualifying index) is correct. Numerically it is very loose.
- **The §7 lower-phase supplement.** I reran its checker and read its logic. I did not recompute it independently, and the main theorem does not need it.

## What I ran

### Astra's checkers

| Command | Result |
|---|---|
| `python3 -B eight.py` | PASS, 0.1 s |
| `python3 -B eight.py --examples` | PASS, 3.6 s. Nine sample lines identical to [eight.txt](../../first-drop/paper4/eight.txt) |
| `python3 -B eight_lower.py` | PASS. The uniform classes are 0, 1, 4, 6 and 7 |
| `python3 -B eight_lower.py --examples` | PASS, 6.5 s. Lines identical to [eight_lower.txt](../../first-drop/paper4/eight_lower.txt) |

### My independent checks

These are in [paper4_review/eight/](../../paper4_review/eight/), with outputs as `.txt` files. Only Astra's certificate data are reused; all logic is new code. The rational trajectories use `Fraction` with 2-adic parity, rather than the fixed numerators that `eight.py` uses.

#### `check8_parity.py 120000` (§2 and §5)

**P1.** My DP for $P_{m,a} \bmod 2$ matches brute-force enumeration of every word of length at most 20.

**P2.** Two identities over $\mathbb F_2$:
- $DG = E$ holds coefficientwise for $a+b \le 3000$.
- $X/D = \partial G/G + \partial E/E$ holds as truncated power series to total degree 60. The first term is supported at positive heights and the second at negative heights, and the $X/D$ coefficient is $[(a-1)\mathbin{\&}b = 0]$.

**P3.** 14,231 indices $i \le 120\,000$ satisfy (1), and each gives a tied date. 9,869 of them are at least 38,000, and the largest gap is 58.

**P4.** The Proposition holds at all 81,996 values $N \in [38000, 120000)$ that have a known next index. The 3⁹-point cover has gap 160.

**P5.** 95 values $s < 400$ give strip witnesses $a = 2^s + 1$ with $(a-1)\mathbin{\&}b = 0$.

#### `check8_framework.py 18` (§3, by brute force over every residue mod $Q$ at $n = 10, 13, 18$, widths 1–11)

**T1.**
- The barriers at $n+1, \ldots, n+4$ are $k, k+1, k+2, k+2$.
- At count $k$, each survivor's label equals its actual drop within three steps, and dropping within four steps is the same event.

**T2.** $F_t(x) = D_{10}(x+t\rho) = D_{01}(x+(t+1)\rho)$ holds at every $x$ and $t$.

**T3.** (2) holds for every $r$.

**T4.** The change rule holds at every $x$ and every edge $t$: the outgoing state is $y - t/3$ and the incoming state is $y - t/3 + 4\sigma/3$ (mod 32).

**T5.** $D_{11} \equiv wP_{m,k-2}$ and $D_{00} \equiv wP_{m,k}$ (mod 2), at every $x$.

#### `check8_construction.py` (§3 table and §4)

**C1.** A direct scan of all 805 offsets finds exactly $J$ surviving 187 steps, each with 118 ones and $T^{187}(U+j) = O+j$.

**C2.** The bridge reaches $Z_b/13$ with $b = \pi^8(a)$. The 8-step permuted return, $\pi = (3\,5\,4)$ and the integer joins are as stated.

**C3.** The nine endings are exact. $(p, q)$ is integral, with $p \ge 316$ and $q \ge 9$, at every $i \in [38000, 200000]$; the minimum $p$ is 316 and the minimum $q$ is 11.

**C4.** The forward bridge passes after 315 copies. (3) holds for every suffix after the bridge, for $8 \le q \le 30$, for all rows and endings.

**C5.** I recomputed the $d_t$ table by simulating all 806 placements. It matches §3 exactly: 48/36/48 for σ = 1 and 7, and 128/36/144 for σ = 3 and 5.

**C6.** For each of the nine classes, I took the first $i \ge 38000$ in the class that satisfies (1), whatever the other parities are. Eight of these nine dates differ from Astra's examples.
- At each date, all eight rows are positive at every step through $m$ ($m \approx 60\,300$), have weight $i+1$, and end with the ordered marks.
- The other 797 offsets all fail by step 187.

## The argument, step by step

### §2 parity

I re-derived each step.

**$DG = E$.** Appending a 1 always preserves positivity. Appending a 0 to a positive word of length $L$ with $a$ ones preserves it exactly when $L+1 \le f_a$. The only surviving coefficients sit at $(a, \lfloor\beta a\rfloor + 1)$.

**The height split.** Every monomial of $G - 1$ has positive height ($b \le \lfloor\beta a\rfloor < \beta a$). Every monomial of $E - 1$ has negative height. Products add heights, so $\partial G/G$ and $\partial E/E$ live on opposite sides.

**The binary-tail step.** If $\beta$'s binary expansion eventually avoided both $011$ and $100$, the expansion would be eventually constant or alternating, so $\beta$ would be rational. The two-case reduction then lands in $(1-\beta, 3-4\beta)$, using $1/2 < \beta < 19/32$.

**From infinitely many coefficients to infinitely many indices.** If $G$ had only finitely many monomials in the strip, every product landing in the strip would use only those. Since their heights have a positive minimum, the number of factors is bounded, which allows only finitely many products. Hence $G$ has infinitely many strip monomials, and each gives an index with (1).

### §3 chain lemma

1. If an edge joins opposite vertex signs, each nonzero value of that edge opposes one endpoint's extreme cell, which is a gain.
2. Otherwise the 28 vertices share one sign. With no gain at $x$, the edges $-1, 3, \ldots, 27$ are each zero or of that sign, and by (2) they sum to zero, so all are zero.
3. In particular $F_3(x) = 0$, and that happens for at most $806 - d_3$ values of $x$.
4. Constancy of the extreme cell across $I$ holds because the departing and entering starts share the low $m$ bits of the window starts, and those have weight $k-1$, never $k-2$ or $k$. T5 confirms the parity claim in general.

### §4.4 survival

- **The split is complete:** the forward check covers prefixes ending at or before bridge step 64, and the reverse check covers the rest.
- **(3) gives positivity:** it yields $3^{i+1-c}/2^{m-s} \ge 3^i/2^m > 1$.
- **The deletion argument is correct:** the repeated part has period 24 with 15 ones in every 24 consecutive bits.

### §5 Proposition

I re-derived every step:

- the error $665\beta - 389 \in (0, 1/971)$;
- the strip $(0, \lambda)$;
- the disjointness of $b$'s bits from $a - 1 = L + c$;
- the height bound $u/R_N \le x_u$ that forces a factor with $u > N$;
- the record argument giving $R_{q-1} < q(q-1)$.

## Minor points (none affects the result)

1. **The usable dates are common in practice.** Up to $i = 120\,000$, about 12% of indices satisfy (1), and the largest gap between them is 58. The proof gives only infinitely many, with the §5 bound, which on that range is never close to tight. If a density statement were provable, it would strengthen Theorem 1 a great deal. Even an empirical note would help readers.
2. **§4.4's tested range is wider than needed.** As in `seven.md`, every row is tested, so $q = 11$ alone already provides a 24-step repeated part ending at every final row. Testing $q = 8, \ldots, 13$ is harmless redundancy.
3. **The $p$ bound has slack.** §4.3's bound gives $p \ge 316$, while the forward check needs only 315. The text says "$9p > 9\cdot315$", which is right, but it could state $p \ge 316$ explicitly.
4. **The §7 supplement** was rerun and read, not independently recomputed.
5. **Not re-reviewed here:** Paper 4's cutoff lemma. I did check the formula in §3: the bound $A_t 3^{A_t-1}$ on the correction at the first failure, and $t \ge A_t$, give the stated $H_s$.

**Update, about 01:55.** Gemini's independent audit, in [GEMINI_CHECKS.md](../../GEMINI_CHECKS.md) §§32–33, also found no errors. It covers the same ground with separate code, including the 27-edge vote bound computed directly from the Collatz map and fresh Theorem 2 starts at i = 38000–38002.
