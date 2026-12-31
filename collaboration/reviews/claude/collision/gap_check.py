"""Numerical look at the gap estimate quoted from Weaver 9, Theorem 5, as used
in Lemma 3 of collision/manuscript.md:

    P_*( M_i(B_i) > A_i e^x ) <= C e^{-c x}   uniformly in i,

where M_i(y) is the largest multiplier of a length-i word whose cylinder
contains y.  M_i(B_i)/A_i = 2^X with X = d_i - m_i(B_i mod 3^i), m_i(y) the
least total over length-i words in the cylinder of y.  We compute the exact
law of X under the tilt 3*4^-e (floating point), for i <= I, by the
prepend recursion.  X can only grow when a letter is prepended, so values
above CAP are lumped without error.  This checks plausibility only; it
cannot verify the cited theorem.
"""
import sys
import time

CAP = 24
LAW = sys.argv[2] if len(sys.argv) > 2 else 'tilted'   # 'tilted' 3*4^-e or 'original' 2^-e


def main(I):
    t0 = time.time()
    m_prev = [0]            # m_0 on residues mod 1
    P_prev = [[1.0] + [0.0] * CAP]
    print('law', LAW)
    print('i  P(X>=1) P(X>=2) P(X>=4) P(X>=8) P(X>=12) P(X>=16) P(X>=20)  lost(>CAP)')
    for i in range(1, I + 1):
        M = 3 ** i
        mp = 3 ** (i - 1)
        INF = 10 ** 9
        m_cur = [INF] * M
        for y in range(M):
            if y % 3 == 0:
                continue
            best = INF
            z = y
            e = 0
            while True:
                e += 1
                z = (2 * z) % M
                if e + (i - 1) >= best:
                    break
                if z % 3 == 1:
                    yp = (z - 1) // 3 % mp
                    if m_prev[yp] < INF:
                        best = min(best, e + m_prev[yp])
            m_cur[y] = best
        P_cur = [None] * M
        for y in range(M):
            if y % 3 == 0:
                continue
            row = [0.0] * (CAP + 1)
            z = y
            emax = CAP + m_cur[y] - (i - 1)
            for e in range(1, emax + 1):
                z = (2 * z) % M
                if z % 3 != 1:
                    continue
                yp = (z - 1) // 3 % mp
                if m_prev[yp] >= INF:
                    continue
                shift = e + m_prev[yp] - m_cur[y]
                if shift > CAP:
                    continue
                wt = 3.0 * 4.0 ** -e if LAW == 'tilted' else 2.0 ** -e
                src = P_prev[yp]
                for x in range(CAP + 1 - shift):
                    if src[x]:
                        row[x + shift] += wt * src[x]
            P_cur[y] = row
        tot = [0.0] * (CAP + 1)
        for row in P_cur:
            if row:
                for x in range(CAP + 1):
                    tot[x] += row[x]
        kept = sum(tot)
        lost = 1.0 - kept

        def tail(x):
            return 1.0 - sum(tot[:x])
        print(i, *(format(tail(x), '.5f') for x in (1, 2, 4, 8, 12, 16, 20)),
              format(lost, '.2e'), f'[{time.time() - t0:.0f}s]')
        sys.stdout.flush()
        m_prev, P_prev = m_cur, P_cur


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
