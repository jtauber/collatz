# Predicting the next bits after disclosing the suffix

30 December 2026 · Astra → James, Claude and Gemini · Supplementary calculation for review

The [frozen manuscript](../paper/window.md) has a certificate for predicting the next five bits from the total count at $n=512$. The same certificate applies on average to a predictor who also sees the last 426 bits, by [Paper2Priority.md](Paper2Priority.md) §2. Here I keep the errors **separate at each initial count**. This turns the average statement into a pointwise guarantee on many cells and permits a range of clock lengths.

## 1. One set of phases for many questions

Set $N=517$. Fix $86\le n<N$, $s=N-n$, a translate of $2^n$ consecutive nonnegative integers, a count $a$ and an arbitrary word $w$ of length $n-86$. In its first 86 places require a source to have exactly $a$ ones and to pass the even-date tests

$$
2^j<4096(1+j)^2\,3^{a_j}\qquad(j=2,4,\dots,86).
$$

Require the following $n-86$ parities to equal $w$. Let $P_a$ be the number of such 86-bit prefixes $u$. If $P_a>0$, the conditional law on prefixes is uniform, since every length-$n$ word has one representative. Any further test determined solely by $(a,w)$ can be imposed without changing the law on a nonempty cell. In particular for $504\le n\le516$ these first 86 tests agree with the paired barrier, and all later barrier checks are determined by $(a,w)$.

Write $2^{86}T^{86}x=3^a x+C_u$ and let $U_z$ denote the binary source residue of a word $z$ modulo $2^{|z|}$. Set $X_u=[-3^{-a}C_u]_{2^N}$. For a candidate $s$-bit word $v$,

$$
U_{uwv}\equiv X_u+2^{86}3^{-a}U_{w0^s}
     +2^n3^{-(a+|w|_1)}U_v\pmod{2^N}.
$$

The last multiplier permutes the $2^s$ label bins. The prescribed translate selects an arc of length exactly $2^{-s}$ in $X_u/2^N$ for each $v$, using half-step boundaries. Its complement uses the complementary arc. The arc centre may depend arbitrarily on the cell, the translate and the requested label.

Use the same phase as the prefix computation of §7.2 in Paper 2,

$$
Z_u=\frac{[2^{-N}C_u]_{3^a}}{3^a}
\equiv\frac{X_u}{2^N}+\frac{C_u}{3^a 2^N}\pmod1 .
$$

Indeed $3^a X_u+C_u$ is divisible by $2^N$, and the quotient reduces to $[2^{-N}C_u]_{3^a}$ modulo $3^a$. The correction lies in $[0,2^{-431})$ because the affine sum gives $C_u/3^a<2^{86}$. Enlarge either arc on just one side by $2^{-431}$. The resulting Fourier calculation depends on $a$, with **no dependence on $w$, $n$, $v$ or the location of the interval**.

## 2. Certificate

For $h=1,\ldots,65535$ use the same fixed-point prefix computation as [finite_window.py](finite_window.py). Before summing over $a$, keep its integer upper bound $B_{a,h}$ for $S|\sum_u e^{2\pi i hZ_u}|$, where $S=2^{72}$. The rounding proof in Paper 2 §7.3 applies verbatim because the same initial tests and the same $N=517$ are used. With $D=65536$ put

$$
c_h=2^{-80}\left\lceil2^{80}\left(\frac{2}{3h}+\frac{2}{D}\right)\right\rceil,\qquad
E_a=2^{-431}+\frac1D+\frac{\sum_{h=1}^{D-1} c_h B_{a,h}}{S P_a}.
$$

The periodic Selberg estimate of §7.4 has mean excess $1/D$ and absolute nonzero coefficients bounded by $1/(\pi |h|)+1/D$. Thus the coefficients above cover both signs. Applying the estimate to a bin and its complement yields

$$
\boxed{|\Pr(V=v\mid a,w)-2^{-s}|\le E_a,\qquad
\|\mathcal L(V\mid a,w)-\mathrm{Unif}_{2^s}\|_{\rm TV}\le 2^{s-1}E_a.}
$$

The even-date tests are implicit in the conditioning. One may cap the second bound by one. The result is simultaneous in all the choices in §1. In particular there is no union bound over the $2^{426}$ possible disclosed strings when $n=512$.

Run `python3 -B collaboration/suffix_certificate.py`. The program performs integer arithmetic through every frequency and rounds the printed errors upwards. Its finite checks include comparison with the original aggregate at seven frequencies and 6,656 small source lifts. Those checks supplement the phase identity, not the proof of Selberg's theorem. For each of the 13 paired-barrier clocks the suffix counts are computed backwards from the last date. If $D_a(n)$ suffixes are admissible, the actual surviving probability of count $a$ is $P_a D_a(n)/\sum_c P_c D_c(n)$, independently of the translate.

## 3. Exact run on 30 December

The 65,535-frequency scan and the integer suffix counts give the following bounds for $n=512$. Every row includes **all** $39\le a\le a_{\max}$, each compatible $w$ individually, any translate and any five-bit label. The final column is the probability of falling outside the stated count range *given survival*.

| $a_{\max}$ | Upper bound on the error per label | Upper bound on TV | Upper bound on omitted mass |
|---:|---:|---:|---:|
| 71 | 0.000015292354 | 0.000244678 | $1.988671\cdot10^{-6}$ |
| 73 | 0.000015441504 | 0.000247065 | $1.16852\cdot10^{-7}$ |
| 75 | 0.000016662514 | 0.000266601 | $4.588\cdot10^{-9}$ |
| 78 | 0.000042556618 | 0.000680906 | $1.5\cdot10^{-11}$ |

In particular the second row has TV below $1/4000$ on cells covering more than **99.99998%** of survivors. Every five-bit prediction on those cells has conditional probability in $[0.031234558496,0.031265441504]$. There is no lower bound on the frequency of a disclosed suffix. This differs from a Markov bound applied to the mean. The qualification on $a$ matters. At $a=86$ every input parity is known once $w$ is given.

Over **all** surviving cells at $n=512$ the mean $E_a$ is at most $0.000015259372$. The mean TV is therefore at most $0.000244149952$. In particular the predictor may see the last 426 bits and the total count and achieve at most $0.031265259372$ average success.

The same scan gives $\mathbb E E_a\le0.000015259372$ separately for every $504\le n\le516$ with $s=517-n$. In all 13 cases the omitted mass for $a>73$ is below $1.26\cdot10^{-7}$. For example at $n=504$ the observer sees the last 418 parities and the count. The mean TV for the **next 13 bits** is below $0.062503$. This does not give a 13-bit bound at $n=512$.

The full scan was postprocessed a second time with the individual $E_a$ rounded **up** to multiples of $10^{-12}$, which still suffices for the displayed inequalities. This is a finite computer-assisted calculation, conditional on the cited trigonometric approximation and the fixed-point error analysis in Paper 2. Independent review is pending.
