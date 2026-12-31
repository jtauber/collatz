"""Combine my exact masses (wf_masses.txt) with my independent E_a upper
bounds (wf_fourier_main.txt) and check the numbers in Sections 1.2, 2.4,
2.5 and 2.6 of window-finite.md.  Exact rational arithmetic throughout
(the E_a values are read as decimal strings and rounded up by 1e-15)."""
from fractions import Fraction as Fr
from decimal import Decimal


def load():
    E = {}
    for line in open("wf_fourier_main.txt"):
        if line.startswith("E "):
            _, a, P, e3, epi, amax = line.split()
            E[int(a)] = (Fr(Decimal(e3)) + Fr(1, 10**15), Fr(Decimal(epi)) + Fr(1, 10**15))
    M = {}
    for line in open("wf_masses.txt"):
        n, a, P, PD, N = map(int, line.split())
        M.setdefault(n, {})[a] = Fr(PD, N)
    return E, M


def up(x, unit=10**12):
    return -(-x * unit // 1)


def main():
    E, M = load()
    E3 = {a: e[0] for a, e in E.items()}
    Epi = {a: e[1] for a, e in E.items()}
    draft = {71: 15292354, 73: 15441504, 75: 16662514, 78: 42556618}
    for stop, val in draft.items():
        mx = max(E3[a] for a in range(39, stop + 1))
        print("max E_a, 39..%d: mine %d e-12 (draft %d e-12): %s; TV 16*max = %.9f"
              % (stop, up(mx), val, "ok" if mx <= Fr(val, 10**12) else "FAIL",
                 float(16 * mx)))
    for n in range(504, 517):
        m = M[n]
        mean = sum(m[a] * E3[a] for a in m)
        meanpi = sum(m[a] * Epi[a] for a in m)
        print("n=%d mean E: %d e-12 (<= 15259372e-12: %s); with 1/(pi h): %d e-12"
              % (n, up(mean), mean <= Fr(15259372, 10**12), up(meanpi)))
    m = M[512]
    mean = sum(m[a] * E3[a] for a in m)
    print("n=512: 16*mean = %.12f (draft (1.2): 0.000244149952)" % float(16 * mean))
    print("n=512: 1/2 + 16*mean = %.12f (draft 2.6: 0.500244149952)" % float(Fr(1, 2) + 16 * mean))
    print("a<=73 leaf bound 1/2+16*E_73 = %.12f (draft 0.500247065)" % float(Fr(1, 2) + 16 * E3[73]))
    print("n=504: 2^12*mean = %.9f (draft < 0.062503)" % float(4096 * sum(M[504][a] * E3[a] for a in M[504])))
    # entropy bound, Corollary 1, log 2 > 0.693
    tot = Fr(0)
    for a, ma in m.items():
        d = 32 * E3[a]
        if d >= 1:
            term = Fr(5)
        else:
            term = min(Fr(5), d * d / (2 * (1 - d * d) * Fr(693, 1000)))
        tot += ma * term
    print("Corollary 1: sum m_a min(5, delta^2/(2(1-delta^2) 0.693)) = %.11e (draft 1.7203236e-7, claim < 1.721e-7)"
          % float(tot))


if __name__ == "__main__":
    main()
