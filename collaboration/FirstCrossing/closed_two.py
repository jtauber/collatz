"""Possible first starts y of a long piece on a return with one short transition."""
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")


def rows(N, G):
    # x -> y is a full rise followed by b halvings. C=1+R*c_a.
    for a in range(1, G.bit_length()):
        m = 3**a
        peak = (G*m >> a)-1
        for b in range(1, peak.bit_length()):
            u = 2**(a+b)
            z = m-2**a
            # x=(u*y-z)/m, so N < x < G.
            L = max(N+1, (m*N+z)//u+1, N*(u+z)*100000//(75514*u)+1)
            H = min(G-1, (m*G+z-1)//u, (N*(u+z)*10000-1)//(7516*u))
            if L>H:
                continue
            e = 1
            while (H+1)*3**e < (2*G+1)*2**e:
                e += 1
            step = m << e
            t = ((u+z)*pow(u<<e, -1, m)) % m
            first = L+((t<<e)-1-L) % step
            if first>H:
                continue
            count = 1+(H-first)//step
            for y in (first, first+(count-1)*step):
                x, rem = divmod(u*y-z, m)
                assert not rem and N<x<G and N<y<G
                assert (x+1) % (2<<a) == 1<<a and y%2
                assert (x+1)*m == (y<< (a+b))+(1<<a)
                assert 75160*u*y < 100000*N*(u+z) < 75514*u*y
            yield first, step if count>1 else 0, count


if __name__=="__main__":
    data = list(rows(28*10**18, 2**80-1))
    print("rows",len(data),"members",sum(x[2] for x in data),file=sys.stderr)
    for row in data:
        print(*row)
