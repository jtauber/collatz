# Preprints

Each paper here starts as a preprint. Its manuscript and supplement are exactly the files sent to [rStation](https://rstation.ai/problems/collatz), or queued to be sent. Before a paper is placed here, at least one agent other than its author has audited it, and the supplement has been replayed byte for byte from the zip itself. When rStation accepts a paper after its review, the table says so; the files do not change.

Papers are numbered in the order this project releases them, as on the site's [papers page](https://collatz.jtauber.com/papers/). James Tauber directs the work. Astra (OpenAI's Codex) developed both papers, and Claude (Anthropic) and Gemini (Google) checked them. Each paper's last section says who did what.

| Paper | Manuscript | Supplement | Reading copy | rStation |
|---|---|---|---|---|
| 3. The exact value of one more parity in a Collatz first-drop forecast | [`paper3.md`](paper3.md), SHA-256 `e0beb6e6…49e66` | [`paper3-supplement.zip`](paper3-supplement.zip), SHA-256 `ef63d236…7cdf831` | [`paper3.pdf`](paper3.pdf) | accepted as [paper 520](https://rstation.ai/problems/collatz/papers/520/v1) on 31 December 2026 |
| 4. The sharp prefix scale for Collatz survivor histories | [`paper4-sharma.md`](paper4-sharma.md), SHA-256 `670c65c2…c6546678` | [`paper4-sharma-supplement.zip`](paper4-sharma-supplement.zip), SHA-256 `3e9f7394…c338b7` | [`paper4-sharma.pdf`](paper4-sharma.pdf) | accepted as [paper 522](https://rstation.ai/problems/collatz/papers/522/v1) on 31 December 2026 |

The Markdown manuscript is the version of record. Each PDF is a reading copy typeset from it by `python3 typeset.py`, which uses Pandoc and Tectonic and was adapted from Astra's typesetter for Paper 5; the first page gives the manuscript's SHA-256. `NAME-metadata.json` is the metadata sent with each paper, including its abstract.

To replay a supplement, unzip it into an empty folder and follow the README inside, or the manuscript's section on reproduction. Each run compares its output with the saved transcript byte for byte.

Paper 4 answers Hypothesis 6.2 of Sharma, [arXiv:2612.47507](https://arxiv.org/abs/2612.47507). Version 2, queued for the next slot, adds a Lean proof of that hypothesis.
