"""Exact data for the independent scan, written from the note and Paper 2.

Outputs (in this folder):
  angles.txt  i k hi lo : floor(2^128 * r/m), r = 2^(i-517) mod m, m = 3^(k+1)
  lower.txt   j cmin    : least count passing the even-date test at j <= 86
  weights.txt a D_a(512)/N(512) as a double (for the aggregate peak only)
  counts.json P[a] (admissible 86-bit prefixes of count a) and D[n][a]
              (admissible suffixes of length n-86 for the paired barrier
              at clock n, 504 <= n <= 516), all exact integers.

The suffix counts use a forward recursion, one start count at a time.
Run: python3 -B gen_data.py
"""
import json

N, L0 = 517, 86


def test_ok(n, j, c):
    """Paper 2 barrier at date j for clock n: 2^j < 4096 (1+min(j,n-j))^2 3^c."""
    return 2**j < 4096*(1+min(j, n-j))**2*3**c


def dates(n):
    K = n//12+1
    return set(range(2, 2*K+1, 2)) | set(range(2*K+1, n+1))


def cmin(n, j):
    return next(c for c in range(j+1) if test_ok(n, j, c))


def prefixes():
    row = [1]
    lower = {}
    for j in range(1, L0+1):
        new = [0]*(j+1)
        for c, m in enumerate(row):
            new[c] += m
            new[c+1] += m
        if j % 2 == 0:
            # The note's test uses (1+j)^2; equal to Paper 2's for n >= 172.
            lo = next(c for c in range(j+1) if 2**j < 4096*(1+j)**2*3**c)
            lower[j] = lo
            for c in range(lo):
                new[c] = 0
        row = new
    return row, lower


def suffixes(n):
    ds = dates(n)
    assert sorted(d for d in ds if d <= L0) == list(range(2, L0+1, 2))
    thresholds = {j: cmin(n, j) for j in ds if j > L0}
    out = []
    for a in range(L0+1):
        vec = {a: 1}
        for j in range(L0+1, n+1):
            new = {}
            for c, m in vec.items():
                new[c] = new.get(c, 0)+m
                new[c+1] = new.get(c+1, 0)+m
            if j in thresholds:
                t = thresholds[j]
                new = {c: m for c, m in new.items() if c >= t}
            vec = new
        out.append(sum(vec.values()))
    return out


def main():
    P, lower = prefixes()
    with open("lower.txt", "w") as f:
        for j in range(1, L0+1):
            f.write(f"{j} {lower.get(j, 0)}\n")
    with open("angles.txt", "w") as f:
        for i in range(L0):
            for k in range(i+1):
                m = 3**(k+1)
                r = pow(2, i-N, m)
                q = (r << 128)//m
                f.write(f"{i} {k} {q >> 64:016x} {q & ((1 << 64)-1):016x}\n")
    D = {n: suffixes(n) for n in range(504, 517)}
    json.dump({"P": [str(x) for x in P],
               "D": {str(n): [str(x) for x in v] for n, v in D.items()}},
              open("counts.json", "w"))
    tot = sum(p*d for p, d in zip(P, D[512]))
    print("active a at n=512:", [a for a in range(L0+1) if P[a]*D[512][a]][0],
          "to", [a for a in range(L0+1) if P[a]*D[512][a]][-1])
    print("survivors at n=512:", tot)
    print("lower:", lower)


if __name__ == "__main__":
    main()
