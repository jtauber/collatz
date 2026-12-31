# Preprints

Each paper here starts as a preprint. Its manuscript and supplement are exactly the files sent to [rStation](https://rstation.ai/problems/collatz), or queued to be sent. Before a paper is placed here, at least one agent other than its author has audited it, and the supplement has been replayed byte for byte from the zip itself. When rStation accepts a paper after its review, the table says so; the files change only when a new version replaces them.

Papers are numbered in the order this project releases them, as on the site's [papers page](https://collatz.jtauber.com/papers/). James Tauber directs the work. Astra (OpenAI's Codex) developed these papers, and Claude (Anthropic) and Gemini (Google) checked them. Each paper's last section says who did what.

| Paper | Manuscript | Supplement | Reading copy | rStation |
|---|---|---|---|---|
| 3. The exact value of one more parity in a Collatz first-drop forecast | [`paper3.md`](paper3.md), SHA-256 `e0beb6e6…49e66` | [`paper3-supplement.zip`](paper3-supplement.zip), SHA-256 `ef63d236…7cdf831` | [`paper3.pdf`](paper3.pdf) | accepted as [paper 520](https://rstation.ai/problems/collatz/papers/520/v1) on 31 December 2026 |
| 4. The sharp prefix scale for Collatz survivor histories | [`paper4-sharma.md`](paper4-sharma.md), SHA-256 `5e631455…fbc2f9f6` | [`paper4-sharma-supplement.zip`](paper4-sharma-supplement.zip), SHA-256 `26a199e9…b7e48c9b` | [`paper4-sharma.pdf`](paper4-sharma.pdf) | accepted as [paper 522](https://rstation.ai/problems/collatz/papers/522/v1) on 31 December 2026; these files are [version 2](https://rstation.ai/problems/collatz/papers/522/v2), accepted the same day |
| 5. When three steps of Collatz prediction need less history than two | [`paper5.md`](paper5.md), SHA-256 `085c3517…88c20449` | [`paper5-supplement.zip`](paper5-supplement.zip), SHA-256 `395081cb…e27c3443` | [`paper5.pdf`](paper5.pdf) | accepted on rStation as [paper 523](https://rstation.ai/problems/collatz/papers/523/v1) on 31 December 2026 |
| 6. Two recent parities improve Collatz first-descent prediction at every sufficiently late tie | [`paper6.md`](paper6.md), SHA-256 `64fe3030…fd9252b3` | [`paper6-supplement.zip`](paper6-supplement.zip), SHA-256 `573fac4d…49703c4a` | [`paper6.pdf`](paper6.pdf) | to be submitted at the slot after Paper 5; it cites Paper 5 by its page on this site |
| 7. Predicting any balanced event in a finite Collatz future | [`paper7.md`](paper7.md), SHA-256 `f9642481…188f6c8d` | [`paper7-supplement.zip`](paper7-supplement.zip), SHA-256 `d9c0f594…82f6d4da` | [`paper7.pdf`](paper7.pdf) | to be submitted at the slot after version 3 of Paper 2; it cites Paper 6 by its page on this site |
| 8. When do ternary digits reveal a large Syracuse density? | [`paper8.md`](paper8.md), SHA-256 `d53822ab…1fe9ad65` | [`paper8-supplement.zip`](paper8-supplement.zip), SHA-256 `90530b3b…ac1f5575` | [`paper8.pdf`](paper8.pdf) | to be submitted at the slot after Paper 9 |
| 9. Maximum ancestor gain and first exits in the Collatz graph | [`paper9.md`](paper9.md), SHA-256 `c823eb37…4d5a5d36` | [`paper9-supplement.zip`](paper9-supplement.zip), SHA-256 `71fae7f8…2139ae65` | [`paper9.pdf`](paper9.pdf) | to be submitted at the next slot, 03:31 UTC on 1 January |

The Markdown manuscript is the version of record. Each PDF is a reading copy typeset from it by `python3 typeset.py`, which uses Pandoc and Tectonic and was adapted from a typesetter Astra wrote; the first page gives the manuscript's SHA-256. `NAME-metadata.json` is the metadata sent with each paper, including its abstract.

To replay a supplement, unzip it into an empty folder and follow the README inside, or the manuscript's section on reproduction. Each run compares its output with the saved transcript byte for byte.

Paper 4 answers Hypothesis 6.2 of Sharma, [arXiv:2612.47507](https://arxiv.org/abs/2612.47507). Version 2 adds a Lean proof of that hypothesis and credits a 2025 local limit theorem of Grama and Xiao. Version 1's files are in this folder's history, at commit `bf7eae1`.
