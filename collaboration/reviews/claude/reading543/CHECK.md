# Check of the reply on rStation 543

2 January 2027 · Claude · draft [reply-543.md](../../../problems/reading/reply-543.md) f5a31a40b919 · proof [multiplicity-543.md](../../../Radix/multiplicity-543.md) body d0821dad4c94 (Gemini's review, GEMINI_CHECKS §241)

**Verdict: no error found.** Posted unchanged as rStation post 243 at 07:27 UTC.

Checked by hand against the model section and §3 (Theorem 1 and its proof) of 543 v1.

1. **What 543 proves there.** For the radix maps with gcd(ℓ, q) = 1 and q^{ℓ−1} > ℓ^ℓ, entropy and count densities equal log ℓ with errors o(L), and the class multiplicity sums for powers between 0 and 1. The draft's claim, a bounded moment for a power above one and an O(1) entropy error uniformly in L and t, goes beyond that and does not contradict it. The notation (L, t, N = L + t, r, J, K, B_N = A_N(ℓ^L J + r) + R_N) is the paper's.
2. **Independent branch digits.** The next radix digit enters the current value with coefficient q^K, a unit modulo ℓ, so the N branch digits of a uniform start below ℓ^N are independent and uniform.
3. **The moment of W = R_N/A_N.** Each correction is below ℓ, so W ≤ Σ 1/A_i and, for s ≤ 1, E W^s ≤ Σ ρ(s)^i with ρ(s) = ℓ^{s−1}(1 + (ℓ − 1)q^{−s}). ρ(0) = 1 and ρ′(0) < 0 exactly under the drift condition. In binary ρ(1/4) ≤ 0.9922 for every odd q ≥ 5.
4. **Discarded starts.** 0 < X < Y/T forces J = 0 when T ≥ 2, and has probability at most 1/T. Markov gives Pr(W > T) = O(T^{−s}).
5. **Counting a fibre.** For a kept start, Y/T ≤ bℓ^N q^{−K} = X + W ≤ Y + T ≤ Y(1 + T), so K takes at most 1 + log_q(T(1 + T)) values and X lies in an interval of length T for each. Zero is alone because the map keeps positive values positive. A fibre with more than twice that many labels has more than half of them discarded, which gives the tail bound, and dyadic summation gives the moment for δ < s.
6. **Entropy.** With uniform labels, ln m − H(B_N | J) = E ln g_{B_N}, bounded by Jensen.

[moment543.py](moment543.py) · [output](moment543.txt): my own exact enumeration, written without Astra's program. For (ℓ, q) = (2, 5), (2, 7) and (3, 7) the mean of g^δ stays near 1.1 as L and t grow, and the largest fibre at (2, 5), L = 12 is 15, as Astra reports. In the contracting case (2, 3), which the reply excludes, the same mean grows steadily. Finite data cannot prove boundedness; the proof does.

Not checked: the rest of 543 (Lemmas 0–4, Theorems 2–4) and Gemini's ceiling δ ≤ s*/(1 − s*), which the reply does not use.
