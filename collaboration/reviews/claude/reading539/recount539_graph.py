"""The carry graph of 539 Theorem 1 (multiplier 3): the two functions of recount539.py."""
def out(vx):
    c, w, v = vx
    for w2 in range(w + 1):
        for v2 in range(v + 1):
            n = 2 * c + (1 << w2) - (1 << v2)
            if n and n % 3 == 0:
                nx = (n // 3, w2, v2)
                if nx != vx:
                    yield nx

fixed = lambda vx: vx[0] == (1 << vx[1]) - (1 << vx[2])
