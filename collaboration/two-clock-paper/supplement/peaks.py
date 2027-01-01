"""Rational enclosures for the two odd survival probabilities."""
from fractions import Fraction as Q


def peak_cdf(u, n):
    """Probability of no crossing of 1/u in n odd steps. All comparisons exact."""
    # The cut at each date is the largest integer s with 2^s < u*3^j.
    cuts = []
    top = u.numerator
    for _ in range(n):
        top *= 3
        cuts.append(((top-1)//u.denominator).bit_length()-1)
    max_extra = cuts[-1]-n
    if max_extra<0:
        return Q(1)
    # Row counts at s=j+i. If i>max_extra no later crossing is possible.
    row = [1]+[0]*max_extra
    failures = 0
    for j,c in enumerate(cuts,1):
        tot = 0
        for i,num in enumerate(row):
            tot += num
            if j+i<=c:
                failures += tot << (cuts[-1]-j-i)
                row[i] = 0
            else:
                row[i] = tot
    return 1-Q(failures,2**cuts[-1])


def peak_enclosure(n, lo, hi):
    edges = [lo,hi]
    for j in range(1,n+1):
        p = 3**j
        s = ((p*hi.numerator-1)//hi.denominator).bit_length()-1
        if s>=j and lo<Q(2**s,p)<hi:
            edges.append(Q(2**s,p))
    edges.sort()
    area = sum((b-a)*peak_cdf((a+b)/2,n) for a,b in zip(edges,edges[1:]))
    upper = area/(hi-lo)
    # sqrt(3)/(2*sqrt(2)-1) < 948/1000, by squaring twice.
    r = Q(948,1000)
    assert 9*r*r>3 and (9*r*r-3)**2>32*r**4
    # Separate calculation on shortcut time. For a state after s bits with
    # j successes, a success at s+1 kills precisely if u*3^(j+1)>2^(s+1).
    # Strict crossing puts a breakpoint in the interval ending there.
    # Generate the subdivision again, this time in order of bit count.
    alt_edges = {lo,hi}
    j = 1
    for bit in range(1,(3**n).bit_length()+1):
        while j<=n and (hi.denominator<<bit) >= hi.numerator*3**j:
            j += 1
        if j>n:
            break
        if bit>=j and Q(1<<bit,3**j)>lo:
            alt_edges.add(Q(1<<bit,3**j))
    assert sorted(alt_edges)==edges
    alternate = sum((b-a)*peak_bits(b,n) for a,b in zip(edges,edges[1:]))
    assert area == alternate
    divisor = 2 if hi>Q(1,16) else (4 if hi>Q(1,144) else 12)
    assert hi*divisor**2 <= 1
    return upper-r**n/divisor,upper,len(edges)-1


def peak_bits(u,n):
    # Value at the right endpoint uses strict crossing. Count in reverse
    # through the binary tree, dropping states which cannot possibly hit.
    S = (u.numerator*3**n//u.denominator).bit_length()-1
    if S<n:
        return Q(1)
    powers = [u.numerator*3**i for i in range(n+1)]
    # At date S no subsequent success can cross. At date s the minimum
    # successes j to allow a future crossing satisfies j>=n-(S-s).
    future = [0]*(n+1)
    first = n
    for s in range(S-1,-1,-1):
        bound = u.denominator << (s+1)
        while first and powers[first] > bound:
            first -= 1
        # first = largest safe number of successes at s+1 (or n).
        # A halving/even step leaves the success count unchanged.
        for j in range(max(0,n-S+s),min(first,s,n-1)+1):
            future[j] += (1 << (S-s-1)) if j+1>first else future[j+1]
    return 1-Q(future[0],1<<S)


def print_enclosure(tag,lo,hi,n):
    lower,upper,cells = peak_enclosure(n,lo,hi)
    scale = 10**12
    a = (lower*scale)//1
    b = -((-upper*scale)//1)
    print(f"  {tag}: n={n}, position intervals={cells}")
    print(f"  {a}/{scale} <= {tag} <= {b}/{scale}")
    assert 1-hi<lower<upper<1
    return Q(a,scale),Q(b,scale)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    b4 = print_enclosure("b4", Q(3, 32), Q(3, 16), 320)
    b6 = print_enclosure("b6", Q(3, 128), Q(3, 64), 320)
    assert b4[0]*b6[0] > Q(85757361, 10**8)
    assert b4[1]*b6[1] < Q(85757365, 10**8)
