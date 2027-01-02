"""Checks for the split-list criterion and the two-modulus rule."""
from math import erf, exp, fsum, hypot, isqrt, log, log2, pi, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def partitions(total,cap):
    if not total:
        yield ()
    for top in range(1,min(cap,total)+1):
        for rest in partitions(total-top,top):
            yield (top,)+rest


def occupancy():
    # Any integer counts on the optimal direct set; no geometry needed.
    tried = 0
    worst = 0
    for total in range(1,26):
        for counts in partitions(total,total):
            for k in range(1,total+1):
                ell,r = divmod(total,k)
                if r:
                    continue
                lost = total-sum(min(n,k) for n in counts[:ell])
                deviation = sum(min(n,abs(n-k)) for n in counts)
                assert deviation <= 2*lost and lost <= 2*deviation
                assert (lost==0)==(set(counts)=={k})
                if deviation:
                    worst = max(worst,lost/deviation)
                tried += 1
    print("occupancy cases",tried,"largest loss/deviation",worst)


def gamma(t):
    return erf(sqrt(t))-2*sqrt(t/pi)*exp(-t)


def dual(m,T):
    # For each horizontal component optimize the vertical component
    # and stop as soon as the horizontal component alone is too large.
    step = T/(gam*m)
    ans = step
    d = 1
    while d/alpha < ans:
        x = d*m/alpha
        ans = min(ans,hypot(d/alpha,step*(x-round(x))))
        d += 1
    return ans


def integral(m,k,T,samples=20):
    # Integrate the cap multiplicity, the capped count and D_k in
    # the quotient rectangle. Exact horizontal events up to roundoff;
    # midpoint quadrature only in the short vertical interval.
    step = gam*m/T
    height = sqrt(2*t)
    whole,kept,dist = [],[],[]
    for i in range(samples):
        y = (i+0.5)*step/samples
        events = [(alpha,0)]
        initial = 0
        for j in range(-int(height/step)-2,int(height/step)+3):
            v = y+j*step
            if abs(v)>=height:
                continue
            width = (t-v*v/2)/log(2)
            assert 0<width<alpha
            left = ((j*m)-alpha*round((j*m)/alpha))%alpha
            right = left+width
            if right>alpha:
                initial += 1
                right -= alpha
            events.extend([(left,1),(right,-1)])
        pos = 0
        count = initial
        for r,incr in sorted(events):
            length = r-pos
            assert length>=0 and count>=0
            whole.append(length*count)
            kept.append(length*min(count,k))
            dist.append(length*min(count,abs(count-k)))
            count += incr
            pos = r
        assert count==initial
    return tuple(fsum(a)*step/(samples*A) for a in (whole,kept,dist))


alpha = log2(3)
mu = 2-alpha
gam = mu/alpha
t = log(3)/2
A = 4*sqrt(2)*t**1.5/(3*log(2))
b = A/mu


def tests():
    occupancy()
    g = gamma(t)
    upper = gamma(t*2**(-2/3))+gamma(t*1.5**(2/3))-g
    print("b %.9f  direct %.9f  B7 upper %.9f  gap at least %.9f (numerical)"%
          (b,g,upper,g-upper))
    assert 0<upper<g<1
    print("q ell k m shortest_dual cap_retained D/A")
    # Take nearest-integer records of log2(3), verifying the samples
    # by 2^(2 ell-1) < 3^(2 q) < 2^(2 ell+1).
    record = 1.
    rows = 0
    for q in range(1,40001):
        ell = round(alpha*q)
        err = abs(q*alpha-ell)
        if err>=record:
            continue
        record = err
        if ell<40 or err*q>1:
            continue
        assert 1<<(2*ell-1) < 3**(2*q) < 1<<(2*ell+1)
        k = isqrt(ell)
        T = k*ell/b
        choices = []
        for m in (ell,ell-1):
            d = dual(m,T)
            w,u,z = integral(m,k,T)
            assert abs(w-1)<0.001 and u<=w+1e-8
            print(q,ell,k,m,"%.6f %.6f %.6f"%(d,u,z))
            choices.append((1-m/ell+1/d,u,z))
        if k>=30:
            assert choices[1][0]<choices[0][0]
            assert choices[1][1]>choices[0][1]
        rows += 1
    assert rows>=6


if __name__=="__main__":
    tests()
