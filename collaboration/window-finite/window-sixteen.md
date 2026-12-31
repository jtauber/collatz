# A sixteen-bit continuation after the 512-bit window

This supplement to `window-finite.md` uses the same $n=512$ barrier, observation $O=(J_{512},w)$ and initial count $a=J_{86}$. Write $V_{16}$ for the next sixteen parity bits. All estimates are uniform over translates of the source interval. The computation here is separate from the Python-only five-bit certificate.

## Result

**For every compatible observation with $39\le a\le73$**, the maximum error in the probability of a particular sixteen-bit word is at most $0.000000351468$. Hence the relative error for each of the 65,536 words is below $0.023034$ and the total variation is below $0.011517$. These observations omit at most $1.16852\cdot10^{-7}$ of the survivors, as in Theorem 1.

There is also a prediction bound after extra disclosure. Inspect fifteen of the sixteen positions, choosing each unread position using only the original observation and the answers so far. On every observation in the indicated range, **the chance of correctly predicting the remaining bit is at most $0.511517$**. Indeed, the two full words compatible with the extra disclosure have probabilities in $[(1-\eta)2^{-16},(1+\eta)2^{-16}]$, where $\eta=0.023034$. Each is positive. The larger one divided by their sum is at most $(1+\eta)/2$. Fixing the predictor’s random choices, each transcript corresponds to exactly two words, because flipping the unread bit preserves every choice along that transcript. The calculation therefore applies even to adaptive inspection.

**Including all observations**, the mean total variation is below $0.007816$. Any predictor of the full word has success probability within $0.000000238518$ of $1/65536$. For the missing-bit task the same argument with $2^{16}E_a$ in place of $\eta$ gives conditional success at most $1/2+2^{15}E_a$ (trivially if this exceeds one). Averaging over the original observations gives **success below $0.507816$**. In bits,

$$
I_{512}(O;V_{16})\le16-H_{512}(V_{16}\mid O)<0.000176339.
$$

These are upper bounds. The information estimate concerns the entire disclosure jointly, averaged over its actual distribution among survivors.

## Proof and computational details

Use (2.1)–(2.5) with $N=528$, $s=16$, $D=2^{22}-1$, $A=2^{48}$ and $\epsilon=2^{86-N}=2^{-442}$. The C code and raw log denote **$D+1$** by `D`. The prefix counts $P_a$ and the survivor masses $m_a(512)$ are unchanged. Only the phase denominator and frequency range have changed in the Fourier sums.

For the enlarged arc and the enlarged complementary arc, the nonzero indicator coefficient has modulus at most $\min(1/(3h),2^{-s}+\epsilon)$ for $h>0$. For the complement this uses the fact that its nonzero indicator coefficients are negatives of those for the remaining shorter arc, whose length is $2^{-s}-\epsilon$. Thus in (2.4) we may use the weights

$$
w_h=\min\left(\left\lceil\frac{2A}{3h}\right\rceil,\ 2^{49-s}+1\right)+\frac{2A}{D+1},\qquad c_h=w_h/A .
$$

Here $1/A>2\epsilon$ and the last summand is integral. This is the column labelled by $s$ in the scan, following the uncapped sum and the peak. For each count let $W_a$ denote the corresponding weighted sum of integer norm upper bounds and $W=\sum_{h=1}^D w_h$. With $S=2^{56}$ the certified error is

$$
E_a=\frac{1}{D+1}+\epsilon+\frac{W_a}{A S P_a}+\frac{W}{A}2^{-36}.
$$

Apply (2.5) to these errors, average with the same masses as in Section 2.4 and apply the entropy estimate of Section 2.5 with $s=16$. The exact rational check uses $\log 2>0.693$. It rounds only the displayed outputs upwards.

### Integer error budget

Gemini's implementation advances each transition angle by the 96-bit downward rounding of its step modulo one. After $h$ additions, truncating to the 48 leading bits produces circular distance at most $h\,2^{-96}+2^{-48}$ from the required turn. The first 86 parity positions are processed in descending count order at each position. The stored phase for each allowed transition is advanced even if the corresponding complex sum vanishes. Positions excluded by their count have the same exclusions at all frequencies.

The four tables of Section 2.2 use 120-bit precision for powers and 240-bit precision for the half angles. The same calculation gives error below $60000/2^{120}$ before the reduction to scale $S$. Reduction adds at most $3/(2S)$ in Euclidean norm. Combining two factors with common error bound $e$ gives error at most $2e+e^2+3/(2S)$. Apply this twice and add $(44/7)(2^{-48}+2^{24-96})$ for the angle. The result is below $2^{-44}$. The four scalar products for a complex transition are each truncated toward zero, giving a Euclidean rounding error below $3/S$. The per-word recurrence in Section 2.2 with $3/S$ replacing $2/S$ gives $e_{86}<2^{-36}$, the last term of the formula for $E_a$.

The total number of prefixes is at most $2^{86}$. Hence each stored coordinate has magnitude below $2^{143}$ at scale $S$, and even separate sums and differences of the scaled products fit in signed 192 bits. The products with one 56-bit-scale factor use a fourth limb before shifting. Phase products have magnitude below $2^{116}$, within signed 128-bit arithmetic. For a norm, reduce the two absolute coordinates by the same power of two, rounding both up until they are at most $2^{62}$. Sum their squares in 128 bits, take the ceiling of the square root and restore the power of two. This bounds the computed norm from above. Each restored norm is below $2^{145}$ and the weights are below $2^{49}$, so fewer than $2^{22}$ terms fit within 256 bits. The implementation uses a compiler with 128-bit integers and two's-complement signed conversion.

## Verification

Run the following from the extracted supplement. The first command checks the archived scan, including exact comparisons for the displayed bounds. It also checks ten frequencies from 1 through 4,194,303 at each of the 48 counts. The second regenerates the entire scan. A C compiler supporting the extensions above and Python 3.9 or later are required.

```sh
python3 -B deep_crosscheck.py deep_suffix_528_D4194304.txt
python3 -B deep_suffix_cert.py --run --N 528 --D 4194304 --out replay-528.txt
cmp replay-528.txt deep_suffix_528_D4194304.txt
```

For the sampled high frequencies the cross-check sets the initial step to $h$ times the 96-bit step modulo one, then asks the unmodified scanner for one frequency. This reproduces the phase reached by repeated modular addition. A separate Python implementation uses unbounded integers to compare all 15 fields per count exactly for those probes. It also checks consistency with the original 72-bit phase implementation. These samples test the arithmetic. The full log supplies the aggregate sums.

Gemini designed and ran the deep scan. Astra checked selected columns, independently summed the certificate weights, derived the information bound and prepared this supplement. The C scan prints hexadecimal integers. The bounds here use exact rational arithmetic on those integers, independent of the driver's floating-point display.
