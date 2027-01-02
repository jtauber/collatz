"""Exact verifier for FiveRiseMITM.md and collaboration/five_rise_mitm.c.

Usage:
  python3 -B collaboration/five_rise_audit.py          # fast (~4s: brute force, N=44, N=122, all witnesses & joins)
  python3 -B collaboration/five_rise_audit.py --full   # also replays N=203 (~13s) and N=329 (~97s)
"""
from decimal import Decimal, getcontext
from pathlib import Path
import re
import subprocess
import sys
import tempfile

getcontext().prec = 60
HERE = Path(__file__).resolve().parent


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def rises_of(x, r=5):
    check(x > 0 and (x & 1) == 1, ("odd", x))
    y = x
    al, ll = [], []
    for st in range(r):
        a = ((y + 1) & -(y + 1)).bit_length() - 1
        al.append(a)
        y = (3**a) * ((y + 1) >> a) - 1
        if st < r - 1:
            l = (y & -y).bit_length() - 1
            ll.append(l)
            y >>= l
    return al, ll


def steps_to_one(x):
    y, st = x, 0
    while y != 1:
        y = (3 * y + 1) >> 1 if (y & 1) else y >> 1
        st += 1
        check(st < 200000, ("convergence", x))
    return st


def run_mitm(exe, N, K, T=0, threads=4, pbits=0):
    out = subprocess.check_output(
        [str(exe), str(N), str(K), str(T), str(threads), str(pbits)],
        stderr=subprocess.DEVNULL, text=True
    )
    wits = {}
    for m in re.finditer(r"WITNESS sum=(\d+) x=(0x[0-9a-f]+)", out):
        s, x = int(m.group(1)), int(m.group(2), 16)
        al, _ = rises_of(x, 5)
        check(sum(al) == s and x < (1 << N), ("witness", x, s))
        wits[x] = s
    return wits


# Verified full witness sets from full scans:
WITS_122_142 = {
    0x2d3ab4a7ab7e4bf2556fc9dbfffffff: 145,
    0xd765680d42f607ad085ede9bffffff: 143,
    0x1aecad01a85ec0f5a10bdbd37ffffff: 143,
    0xe4fa69afd401cd3a61e89fffffffff: 143,
    0x1c9f4d35fa8039a74c3d13fffffffff: 143,
    0xc46e7301040d4ab686f201bda12f67: 142,
    0x188dce602081a956d0de4037b425ecf: 142,
    0x2189f46dabe1a4b7d5dc2e5a99cf89f: 142,
    0x143181c13e4710b838c8e4de9ffffff: 142,
    0x286303827c8e21707191c9bd3ffffff: 142,
    0x354ead4847ca33d48746e19ffffffff: 142,
    0x157779e87be02b3d792dcefffffffff: 142,
    0x2aeef3d0f7c0567af25b9dfffffffff: 142,
    0x22e46be18b8e30ea87de5ffffffffff: 142,
}

WITS_203_225 = {
    0x3d56684bda12f684bda12f684bda12f684bda12f684bda12f67: 225,
    0x7aacd097b425ed097b425ed097b425ed097b425ed097b425ecf: 225,
    0x4cec870441d79e2672941869c981bdc78995120d2dfb899bff: 225,
    0x99d90e0883af3c4ce52830d393037b8f132a241a5bf71337ff: 225,
    0x6f7a7e061a1ef86bd6a628a6fc1f5dcec878042315ae60fffff: 226,
    0x4a51a95966bf5047e46ec5c4a814e93485a5581763c995fffff: 227,
    0x2b98a68475e54db09d4c551723c6ec6a73237d8f0b23ffffff: 225,
    0x76649d5ba1c76306edeaf8cdc53541dc2ae1403b862efffffff: 230,
    0x4eedbe3d1684ecaf494750892e23813d71eb8027aec9fffffff: 231,
    0x6fcdba14c255e81f7b5f04b96367fe09ef6598c711bffffffff: 225,
    0x4d6ad995b6f3f5fedefbb923c04a4fdbb7a34fd5c5fffffffff: 225,
    0x5d94545a5305f3cacaad59037cafd4e05108d3145bfffffffff: 225,
    0x6626b19cc582ea34db92bd95b62ebb39e1c4bb3163fffffffff: 225,
    0x3e62e2e6e203f7dc871e3b57a87538958b5b3762e7fffffffff: 226,
    0x4419cbbdd901f1789261d3b9241f277bebd87ccb97fffffffff: 226,
    0x7cc5c5cdc407efb90e3c76af50ea712b16b66ec5cffffffffff: 226,
    0x2d6687d3e6014ba5b6ebe27b6d6a1a529d3afddd0ffffffffff: 227,
    0xcd37cd17fe7a3a6019e0bb8bef686612f0ffffffffffffffff: 225,
    0x6ba5312ef1a2bfeeba49e4b123479f928a9ffffffffffffffff: 225,
    0xfb32e4c68776d111df8096aac3c43effffffffffffffffffff: 225,
    0xa777432f04f9e0b695006471d7d829ffffffffffffffffffff: 226,
    0x1f665c98d0eeda223bf012d5587887dffffffffffffffffffff: 225,
    0x14eee865e09f3c16d2a00c8e3afb053ffffffffffffffffffff: 226,
    0xcfe4e9cc10f8937b98e4c3f621b2efffffffffffffffffffff: 225,
    0x19fc9d39821f126f731c987ec4365dfffffffffffffffffffff: 225,
    0x5fbb391a5379754f8abe0efffffffffffffffffffffffffffff: 226,
}

WITS_329_356 = {
    0x1bfb94616a54ee28785d12769ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff: 357,
    0x12a7b840f18df41afae8b6f9bffffffffffffffffffffffffffffffffffffffffffffffffffffffffff: 358,
    0x16e574d5c541be82aa50142f3b9d89ffbb4fdd06e0edad401aae9ffffffffffffffffffffffffffffff: 357,
    0x18dfa0569767f023f936494cfffffffffffffffffffffffffffffffffffffffffffffffffffffffffff: 359,
    0x1f24aaf1afd0f820148a5b291454bc0867f41886d3098e8c4331e4ab9b29bffffffffffffffffffffff: 358,
    0xc6fd02b4bb3f811fc9b24a67ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff: 359,
}


def verify_telescoping():
    for x in range(1, 1 << 14, 2):
        for r in (2, 3, 4, 5, 6):
            al, ll = rises_of(x, r)
            s, tot = [], 0
            for a in al:
                tot += a
                s.append(tot)
            f = [0]
            for l in ll:
                f.append(f[-1] + l)
            mod = 1 << (s[-1] + f[-1])
            rhs = sum(
                (1 << (s[j] + f[j])) * pow(3, -s[j], mod) * (1 - (1 << ll[j]))
                for j in range(r - 1)
            ) % mod
            check((x + 1) % mod == rhs, ("telescoping", x, r))
    print("[OK] Exact r-rise telescoping identity verified on all 8,192 odd x < 2^14 for r=2..6.")


def verify_witness_tables():
    for label, N, table in [
        ("N=122 (K>=142)", 122, WITS_122_142),
        ("N=203 (K>=225)", 203, WITS_203_225),
        ("N=329 (K>=356)", 329, WITS_329_356),
    ]:
        for x, s in table.items():
            al, _ = rises_of(x, 5)
            check(x < (1 << N) and sum(al) == s, (label, hex(x), s))
            steps_to_one(x)
        print(f"[OK] All {len(table)} witnesses for {label} verified (exact 5-rise sum & reach 1).")
    check(max(WITS_122_142.values()) == 145 and list(WITS_122_142.values()).count(145) == 1, "122 sharp")
    check(max(WITS_203_225.values()) == 231, "203 sharp")
    check(max(s for x, s in WITS_203_225.items() if x < (1 << 202)) == 227, "202 sharp")
    check(max(s for x, s in WITS_203_225.items() if x < (1 << 201)) == 226, "201 sharp")
    check(sum(1 for x in WITS_329_356 if x < (1 << 328)) == 1, "328 1 exc")
    check(sum(1 for x in WITS_329_356 if x < (1 << 327)) == 0, "327 0 exc")


def verify_chains():
    # Exact cycle-chain joins from Five74 (exit 37229 <= 306*122 = 37332) into middle34 (entry 440953)
    chains = [
        ("99/142 (0 extra exc)", 37332, [(5, 122, 145), (4, 203, 223), (4, 333, 354), (4, 532, 554), (4, 852, 879)]),
        ("100/143 (1 extra exc: x_122)", 37229, [(5, 122, 143), (5, 201, 226), (4, 333, 354), (4, 532, 554), (4, 852, 879)]),
        ("101/144 (2 extra exc: x_122, x_328)", 37229, [(5, 122, 143), (5, 201, 226), (5, 328, 355), (4, 532, 554), (4, 852, 879)]),
        ("101/144 (3 extra exc, 0 at 327)", 37229, [(5, 122, 143), (5, 201, 225), (5, 327, 355), (4, 532, 554), (4, 852, 879)]),
    ]
    for name, h, seq in chains:
        runs = odd = 0
        for r, N, B in seq:
            check(h <= 306 * N, (name, N, h))
            h = h + 179 * B - 305 * r
            runs += r
            odd += B
        check(odd <= 2288 and h <= 440953, (name, odd, h))
        print(f"[OK] Chain {name}: early_runs={runs}, odd={odd}<=2288, exit={h}<=440953")

    # Endgame ceilings: Finish38 shapes/k1 & EndpointBounds through n=101 (102 runs),
    # BandProfile highRestart with block6261 3-run prepend through n=143 (144 runs).
    ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
    gap_AB = Decimal(10439860591) * ln2 - Decimal(6586818670) * ln3
    for n in range(97, 102):
        R = n - 60
        arcC = 2 * (97 * R + 49 + 16 * (R % 2))
        rhs = Decimal(60) / Decimal(1 << 49) + Decimal(arcC) / (324 * Decimal(1 << 38))
        check(rhs < 9 * gap_AB, ("shapes", n))
        ep_charge = Decimal(n - 5) / 2048 + Decimal(1) / 32 + Decimal(437) / 162
        check(ep_charge < Decimal("2.78262349"), ("endpoint", n))

    def arcBound_empty(k, h0):
        tot, h = 0, h0
        for _ in range(k):
            p = h // 306
            tot += p
            h = h + 179 * p - 305
        return tot

    lastLimit, lastHeight = 6580868259, 1178508152627
    K4 = 5399617844913267584627353565
    highCost = lambda s, j: 2954331 + (lastLimit - 14) + arcBound_empty(j - 22 - s, lastHeight)
    check(highCost(29, 140) == 4171452846495915429146207142, "highCost 29 140")
    check(306 * 5847 <= 1915674 and 1915674 + 179 * 7546 - 305 * 3 == 3265493, "block6261 join")
    for n in range(140, 144):
        check(7546 + highCost(29, n - 3) < K4 and highCost(29, n) < (1 << 94), ("highRestart", n))
    print("[OK] Endgame analytical bounds verified through 102 unconditional / 144 conditional runs.")


def main():
    full = "--full" in sys.argv[1:]
    verify_telescoping()
    verify_witness_tables()
    verify_chains()

    with tempfile.TemporaryDirectory() as td:
        exe = Path(td) / "five_rise_mitm"
        subprocess.run(
            ["cc", "-O3", "-std=c11", "-Wall", "-Wextra", "-Werror", "-pthread",
             str(HERE / "five_rise_mitm.c"), "-o", str(exe)],
            check=True
        )
        # 1. Exhaustive brute-force match on N=10, 12, 14, 16 (both T=0 and T=2)
        for N in (10, 12, 14, 16):
            brute = {}
            for x in range(1, 1 << N, 2):
                s = sum(rises_of(x, 5)[0])
                brute[x] = s
            mx = max(brute.values())
            exp = {x: s for x, s in brute.items() if s == mx}
            for T in (0, 2):
                check(run_mitm(exe, N, mx, T, 2, 0) == exp, ("brute", N, mx, T))
                check(run_mitm(exe, N, mx + 1, T, 2, 0) == {}, ("brute+1", N, T))
        print("[OK] Exhaustive brute-force cross-check passed for N=10,12,14,16 (T=0 and T=2).")

        # 2. duyvt6663 PR #55 sharp record at N=44 (Cap 5 44 63)
        w44 = run_mitm(exe, 44, 63, 3, 4, 2)
        check(w44 == {4648800894975: 63}, ("N=44 K=63", w44))
        check(run_mitm(exe, 44, 64, 3, 4, 2) == {}, "N=44 K=64")
        print("[OK] Reproduced sharp Cap 5 44 63 (unique witness 4648800894975).")

        # 3. Astra Target #1: Cap 5 122 145 (sharp!)
        check(run_mitm(exe, 122, 142, 3, 8, 2) == WITS_122_142, "N=122 K=142")
        check(run_mitm(exe, 122, 146, 3, 8, 2) == {}, "N=122 K=146")
        print("[OK] Verified sharp Cap 5 122 145 (unique witness 0x2d3ab4a7ab7e4bf2556fc9dbfffffff; 0 >= 146).")

        if full:
            check(run_mitm(exe, 203, 225, 5, 8, 2) == WITS_203_225, "N=203 K=225")
            print("[OK] Full replay verified N=203 K=225 (26 witnesses, sharp max 231).")
            check(run_mitm(exe, 329, 356, 5, 8, 2) == WITS_329_356, "N=329 K=356")
            print("[OK] Full replay verified N=329 K=356 (6 witnesses, sharp max 359).")

    print("ALL FIVERISE MITM CHECKS PASSED!")


if __name__ == "__main__":
    main()
