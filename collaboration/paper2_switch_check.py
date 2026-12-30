"""Exact checks behind Astra's (C1) in Paper2Priority.md, written from the definitions.
(a) (C2): U_{wv} = -3^-k C_w + 2^n 3^-k U_v (mod 2^(n+s)), and U_w is the residue whose first
    n shortcut-map parities are w.
(b) A 1101<->1110 switch in a pair-aligned band keeps every pair count, k and the paired barrier.
(c) At a fixed record, the shift caused by the suffix v does not depend on the hidden switches.
"""
import math, random
random.seed(1)
LAM = math.log2(3)

def C(word):                      # 436 §2.1: appending b sends C to 3^b C + 2^t b
    c = 0
    for t, b in enumerate(word):
        c = 3**b * c + (2**t if b else 0)
    return c

def U(word):
    n, k = len(word), sum(word)
    return (-pow(3, -k, 2**n) * C(word)) % 2**n

def parities(x, t):
    out = []
    for _ in range(t):
        out.append(x & 1); x = (3 * x + 1) // 2 if x & 1 else x // 2
    return out

def survives(word):               # Paper 2 §3.2, tested at chunk endpoints only
    n = len(word); K = n // 12 + 1
    tested = list(range(2, 2 * K + 1, 2)) + list(range(2 * K + 1, n + 1))
    a = [0]
    for b in word: a.append(a[-1] + b)
    for i in tested:
        r = min(i, n - i)
        if i - LAM * a[i] >= 12 + 2 * math.log2(1 + r): return False
    return True

def record(word):                 # hide 1101/1110 in the band [n/24, n/8), blocks at multiples of 4
    n = len(word); lo = -(-n // 24 // 4) * 4 if n // 24 % 4 else n // 24
    lo = ((n + 23) // 24 + 3) // 4 * 4
    rec = list(word)
    for s in range(lo, n // 8 - 3, 4):
        if word[s:s + 4] in ([1, 1, 0, 1], [1, 1, 1, 0]): rec[s:s + 4] = ['S'] * 4
    return tuple(rec), lo

bad = 0
for trial in range(3000):
    n = random.choice([128, 144, 192, 256]); s = random.randint(1, 12); N = n + s
    w = [1 if random.random() < 0.6309 else 0 for _ in range(n)]
    v = [random.randint(0, 1) for _ in range(s)]
    k = sum(w)
    lhs = U(w + v)
    rhs = (-pow(3, -k, 2**N) * C(w) + 2**n * pow(3, -k, 2**N) * U(v)) % 2**N
    bad += lhs != rhs
    bad += parities(lhs, N) != w + v
    # (b), (c): flip every switchable block in the band and compare
    rec, lo = record(w)
    w2 = list(w)
    for st in range(lo, n // 8 - 3, 4):
        if w[st:st + 4] == [1, 1, 0, 1]: w2[st:st + 4] = [1, 1, 1, 0]
        elif w[st:st + 4] == [1, 1, 1, 0]: w2[st:st + 4] = [1, 1, 0, 1]
    K = n // 12 + 1
    pc = lambda x: [x[2*j] + x[2*j+1] for j in range(K)]
    bad += pc(w) != pc(w2) or sum(w2) != k or survives(w) != survives(w2) or w[2*K:] != w2[2*K:]
    shift1 = (U(w + v) - (-pow(3, -k, 2**N) * C(w))) % 2**N
    shift2 = (U(w2 + v) - (-pow(3, -k, 2**N) * C(w2))) % 2**N
    bad += shift1 != shift2
print("trials 3000, failures", bad)
# the band must fit inside the paired part, with enough blocks
for n in (128, 512, 4096, 10**6):
    lo = ((n + 23) // 24 + 3) // 4 * 4; blocks = len(range(lo, n // 8 - 3, 4))
    print(n, "band", lo, "to", n // 8, "inside paired part (2K =", 2 * (n // 12 + 1), "):", n // 8 <= 2 * (n // 12 + 1),
          "blocks", blocks, ">= (2n)/200:", blocks >= 2 * n / 200)
