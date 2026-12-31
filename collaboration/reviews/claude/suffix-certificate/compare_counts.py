"""Exact comparison of my counts (gen_data.py) with the author's data() and
survivor_masses(). Run from collaboration/."""
import json, os, sys
from fractions import Fraction as F
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(here, "..", "..", "..")))
from finite_window import data  # noqa: E402
from suffix_certificate import survivor_masses  # noqa: E402
d = json.load(open(os.path.join(here, "counts.json")))
P = [int(x) for x in d["P"]]
D = {int(n): [int(x) for x in v] for n, v in d["D"].items()}
_, _, P2, D2, N2, _ = data(512, 5)
print("P equal:", P == P2[:87] and all(x == 0 for x in P2[87:]))
print("D(512) equal on 0..86:", D[512] == D2[:87])
for n in range(504, 517):
    tot = sum(p*q for p, q in zip(P, D[n]))
    mine = {a: F(P[a]*D[n][a], tot) for a in range(87) if P[a]*D[n][a]}
    print(n, "masses equal:", mine == survivor_masses(n), "active", min(mine), max(mine))
