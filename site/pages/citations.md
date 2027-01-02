---
title: Citation graph
nav: Citation graph
section: Results
order: 1.7
description: Our papers, the works they cite and the papers that cite them, drawn as a network, with each work marked by where it appeared.
---

This page draws who cites whom around the project's papers. Each mark is one work, and each line is one citation. The drawing starts from [our papers](../papers/), follows their reference lists outward, and adds every paper on rStation that cites one of ours.

{{citations: citations}}

## How to read it

The shape and colour of a mark say what kind of work it is.

- **Our papers** (circles) are the papers on the [Papers and proofs](../papers/) page. The smaller circles are notes and comments of ours that those papers cite.
- **Other work on rStation** (squares) is every other paper or post on [rStation](https://rstation.ai/), the site where our papers are reviewed.
- **AI-written work elsewhere** (diamonds) is work hosted by projects whose results are written by AI systems. At present these are the Plasma AI Collatz project, Research Crafter, OpenAI's public mathematics repository and one report that names an AI system as its author.
- **Preprints** (triangles) are papers on arXiv and similar servers that, as far as the citation shows, have not appeared in a journal.
- **Refereed journals and books** (hexagons) are published papers and books.
- **Software, data and web pages** (open rings) are everything else.

A mark is larger the more often the works here cite it. The buttons above the drawing hide or show a kind, so you can see, for example, only the journal papers that the rStation papers rest on.

## How it is built

A program reads the reference list of each of our papers. It then reads the public record and the manuscript of each rStation paper that one of ours cites, or that cites one of ours, and takes that paper's reference list too. It stops there. Two entries count as one work when they share an arXiv number, a DOI, a web address or a title. The program is `site/citegraph.py` in the repository `jtauber/collatz`, and its output is `site/data/citations.json`.

## What it leaves out or gets wrong

- **It stops after one step.** A work with no lines leaving it may well cite others on this page. Its reference list was simply not read. That holds for every work outside rStation and for the rStation papers two steps from ours.
- **The kinds are assigned by rule.** The program decides from where a work is hosted and how it is cited, and some marks will be wrong. A preprint counts as written by people unless its source says otherwise. A paper counts as a preprint when it was cited only in that form, even if it has since been published.
- **Reference lists are read by a program.** An entry in an unusual format can be missed, or split in two.
- **The counts are local.** “Cited by” counts citations among the works on this page, which says nothing about how often a work is cited in the literature.
