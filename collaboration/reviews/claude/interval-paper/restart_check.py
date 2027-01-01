"""Second-review check of Part IX §4 of the interval paper (restart clocks), written without the supplement's code.

Recomputes b_i and C_i' in exact rationals, checks the conditions the proof uses, and compares with the table
in the manuscript. Also checks the two arithmetic facts quoted in the text. Run: python3 -I -B restart_check.py"""
from fractions import Fraction as Fr
from math import ceil

ROWS = {  # depths: (A, c, Q, restarts, printed clocks at i = 3, 6, 9, 12, printed exponents at 4n, 8n, 12n, 16n)
    "9/9": ("0.93826", "0.404", 2048, 9, ["3.9459", "7.9318", "11.9251"], ["0.94", "0.93831", "0.938262"]),
    "9/11": ("0.93660", "0.405", 2048, 9, ["3.9445", "7.9301", "11.9234"], ["0.93824", "0.93665", "0.936602"]),
    "16/25": ("0.9334407", "0.4894", 2**18, 12, ["3.9448", "7.9322", "11.9312", "15.9311"],
              ["0.93598", "0.93355", "0.933445", "0.933441"]),
}
ok = True
for name, (A, c, Q, k, clocks, exps) in ROWS.items():
    A, c = Fr(A), Fr(c)
    b, C = [Fr(1)], [Fr(0)]
    for i in range(k):
        d = (b[i] - A) / (b[i] + c)
        t_over_n = Fr(4, 3) - Fr(13, 3 * Q) - d / 3        # t <= n + (n - delta - 13n/Q)/3
        conds = [0 < d < Fr(1, 20),                         # so l >= 19n/20 and the induction applies
                 2 * C[i] + 1 <= Fr(2**60, 10**12),         # the two spare bits and the rounding fit in 1e-12 n
                 t_over_n >= 1]                             # the first observation, at j = n, is not the later one
        ok &= all(conds)
        C.append(t_over_n + (1 - d) * C[i] + Fr(1, 10**12))
        b.append(b[i] * (1 - d) + Fr(1, 10**9))
    for m, (clock, e) in enumerate(zip(clocks, exps)):
        i = 3 * (m + 1)
        up = ceil(C[i] * 10**4) / 10**4
        good = C[i] <= Fr(clock) and Fr(clock) - C[i] < Fr(1, 10**4) and b[i] <= Fr(e) and C[i] < Fr(4 * i, 3)
        ok &= good
        print(f"{name:6} i={i:2}  C'={float(C[i]):.6f} (printed {clock}, least 4-place bound {up:.4f})  "
              f"b={float(b[i]):.9f} (printed {e})  saving on {4 * i // 3}n: {float(Fr(4 * i, 3) - C[i]):.4f}n  {'ok' if good else 'MISMATCH'}")
ok &= Fr(20, 19) ** 12 < 2 and 35 * 10**12 < 2**60
print("(20/19)^12 < 2 and 35e12 < 2^60:", Fr(20, 19) ** 12 < 2 and 35 * 10**12 < 2**60)
print("ALL OK" if ok else "FAILED")
