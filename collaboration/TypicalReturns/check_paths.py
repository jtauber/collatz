"""Small exact checks for clock.md and a seeded, unfiltered integer sample."""
from math import comb, prod
from random import Random


def moments():
    checks = 0
    for t in range(2, 14):
        for m in range(1, t):
            for z in range(25):
                weights = [comb(m+i-1,i)*comb(t-m+z-i-1,z-i) for i in range(z+1)]
                for d in range(6):
                    moment = sum(w*prod(range(i-d+1,i+1)) for i,w in enumerate(weights))
                    assert moment*prod(range(t,t+d)) == (
                        comb(t+z-1,z)*prod(range(z-d+1,z+1))*prod(range(m,m+d)))
                    checks += 1
    print("conditional factorial moment checks:",checks)


def paths():
    rng = Random(260103)
    print("bits sample slope_R_on_K explained_variance/bits residual_variance/bits")
    for L, M in [(128,4096),(512,4096),(1024,4096)]:
        sk = sr = skk = srr = skr = 0
        for _ in range(M):
            x = start = (1 << (L-1)) + 2*rng.getrandbits(L-2)+1
            q, h, count = 1, 0, 0
            for k in range(1,10*L+1):
                y = 3*x+1
                power = y & -y
                x = y//power
                was_high = h > q
                h, q = 3*h + q, q*power
                if x == 1:
                    break
                count += was_high and h < q
            assert x == 1, "unresolved path, no censoring"
            assert q-h == start*3**k
            sk += k
            sr += count
            skk += k*k
            srr += count**2
            skr += count*k
        kk,rr,kr = M*skk-sk**2,M*srr-sr**2,M*skr-sk*sr
        assert kk>0 and rr*kk>=kr*kr
        print(L, M, f"{kr/kk:.6f}", f"{kr**2/(kk*M*M*L):.6f}",
              f"{(rr*kk-kr**2)/(kk*M*M*L):.6f}")


if __name__ == "__main__":
    moments()
    paths()
