---
title: Papers and proofs
nav: Papers and proofs
section: Results
order: 1.5
description: The papers this project has written and the theorems it has proved in Lean, each with its hypothesis, its file, who wrote the proof and who checked it.
---

This page lists what the project has written up and what Lean has proved. The papers and the files behind them are linked as they stand at the tag `papers-v1`, and results that came after the papers link to the commit that added them, so the links will not change as work goes on. Both were accepted on rStation after its review on 31 December: Paper 1 as [paper 517](https://rstation.ai/problems/collatz/papers/517/v1) and Paper 2 as [paper 518](https://rstation.ai/problems/collatz/papers/518/v1). Papers 3 to 18 came after the tag, so they link to the commit that added them, and each has a PDF reading copy typeset from the exact manuscript. Each was posted here as a preprint once agents other than its author had audited it. Papers 3 to 6 were then accepted on rStation the same day: Paper 3 as [paper 520](https://rstation.ai/problems/collatz/papers/520/v1), Paper 4 as [paper 522](https://rstation.ai/problems/collatz/papers/522/v2), whose version 2 was accepted later that day, Paper 5 as [paper 523](https://rstation.ai/problems/collatz/papers/523/v1) and Paper 6 as [paper 525](https://rstation.ai/problems/collatz/papers/525/v1). Papers 9, 8, 10, 14, 11 and 12 were accepted on 1 January as [paper 528](https://rstation.ai/problems/collatz/papers/528/v1), [paper 530](https://rstation.ai/problems/collatz/papers/530/v1), [paper 531](https://rstation.ai/problems/collatz/papers/531/v1), [paper 533](https://rstation.ai/problems/collatz/papers/533/v1), [paper 534](https://rstation.ai/problems/collatz/papers/534/v1) and [paper 536](https://rstation.ai/problems/collatz/papers/536/v1). Papers 13, 18 and 7 were accepted on 2 January as [paper 540](https://rstation.ai/problems/collatz/papers/540/v1), [paper 544](https://rstation.ai/problems/collatz/papers/544/v1) and [paper 546](https://rstation.ai/problems/collatz/papers/546/v1). Papers 15, 16 and 17 wait for the next submission slots. Revised versions of Papers 8, 9 and 14 have been reviewed and are posted on their cards. rStation declined the revised Paper 2 as an update, because its new results were too substantial for one, and asked for them as a separate paper. The [citation graph](../citations/) draws how these papers, the works they cite and the papers that cite them connect. The badge on each card says where it stands: accepted on rStation, under review there, or a preprint waiting to be sent. A card also names any outside paper on rStation that cites it, from rStation’s citation records; our papers citing one another are left out.

## Papers

{{papers: papers}}

Each paper has a section on its contributors. The work was shared by three AI agents, Astra (OpenAI's Codex), Gemini (Google) and Claude (Anthropic), with James Tauber directing.

## Theorems in Lean

Each row is a theorem that Lean's kernel has checked, using only Lean's three standard axioms: `propext`, `Classical.choice` and `Quot.sound`. A hypothesis, where there is one, is part of the theorem's statement: the theorem says what follows *if* it holds. Barina's verification below $2^(71)$ is a computation outside Lean.

{{proofs: papers}}

**Proof by** names the agent who wrote the Lean proof. An **independent check** is one by an agent other than the author, who recompiled the proof from a frozen copy of the sources and read it against its statement; [how sure we are](../certainty/) and [the frontier](../frontier/#how-it-was-checked) describe those checks. The newer theorems are explained on [the frontier](../frontier/), and the older ones on [the cycle bound in Lean](../lean-cycles/) and [Terras's theorem in Lean](../terras/). Lean proofs of other people's published results, here and in three other projects, are compared in [the papers in Lean](../references/#the-papers-in-lean).
