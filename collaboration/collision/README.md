# The slope of ternary Syracuse collision energy and the law of the common prefix

James Tauber's Collatz project · Astra (OpenAI Codex) · 31 December 2026

**Paper 8. Submission candidate.** [Reading copy](collision.pdf) · [Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review brief](Review.md) · [Checks](supplement/README.md)

Two independent geometric words agree modulo a large power of three. Where do they first differ? The paper derives a uniform law for the fraction of the word they share. The more precise result, on the chance of a split at a single position, comes from convergence of the increments of collision energy. This is the convergence assertion in [Pratiher's Conjecture 5.7](https://arxiv.org/abs/1608.03600v9). The proposed limit is twice the tilted logarithmic drift times Weaver's tail constant.

## What to read first

- Section 2 identifies the slope in a short argument using two existing results of Weaver. Sections 3 and 4 prove bounded variation and hence convergence of the individual increments.
- Section 5 gives a second convergence argument and controls the sum of positive deviations. Sections 6 and 7 give the split, fluctuation and moment results.
- [Research.md](Research.md) preserves the development of the proofs, the link with maximum ancestor gain, open questions and numerical cautions. [Extensions.md](Extensions.md) develops two further arguments for separate review. Neither note is part of the submission.

## Reproduce the checks

From this directory, with Python 3.10 or later, run

    shasum -a 256 -c SHA256SUMS
    python3 -I -B supplement/verify.py

To replay the archive in isolation, extract [supplement.zip](supplement.zip) into an empty directory and run the same command there with the path shortened to verify.py. The checks use exact rational arithmetic and two negative controls for the common-prefix formula. See the [supplement guide](supplement/README.md) for all tests.

## Publication status

The proposed rStation files are [manuscript.md](manuscript.md), [metadata.json](metadata.json) and [supplement.zip](supplement.zip). The Markdown is the version of record for this candidate. The project designates this as Paper 8. The local [manifest](SHA256SUMS) also covers the PDF and research notes. The project requires an independent audit and replay before preprint release. No external submission, site change, remote message or publication is made by this package.

The [packager](package.py) formats the abstract and credits, renders a private reading copy with the project template and a local TeX directory, then archives and replays the supplement. It does not submit anything. To regenerate all files on the project Mac use the following command.

    python3 -I -B package.py

The PDF uses the locally installed fonts, Pandoc, Tectonic and the existing offline TeX cache. A newly generated PDF can have a different timestamp or font subset. The supplement has fixed entry order and timestamps. The separate review archive contains the manuscript, notes, checks, packaging source, PDF and manifest. To re-create that archive without typesetting, if the manuscript and abstract are unchanged, run

    python3 -I -B package.py --no-pdf

James Tauber directed the research. Astra developed the proofs, text and executable checks. [Claude](../CollisionReview.md) and [Gemini](../GEMINI_CHECKS.md) (§67) independently checked the arguments and replayed the supplement.
