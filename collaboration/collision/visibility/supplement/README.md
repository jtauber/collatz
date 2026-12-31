# Exact checks for When do ternary digits reveal a large Syracuse density?

Run in this directory with Python 3.10 or later. Only the standard library is needed.

    python3 -I -B verify.py

The driver runs both scripts in isolated processes, normalises CRLF line endings and requires an exact match to expected.txt. Each check raises on failure independently of Python's assertion settings. No downloads or other project files are needed.

## Digits, branches and stopped compositions

In digits.py the routine advance uses the cyclic difference equation for the complete geometric first-letter sum from the collision-energy supplement. At depth n it loops through the units modulo 3 to the power n by repeated division by two. Each step halves the accumulated value and adds three halves of the suffix density when the preceding unit is 1 modulo 3. The first lap fixes the geometric tail by division by one minus two to the negative period. The second lap records the exact values. Every level is checked for mass one and projection to the previous level.

There are 729 terminal cells and six choices of cap. A branch is pruned only if its best possible future multiplier, with every unused letter equal to one, cannot cross by depth six. Thus no alphabet cutoff is used to compute the densities or crossing prefixes. The finite cap is the remaining density after all first crossings through the terminal depth are removed. Survival through that depth from level one supplies a valid lower bound for each shorter continuation. The variable named p0 in this script is this finite probability.

The recorded counts pool cases over caps and thresholds. A nested case is a cap and cell with positive contributions at two or more lengths. Multiple and missed count the two types of error in (9) at finite depth. The adaptive test keeps the first visible projected word, observes that its selection event is a union of cells of the appropriate depth and checks the local maximal bound. It truncates the observation delay at the terminal depth. The false positive check sums the signed error over each observed level set. The gap check includes every later estimate through depth six.

A separate test enumerates every nonempty word with at most five letters and sum at most eleven. At four boundaries it checks the reversal of the cap and averages the outside density over the inner cylinder at each first drop. It verifies the weighted increment before taking expectations. Two controls replace the tilted excess coefficient by the original probability and remove the last forward letter in place of the first.

## Passage

In passage.py the forward calculation counts surviving words by depth and letter sum. At each step a cumulative sum appends every possible positive letter. A state can be dropped if the terminal gain would still be too small even with all remaining letters equal to one. A word with k letters of total s has tilted mass 3^k / 4^s.

For seven caps through depth ten a second calculation generates all compositions at every potential crossing length and tests the minimum of reversed partial gains against the overshoot. The counts agree separately at every length and total. A control uses only positivity of the reversed log increments' partial sums. The final five probabilities use the forward calculation alone. Their boundaries and probabilities are exact rationals. The transcript rounds only those five results to eight decimal places.

These tests do not estimate either unknown tail constant. They check finite identities used in the proofs and make no claim to verify an infinite limit computationally.
