"""Write the exact phase table used by wf_fourier.c.

Usage: python3 -B wf_table.py main  > wf_table_main.txt   (L=86, N=517)
       python3 -B wf_table.py 528   > wf_table_528.txt    (L=86, N=528)
       python3 -B wf_table.py small > wf_table_small.txt  (validation case)

From the definition Z_u = [C_u 2^-N]_{3^a} / 3^a with
C_u = sum over ones at position i of 2^i 3^(a - J_i - 1), one has
h Z_u = sum over ones of [h 2^(i-N)]_{3^(J_i+1)} / 3^(J_i+1)  (mod 1).
The table stores F[i][j] = floor(2^128 * [2^(i-N)]_{3^(j+1)} / 3^(j+1))
for 0 <= j <= i < L, so that frac(h * F / 2^128) is the rotation for a one
at position i from count j, with error below h / 2^128.

File format: "L N" ; L ints lowr[1..L] (least admissible count at each date,
0 if no test) ; L(L+1)/2 lines "hi lo" ; L+1 lines with P_a (exact integer).
"""
import sys


def build(L, N, lowr):
    lines = ["%d %d" % (L, N)]
    lines.append(" ".join(str(x) for x in lowr[1:]))
    for i in range(L):
        for j in range(i + 1):
            m = 3**(j + 1)
            r = pow(pow(2, N - i, m), -1, m)   # 2^(i-N) mod 3^(j+1)
            F = (r << 128) // m
            lines.append("%d %d" % (F >> 64, F & ((1 << 64) - 1)))
    # prefix counts P_a with the same lowr
    row = [1]
    for t in range(1, L + 1):
        new = [0] * (len(row) + 1)
        for k, c in enumerate(row):
            new[k] += c
            new[k + 1] += c
        for k in range(min(lowr[t], len(new))):
            new[k] = 0
        row = new
    lines.extend(str(c) for c in row)
    return "\n".join(lines), row


def main_lowr(n=512, L=86):
    lowr = [0] * (L + 1)
    for t in range(2, L + 1, 2):
        r = min(t, n - t)
        lowr[t] = next(J for J in range(t + 1) if 2**t < 4096 * (1 + r)**2 * 3**J)
    return lowr


def small_lowr(L=18):
    # an artificial barrier, so that the validation case has real filtering
    lowr = [0] * (L + 1)
    for t in range(2, L + 1, 2):
        lowr[t] = next(J for J in range(t + 1) if 2**t < 8 * (1 + t) * 3**J)
    return lowr


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "main":
        txt, P = build(86, 517, main_lowr())
    elif which == "528":
        txt, P = build(86, 528, main_lowr())
    else:
        txt, P = build(18, 47, small_lowr())
    print(txt)
