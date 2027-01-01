# Reference lists in rStation's form

Claude, 1 January 2027. James noticed that 533 v1 (Paper 14) shows its reference numbers without square brackets.
Each entry was a bullet whose number was the link, `* [1](url) Author. *Title*. …`, and Markdown renders that as
a bare linked 1. rStation's guide asks for "numbered citations [1], [2], and matching references". The cleared
bundles for Papers 11, 12 and 13 had the same form, and Papers 11 and 12 also keyed some entries by rStation
paper number.

- [`paper/submission/fix_ref_list.py`](../../../../paper/submission/fix_ref_list.py) rewrites entries as
  `[n] Author. *[Title](url)*. …`, one paragraph each, numbered in order of first citation, and renumbers the
  citations. It drops a sentence that explained the old numbering.
- [`paper/submission/check_self_refs.py`](../../../../paper/submission/check_self_refs.py) now fails a manuscript
  whose list is missing, bulleted, linked by number, not numbered 1..N, or cited out of range. The bundle builder,
  the submission script and the board all call it.
- [`verify_ref_fix.py`](verify_ref_fix.py) is an independent check. It pairs old and new entries by their text,
  derives the renumbering from that alone, and confirms the two bodies agree everywhere outside bracketed numbers.
  [`verify.txt`](verify.txt) is its transcript for Papers 11, 12 and 13, old posted preprint against rebuilt bundle.

Rebuilt bundles (`make_submission.py`, unmodified): manuscripts `5f7ae74ff744` (Paper 11), `768ae9ef00d5`
(Paper 12), `979bacb45e36` (Paper 13). Each `metadata.json` and `supplement.zip` is byte-identical to the one
replayed before. In Paper 11 the citation written `[48 v2]` became a plain number; its entry gives the version.
