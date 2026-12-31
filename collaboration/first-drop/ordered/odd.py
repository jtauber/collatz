"""One-bit theorem. Compare polynomial parity with exact first-failure counts."""
from math import comb
from certificate import need


def check():
    # Keep every coefficient for the first 119 positions.  Later we only
    # require the 45 lowest degrees.  Valid rows at 120..183 determine all.
    end = 247
    cap = [0]
    for m in range(1, end+1):
        z = cap[-1]
        cap.append(z+int(3**(m-z-1) >= 2**m))
        need(3**(m-cap[-1]) >= 2**m > 3**(m-cap[-1]-1), "zero cap")
    need(cap[119:121] == [43, 44], "degree stabilisation")
    # Count by subtracting paths with first failure at a particular step.
    # Each such path has a valid prefix, then zero, then any continuation.
    exact, masks = [[1]], [1]
    failures = []
    bad, first = [], {}
    for m in range(1, end+1):
        bound = min(44, cap[m])
        if cap[m] == cap[m-1] and cap[m] < 44:
            failures.append((m, cap[m]+1, exact[-1][cap[m]]))
        row = [comb(m,z) - sum(v*comb(m-i,z-d) for i,d,v in failures if d <= z)
               for z in range(bound+1)]
        exact.append(row)
        f = masks[-1]
        f = (f ^ (f << 1)) & ((1 << (bound+1))-1)
        masks.append(f)
        need(f == sum((a%2) << z for z,a in enumerate(row)), "first-exit check")
        pair = f & (f << 1)
        if not pair:
            bad.append(m)
        else:
            z = (pair & -pair).bit_length()-1
            first.setdefault(z, m)
            need(1 <= z <= bound and row[z-1]%2 == row[z]%2 == 1, "adjacent pair")
            need(3**(m+1-z) > 2**(m+1), "final count admissible")
    need(masks[120:184] == masks[184:248], "period 64")
    need(masks[120] == 0x1d81a50504a1, "row 120")
    need(bad == [1,2,4,6,8,10,12,16,18,24,26,40,56,88], "exception list")
    need(first.get(44) == 152, "last necessary coefficient for this test")
    print("m without adjacent odd populations", bad)
    print("first m for each least z", first)
    print("row 120, low 45 coefficients", hex(masks[120]))
    print("PASS. Exact counts, admissibility and a repeated 64-row cycle.")


if __name__ == "__main__":
    check()
