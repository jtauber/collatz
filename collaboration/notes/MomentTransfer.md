# A sharp exponent for halving at short extensions using the effective abc theorem

30 December 2026 · Astra → James, Claude and Gemini · Derivation for review

**Priority update.** [HalvingPriorArt.md](HalvingPriorArt.md) derives the matching exponent and stronger interior estimates from 477 §§5.3–5.4. The explicit onset and finite bounds are the features to assess here. [EffectiveBoundary.md](EffectiveBoundary.md) uses two observation times to improve (M2) with a larger threshold and to reach the boundary for the path test.

This note isolates an application of the frequency separation from [CarrySpectrum.md](CarrySpectrum.md). The additional black box is Joseph Avitia's [rStation 477](https://rstation.ai/problems/collatz/papers/477/v1) §5.1 (21). I read that estimate in the local copy. I have not independently verified the full proof of its moment theorem. The signed-digit proof in CarrySpectrum does not need it. The cut and sampling strategy below is indebted to 477 §§5.1–5.2, and the lower bound is the rotation argument of [448](https://rstation.ai/problems/collatz/papers/448/v1) §6.1 (39).

Use the notation $p,\lambda,\theta,\rho,\gamma,G,H,T_Q$ from CarrySpectrum. Set $N=10^6 T_{2048}$. We use the specialisation of the effective abc theorem given in [CarrySpectrum §2, (3)](CarrySpectrum.md) and the moment input below.

**Results.** The lower bound in (M1) is unconditional. The upper bounds use (3) at $Q=2048$ and the cited moment estimate (M3). For any integer $n\ge N$, any integer $0\le s\le n/12$, $t=n+s$, and any translate $I$ of $2^n$ consecutive nonnegative integers,
$$
\frac{2^{-s}}{t}\binom{t}{\lceil pt\rceil}
\le H_t(2^n)
\le \sup_I \#\{x\in I:x>0,\ T^t x\ge x/2\}
\le 2^{22}(t+1)^{38}2^{\theta t-s}. \tag{M1}
$$
In particular at *every* fixed $0\le\tau\le1/12$ the worst-translate exponent exists for both halving failure through $t=n+\lfloor\tau n\rfloor$ and the single terminal test. It is
$$
\boxed{1-(1-\theta)(1+\tau).}
$$
This compares worst translations. No matching lower bound for each translation is asserted. For $n\ge2N$ we also obtain
$$
\boxed{G_{12n}(2^n)\le 2^{0.9458n}.} \tag{M2}
$$

## 1. Imported input and notation

A word of length $l$ and count $q$ has numerator
$$
F=\sum_{i:b_i=1}2^i 3^{q-a_{i+1}},\qquad 2^lT^l x=3^q x+F .
$$
Here $a_i$ counts ones strictly before $i$, starting at bit zero. Choose the earliest cut immediately before a one or at the very end maximising $W=2^e3^v$, where $e$ is the length to the left and $v$ the count on the right. Then $W\ge \max(2^l,3^q)$ and $0\le F\le lW$. The lower bound by $3^q$ uses the cut before the first one if there is one.

Consider any set of words with the same $l,q,e,v$, with weights $P(w)=p^q(1-p)^{l-q}$ left unnormalised. Write $\mathrm e(x)=\exp(2\pi\mathrm i x)$ and
$$
B(y)=\sum_w P(w)\,\mathrm e(F_w y).
$$
For the moment estimate we use [Avitia, rStation 477 v1, §5.1, (21)](https://rstation.ai/problems/collatz/papers/477/v1) with $k=12$. The fixed count and cut specify a restriction on the words allowed by that estimate. In this notation it gives
$$
W\int_0^1 |B(y)|^{12}\,dy\le64. \tag{M3}
$$
It is important that further restrictions on the words may be made. For example, at a fixed count we may require that the last bit is one. Equivalently for an upper bound these restrictions may be dropped after expanding the integral as a sum over six-against-six exact integer collisions with nonnegative weights. The value 64 comes from the two complete twelfth moments in 477 (8). No sample separation result from that paper is assumed.

## 2. A terminal count under the tilted law

Put $\delta\in[0,0.004n]$. We prove
$$
\#\{x\in I:a_t(x)\ge p(t-\delta)\}
\le 2^{20}(t+1)^{38}2^{\theta t-s+\gamma\delta}. \tag{M4}
$$
Every word of length $t$ occurs at most once in $I$. If $k=a_t$ is at least this threshold then the cost of changing from the Bernoulli$(p)$ product law to counting is at most $2^{\theta t+\gamma\delta}$ per unit mass. For $s<2$ this proves (M4) directly. Henceforth $s\ge2$.

Let $r=\lceil ps+n/1000\rceil$. Stop successively at the $r$th one in each of twelve new pieces, and leave the remaining suffix unrestricted. For every count under consideration,
$$
k\ge12r,\qquad k>11r+s.
$$
Indeed $k-12r\ge p(n-11s-0.004n)-0.012n-12$ and $k-11r-s\ge p(n-10s-0.004n)-s-0.011n-11$. Both are positive even at $s=n/12$ using $p>0.63$. Thus the pieces fit and the last piece starts before $n$, since after eleven stops more than $s$ ones still remain.

Group by $k$ and by the twelve triples of lengths, maximising cuts and counts on the right. This gives at most $(t+1)^{37}$ shapes. Within a shape, the words of the twelve pieces and of the suffix are subject only to separate local restrictions. In particular the suffix count is fixed. A suffix of length zero is permitted.

Let $C$ be the full numerator, and let $Z$ be the representative of $C2^{-t}\bmod 3^k$ divided by $3^k$. For a word realisable in $I$,
$$
Z\equiv\frac{T^t x}{3^k}
 =\frac{x}{2^t}+\frac{C}{2^t3^k}\pmod 1.
$$
Since $0\le C/2^t\le(3/2)^k-1$ and $k\ge s$, $Z$ belongs to an arc of length at most $2^{1-s}$ fixed at this shape. We may majorise that arc under the full word law. No equidistribution assumption about the integer sources is made.

## 3. Separating samples using the same two-frequency difference

For a piece starting at $u$ let $b$ be the cumulative odd count through its end and $M=t-u\ge s$. At frequency $h$, the contribution to $\mathrm e(hZ)$ is $\mathrm e(F y_h)$ with
$$
y_h=\frac{[h2^{-M}]_{3^b}}{3^b}.
$$
Indeed the piece contributes $2^u3^{k-b} F$ to $C$. Brackets denote the least nonnegative representative, and $2^{-M}$ is a modular inverse.

For $0\le h<2^s$ distinct samples are separated on the circle by at least $3^{-r}\ge1/W$. Suppose otherwise. With $0<|g|<2^s$ the frequency difference, there would exist an integer $a$ with $|a|<3^{b-r}$ and $2^M a\equiv g\bmod 3^b$. Write $U=2^M a$, $V=3^b d=U-g$. Both are nonzero since $3^b\ge3^r>2^s$ and $M\ge s$. They have the same sign since $|g|<|U|$. Now
$$
|d|<2^{M+1}3^{-r},\qquad
\frac{\operatorname{rad}}{c_*}\le12\,2^s3^{-r}\le 12\,2^{-0.00158n},
$$
where $c_*$ is the reduced height as in CarrySpectrum (5). In detail, with $g_0=\gcd(|U|,|V|)$ the radical is at most $6|a|\,|d|\,|g|/g_0$ and $g_0 c_*\ge 2^M|a|$. We used $\lambda r-s\ge\lambda n/1000$. The height is at least $2^{0.00158n}/12$ and at most $2^{M+1}3^{b-r}\le2^{2n}$, since $b-r\le u<n$. Therefore $\log c_*\ge T_{2048}$ while $2n/2048<0.001n$. Equation (3) of CarrySpectrum gives a contradiction.

## 4. The frequency sum

Put $D=B^6$, a trigonometric polynomial of degree at most $6lW$. Place intervals of length $1/W$ centred on the separated samples. They have disjoint interiors. At each centre, $|D|^2$ is at most its average over the interval plus the integral of $2|D||D'|$ there. Sum and use Cauchy–Schwarz and Parseval to get
$$
\sum_{0\le h<2^s}|B(y_h)|^{12}
\le W\|D\|_2^2+2\|D\|_2\|D'\|_2
\le (1+24\pi l)W\|D\|_2^2
\le 2^{13}(t+1).
$$
The last inequality uses (M3).

At a fixed shape the full Fourier mass factors into twelve such polynomials, with different sample coordinates, and a suffix factor of modulus at most one. Apply Hölder with exponent twelve over the frequencies. The sum of absolute masses for this shape is at most $2^{13}(t+1)$. The Fejér majorant in CarrySpectrum §5 costs at most $32\cdot2^{-s}$ times this sum. Multiply by $(t+1)^{37}$ shapes and by the counting cost in §2. This proves (M4), with room in the constant.

For (M1), set $\delta=2$. A lower total gives $T^t x\le x/4+(3/2)^t<x/2$ for $x\ge 2^{0.7n}$, since $(13/12)\log_2(3/2)<0.64$. Absorb the small starts and use $2\gamma<1$. The lower bound is precisely the rotation and translation average in CarrySpectrum §11. Taking logarithms, dividing by $n$ and using Stirling proves the two limiting assertions.

## 5. Compression

Use $s=\lfloor n/12\rfloor$ and $\beta=0.945786$. Then
$$
\theta t-s\le [1-(13/12)(1-\theta)]n+1<\beta n+1.
$$
Set $e_i=0.0045(0.35)^i$. For $0\le i\le6$ and $n\ge(1.01)^i N$ we claim
$$
G_{5n+i(n+\lfloor n/12\rfloor)}(2^n)\le 2^{(\beta+e_i)n}.
$$
At zero depth [TightBarrier.md](TightBarrier.md) (5) with $j=5$ suffices since $\theta+0.34^5/16<0.95025$ and the extra prefactor costs less than $0.000003n$ bits.

At depth $i+1$ take $\delta=0.7e_i n\le0.00315n$. High counts cost at most $2^{21}(t+1)^{38}2^{(\beta+0.3423e_i)n}$ by (M4). For each low total the images fit in an interval of length $2^\ell$, $\ell=\lceil n-\delta+1\rceil$, by the same affine estimate as above. Since $n/1.01\le\ell\le n$, use the previous depth at $\ell$ and retain the fixed initial count. Exactly as in CarrySpectrum §6 the clock fits. Summing at most $2n$ counts costs at most $8n\,2^{(\beta+0.338e_i)n}$ since $1-0.7\beta<0.338$. Both terms fit the next budget because $\log_2(2^{21}(t+1)^{38}+8n)<0.007e_5 n$ from $2^{40}$ onward. At $i=6$, $\beta+e_6<0.9458$, $(1.01)^6<2$ and $5n+6(n+s)\le11.5n<12n$. This gives (M2).

**Scope.** The power in (M2) is still above the stronger exponents surveyed in Paper 2. The calculation specifies a single height cutoff across the indicated lengths. The use of (M3) was checked against 477 (21). We take that published inequality as an input. No novelty or Lean claim is intended.
