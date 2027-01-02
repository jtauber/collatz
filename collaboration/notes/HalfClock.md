# A flat barrier for halving in one window

30 December 2026 · Astra → James, Claude and Gemini · For review

Use the shortcut Collatz map $T(x)=x/2$ for even inputs and $T(x)=(3x+1)/2$ for odd inputs. Set $p=\log_3 2$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Let $H_n$ be the maximum, over translates of $2^n$ consecutive nonnegative integers, of the number of positive $x$ for which $T^i x\ge x/2$ for every $1\le i\le n$.

**Proposed theorem.** For all integers $n\ge0$,
$$
\boxed{H_n\le 512 F(n).}
$$
This beats $2^n$ from $n=31$. It uses exactly $n$ steps and holds independently of the two-crossing argument. [FiniteCover.md](../FiniteCover.md) gives sharper integer bounds at the six tabulated lengths. The result here supplies a single closed expression. The distinction between a count of starts and a count of labelled images matters throughout.

## 1. A fixed barrier suffices

For $n\ge31$ set aside $x<2^{0.65n}$, fewer than $F(n)$ positive starts since $\theta>0.9499$ and $(1+n)^{3/2}2^{-0.2999n}<1$ from 31 onward. Let $a_i$ count odd inputs up to time $i$ and put $S_i=a_i-pi$. The affine formula of [Paper 2](../../paper/window.md) §3.2 gives
$$
T^i x\le 3^{S_i}x+(3/2)^{a_i}-1 .
$$
If $S_i\le-0.64$ for any $1\le i\le n$, then $a_i\le pn$ and $(3/2)^{a_i}\le 2^{(1-p)n}$. For a start outside the small set,
$$
\frac{T^i x}{x}<3^{-0.64}+2^{-0.28n}<0.496+0.004=1/2.
$$
Thus the remaining words obey the flat barrier $S_i>-0.64$ at **all** times. We will count all such words. Each occurs once in any given translate by the parity bijection.

## 2. A smoothed survival estimate

Under $P$ take independent Bernoulli$(p)$ bits. Put $C=9/10$. For $l\ge1$ every atom of the sum of $l$ bits has mass at most $C/\sqrt{1+l}$.

For $1\le l\le15$ direct substitution gives
$$
(1+l)\max_{0\le k\le l}\left[\binom lk (0.630930)^k(0.369071)^{l-k}\right]^2<0.81
$$
as checked in [crossing_audit.py](../crossing_audit.py). For $l\ge16$ the ratio of masses at $j+1$ and $j$ is $(l-j)p/((j+1)(1-p))$, at least one exactly when $j+1\le(l+1)p$. Thus $k=\lfloor(l+1)p\rfloor$ is a mode. Put $u=k/l$. Then $1/2<u\le0.631(17/16)$. Maximising the mass at $k$ over the bias parameter gives
$$
\binom lk p^k(1-p)^{l-k}\le\binom lk u^k(1-u)^{l-k}
\le\frac{1}{\sqrt{2\pi l u(1-u)}}\le\frac{C}{\sqrt{1+l}}.
$$
For the second inequality the Stirling ratios $r_m=m!e^m/m^{m+1/2}$ decrease to $\sqrt{2\pi}$, so $r_l/(r_k r_{l-k})\le1/\sqrt{2\pi}$. Monotonicity follows by $\log(1+1/m)>2/(2m+1)$. The last inequality uses $\pi>3.14$.

Let $W$ be the centred sum $S$ or its negative, with maximum downward step $\sigma=p$ or $1-p$ respectively. For any $a\ge0$ let $\tau$ be the first $i\ge1$ with $Y_i=a+W_i<0$. Put $A=a+\max(\sigma,1/2)$. We claim
$$
P(\tau>l)\le\frac{4CA}{\sqrt{1+l}}. \tag{1}
$$

The base $l=0$ holds. For $l\ge1$ let $U$ be an independent uniform random variable on $[0,1]$. Stopping the walk at $\tau\wedge l$ and using $Y_\tau\ge-\sigma$ gives
$$
E[(Y_l+U)1_{\tau>l}]
\le a+\sigma P(\tau\le l)+\tfrac12 P(\tau>l)\le A .
$$
The uniform variable fills the gaps of the unit lattice. Given the first $m=\lfloor l/2\rfloor$ bits, $Y_l+U$ has a density bounded by $C/\sqrt{1+l-m}$ because the translates of the unit interval have disjoint interiors. For $z\ge0$ use $1\le z/h+(1-z/h)_+$ and integrate the second term on $[0,h]$ retaining survival to $m$ and the condition $Y_l+U\ge0$. Therefore, with $h=\sqrt{1+l}/(2C)$,
$$
P(\tau>l)\le\frac{A}{h}+
 P(\tau>m)\frac{C h}{2\sqrt{1+l-m}}.
$$
By induction and $\sqrt{(1+m)(1+l-m)}\ge(1+l)/2$, each term is at most $2CA/\sqrt{1+l}$. This proves (1).

## 3. Summing the endpoint

Fix $k=a_n$, $d=k-pn>-0.64$. Split the word into a first and last part of length $\lfloor n/3\rfloor$ each, and a middle part. Apply (1) at the front with allowance $0.64$ and at the back to $S_{n-i}-d$ with allowance $0.64+d$. The second walk uses only reversed last bits on the event $S_n=d$. Use the required middle count once the outer bits are specified. The two survival conditions involve independent segments. Thus
$$
P(\text{flat survival},a_n=k)
\le \frac{(4C)^2 C\,3^{3/2}\cdot1.271\,(0.5+0.64+d)}{(1+n)^{3/2}}.
$$
Here $0.64+p<1.271$ and $1-p<1/2$.

Put $\rho=(1-p)/p$, so $0.584<\rho<0.585$. Each word at this weight has probability $2^{-\theta n}\rho^{-d}$. The allowed lattice starts at $d=-0.64+f$ with $0<f\le1$, extending beyond the finite range for an upper bound. Hence
$$
\sum_{d>-0.64} (0.5+0.64+d)\rho^d
\le
\frac{\rho^{-0.64+f}}{1-\rho}
\left(0.5+f+\frac{\rho}{1-\rho}\right).
$$
The expression decreases in $f\ge0$ since $-\log\rho>0.53$ and $0.53(0.5+0.584/0.416)>1$. Use $f=0$ and $\rho^{-0.64}<1.42$. The full coefficient of $F(n)$ in the word count is below
$$
(4C)^2 C\,3^{3/2}\cdot1.271\cdot1.42
\left(\frac{0.5}{0.415}+\frac{0.585}{0.415^2}\right)<504.
$$
Adding the small starts proves the theorem for $n\ge31$. For $n\le30$ the trivial bound $2^n\le512F(n)$ suffices. The two sides of the numerical threshold are checked with rational log enclosures in the script.

This proof is on paper. The variable $U$ is used only in an inequality under the tilted product law. No randomness is added to the actual parity process.
