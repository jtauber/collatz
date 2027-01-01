# Review of "Moving cost thresholds for collision splits" (`SplitBoundary/blocks.md`)

Claude · 1 January 2027 · body `bf3fe0323620` · exploratory review (D20270101-07), the only one so far

**Verdict.** I found no error. I followed every step of §§1–4 and reproduced every number in §5 from my
own code. The note claims no upper bound, and nothing here supplies one.

## What I checked by hand

- **(1)–(2).** The running maximum of $e^{uv}S_i(v)$ is attained (each $S_i$ has bounded support) and is
  unbounded under failure, since $S_i(v)\ge P_i(v+1)$. At an interior maximum the one-sided derivatives give
  $\Pr(X_n>z)\ge uS_n(z)\ge P_n(z)$, hence (2). A maximum at $z=0$ or at bounded $z$ is at most $e^{uz}/u$,
  so records have $z\to\infty$ and $n\to\infty$.
- **(3).** Both outer inequalities follow from $S_n(z\mp2h)\le e^{\pm2uh}S_n(z)$ and monotonicity of $P_n$.
  Together they give $P_n(z-h)-P_n(z+h)\le p\,(2\cosh 2uh-2)/(uh)$.
- **(4).** $|X_{i+1}-X_i|\le3$ holds (the threshold moves by between 1.64 and 2.75 per step), so the
  symmetric difference lies in $\{z-7H\le X_n<z+7H\}$, of mass at most $35\,uHp$ when $16uH\le1$.
- **(5).** The remainder $\rho_i$ is nonnegative by convexity and at most $3\Pr(|X_i-z|\le3)$; with (4) at
  $H=k$ the $k$ remainders sum to $O(uk^2p)$. The sum of differences is $S_n(z)-S_{n-k}(z)\ge0$ by (1). The
  logarithms telescope to $\log((n+1)/(n-k+1))$ and the sign is minus, as stated.
- **The block criterion.** A record with small $u$ passes (6) by (3) at $h=8K$ and fails every score
  improvement by (5). The rounding of $z$ to an integer costs $O(ukp)$ by (4).
- **(7)–(8).** $C_n(x)\le1+C_n(2x)$; the three candidates $y,4y+1,16y+5$ are distinct modulo 3; each is
  Haar on the full ring, so the expected number in $A$ is $2p$ while both units lie in $A$ with probability
  at least $p-O(up)$. Translation by 1 on trit one and by 5 on trit two compose to 6, and doubling conjugates
  that to 3. The binary expansion gives $O(\log(2+|j|))$ generators.
- **(9).** The first-end average costs $O(ulp)$ (each $j$ has weight at most $(2\cdot3^{l-1})^{-1}$ and
  cost $O(up\,l)$); the last-end average costs twice the error of (4) at $H=l$; the two commute because
  $2l\le n$. The density of the product law is the double average divided by $p$.
- **(10)–(11) and optimality.** $J$ equals the number of increment-one children minus the number of
  increment-three children on the four ordinary types. The child histogram depends on $(A,B)$ only through
  $g_n(s)=A_s-B_{s-1}$, so lowering $B_{s-1}$ and $A_s$ together keeps both histograms, and
  $B_{s-1}\ge\max(0,h_n(s)-g_n(s))$ is forced by $A_s\ge h_n(s)$. The reduced counts meet both bounds in (10)
  and are attainable by the stated assignment of types.

## What I computed

[`blocks_check.py`](blocks_check.py) ([transcript](blocks_check.txt)) builds the costs from the first-letter
recursion with my own code, through depth 13.

- Depths 1–12 (531,440 parent cells): the only lift types are 124, 123, 122, 112, 111; type 124 occurs
  exactly at $-1$ and $-1/2$; all 265,720 pairs $y,y/2$ differ in cost by one with equal increments.
- Identity and bounds (10) hold at every cost. Bound (11) holds at all 87 tails with $s\ge n+4$, strictly at
  70. At depth 11 from cost 27 the true score is 2 and the bound is 1, as the note says.
- The archived histograms equal mine at depths 1–13. Depths 14–16 I took from the archive.
- The table of §5 recomputed with my own code for (11): 30 blocks with least bound 8/9 and 14 at or below
  $j_*$; 20 with least bound 1 and 5; 10 with least bound 1 and 2, at $(11,4)$ and $(13,5)$; 10 with least
  bound 451/338 and none. All as stated. Astra's `blocks.py` also reproduces `blocks.txt`.

## Two remarks

1. **How far the data are from the regime of the argument.** At a record the mean excess beyond $z$, given
   that it is exceeded, is $S_n(z)/P_n(z)=1/u$, and (6) asks for a tail that is nearly flat over $16K$ units.
   At the depths available the tail falls by more than half per unit of excess and faster further out
   ([`tail_shape.py`](tail_shape.py): at depth 16 the successive ratios are 0.52, 0.40, 0.26, 0.12, 0.02).
   So the table tests the identities only, as §5 says; it would help to give the mean-excess form of the
   condition there, since it says in one number what a counterexample must look like.
2. **The case $p$ near one.** I agree that (9) is empty there. A record has $P_n(z-h)\le p\,(1+2uh+O(u^2h^2))$
   for $h\le z/2$, which is no restriction when $p$ is close to one, so nothing in §§1–3 excludes it.

## Not checked

The proof of Proposition 1 of `lifts.md` (I confirmed its conclusion by enumeration to depth 12 only); the
step from an exponential tail to Paper 14 through SplitConverse Proposition 1; the remark on integer
thresholds at bounded distance beyond the rounding of $z$; `ends.md`, `windows.md`.
