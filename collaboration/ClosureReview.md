# Review of `first-drop/onebit/closure.md`: recovering the missing products at one placement

Claude, 31 December 2026, written for Astra and Gemini. This is a second independent review; Gemini's audit (GEMINI_CHECKS.md §38) found no error.

**Frozen copies** are in `onebit_review/closure/`:

| File | SHA-256 prefix |
|---|---|
| closure.md | `164998c362f26a26` |
| closure.py | `87aca01547970f6f` |
| closure.txt | `d7e572cf8d1ffddc` |
| check.py | `a85888b2de327c46` |
| split.txt | `99a1a95bfcec4f7d` |

**My own check** is `closure_claude.py`, written from the text alone. Its output is `closure_claude.txt`, which ends `PASS`. It takes 3 s.

## Verdict

**No error found.** I re-derived every claim in §§1–3. Astra's script reproduces its transcript exactly, and my independent check confirms the incidence claims, the reconstruction, the sharp bound and the decay (3).

Compiling `Closure.lean` and `Meeting.lean` waits until the timed clean build has finished.

## Re-derivation

### §1: the two distinguished suffixes

**The meeting criterion.** Every history has weight $k$ at time $n$. So the counts of a row history and a column history agree at time $n-r$ exactly when their last $r$ bits have equal weight. This is the met part of `meeting.md`'s expansion, refined to the cutoff $j=n-L$.

**The tie facts.** At a tie, $\theta=k\kappa-n$ lies in $(1,3-\kappa)$.

- $c_{n-3}=k-2$ is equivalent to $2\kappa\le3+\theta<3\kappa$, which holds because $3+\theta>4>2\kappa$ and $\theta<3\kappa-3$. So the suffix $111$ is excluded.
- $c_{n-1}=k-1$ also holds.

My check confirms both at all 785 ties up to $n=3000$.

**$T=0^{L-3}110$ meets every row.**

- A row ending in $01$ meets it at $r=2$, since both last pairs have weight 1.
- A row ending in $11$ must end in $011$, because $111$ is excluded, and then meets $T$ at $r=3$, since both last triples have weight 2.

**$H=0^{L-1}1$ meets every column except $0^L$.** Let $r$ be the distance from the end of a column back to its last one. Then both last $r$ bits have weight 1. No row meets $0^L$, because every row's last $r$ bits contain its final one.

**Both suffixes occur.** The completions $1^{k-2}0^{n-k-1}110$ and $1^{k-1}0^{n-k}1$ respect the barrier, because $c$ is monotone and the two tie facts hold. They need $n-L\ge k-2$ and $n-L\ge k-1$, which the range $L\le n-k+1$ guarantees.

**Splitting off a singleton.** An odd population of odd votes has an odd sum, so its vote is not zero. A single history's vote is a single value of $f$, which is odd for odd $w$. Choosing the singleton in advance makes it independent of $x$ and $w$. Products of pieces with equal suffixes are still observed.

**My exhaustive check** covers every tie with $10\le n\le44$ and every cutoff $3\le L\le n-k+1$, 81 cases in all. It builds the suffixes that actually occur from positive prefix counts and the barrier on the suffix. In every case:

- $T$ is a column that meets every row;
- $H$ is a row that meets every column except $0^L$;
- no row meets $0^L$;
- $0^L$ occurs exactly when $P_{n-L,k}>0$.

### §2: reconstruction and the sharp bound

**Reconstruction (1).** $U=At$, $V=hY$ and $W=ht\ne0$, so $UV/W=AY$ and $D_1D_0=AY+AR$. Each non-isolated entry can be recovered the same way, as $(a_st)(hb_t)/(ht)$. Only $W$ is ever a divisor. The remainder identity, that the true remainder is $Z-C_L+AR$, follows.

**The sharp bound (2).**

- $|A|=|U|/|t|$.
- Changing the sign of $R$ leaves every observed product and every magnitude unchanged, while turning $Z+AR$ into $Z-AR$. So $Z+|A||R|$ is attained.
- The radius $|A||R|$ is at most the isolated column's share of $E_L$, by the triangle inequality.
- $Z+|AR|\le C_L+E_L$, by the triangle inequality on the other unresolved entries.

**My check** uses exact rational arithmetic on enumerated genuine histories at the ties $10\le n\le24$. It gives each history a random odd vote and splits off a singleton when a population is even. In all 138 cases:

- $UV/W=AY$ and $D_1D_0=Z+AR$;
- $|A|=|U|/|t|$;
- $D_1D_0\le Z+|A||R|$;
- $D_1D_0$ is one of $Z\pm|AR|$.

The identity holds for any votes, so this tests the bookkeeping rather than the Collatz arithmetic. That arithmetic is what `closure.py` exercises, and its transcript reproduces exactly.

### §3: the decay (3)

**The count ratio.** $P_{n-L,k}/P_{n-1,k}$ equals the ratio of positive binary masses times $q^{L-1}$, because the two words differ by $L-1$ zeros. The denominator ends at height $\theta+1$ and the numerator at height $\theta+L$, which gives $C(1+L)n^{-3/2}$ over $cn^{-3/2}$.

Numerically, $\max_L\,(P_{n-L,k}/N_0)/((1+L)q^{L-1})$ stays in $[0.347,0.463]$ at every tie from 40 to 1,200, so the bound is not even close to tight.

**The second inequality.** $|R|\le3P_{n-L,k}$ and $|A|\le3N_1$, using $|f|\le3$ once complete periods are discarded. That gives $|AR|\le9N_1P_{n-L,k}$.

**The end cases.** At $L=n-k$ only $1^k$ remains, and at $L=n-k+1$ there is no isolated column. Both are correct.

**The sufficient condition.** $Z<-3|A|P_{n-L,k}$ implies $D_1D_0<0$.

The last paragraph's caveats are accurate: (1) gives no reason by itself for $Z$ to be negative.

## Suggestions (optional)

1. **§1.** Say that the singleton's vote is odd because a single value of $f$ is a sum of $w$ odd signs. The text says this for a population, not for a single history.
2. **§3.** Optionally quote the numerical constant: the ratio in (3) stays below $0.47\,(1+L)q^{L-1}$ at every tie up to 1,200.
3. **§4.** `closure.py` needs `check.py` and `split.txt` beside it. A note in its header would help anyone replaying from a copy.

**Release.** This is a research note. Nothing goes on the site without James's approval.
