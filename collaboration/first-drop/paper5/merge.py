"""Sharp bound with eight distinct mark residues in the local mixed-vote model.

Run python3 -B merge.py. See paper5.md section 6.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paper4"))
import eight
from eight import check
from pair import certify, changes
from ten import canonical, geometry

CASES = (
    ((0, 1, 3, 4, 11, 14, 22, 25), 10,
     (1, 3, 4, 25, 22, 11, 0, 11, 22, 14, 25, 1, 3, 4)),
    ((0, 1, 3, 11, 14, 22, 24, 25), 9,
     (24, 25, 0, 14, 3, 14, 24, 25, 11, 1, 22, 11, 0, 1)),
)


def packing():
    # Ordered residues of all positive 16-bit words.  Duplicate the first
    # 13 across the period boundary so that every block of 14 is tested.
    pool = [(0, 0, 1)]
    for h in range(16):
        nxt = []
        for high in (0, 1):
            for x, y, p in pool:
                z = y+high*p
                q = p*3 if z % 2 else p
                if q >= 1 << (h+1):
                    nxt.append((x+(high << h), (3*z+1)//2 if z % 2 else z//2, q))
        pool = nxt
    xs = [x for x, _, _ in pool]
    check(len(xs) == 2114 and xs == sorted(set(xs)), "ordered live residues")
    xs += [x+(1 << 16) for x in xs[:13]]
    distance = min(max(xs[i+j+11]-xs[i+j] for j in range(3)) for i in range(len(pool)))
    check(distance == 172, "packing")
    print("live residues modulo 65536, minimum maximum spacing", len(pool), distance)
    return distance


def possible(h, f, distance):
    # Upper bound for 3**f times the difference of the affine corrections
    # of two positive words of equal length and weight.
    p, gap = 1, 0
    for i in range(f):
        latest = min(p.bit_length()-1, h-f+i)
        gap = 3*gap + (1 << latest) - (1 << i)
        p *= 3
    return p >= 1 << h and gap >= distance*p


def length_bound():
    # The correction difference is unchanged by appending common ones
    # to the formal words. Up to length 15 use only eleven distinct gaps.
    check(not any(possible(15, f, 11) for f in range(16)), "short prefix")
    distance = packing()
    check(not any(possible(1138, f, distance) for f in range(1139)), "merged prefix")
    check(possible(1139, 719, distance), "limit of this bound")
    print("first length allowed by the combined bounds, sample weight", 1139, 719)


def run():
    check(geometry(8) == {s for s, _, _ in CASES}, "support classification")
    for number, (support, second, witness) in enumerate(CASES):
        check(canonical(support) == support == tuple(sorted(set(witness)))
              and len(witness) == 14, "support")
        rows = changes(support, 3)
        jumps = [[(y, b[t]-a[t]) for y, a, b in zip(support, rows, rows[1:])
                  if a[t] != b[t]] for t in range(32)]
        check(not jumps[23], "permanent cut")
        letters = []
        for start in (1, second):
            check(start+4+4 <= 23 and 23+1+4 <= 32+start, "free arcs")
            block = jumps[start:start+4]
            check(all(len(j) == 1 and j[0][1] == -1 for j in block), "unit jumps")
            names = tuple(j[0][0] for j in block)
            letters.extend(names)
            print("shape, first site, decreasing letters", number, start, names)
        check(tuple(sorted(letters)) == support, "disjoint runs")

        if number == 0:
            residues = tuple((y-21) % 32 for y in eight.Y)
            order = tuple(residues.index(y) for y in witness)
            check(order[:3] == order[11:], "three repeated rows at distance eleven")
            print("row indices in the existing eight-row return", order)
        for q in range(3 if number == 0 else 1):
            marks = (tuple(residues[eight.phase(a, q)] for a in order)
                     if number == 0 else witness)
            for sigma in (1, 3, 5, 7):
                proof = certify(changes(marks, sigma), range(15))
                check(proof is not None, "two-branch sign certificate")
                print("shape q sigma certificate", number, q, sigma, proof)
    length_bound()
    print("PASS. Fourteen marks suffice on both supports, all odd shifts.")


if __name__ == "__main__":
    run()
