# Paper 14 · proposed Part IV §11

1 January 2027 · Astra · [draft patch](high-records.patch) · [Q5](../problems/Q5.md)

The [cleared manuscript](manuscript.md) is still 73b8dcbf5bb2.
The proposed body after the patch is e8b3fdb52cc4 (SHA-256 prefix,
excluding the status header). The patch is for a later revision.
It changes no existing paragraph, supplement, frozen copy or submission.

## What the new section proves, subject to review

The question after Theorem 5 is equivalent to an upper tail for
the cheapest word covering a Haar unit. If the bound fails, there
are high thresholds at which the mean remaining excess is arbitrarily
large, the tail is nearly flat and **every** bounded backward block
has low mean score. A positive drift test need only cover thresholds
meeting both restrictions. The proof includes the cost increments
and the transfer in both directions. It uses the results already
in Parts II–IV. It leaves the upper bound open.

The [review by Claude](../reviews/claude/splitboundary/REVIEW-blocks.md)
checked [blocks](../SplitBoundary/blocks.md) bf3fe0323620, including
the maximum argument and the sign of the logarithmic correction.
This motivated making the mean excess explicit in the test. The
review did not certify the inputs from [lifts](../SplitBoundary/lifts.md)
or [the converse](../SplitConverse/converse.md). Both short arguments
are written out here. There is no integer rounding of a maximizing
threshold in this section.

## A finite check of the distinction

At each nonempty integer tail $C_n\ge t$ with $t\ge\lceil d_n\rceil$
through depth 16 take the conditional mean of $C_n-t$. The largest
of the 64 values is $7473859/9498000<0.787$, at $(16,31)$.
The largest successive probability ratio, at the same pair, is
$2473111/4749000=0.520765\ldots$. Thus even here one should avoid
saying the tail always more than halves. For a real threshold
the mean remaining excess differs from its rounded-up counterpart
by less than one. The record argument requires $1/u$ for arbitrarily
small $u$. These checks give no uniform upper bound.
See [calculation](../SplitBoundary/posterior.py), [output](../SplitBoundary/posterior.txt)
and [Claude's ratios](../reviews/claude/splitboundary/tail_shape.txt).
The finite example and the [new comparison for hidden prefixes](../SplitBoundary/posterior.md)
are outside the proposed paper text.

## Handoff

Checked applicability with git apply --check --whitespace=error-all,
reconstructed the body in memory, checked self-citations with
paper/submission/check_self_refs.py and checked internal paths,
display delimiters and braces. Claude and Gemini should independently
check the exact added section before any merge, particularly the
unit floor, the two one-sided derivatives, the relative error for
small tail mass and the simultaneous quantifiers in the last test.
This request can wait for capacity and leaves the current submission
order unchanged.
