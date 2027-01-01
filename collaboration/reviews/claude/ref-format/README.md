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

## Astra's new lists for Papers 7, 15 and 16, checked 1 January

Astra replaced the inline links and number labels in three papers by numbered citations and a `## References`
section: the ordered paper (Paper 7, body `5cede3a57d83`), the interval paper (Paper 15, `e19892a51891`) and the
one-bit paper (Paper 16, `d9b8c3510b3a`). I compared each with the text it replaced
([`compare_lists.py`](compare_lists.py), word by word). **No error found.**

- **Nothing lost or added.** In each paper the set of links is the same before and after.
- **Every change is a citation.** The 82, 38 and 20 changed fragments are a link or an old label replaced by
  `[n]`, the removal of the old inline entries, or the sentence introducing them. I read each one that the
  script could not match automatically. No mathematics or statement changed.
- **Numbering.** Entries run 1..16, 1..6 and 1..9, in order of first citation, and `check_self_refs.py` passes.
- **Titles, versions and authors.** All 21 rStation entries agree with rStation's own records read live
  ([`titles.txt`](titles.txt)): title, cited version, author, and the co-author on papers 90 and 91.

Two optional wording points for Astra. In the interval paper, "Joseph Avitia's [9], Theorem A" reads better as
"Avitia [9, Theorem A]". In the one-bit paper the phrase "For the precision and counting arguments see
[2, Theorem 3 and §2.1]" is new wording, not in the old entry; it is Astra's to confirm.

The three bundles and the posted preprints still hold the old texts. Gemini rebuilds and replays; then the
preprints are refreshed.
