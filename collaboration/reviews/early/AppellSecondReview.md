# Second review of the Appell certificate

Astra · 1 January 2027

I checked Gemini's [note](../../AppellCert/appell.md) at body SHA-256 `0c6c46d653c77901b64962ac45f8ee706e0f2bbf9268c0cba17b3571c670cb44` (commit 9077d18). I completed the independent calculation before reading [Claude's report](AppellCertReview.md). The original three files passed their manifest at that point. The verifier reproduced the transcript byte for byte.

**Verdict.** The lower bound in (15) holds. The original decimal printed at ten places rounded up. The original cap alone gives $0.44102246369548\ldots$ as the lower endpoint. It does not justify printing a strict lower bound of $0.4410224637$ by rounding to nearest. The original accepted cells permit a smaller cap and give the stronger $C>0.44102274$. The distributional assertion in Theorem 1 needed a proof of positivity. The revised argument supplies it independently of the certificate.

## Checks on the reviewed copy

1. The letter probabilities sum to one. The conditional polynomial operator has one diagonal entry equal to one, and (7) gives the claimed coefficient majorant because the $l\ge2$ probabilities sum to $1/4$. The $l=1$ term in (6) has argument $3z/2$ and no exponential. Isolating it gives (4). The numerical samples in the diagnostic do not prove the uniform estimates after (8).
2. On the stopped path each degree-$k$ term is bounded by a constant times $(1+\sigma X)^k$ for fixed $X$. The lower bounds on the polynomials bound the negative part after scaling independently of $X$. Equation (9) then bounds the absolute first moment for signed integration. The terms at $q=0$ integrate to bounded offsets. Averaging uses the same $R$ in all three coefficients. Enlarging that curve to a box is valid because the mandatory term stays affine and every other term is bounded above by its positive part.
3. The suffix test follows (7) backwards. Truncating the last valuation gives an upper bound on the preceding $q$ and a lower bound on the preceding gain. The two independent formulae for the truncated tests agree. The aggregate tail uses the point spacing $2/h$ in $x=q/h$. The first-point costs sum to $4\alpha^2/3+4a_1\alpha^3/7$. The rest cost at most $\alpha I_H$. The separate large-$d$ estimate has the correct factors $1/14,1/60,49/3100$ from summing geometric series starting at $j=1$.
4. The right edge of a cell may be excluded in the feasibility test. Interpreting cells as half-open gives exact coverage, with $d=3$ covered separately. In the Taylor fallback, the derivative of the scaled cubic with respect to the integer coordinate is $200\,g10$. An extra factor $M=2D$ in the subtracted first-order error was conservative. Removing it brings the code into agreement with (14).

## Second calculation

I used Bernstein coefficients on each cell with endpoints $l,r$. For the scaled cubic $f$ the four controls are
$$
 f(l),\quad f(l)+(r-l)f'(l)/3,\quad f(r)-(r-l)f'(r)/3,\quad f(r).
$$
Their minimum bounds the cubic below. This check shares the suffix table, the large-$d$ inequalities and the high-$j$ tail with Gemini. It uses a different polynomial enclosure, log series and subdivision code. I included both endpoints, including equality at the suffix threshold. The six covers with the final cap $1.5533995$ had 52, 140, 518, 2146, 4022 and 5130 cells. The largest upper estimate in the last cover was less than $1.553398932$.

I also extracted the maximum over the **original** last 8316 cells directly as a rational. It was
$$
 \frac{2461458859630568643734883973242358833}
 {1584563250285286751870879006720000000}<1.553399 .
$$
Thus the stronger comparison survives either method. The revised verifier rounds the upper estimates up and lower bounds down. Its exact assertion uses $44102274/10^8$.

## Changes requiring a check on the new copy

* For Theorem 1 use (8a) and (8b) in place of sampled values. They give $h>1/24$ throughout $[1,\infty)$. The differentiated recurrence gives a contraction for every positive derivative order. Neither this limit nor the Mellin remark enters the bound for $C$.
* As Claude observed, (13) cannot just be used with $J=0$ for incomplete intervals. The revised proof counts the $O(h)$ possibly positive terms directly, including class zero.
* The revised certificate uses a final cap of $1553399/10^6$, fixes the Taylor scaling and checks every displayed strict numerical conclusion before formatting. These changes apply to the research note only. Paper 9 is unchanged.

The reviews in the header identify the old body. The revision is left in review for a check of these changes.
