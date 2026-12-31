"""Certificates found by the frontier search, each accepted by Codex's own
suffix_check (CLAUDE_CODEX.md, second Python block, run verbatim from
codex_blocks.py) with the real pairs() check on every row.
Run:  PYTHONPATH=/Users/jtauber/Development/AI/collatz python3 -B certificates.py [--all]
(--all includes the 25-row e=71 table up to H = 8,890,649: ~5 min single core.)"""
import sys
from verify_codex import check

T71 = [93, 148, 240, 387, 621, 1001, 1613, 2603, 4198, 6774, 10931, 17638, 28465,
       45942, 74143, 119660, 193126, 311689, 503047, 811884]
CERTS = [
    # (e, n, h, Hs, steps)   n means: no cycle with m <= n runs
    (38, 58, 57, [75, 115, 183, 293, 472, 759, 1225, 1974, 3186, 5138, 8290, 13378,
                  21588, 34842, 56230, 90748],
     [(17, 58), (19, 11), (21, 4), (29, 0), (53, 0)]),          # same table height as Codex
    (28, 50, 35, [43, 75, 115, 184, 296, 476, 765, 1237, 1992, 3209, 5182, 8357, 13487,
                  21764, 35125, 56687, 91487, 147656, 238306, 384607, 620742, 1001826],
     [(11, 50), (13, 20), (15, 4), (17, 0), (29, 0)]),
    (38, 63, 49, [62, 95, 152, 247, 396, 635, 1023, 1651, 2662, 4296, 6931, 11183, 18048,
                  29124, 47005, 75857, 122429, 197593, 318900, 514684, 830667],
     [(17, 63), (19, 11), (21, 4), (23, 0), (43, 0)]),
    (71, 109, 81, T71, [(35, 109), (41, 8), (43, 0), (71, 0)]),
    (71, 114, 81, T71 + [1310340, 2114809, 3413175, 5508660, 8890649],
     [(35, 114), (41, 8), (43, 0), (71, 0)]),
]

if __name__ == "__main__":
    for e, n, h, Hs, steps in CERTS:
        if Hs[-1] > 2*10**6 and "--all" not in sys.argv:
            print(f"skip e={e} n={n} (Hmax={Hs[-1]}); use --all")
            continue
        print(f"e={e} n={n} h={h} rows={len(Hs)} Hmax={Hs[-1]}:", check(e, n, h, Hs, steps), flush=True)
