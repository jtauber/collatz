"""Reference two-run test `pairs` (verbatim from collaboration/CLAUDE_CODEX.md, first python block),
plus a bool wrapper, an instrumented copy that times each phase, and the e=71 table walk.

Run with plain `python3` (assertions must be enabled).
"""
import sys, time
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.set_int_max_str_digits(0)
rho = F(485, 306)
loss = F(305, 306)


# ---- verbatim from the notes -------------------------------------------------------------
def pairs(B, H, g=32):
    assert 1 <= g <= B < H
    for j in range(g):
        a, b = j*B//g + 1, (j+1)*B//g
        D, T = H-b, 3**(b-a) << (B-b)
        M = 1 << D
        if D <= 256:
            u = pow(3, -a, M)
            assert all(((1-2**l)*u) % M > T for l in range(1, D+1))
            continue
        if 485*b <= 306*(H-1-B):
            continue
        z, u, t = 3**a, 1, 1
        while t < D:
            t = min(2*t, D)
            mask = (1 << t)-1
            u = (u * (2 - ((z*u) & mask))) & mask
        assert 0 < u < M and ((z*u) & (M-1)) == 1
        w = D - T.bit_length()
        assert w > 0
        X = u >> (D-w)
        assert X > 1
        for v in (X, X-1):
            live = M-1
            for i in range(w):
                column = (u << (w-i)) & (M-1)
                live &= column if (v >> i) & 1 else M-1-column
            assert live == 0
    return B + (179*(H-1)+305)//306
# -------------------------------------------------------------------------------------------


def passes(B, H, g=32):
    try:
        pairs(B, H, g)
        return True
    except AssertionError:
        return False


def pairs_timed(B, H, g=32):
    """Same computation as `pairs`, with per-phase CPU-time accumulators.
    Returns (ok, phases dict, stats dict)."""
    pc = time.process_time
    ph = dict(T=0.0, small=0.0, pow3=0.0, newton=0.0, check=0.0, mask=0.0)
    st = dict(groups_skipped=0, groups_small=0, groups_full=0, ws=[], Ds=[])
    ok = True
    assert 1 <= g <= B < H
    for j in range(g):
        a, b = j*B//g + 1, (j+1)*B//g
        t0 = pc()
        D, T = H-b, 3**(b-a) << (B-b)
        M = 1 << D
        ph['T'] += pc()-t0
        if D <= 256:
            t0 = pc()
            u = pow(3, -a, M)
            good = all(((1-2**l)*u) % M > T for l in range(1, D+1))
            ph['small'] += pc()-t0
            st['groups_small'] += 1
            if not good:
                ok = False
                break
            continue
        if 485*b <= 306*(H-1-B):
            st['groups_skipped'] += 1
            continue
        st['groups_full'] += 1
        st['Ds'].append(D)
        t0 = pc()
        z = 3**a
        t1 = pc(); ph['pow3'] += t1-t0
        u, t = 1, 1
        while t < D:
            t = min(2*t, D)
            mask = (1 << t)-1
            u = (u * (2 - ((z*u) & mask))) & mask
        t2 = pc(); ph['newton'] += t2-t1
        good = 0 < u < M and ((z*u) & (M-1)) == 1
        t3 = pc(); ph['check'] += t3-t2
        if not good:
            ok = False
            break
        w = D - T.bit_length()
        st['ws'].append(w)
        if not w > 0:
            ok = False
            break
        X = u >> (D-w)
        if not X > 1:
            ok = False
            break
        t0 = pc()
        for v in (X, X-1):
            live = M-1
            for i in range(w):
                column = (u << (w-i)) & (M-1)
                live &= column if (v >> i) & 1 else M-1-column
            if live != 0:
                ok = False
                break
        ph['mask'] += pc()-t0
        if not ok:
            break
    return ok, ph, st


def table71():
    """Rows (B, H) of the e=71 table in suffix_check(71, 105, 81, Hs, ...), and the final x."""
    Hs = [93, 149, 241, 387, 622, 1001, 1615, 2603, 4203, 6779, 10940, 17657, 28493, 45984, 74220]
    x = F(81)
    rows = []
    for H in Hs:
        B = -(-x//1)
        rows.append((int(B), H))
        x += (rho-1)*(H-1) - 2*loss
    return rows, x


if __name__ == "__main__":
    rows, x = table71()
    for B, H in rows:
        t0 = time.process_time()
        ok = passes(B, H)
        print(f"B={B:6d} H={H:6d} E=H-B={H-B:5d} (H-1-B)/B={(H-1-B)/B:.4f} pass={ok} cpu={time.process_time()-t0:.3f}s")
    print("next x =", float(x), "next B =", -(-x//1))
