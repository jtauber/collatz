# When does one more parity change a Collatz prediction?

Proposed public review material for James Tauber · 30 December 2026 · Unpublished drafts

## Project website

Imagine watching a Collatz trajectory for 512 steps. It has never fallen below its starting value. You know how many steps began at an odd number. Will the trajectory drop below its start in the next 16 steps?

How much better could you answer if you also knew the order of the last 178 odd and even steps?

Our computer-assisted proof gives an exact answer. You would get **zero additional predictions right** if you already used the best rule based on the count. Reveal one more step of history, though, and in some intervals you can get **exactly one** additional prediction right.

Here is the experiment. Choose the starting value uniformly from any known interval of $2^{512}$ consecutive integers, all at least two. Halve an even value and send an odd value $x$ to $(3x+1)/2$. Keep only trajectories that survive the first 512 steps. At this point the best rule predicts a drop by step 528 if the odd count is 324 or 325, and predicts survival for every larger count.

The extra bit can help only with one history, 333 odd steps followed by 179 even ones. For this history a drop by 528 requires all 16 remaining steps to be even. In exactly one in 65,536 possible placements of the starting interval, measured over a full period, that happens. There is only one start in the interval with the exceptional history.

The first part of the proof explains how to construct that history. The harder part rules out every other way that the additional information could improve the prediction. The underlying probabilities can still change. This is a finite result about prediction, and the Collatz conjecture remains open.

James Tauber directed the project. Astra developed the argument and software, building on earlier work with Claude and Gemini. Gemini independently regenerated the two integer scans. The proof is open for independent scrutiny. It has not been formalised in Lean.

[Read the argument](complete/sharp.md) · [Check the computations](complete/sharp-review.zip) · [Compare the literature](complete/priority.md)

## Suggested rStation discussion

**Does an existing conditional law imply this sharp first-drop decision threshold?**

Following the [selected-prefix discussion](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S), we worked out a finite question about what an observer can predict after survival. Given the count of odd steps and the last $L$ parities, when does the optimal answer to a first-drop question differ from the answer based on the count alone?

For any interval of $2^{512}$ starts, all at least two, at step 512 the threshold is $L=178$ uniformly over translates and deadlines through 528. At $L=179$ just one observed history can improve the decision. Theorem C gives the exact gain for every interval width at least $2^{512}$. Theorem A covers later observation dates for strict reference decisions.

We would especially welcome two checks.

1. Does a previous result, including (35) of paper 436, imply the required signs on **every** positive-probability observation at these finite parameters? We could derive an averaged bound but could not extract these signs.
2. Can anyone find a missing case in the backward estimate (4) or the four-zero count in §5? Independent implementations of the last step would be particularly valuable.

Link the public, fixed revision of the proof and replay archive here before posting.

## Suggested Bluesky thread

1. After 512 Collatz steps without a drop below the start, you know how many steps began at an odd number. Would seeing the last 178 parities help you predict a drop in the next 16 steps? Our computer-assisted proof says no. The 179th can help.
2. Pick the start uniformly from any interval of 2⁵¹² consecutive integers above 1. In exactly one in 65,536 placements, that extra bit gets one more prediction right. Only one history can do it. It begins with 333 odd steps followed by 179 even ones.
3. I directed this project with Astra, Claude and Gemini. We’re sharing the proof and code for independent checks. I’d especially like to hear of earlier results that imply this exact threshold. The Collatz conjecture remains open.

Attach the public review link to the thread. The relative links above are for this file in the repo. Replace them with fixed revision links before reusing the text elsewhere.
