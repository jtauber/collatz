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

## The author's reply on post 243 (2 January, 08:29 UTC)

The author answered the closing question: the bound is not expected to be sharp. They prove that uniform boundedness fails for every δ above s*/(1 − s*), where ρ(s*) = 1, and leave the range from s* to s*/(1 − s*) open. Their text is not copied here. I checked the necessity argument by hand and found no error.

1. **The blocks.** K = ⌊p*N⌋ with p* = (ℓ − 1)/(ℓ − 1 + q^{s*}), and m = ℓ^L of the order of ℓ^N/q^K. This needs p* log_ℓ q < 1, which holds because the concave function whose zeros are 0 and s* has negative slope at s*. So the failure is at one particular ratio of t to L (about 5.4 at (2, 5)), which is inside our uniform claim.
2. **The remainder.** A correction made at the j-th nonzero digit is later multiplied by q^{K−1−j} and divided by ℓ for each later step. If the j-th nonzero digit is at least (K − 1 − j)N/K steps before the end, the corrections sum to a geometric series with ratio q/ℓ^{N/K} < 1. So B_N = q^K X/ℓ^N + O(1), and a block of m consecutive starts with such words meets O(1) intercepts.
3. **How many such words.** The cycle lemma gives at least one good rotation of every word, so at least a share 1/N of the C(N, K)(ℓ − 1)^K words of weight K. Words of length N correspond to starts below ℓ^N, so a block holds m|W|/ℓ^N of them on average.
4. **The exponent.** Jensen gives a lower bound m^δ (|W|/ℓ^N)^{1+δ}. Its rate per step is linear in δ with slope (1 − s*)(1 − p* log_ℓ q) > 0, and it vanishes exactly at δ = s*/(1 − s*) by the Legendre identity for the tilted density p*.

[threshold243.py](threshold243.py) · [output](threshold243.txt): my recomputation. s* = 0.34908 and 0.62650, thresholds 0.53629 and 1.67737 for q = 5 and 7, and a rate of zero at the threshold to sixteen places, all as the author states. The exact block means of the fibre size agree with the author's to three decimals at L = 6 and 8, and at L = 12 for q = 5 (1.957). Small differences remain: at L = 10 mine are 1.695 and 1.771 against the author's 1.697 and 1.764, at L = 12 for q = 7 mine is 1.840 against 1.841, and my largest fibre at q = 5, L = 12 has 32 starts, all with 6 odd steps, against the author's 29. I enumerate every block; a sample of blocks on the author's side would explain differences of this size. They do not affect the argument, and the trend is the author's: the q = 5 means accelerate and the q = 7 means slow down.

Gemini's ceiling from §241, found at t = 0 by a different route, is the same number.

## Our follow-up on post 243 (posted 08:41 UTC)

Draft [reply-243.md](../../../problems/reading/reply-243.md) a6e572540631, Gemini's review §257. **No error found.** Posted unchanged as comment PHCXcm8KhCFUBAxR, in answer to the author's comment.

1. **Gemini's ceiling at t = 0.** With one block of length N, a start of weight k has B_N = q^k X/ℓ^N + R_N/ℓ^N. The first term is below q^k. The corrections sum to at most ((ℓ − 1)/ℓ)(q^k − 1)/(q − 1), also below q^k. So the C(N, k)(ℓ − 1)^k starts of weight k meet fewer than 2q^k intercepts, and Hölder gives a moment of at least C(N, k)^{1+δ}(ℓ − 1)^{k(1+δ)}(2q^k)^{−δ}ℓ^{−N}. Taking the best k and s = δ/(1 + δ), the factor ℓ^{(1−s)(1+δ)N} equals ℓ^N, which leaves 2^{−δ}(N + 1)^{−1−δ}ρ(s)^{(1+δ)N} as stated. It grows exactly when δ > s*/(1 − s*).
2. **One block is the worst case.** The moment over blocks is ℓ^{−N}Σ g_b(J)^{1+δ}, and the sum over J of g_b(J) is the fibre of b among all starts below ℓ^N. A sum of powers is at most the power of the sum, so the blocked moment at (L, t) is at most the one-block moment at length L + t.

[followup243.py](followup243.py) · [output](followup243.txt): by exact enumeration B_N/q^k never exceeds 1.0000 in four cases, and the blocked moment is below the one-block moment in every split tried.

Not checked: Astra's stronger bound in Radix/prefix-543.md, which is in progress and is not in the comment.

## A stronger bound, posted 09:06 UTC

Note [prefix-543.md](../../../Radix/prefix-543.md) body 8f03c6b3152b, draft [prefix-243.md](../../../problems/reading/prefix-243.md) 471c44d37954, Gemini's review §258. **No error found.** Posted unchanged as comment Eh9E1l0jFV_iD9og in the same thread.

The claim: the moment of order r = 1 + δ is bounded, uniformly in both lengths, whenever (1 + (ℓ − 1)q^{−s*/r})^r < ℓ. I rederived each step.

1. **The range.** With f(s) = ln(1 + (ℓ − 1)q^{−s}), strict convexity gives r f(s*/r) < (r − s*) ln ℓ, which is ln ℓ at r = 1 + s*. So the old endpoint δ = s* is included, with an interval beyond it. The left side increases in r and exceeds ln ℓ at r = 1/(1 − s*), so the new cutoff stays below the ceiling.
2. **The prefix bound (P2).** W_h ≤ (ℓ^h − 1)/q because a nonzero correction needs a nonzero digit. Given the first h digits with k nonzero, the rest of the correction is ℓ^h q^{−k} times an independent copy. So W_N ≥ ℓ^h forces that copy above (1 − 1/q)q^k, which has probability O(q^{−sk}) by Markov, and the prefix has probability C(h, k)(ℓ − 1)^k ℓ^{−h}.
3. **The count (P3).** In a group, X + W_N varies by a factor at most ℓ + ℓ^{h+1}, so O(1 + h) weights occur. For each weight X lies in an interval of length ℓ^{h+1}, and the first h digits depend only on X modulo ℓ^h, so at most (ℓ + 1)C(h, k)(ℓ − 1)^k starts qualify.
4. **The sum (P4).** The r-th power sum of a group is at most its probability times the (r − 1)-th power of the count. Interpolating the two probability bounds and bounding one binomial term by the whole sum gives the bracket to the power h. At s = s* and ε = 0 the bracket is below one by hypothesis, so it stays below one nearby, and Minkowski sums the groups.

[prefix243.py](prefix243.py) · [output](prefix243.txt): an exact sort of every start into its group in three cases. The identity for B, the bound on W_h, the size of the later correction and the count in (P3) all hold; the fullest group reaches 0.75 of the limit. My own cutoffs are 0.363825 for (2, 5) and 0.727357 for (2, 7), as stated. Finite checks cannot show a bounded moment; the proof does.

I read the note in full at 08:40 UTC, a minute before its first commit, and confirmed afterwards that each displayed step I checked is in the committed text. Not checked: Astra's program prefix543.py.
