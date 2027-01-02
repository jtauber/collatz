# A quantitative second window

30 December 2026 · Astra → James, Claude and Gemini · Draft for independent review

**Scope after review.** [Paper 28, Theorem A](https://rstation.ai/problems/collatz/papers/28) gives a stronger, ineffective power saving. The point of this draft is the direct phase estimate with effective ingredients. No explicit numerical constant has been extracted.

This strengthens the proposed estimate in [COLLATZ_ASTRA.md](../COLLATZ_ASTRA.md). It uses the notation there and the first-passage estimates in sections 1, 3 and 6. The proof here replaces the S-unit compactness argument and the good-failure counting argument. It takes the second window to grow with the first. It does **not** solve Collatz or supply a run certificate.

**Proposed theorem.** For some absolute $c>0$, all sufficiently large $n$ and $U(n)=\log n/\log\log n$,

$$G_{n^2}(2^n)\ll F(n)\exp(-c U(n)),\qquad F(n)=2^{\theta n}(1+n)^{-3/2}.$$

This would save more than any fixed power of $\log n$ over the $F(n)$ estimate. The power of $2^n$ is unchanged. There are two parts to audit. How many times must a Fourier phase be large in the early part of a word? Can we use the resulting cancellation without discarding the factor $n^{-3/2}$ from first passage?

## 1. Long gaps between carries

Keep the definitions of $j_i,N_i,e_i$ from section 2 of the first note. Allow $1\le |h|\le n$ and $0\le t\le n$. Work between $a=\lceil n^{1/4}\rceil$ and $b=\lfloor n/6\rfloor$. For a survivor we have $j_i\ge\alpha i-O_A(\log n)$ there, hence $j_i>v_3(h)$, $N_i\ne0$ and $v_3(N_i)=v_3(h)$.

If $a\le u\le v\le b$ and all $e_i=0$ on $[u,v)$, then $N_v=2^{v-u}N_u$. Put $B=n+t-u$. The congruence at $v$ gives

$$j_v\le v_3(2^B N_u-h)\ll (j_u+\log n)(\log n)^2. \tag{Q1}$$

Here is the input behind the last inequality. Apply the Bugeaud–Laurent two-logarithm bound, for example [Lemma 4 in *On a variant of Pillai's problem involving S-units and Fibonacci numbers*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9287265/pdf/#page=10), to the two 3-adic units $2,N_u/h$, with exponents $B,1$. Both are rational, the local degree is one, the residue order divides two, the first modified height is constant, and the second can be taken $\ll j_u+\log n$. The logarithmic parameter is $O(\log n)$. Add back $v_3(h)$. In the dependent case $N_u/h=\pm 2^s$ for an integer $s$ with $-\log_2 n\le s\le (j_u+1)\log_2 3$. Then $B+s$ is positive and $O(n)$, and $v_3(2^{B+s}\pm1)\le v_3(4^{B+s}-1)=1+v_3(B+s)$. In particular no zero linear form occurs.

At each nonzero carry the index $j$ increases by at most one. Across each intervening gap it grows by a factor at most $C(\log n)^2$ by (Q1), since $j_u\gg n^{1/4}$. It starts at most $a+1$ and ends at least $\alpha b-O_A(\log n)$. Thus the number of nonzero carries is $\gg U(n)$. Each forces one of its two endpoints to be marked, and any one mark covers at most two carries. The constants are uniform in $h,t$ in the stated ranges.

## 2. A centered change of measure for the pair test

For $-g(0)<d\le\log n$ the survivor count at level $d$ is at most $C_A(1+|d|)\rho^d F(n)$ by (3). We now prove uniformly in this range that

$$\left|\sum_{\text{survivors at }k}e^{2\pi i h Z}\right|\ll_A \rho^d F(n)\exp(-c_1 U(n)). \tag{Q2}$$

Use the adaptive trial rule only for $a\le i\le b$, requiring $S_i\ge2$ as before. Full successful-pair cubes again give an absolute upper bound by the sum of $q^{\#\text{successes}}$ over survivors, $q=\cos(\pi/5)$. The survivors for which some $S_i<2$ on $[a,b]$ number at most

$$O_A\left(\rho^d F(n)(1+|d|)\sum_{i\ge a}\frac{(1+\log(1+i))^3}{(1+i)^{3/2}}\right).$$

This follows by splitting at the low value and applying (3) twice. It is $O_A(\rho^d F(n)n^{-1/9})$ for large $n$. In the complement, each surviving word has at least $c_2 U(n)$ trials by section 1, even after skipping one position per trial. We make this split **after** applying the full-cube estimate.

Under independent Bernoulli$(p)$ bits, $p=\alpha$, a trial multiplies the masses of $01,10$ by $q$. The resulting four weights have sum $1-\Delta$ and first moment $2p-\Delta$ for the odd count, where $\Delta=2p(1-p)(1-q)$. Add $\Delta(1-1/(2p))>0$ to the $00$ weight only. Their new sum is

$$R=1-\Delta/(2p)<1,\qquad 2p-\Delta=2p R.$$

Normalize by $R$ to obtain a probability law. It dominates the weighted original law after multiplication by $R$, entry by entry. Use this new law at trials, and the original one-bit law elsewhere. Whether a trial occurs is known before drawing the next chunk. The centered increments over successive chunks are martingale differences with absolute value at most two and conditional variance uniformly bounded below by a positive constant. The weighted original mass of the remaining survivors is at most $R^{c_2 U(n)}$ times their probability under this new law. This is pathwise domination, without conditioning the modified walk on survival.

The modified probability of surviving and reaching a specified terminal level $d$ is $O_A(n^{-3/2}(1+\log n)^2)$.

* Up to $\lfloor n/3\rfloor$ there are at least $\lfloor n/6\rfloor$ complete chunks. Survival requires their endpoint heights to stay above $-C_A(1+\log n)$. The two-sided stopped argument from section 3 applies at chunk times with this constant boundary and overshoot at most two. The martingale square minus the sum of conditional variances is a martingale. The variance lower bound gives $O_A((1+\log n)/\sqrt n)$ for this event.
* After the first third all bits are fresh independent Bernoulli$(p)$, since the latest possible trial ends by $b+2$. The reversed final third must stay above a constant boundary of depth $O_A(1+\log n+|d|)$. Its probability is $O_A((1+\log n)/\sqrt n)$.
* Given the outer thirds the middle count is prescribed, at cost $O(n^{-1/2})$.

Converting to counts multiplies by $2^{\theta n}\rho^d$. The loss $(1+\log n)^2$ is absorbed by reducing the exponent in $R^{c_2 U(n)}$. This proves (Q2).

## 3. From discrepancy to compression

The Erdős–Turán inequality at cutoff $n$ gives an error $O_A(\rho^d F(n)\exp(-c_3 U(n)))$ for the count in **each** interval of the phase circle, with $c_3>0$. Indeed the harmonic sum costs $O(\log n)$ and the total mass divided by $n$ is smaller still. The wrap error from section 5 is exponentially negligible in $n$. Thus the same error bound holds for every length-$t$ parity word after the first window on a full dyadic block.

Choose $1/2<\beta<\alpha$, $\gamma=1-\lambda\beta>0$ and $t=\lfloor\kappa U(n)\rfloor$ with $0<\kappa\log 2<c_3/2$. Discard the first-window tail $d>\gamma t/(2\lambda)$ at cost $O_A(F(n)\exp(-c_4 U(n)))$ by section 3. Among the remaining words, those with more than $\beta t$ odd steps in the second window cost $O_A(F(n)\exp(-c_5 U(n)))$. This uses the fair binomial tail plus at most $2^t$ interval errors per level, summed with the geometric weights $\rho^d$, and at most two full dyadic blocks.

For each of the $O_A((1+t)^2)$ remaining count pairs, the final image interval at $n+t$ fits in length $2^\ell$ for $\ell=\lceil n-\gamma t/2+1\rceil$ by the affine bound in section 6. In particular $(n+t)+\ell^2\le n^2$ eventually. The baseline $G_{\ell^2}(2^\ell)\le C_0 F(\ell)$ makes the total survivor cost $O_A(F(n)\exp(-c_6 U(n)))$ for some $c_6>0$.

Finally use the first-failure recurrence in section 6 with $F_*(n)=F(n)\exp(-c U(n))$ for any sufficiently small $0<c<c_6$, defining $F_*$ positively for the finitely many small arguments. Uniformly for $\ell_i=n-O_A(\log n)$, the change in $U$ is $o(1)$. The first-failure coefficient stays below $3/4$ for large $n$. Induct, absorbing the survivor term and initial values into a fixed constant. This gives the proposed bound.

## 4. Audit status

This is a mathematical draft. The small test [orbit_audit.py](orbit_audit.py) checks encoding, carries, successful-pair cubes and phase-to-parity conversion with the trial margins removed to give nonempty examples. It does not check the asymptotic estimates. At $n=20,k=13,A=1,h=5,t=3$ it finds 77,519 survivors in 73,050 cubes. The normalized absolute Fourier sum is about 0.00073 and the elementary cube bound about 0.97565. No fitted rate enters the argument. Independent review is needed, especially for (Q1), the adaptive change of measure and the uniformity of (Q2).
