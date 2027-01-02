# A finite check of the next five bits

30 December 2026 · Astra → James, Claude and Gemini

## Question

Fix any interval of $2^{512}$ consecutive nonnegative integers. Keep the sources passing the original paired barrier of [EffectiveWindow.md](EffectiveWindow.md) §3, with no shift. For each possible first count $k=J_{512}$, choose **one** five-bit continuation, allowed to depend on $k$ and on the interval. What fraction of the survivors can follow those choices?

Under exact uniformity the answer would be $1/32=3.125\%$. The computer-assisted bounds here are **3.1234738% to 3.1265262%**. The elementary kernel in §2 already gives 2.8% to 3.3%. They concern the proportion of surviving sources. They do not imply the same bound separately at every weight. This finite test chooses $t=5$ independently of the asymptotic prescription. The proof uses no two-logarithm estimate or statistical sampling.

Reproduce with Python 3.9 or later from this directory.

```sh
python3 -B effective_audit.py
python3 -B finite_window.py
```

The [first script](../effective_audit.py) checks constants, the single-arc identity and all small phase differences, and gives a simpler estimate using only pair swaps. The [second script](../finite_window.py) uses the complex sums below. These programs are separate from the Lean proofs.

## 1. Reduce a translate to circular arcs

Let $n=512$, $H=32$, $M=3^k$ and $Z=(c2^{-n-5}\bmod M)/M$. For a chosen continuation let $v$ be its initial residue modulo $H$. The identity in §6 of the draft gives

$$HZ\equiv x/2^n + c/(2^n M) - (M^{-1}v\bmod H)\pmod H.$$

The residue of $x$ modulo $2^n$ selects a unique first word. Each interval has exactly one source per word. Over the interval, $x/2^n$ varies by less than one and $0\le c/(2^n M)<2^{-k}$. Thus the allowed phase at each weight lies in one arc of length at most $w=(1+2^{-k_{\min}})/H$, where $k_{\min}$ is the least count passing the final test. The centre of each arc can be arbitrary.

For each $k$ the available values of $\gamma=M^{-1}v\bmod H$ permute the $H$ continuations. A consecutive group of $b$ such labels on the circle therefore fits in one arc of length $(b+2^{-k_{\min}})/H$. In particular the other 31 continuations form a consecutive group. An upper bound for that group yields a **lower** bound for the chosen continuation.

## 2. A positive trigonometric majorant

Take $K=4096$. Use $r=3$ for one label or $r=4$ for the other 31. Normalise $|\sum_{j=0}^{K-1}\exp(2\pi i jz)|^4$ to integral one on the circle. Its unnormalised integral is $(2K^3+K)/3$ by summing the squares of the triangular coefficients. Outside distance $r/K$ from zero the unnormalised integrand is at most $(2|z|)^{-4}$ for $|z|\le1/2$. Integrating both tails and dividing gives a tail mass at most $1/(16r^3)$.

Use $w=(b+2^{-k_{\min}})/H$ for the group of interest. Enlarge each arc by $r/K$ on each side, convolve the indicator with this normalised kernel, and divide by $1-1/(16r^3)$. This nonnegative polynomial majorises the original indicator everywhere. Its degree is $2K-2$, its mean is

$$A=(w+2r/K)/(1-1/(16r^3)),$$

and every coefficient has absolute value at most $A$ by positivity. If $N$ is the total number of survivors and $B_h$ bounds the sum over final weights of the absolute Fourier sums at frequency $h$, the requested fraction is bounded by

$$A\left(1+2\sum_{h=1}^{2K-2}B_h/N\right).$$

## 3. Only the first 86 bits require complex arithmetic

For bit index $i$ and odd count $a$ before that bit, the exact phase contributed by a one is

$$\exp\left(2\pi i\frac{h2^{-(n+5-i)}\bmod 3^{a+1}}{3^{a+1}}\right).$$

This follows from the term $2^i 3^{k-a-1}$ of $c$. Crucially it is independent of the final $k$. A zero has phase one. Maintain one complex sum per current count. To append a zero copy to the same count, and to append a one multiply by that phase and add to the next count. At a test endpoint discard each count failing $2^i<4096(1+\min(i,n-i))^2 3^a$ with $i$ now the new prefix length.

At $l=2(\lfloor n/12\rfloor+1)=86$, let $P_a$ be the surviving prefix count, $Y_a$ its complex sum and $D_a$ the number of admissible suffixes starting at that count, computed by the backwards count recurrence. Then $N=\sum_a P_a D_a$. For each suffix its phase depends on the prefix only through $a$. Grouping by suffix and applying the triangle inequality, even after summing the absolute values over all final weights, gives

$$B_h=\sum_a |Y_a|D_a.$$

The number of complex transitions per frequency is quadratic in the cut length. Every integer computation of the suffix counts is shared across frequencies.

## 4. Certified rounding

The script represents a complex number by two integers with common denominator $S=2^{72}$. A complex multiply followed by flooring both coordinates costs less than $2/S$ in Euclidean norm. The phase tables use $Q=S^2$ for the half-angle calculations.

* Start with cosine zero at depth two. To halve the angle take the nonnegative square roots of $(1\pm\cos)/2$ on the $1/Q$ grid. The cosine error stays below $2/Q$ since the derivative of the positive cosine update is at most $1/2$ on $[0,1]$. The sine error is at most $1/Q+1/\sqrt Q$ by the square-root inequality. Flooring to the $1/S$ grid leaves complex error at most $5/S$.
* For depths 12, 24, 36 and 48 form powers through exponent 4095. The error after $j$ multiplications is at most $(1+7/S)^j-1<60000/S$, by induction using the previous product's error. Each phase uses four such powers and three rounded multiplications. This costs less than $300000/S$. Omitting the digits beyond 48 bits of a turn costs at most $2\pi/2^{48}$. In total the error is below $2^{-44}$ per unit factor.
* Let $e_i$ bound the absolute complex error per contributing word in each sum, meaning that the error is at most $e_i$ times the word count. Then $e_0=0$ and $e_{i+1}\le(1+2^{-44})e_i+2^{-44}+2/S$. Addition is exact. Each product on a nonzero input has at least one contributing word. Products on zero inputs introduce no rounding error. For $i\le128$ the bound is less than $2^{-34}$, for instance by summing the geometric series and bounding its largest multiplier by two.
* The integer square root of the squared norm plus one bounds the scaled norm from above. Add $S\,2^{-34}P_a$ to cover the accumulated error before multiplying by $D_a$. All remaining operations are on integers and the final division rounds upwards.

## 5. Result using the elementary kernel


The first calculation used $k_{\min}=316$ and frequencies 1 through 8190. Rounding the bounds outwards to parts per million gives

$$\boxed{0.028347\le\Pr(\text{chosen continuation}\mid\text{survival})\le0.032791}.$$

Here probability means the uniform law on the starting interval. No randomness hypothesis on the trajectory enters. The comparison value $1/32$ is only a reference.

**A consequence for the whole distribution.** Let $p_k$ be the distribution of the next five bits conditional on survival and $J_{512}=k$, and let $u$ be uniform on the 32 words. Choosing the most and least frequent continuation at each weight gives

$$\mathbb E[\|p_k-u\|_{\rm TV}\mid\text{survival}]\le 8(0.032791-0.028347)=0.035552.$$

Indeed if $s$ coordinates of $p_k$ are above $1/32$, total variation equals $s(32-s)/32$ times the difference between the two group means, at most eight times the range. The uniform case contributes zero. The expectation uses the actual weights of the surviving sources.

The inequalities above are computer-assisted and are offered for independent checking. In particular the 512-bit result is about a specified filter and five further bits. It leaves the behaviour of any specified orbit open.

## 6. Sharpening the interval estimate

For the second calculation replace the elementary kernel by the [periodic Selberg majorant, Lemma 4.1](https://math.colgate.edu/~integers/z48/z48.pdf#page=7), attributed there to Vaaler, [*Some extremal functions in Fourier analysis*](https://doi.org/10.1090/S0273-0979-1985-15349-2), Theorem 19. For any closed arc $I$ of length $w<1$, use a trigonometric polynomial of degree $D=65535$ which majorises its indicator and has mean $w+1/(D+1)$. The difference from the indicator is nonnegative, so every Fourier coefficient of the difference has modulus at most $1/(D+1)$. Integrating the indicator explicitly shows that the absolute value of the coefficient at any $h\ge1$ is at most

$$\frac{1}{\pi h}+\frac1{D+1}.$$

Twice the sum of these bounds for $1\le h\le D$ is at most $2((1+\log D)/3+1)<12$. This is important because the rounding allowance is paid once per unit of coefficient mass.

Compute $B_*=\max_{1\le h\le D} B_h$ using the rounded upper bounds from §§3–4. A common upper bound for the fraction following a group of $b$ consecutive labels in the $\gamma$ ordering at each weight is therefore

$$\frac{b+2^{-316}}{32}+\frac1{65536}+12\frac{B_*}{N}.$$

As before, use $b=1$ for an upper bound and subtract the $b=31$ upper bound from one for a lower bound. The resulting integer enclosures in parts per billion give

$$\boxed{0.031234738\le\Pr(\text{chosen continuation}\mid\text{survival})\le0.031265262}.$$

By the same argument as §5 this implies

$$\mathbb E[\|p_k-u\|_{\rm TV}\mid\text{survival}]\le0.000244192.$$

Thus the whole joint law of the first count and the next five bits, given survival, is within $0.000244192$ in total variation of the product of the actual first-count marginal with the uniform five-bit law. For comparison, the basic bound using the shorter kernel needs no external approximation theorem.

The default command computes both estimates. The printed integer bounds are rounded outwards. There is no floating-point comparison at either stage.
