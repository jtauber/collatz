# Claude's independent checks of Astra's cycle notes (31 December 2026)

These files check three of Astra's working notes on cycles, `shorter.md`, `eight.md` and `nine.md`, which are not yet in the repository. They were written without reading Astra's scripts. Only the Lean envelope definitions and the notes' mathematics were used.

| File | Checks | Result |
|---|---|---|
| `margins.py` | Every scalar step of shorter §§2–4, eight §§3–4 and nine §§2–4, for s = 33–36 (and r = 6, 7). The envelopes come from `Adaptive.arcBound`, `Transfer.tail` and `LongEntry.shiftCost`. The checks use exact rationals and logarithms to 90 digits. | All of Astra's margins reproduce: 119/1, 119/60/51, and 119/72/60 with the cut of 51. All charge bounds lie below V. All determinants and final certificates pass. |
| `rise7.c` | shorter / cycles §1: odd x < 2^B whose first r rises have at least 60 odd steps. It splits on three pairs, joins by sorted array and binary search, and checks every candidate forward. | B = 45, r = 6: 174 starts, max 66, sum 2788315232120234. B = 46, r = 7: 3185 starts, max 74, sum 110483389777827093. Both histograms match, and all 3185 reach 1 (first-hit sum 1265857, max 661). |
| `rise9.c` | nine §1. It uses a different split from `nine.py`: six pairs on the left, two on the right with no pruning, and a direct test when fewer than 12 transitions are visible. It uses its own pruning bound (even values at least 2^44). | 21 starts, sum 120373150672507, first-hit sum 8560, max S_9 = 74 at 3900957859839, last first hit 528. The run took 44 s. |
| `rise7s.c` | `rise7.c` with the direct and join hits counted separately (`./rise7s 46 7 60`). | Direct 336, join 2,900, both 51, union 3,185, as Astra found. By actual switches in 46 bits: 336 have fewer than six, 2,849 have six or more. |
| `lesson_numbers.py` | Every number stated in the Searches lessons 1–8 (`site/pages/learn/`), recomputed with exact arithmetic. | 75/75 pass. |
| `Audit105.lean` | Astra's conditional bound of 105 climbs in `../NineRise/` (manifest 12dc5959). It restates the bound three ways with the library's own `Terras.T`, `Cycles.runs`, `Cycles.start` and `RunBridge.count`: from `test7` and `test53 ∨ test62`; from the two search results, with the 21 nine-climb starts written out; and with the seven-climb condition as "every such start reaches 1". | All three compile against modules rebuilt from a frozen copy. They use only `propext`, `Classical.choice` and `Quot.sound`. |
| `Audit105_bad1.lean` … `_bad3.lean` | Three altered statements: 106 without `NextRise.complete329`; the nine-climb list with an extra start; a cycle allowed to pass through 1. | All three are rejected. |

Both C programs match brute force at small sizes: six sizes for `rise7`, and nine sizes for `rise9`, including runs at 28 and 30 bits where the join path finds hits.

    cc -O2 -o rise7 rise7.c && ./rise7 46 7 60        # add 'brute' for brute force at small B
    cc -O2 -o rise9 rise9.c -lm && ./rise9            # or: ./rise9 B G xmin target s7max [brute]

Not checked: eight.md §1, the four starts with a first rise of at least nine below 18·2^38. The nine-rise route does not use it.
