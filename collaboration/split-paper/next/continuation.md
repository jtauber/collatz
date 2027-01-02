### 13. One continuation for many translates

There is a spatial restriction on any failure of the upper bound. A single costly input in a family of translates forces a costly continuation. The same continuation works for the entire family, so the estimate below has no factor for the number of translates.

Put $A_n(z)=\{x\in\mathbb Z_3^\times:X_n(x)\ge z\}$ and $P_n(z)=U(A_n(z))$ as in §11. Fix $t,k\ge1$ with $m=t+2k<n$, a unit cell $b$ modulo $3^t$ and an integer $B\ge C_t(b)$. Define
$$
 L_i=B+23i,\qquad
 V=\left\{\sum_{i=1}^k(2^{h_i}-1)3^{t+2i-2}2^{1-L_i}:
                  h_i\in\{0,1,\ldots,5\}\right\}.
$$
These $6^k$ shifts preserve $b$ and are distinct modulo $3^m$. At the first differing pair of trits the six powers of two are distinct modulo nine.

**Proposition IV.8.** With $r=B+23k+4-am$ and $A-V=\bigcup_{v\in V}(A-v)$,
$$
             U(A_n(z)-V\mid b)\le P_{n-m}(z-r).
$$
If the matching upper bound fails, for every $u>0$ there are arbitrarily large $n,z$ with $P_n(z)>0$ for which, simultaneously for every choice above,
$$
              U(A_n(z)-V\mid b)\le e^{ur}P_n(z).
$$

**Proof.** Take a uniform lift $x$ of $b$. Choose a cheapest word for $b$ using only that cell. Its inverse applied to $x$ gives a Haar residual $y$ on the whole ring. Suppose that before pair $i$ we have words of common total $S$ and length $l=t+2i-2$ with the same Haar residual, representing the translates so far. We have $S\le B$ initially and $S=L_{i-1}$ subsequently.

Write $D=L_i-1-S\ge22$ and $T y=4y+1$. Increase the last letter of every word by $2j$ and change $y$ to $T^j y$. This leaves the represented inputs unchanged. Choose $0\le j\le8$ so that
$$
             2^{D-2j}T^j y\equiv7\pmod9 .
$$
Indeed the expression is $2^D(y+(1-4^{-j})/3)$ and $4$ has order nine modulo $27$. This determines $j$ from the next two trits. Append
$$
            (D-2j-h,\ 1+h),\qquad 0\le h\le5 .
$$
Both letters are positive. For $h=0$ the new residual is $(2^{D-2j+1}T^j y-5)/9$. It is integral by the congruence and, given the two trits, Haar again since the slope on the remaining digits is $2^{D+1}$. Keeping this residual and varying $h$ changes the numerator of the two-letter map from $9y'+5$ to $9y'+3+2^{1+h}$, where $y'$ denotes the new residual. Thus the original input changes by $(2^h-1)3^l2^{1-L_i}$. The new total is $L_i$ in every case. This proves the induction, including preservation of all earlier shifts.

Finally use the common unit correction of §12 at cost at most four and append a cheapest continuation from the resulting uniform unit $Y$. We have
$$
             \max_{v\in V} C_n(x+v)\le B+23k+4+C_{n-m}(Y).
$$
Since $s_n^*-s_{n-m}^*\ge am$, this gives the first assertion.

For the second, maximise $e^{uw}P_j(w)$ over $1\le j\le n$ and real $w$. These maxima exist since each law has finite support and the tails include equality. By Proposition IV.6 they are unbounded under failure. At each strict new record the maximising depth is $n$, and the maximising threshold $z$ tends to infinity along these records. Comparing with $(n-m,z-r)$ proves the assertion.

Thus it would suffice to find, for some fixed $u>0$ at every sufficiently large $n,z$ with positive tail, even one cell and one choice of parameters violating the second inequality. We do not know how to prove this expansion.
