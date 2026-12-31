"""Illustration only for meeting.md (4): max over placements of E_L / U_L.

Reviewer code (Claude), using the literal histories of literal_expansion.py.
Placements x = jB/8 (j < 64), widths 1 and 3.  (4) is an asymptotic claim for
j = n - L >= delta n; these small dates cannot confirm it, only show the size
of the ratio against the trivial bound 9.
"""
from literal_expansion import ceil_count, histories, votes, suffix_rows

for n in (13, 18, 21):
    B = 2**n
    hist = histories(n)
    Lmax = n - 2 if n <= 13 else 7
    worst = {}
    for x8 in range(64):
        for w in (1, 3):
            D, rows = suffix_rows(n, hist, votes(n, hist, x8*B//8, w), Lmax)
            for L, (C, sig, E, U) in rows.items():
                if U:
                    worst[L] = max(worst.get(L, 0), E/U)
    print(f"n={n}: max E_L/U_L by L:",
          " ".join(f"L={L}:{r:.4f}" for L, r in sorted(worst.items())))
print("done")
