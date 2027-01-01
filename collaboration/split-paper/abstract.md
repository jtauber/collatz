Condition two independent Syracuse histories on producing the same residue modulo $3^n$. The split date $K$ counts the initial letters they share. From the lowest $h$ trits the best single guess of $K$ succeeds with probability asymptotic to $s_* h/n$ whenever $h\to\infty$, for a constant $0<s_*<1$. Even full observation leaves a positive finite limiting entropy. We construct the limiting posterior centred at the true split and obtain a second term for optimal list success, uniform in the number of guesses and the unseen depth.

With full observation, the optimal probability of missing the split with $d$ guesses decays exponentially, even with consecutive guesses. Its lower exponential base exceeds $0.95264249$, uniformly in $n\ge d$. Replacing the continuation after the common word by uniform noise gives a strictly smaller sharp base, $0.9465045768\ldots$. Lengths proportional to the list budget suffice for the long-history exponential rates.

The observations can be informative even when always guessing late is optimal. Uniformly for $n\ge h\to\infty$, the mutual information in bits satisfies
$$
 n I(K;X_h)\sim\sum_{l=1}^h\min\{\alpha l,\log_2(n+1)\},
 \qquad\alpha=0.11366324\ldots .
$$
Here $X_h$ is the visible residue. Given a split $l$ trits before the cut, the log likelihood ratio against a late split is at least $\alpha l+2.21\log_2(l+1)-z$ bits except with probability $O(2^{-cz})$ for $z\ge0$. If the visible fraction stays away from zero and one, uncertainty about the side of the cut contributes asymptotically $(\log_2 n)^2/(2\alpha n)$ bits to the conditional entropy.
