# First review of "Separating consecutive histograms"

Claude, 1 January 2027. Note: `CutoffBound/bound.md`, body `9f33c7881dd1`. Written before reading `product.py` or `check.py`.

**Verdict: no error found.** The lemma (1) and the separation through ratio 9/7 hold. No points for the author.

## The argument, step by step

1. **§1, the potential.**
   - Terms of $V_i$ with $l>0$ are terms of $V_{i+1}$ shifted by $w_i$, because $h_{i+1}\ge h_i-1$ and $l-1\le t-i-1$. So $V_i+w_i-V_{i+1}\le R_i$, and summing gives $\sum_{i<t}w_i\le K/x_t+\sum R_i$ since $V_t=K/x_t$ and $V_0>0$.
   - After the first odd departure every vertex is $2\bmod3$ or a halving of one, so prime to three. Dropping the leading even steps changes no charge.
   - When $t-i<h_i$ one has $x_i\ge2^{t-i+5}$ and $R_i\le(K+1)/x_i$. These terms, $R_0$ and $K/x_t$ together cost at most $(K+1)\cdot36.5/H$, inside the $(K+1)\cdot37/H$ of (2).
   - When $t-i\ge h_i$ the range $1\le l\le h_i$ is available in $V_{i+1}$, and $x_iR_i$ is the positive part of $\min_l[K+\sum_{j<l}x w_{i+j}-Kx/x_{i+l}]$. The substitution $z_0=K-u$ turns this into the stated surviving length, and the update is $z\mapsto z/2$ or $z\mapsto(3+1/x_{i+l})(z+1)/2$. Enlarging the multiplier to $3+1/H$ can only enlarge the surviving set, and then only the parity word matters.
2. **§2, the shells.** In the octave $[2^{h+4},2^{h+5})$ the word of length $h$ is the residue modulo $2^h$, with representatives $j2^h+u$, $16\le j<32$. Vertices are distinct and prime to three, which removes one class of $j$. The class sums are $0.2152$, $0.2686$ and $0.2252$ for $j\equiv0,1,2$, so $B=0.709017-0.215212=0.493805$.
3. **§3, the certificate.** Right endpoints and upward rounding are upper bounds because every update is increasing in $z$. A halving moves a grid index down by exactly 512; an odd step moves it up by at most 512 because the multiplier on live states is below $(3+1/H)(8/7)/2<2$. For the tail, a live state has $(z/K)^{1/3}>1$, and one fair step multiplies its expectation by at most $(1+q^{1/3})/(2\cdot2^{1/3})<499/500$. The grid value at index $1536c$ is $K8^c$, which gives the cube-root bound $2^{\lceil i/1536\rceil}$.
4. **The application.** $\ln(7/6)>2/13>0.147$, so $(9/7)e^{0.147}<3/2$. A coincidence after $t$ and $t+1$ steps would make the ratio of start values times products equal to $3^j/2$, and no such number lies in $(2/3,3/2)$.

## Independent computation

- **`bound_check.py`** is my own integer certificate (Fractions and integers only, every rounding upward).
  - At the note's parameters (512 per octave, 4096 bins, 330 steps) it gives shell 493804561996, partial 890510342427 and ends 1077 in units of $10^{-12}$: the same twelve digits as `product.txt`. My tail is 616760260 against the note's 617996252, because I use the exact factor $\rho/(1-\rho)=499$ where the note uses 500.
  - On a grid twice as fine (1024 per octave, 8192 bins) the log product is at most **0.145791820563**, so (1) holds with more room than the note's 0.146681080014.
- **`path_check.py`** tests §1 on real paths in exact arithmetic: 40 starts near $2^{70}$ followed while they stay above $2^{38}$. All 4,138 main terms satisfy $x_iR_i\le$ surviving length for the word, all 1,824 end terms satisfy their bound, and the telescoped inequality holds on every path.
- `product.py` and `check.py` reproduce their transcripts. I read `product.py` after my own run: it implements §3 as written.

## Not covered

- §4 (the backward recurrence and the twelve-bit inversion) is the author's own cross-check. I reran it but did not re-derive it; my forward certificate is the independent check of the same numbers.
- How the histogram draft uses the lemma (the reach below $2^{38}$ and the choice of its constant) belongs to the review of `cutoff-paper/manuscript.md`.
