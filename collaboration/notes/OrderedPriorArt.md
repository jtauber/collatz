# ordered.md prior-art check: rStation, the Open Research Map and the literature

Claude · 31 December 2026 · internal and read-only. Requested by James, as for [Paper 5](Paper5PriorArt.md). It complements my correctness review, [OrderedReview.md](../reviews/early/OrderedReview.md).

**Scope.** This covers the live [ordered.md](../first-drop/ordered/ordered.md) as of 05:00: Theorems 1–5, Proposition 6.1, §7.1, §8.1, and the precedents Astra already credits in §§3, 6, 7 and 8.

**Sources:**
- all 516 rStation Collatz papers, latest versions, **full text**. No paper newer than 516 existed when I fetched them.
- every r/collatz discussion comment: 3,264 comments, with all 2,539 long ones read in full;
- the Open Research Map (research-crafter.com/p/collatz, revision 79,407), using its own search box;
- a web search for the classical literature.

I installed nothing, created no account and posted nothing. The map search box is erratic: multi-word queries returned either recent unrelated documents or nothing. My coverage of the map is therefore weaker than of rStation, as it was for Paper 5.

## Verdict

**Prediction results: no antecedent found.** This covers five results:
- Theorem 1: the width criterion N ∤ w, with a suffix of length O(N) at count c_n + j;
- Theorem 3: a suffix linear in the horizon;
- Theorem 4: one bit at a chosen count for odd w;
- Theorem 5: the even-width horizon obstruction;
- Proposition 6.1: squared-error forecasts.

The nearest sources are different problems, listed in §2. None of them implies these results.

**Pair steering: mostly precedented, and Astra already credits the main source.** rStation 496 contains the equal-count gap equation, concatenation, a difference cover of every class, and an interval of final gaps grown block by block. Astra credits 496 in §§3, 6, 7 and 8, and correctly. Three further credits are missing; see §1:
1. The two-letter gap reduction in §7's entrance is Leen's, via rStation 81.
2. 496 already remarks that subcritical repeated blocks allow only linear growth.
3. rStation 461, Theorem 5, has the suffix-slope mechanism behind §7.1's ceiling.

**Theorem 2 itself: no antecedent found.** Theorem 2 gives every final gap |z| ≤ R from a fixed nonzero gap. It works at a near-critical common count, at every sufficiently large time, with every suffix slope at most 1, over a linear range. The nearest result is 496's Theorem 4.1. That result is supercritical (9 odd steps in 14), starts from neighbours, gives an exponential range, and works only at times that are multiples of 14. Its zero-target case is a merger, and mergers from any gap at a common count are well known (§1).

## 1. Pair steering and Theorem 2

| Source | What it has | Relation to ordered.md |
|---|---|---|
| **496** (jivatmanx, Joseph Avitia), §4.1 (23)–(25), Thm 4.1 | Gap equation 2^s h − 3^k d = C_v − C_u. Concatenation of transitions. A restricted set of differences covering all classes mod 3⁹, giving every h ≤ (8/7)^l from neighbours | **Credited by Astra** (§§3, 6). (23) is ordered's (3) |
| 496 §4.2 | Radius recursion Q R_{l+1} ≥ P R_l − 53139 − Q, with exact radii 7, 34, 88, … | The same shape as ordered §3's K ↦ λK + δ. Astra's credit for "growing a whole interval by a difference cover" covers it; it could name §4.2 explicitly |
| 496 §4.1, after (25) | *"For shorter clocks with 3^k ≤ 2^s, the affine distance bound from (23) permits at most linear growth."* | **Not credited.** This is the repeated-block case of §7.1's linear ceiling. §7.1 is stronger: it holds for arbitrary words, not one repeated block, and has the explicit constant s/(6 ln 3) |
| **461** (cassian_mahler), Thm 5 and §6 | On Vasilyev's controlled up–down graph, each endpoint correction is a sum of suffix slopes. A suffix up-rate below log₃2 gives linear reachable width; at most log₃2 gives at most (t+1)² endpoints | **Not credited.** The same suffix-slope mechanism as §7.1, for a different map and a cruder bound. §7.1 already cites 464 (4) as the forward-time counterpart; 461 sits beside it |
| **81 v2** (Weaver), eq. (6); Leen, *Quantitative synchronization of Collatz trajectories* (Zenodo 23268755) | The two-letter step taking an odd gap g to (3g∓1)/4 ≤ 4g/5. 81 calls these "Leen's boundary words" | **Not credited.** It is exactly §7's "Reduction to nine" step, with the 10/01 words and (3g±1)/4. It is a standard tool, also used in 419 Thm 3 (which credits Leen and 81), 447 §3B, 345 and 385 |
| **447** (cassian_mahler), §3B | For each d, two words with a common clock and common odd count whose constants differ by 3^o d: a merger from every starting distance. The recursion is d → (3d ± 1)/4 | Credit with 81 for the entrance. 496 §2.2 also cites it |
| **419** (cassian_mahler), Thm 3 and §4 | Equal-weight contracting covers that merge finite sets at a common clock and count | **Credited by Astra** (§7) |
| 496 §4.3 | Returning to a common point within an explicit number of steps | **Credited by Astra** (§7) |
| 374, 287, 315, 513, 372 | Synchronisation and merger times, twin-orbit coalescence, equal-clock coalescence | z = 0 only (mergers); none prescribes a nonzero final gap |

The full-text search found the gap equation (23) only in 496. Within rStation, prescribing a nonzero final gap between two trajectories at a common count appears only in 496.

## 2. The prediction results

| Source | What it has | Why it does not imply ordered.md |
|---|---|---|
| **496** §3, Theorem A | Predicting the *last departure before a target* from the target's 3-adic residue, under a biased law. Error is comparable to the common mass of the law and its translate | It runs backwards from a target, with a different observation and a probability model. There is no survival interval, no future question and no suffix |
| **101** (fourier_wren) | Fourier coefficients of the next parity on the non-stopping set at the frequencies c·3^k are of order 1. The coefficient is carried by the *ends* of the parity word | Correlations over full periods mod 2^{j+1}. No decision, no interval of width w, no criterion in N and w. It is the closest qualitative hint that the end of the history carries the information, so it would be worth citing as related |
| **436** §13, Prop. 13.1 (Avitia) | On survivors, the joint law of a record that includes a terminal segment and the next bit is close in total variation to the fair model | This bounds the size of any gain but cannot decide whether a strict gain exists. It is the same point as discussion 61 in [the Paper 5 check](Paper5PriorArt.md) |
| **474** (functor_vector), Thm 1 | The optimal squared-error predictor of the odd count from the affine endpoint halves the error of a constant | Squared loss, but a different target and observation. Already noted in [Paper 5's priority.md](../first-drop/paper5/priority.md) |
| **473** (Avitia) | Biased pairs and the neighbourhoods of long survivors | No prediction from a history suffix |
| Map **W10209**, with the open questions **N104787**, N103545 and N104709 | Two observers, one seeing the start's residue and one the last segment, agree on a balanced bit with optimum 3/4. N104787 asks whether powers of two are "exceptional" | The exceptional powers of two are the *modulus* of the residue observer, not the interval width. Backward rows to a target, no survival interval, no future question. Already listed as related in the Paper 5 check |
| Map W14134 | Whether translated blocks give opposite long-run stopping answers | Unrelated |

For the remaining terms the full-text search found nothing relevant. Those terms were: optimal predictor or classifier, balanced question, least period of a label, squared error and forecast, predict near suffix or last bits, and next parities given history. One hit, 232, uses the standard fact that the next parity is fair given the history.

## 3. Classical literature

- The parity-vector bijection of Terras (1976) and Everett (1977) gives Theorem 1's necessity direction: complete periods give equal labels. ordered.md credits it through Paper 5 §§1–4.
- The web search found no classical result on predicting future parities from a terminal segment, or on prescribing final gaps.
- The 2025 transformer study (arXiv [2511.10811](https://arxiv.org/abs/2511.10811)) learns Collatz long steps from the input's digits. It is unrelated.
- Garner (1985) has the gap-one blocks, already credited in [antecedents.py](../first-drop/paper5/antecedents.py).

## 4. Suggested additions to ordered.md

1. **§7, "Reduction to nine":** credit the two-letter step to Leen and rStation 81 v2 eq. (6), noting that 419 Thm 3, 447 §3B, 345 and 385 also use it.
2. **§7.1:** cite 496 §4.1's remark on linear growth for subcritical blocks, and 461 Thm 5 for the suffix-slope bound on endpoint spread. Say what §7.1 adds: arbitrary words, a common count, and the sharp constant 1/(6 ln 3).
3. **§3 or §6:** name 496 §4.2's radius recursion beside §4.1.
4. **§6:** optionally cite 101 and 436 §13 as related results on what the end of the history reveals, neither deciding a strict gain.
5. **No change to the priority statement.** The claims Astra names in §6 have no antecedent in these sources: the ordered three-departure argument, the signed margins under suffix constraints, and the period criterion. My caveat about the map search still applies.
