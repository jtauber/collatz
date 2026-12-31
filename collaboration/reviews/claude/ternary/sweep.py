"""Independent full-period comparison of true and proxy votes (Claude,
review of ternary.md 987b0e5a).  Shares no code with ternary.py.

Run:  uv run --offline --with numpy python -B sweep.py

Method.  For each date the positive words are enumerated (recon.words).
The true votes D_b(x) for every endpoint x of the period [0, 8B) are
cyclic window sums of an array indexed by the start z (8 lifts per word).
The proxy votes G_b(x) are cyclic window sums of an array indexed by
floor(B*y/P) and built from the terminal histogram {y: count} alone.
A third array places each departure at the tag proxy
  z + l*floor(A/l)  (largest integer = z mod l that is <= By/P).

Reported per (n, w): words, endpoints with D0*D1<0, with G0*G1<0,
endpoints where (D0,D1) != (G0,G1), max |D_b-G_b|; then the bound
2*ceil(d/4) of (1), the bound 8*sum floor(A) on mismatches, and for
tags l = 2, 4, 8 the mismatch count against 8*sum l*floor(A/l); and the
number of odd multiples of B/8 where the proxy fails (the grid of the note
is B/4).
"""
import numpy as np
from recon import count_k, words, LAB


def window(arr, wB):
    """Cyclic sums s[x] = sum arr[x .. x+wB-1] over a period len(arr).
    int32 is ample: the total absolute mass is at most 8 times the
    number of words."""
    Q = len(arr)
    c = np.empty(Q + wB + 1, dtype=np.int32)
    c[0] = 0
    np.cumsum(arr, out=c[1:Q+1])
    np.cumsum(arr[:wB], out=c[Q+1:])
    c[Q+1:] += c[Q]
    out = c[wB:wB+Q] - c[:Q]
    del c
    return out


def run(n):
    k = count_k(n)
    B, P = 1 << n, 3**k
    Q = 8*B
    Pinv = pow(P, -1, B)
    d = k // 3
    lab = np.array(LAB, dtype=np.int64)
    W = []
    for bits, C in words(n, k):
        z = (-C*Pinv) % B
        y = (P*z + C) // B
        W.append(((bits >> (n-1)) & 1, z, y, C // P))
    hist = [{}, {}]
    for b, z, y, _ in W:
        hist[b][y] = hist[b].get(y, 0) + 1
    j8 = np.arange(8, dtype=np.int64)
    sumA = sum(fa for *_, fa in W)
    rows = []
    cells = []
    for b in (0, 1):
        Wb = [t for t in W if t[0] == b]
        cells.append((np.array([t[1] for t in Wb], dtype=np.int64),
                      np.array([t[2] for t in Wb], dtype=np.int64),
                      np.array([t[3] for t in Wb], dtype=np.int64)))

    def votes(place, w):
        """Window sums with each departure of cell b at place(b) (+ jB)."""
        out = []
        for b in (0, 1):
            pos, val = place(b)
            arr = np.zeros(Q, dtype=np.int32)
            np.add.at(arr, pos.ravel() % Q, val.ravel())
            out.append(window(arr, w*B))
            del arr
        return out

    def true_place(b):
        z, y, _ = cells[b]
        return z[:, None] + j8*B, lab[(y[:, None] + j8*P) % 8]

    def proxy_place(b):          # terminal histogram only
        ys = np.array(list(hist[b].keys()), dtype=np.int64)
        cs = np.array(list(hist[b].values()), dtype=np.int64)
        u = np.array([(B*int(v)) // P for v in ys], dtype=np.int64)
        return u[:, None] + j8*B, cs[:, None]*lab[(ys[:, None] + j8*P) % 8]

    def tag_place(l):
        def place(b):
            z, y, fa = cells[b]
            return (z + l*(fa // l))[:, None] + j8*B, lab[(y[:, None] + j8*P) % 8]
        return place

    for w in (1, 3):
        D = votes(true_place, w)
        G = votes(proxy_place, w)
        true_win = int(np.sum(np.sign(D[0])*np.sign(D[1]) < 0))
        proxy_win = int(np.sum(np.sign(G[0])*np.sign(G[1]) < 0))
        mism = int(np.sum((D[0] != G[0]) | (D[1] != G[1])))
        err = int(max(np.max(np.abs(D[0]-G[0])), np.max(np.abs(D[1]-G[1]))))
        # exact grid: equality at every multiple of B/4
        g = np.arange(0, Q, B//4)
        assert np.all(D[0][g] == G[0][g]) and np.all(D[1][g] == G[1][g])
        g8 = np.arange(B//8, Q, B//4)            # odd multiples of B/8
        off8 = int(np.sum((D[0][g8] != G[0][g8]) | (D[1][g8] != G[1][g8])))
        bound1 = 2*(-(-d // 4))
        assert err <= bound1
        assert mism <= 8*sumA
        del G
        tag_rows = []
        for l in (2, 4, 8):
            T = votes(tag_place(l), w)
            mm = int(np.sum((D[0] != T[0]) | (D[1] != T[1])))
            cap = 8*sum(l*(fa // l) for *_, fa in W)
            assert mm <= cap
            tw = int(np.sum(np.sign(T[0])*np.sign(T[1]) < 0))
            tag_rows.append((l, mm, cap, tw))
            del T
        rows.append((n, w, len(W), true_win, proxy_win, mism, err, bound1,
                     8*sumA, tag_rows, off8))
    return rows


def main():
    print("n w paths true_wins proxy_wins mismatched_vectors max_cell_error"
          " | bound(1) 8*sum(floorA) | tag l: mismatches cap tag_wins"
          " | mismatches at odd multiples of B/8")
    for n in (5, 10, 13, 18, 21):
        for r in run(n):
            n_, w, paths, tw, pw, mm, err, b1, cap, tags, off8 = r
            tagtxt = "; ".join(f"l={l}: {a} {c} {t}" for l, a, c, t in tags)
            print(n_, w, paths, tw, pw, mm, err, "|", b1, cap, "|", tagtxt,
                  "|", off8)
    print("PASS")


if __name__ == "__main__":
    main()
