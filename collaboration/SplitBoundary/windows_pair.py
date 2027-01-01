"""Exact finite checks of the dyadic discrepancy lemma and its cost application."""
from collections import Counter, deque
from fractions import Fraction as F
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
lib = runpy.run_path(str(here/'orientation.py'))
levels, trit2 = lib['levels'], lib['trit2']
checks = Counter()


def discrepancy(w,h,l):
    # For either possible number of points of I, consider all circular
    # spans of consecutive images. A limiting interval just covering a
    # span gives the positive supremum. Complements give the negative one.
    d, q = 3**w, 2**l
    a = pow(3,w+h,q)
    value = 0
    for n in (q//d,q//d+1):
        p = sorted(a*j % q for j in range(n))
        twice = p + [j+q for j in p]
        best = 0
        minima = deque()
        for b, z in enumerate(twice):
            while minima and minima[0][0] <= b-n:
                minima.popleft()
            if b<n:
                while minima and minima[-1][1] >= d*b-z:
                    minima.pop()
                minima.append((b,d*b-z))
            if minima:
                best = max(best,d*(b+1)-z-minima[0][1])
        if n<=30:
            expected = max([0]+[d*(j+1)-twice[i+j]+twice[i]
                                 for i in range(n) for j in range(n)])
            assert expected == best
            checks['brute_spans'] += 1
        value = max(value,best,best+q-n*d)
    result = F(value,d*q)
    assert 0<=result<=min(1,F(3**h+2,q))
    if 1<=l<=9:
        total = F(2,q)
        for s in range(1,q):
            r = -s*a % q
            total += F(1,min(r,q-r)*min(s,q-s))
        assert result<=total
        checks['fourier_bound'] += 1
    checks['grids'] += 1
    return result


def short_relations():
    # Test the small-coefficient part of the proof at exponents large
    # enough that the no-wrap argument has content. Include a resonance.
    for t in range(4):
        for l in (10*(t+2),10*(t+2)+5):
            q=2**l
            for w in (1, 13, 2**(l-2)-17):
                seen={}
                for h in range(64):
                    a=pow(3,w+h,q)
                    for s in range(1,2**(t+1)):
                        r=(-a*s+q//2)%q-q//2
                        if 2**t<=max(abs(r),s)<2**(t+1):
                            v=(s & -s).bit_length()-1
                            period=2**(l-v-2)
                            assert (r+pow(3,w+h+period,q)*s)%q==0
                            assert (r+pow(3,w+h+period//2,q)*s)%q!=0
                            for b,(r0,s0) in seen.items():
                                if 4*(h-b)<=l:
                                    assert 3**(h-b)*r0*s == r*s0
                                    checks['nearby_relations'] += 1
                            seen[h]=(r,s)
                            checks['periods']+=1
                if w>13:
                    assert 17 in seen


def relation_levels():
    # U_t in section 6, also checking the integer elimination identity
    # at pairs of extremizers. Large levels can include exact zeros.
    for t in range(1,5):
        row=[]
        for h in range(128):
            best=(t,0,0,0)
            for w in range(1,t+1):
                a=3**(w+h)
                for r in range(-2**t,2**t+1):
                    if r:
                        for s in range(1,2**t+1):
                            v=r+a*s
                            cap=2*(h+1)
                            l=min(cap,(v & -v).bit_length()-1) if v else cap
                            if not v:
                                assert h<=t
                                checks['exact_zeros']+=1
                            best=max(best,(l,h+w,r,s))
                            checks['candidates']+=1
            if best[0]>t:
                for j,old in enumerate(row):
                    if old[0]<=t:
                        continue
                    (l,n,r,s),(m,b,u,v)=sorted((best,old),key=lambda q:q[1])
                    product=3**(b-n)*r*v-u*s
                    assert product % 2**min(l,m)==0
                    if not product:
                        assert h-j<=3*t
                        checks['close_pairs']+=1
                    checks['eliminations']+=1
            row.append(best)
        z=[x[0] for x in row]
        print(t,F(sum(z),len(z)),max(z),[i for i,x in enumerate(z) if x==max(z)])


def empirical():
    peak=F(0)
    for i,table,_ in levels(11):
        B=trit2(table)
        n=len(B)
        for stride in (1,2,3):
            digits=[3**j for j in range(0,i-1,stride)]
            M=len(digits)
            if M<2:
                continue
            squares=Counter()
            for u,b in enumerate(B):
                squares[b]+=(3*sum((u//j)%3==0 for j in digits)-M)**2
            hist=Counter(B)
            # Distinct trits are independent without conditioning.
            assert sum(squares.values())==2*M*n
            for s in range(min(B),max(B)+1):
                mass=sum(q for b,q in hist.items() if b>=s)
                band=sum(hist[s-j] for j in (1,2,3))
                obs=F(sum(q for b,q in squares.items() if b>=s),9*M**2)
                # Retain exact counts of pairs at each gap before Jensen.
                off=sum(2*(M-d)*upper[1,d*stride-1] for d in range(1,M))
                assert obs<=F(mass,M)+34*band*off/M**2
                if band:
                    peak=max(peak,(obs-F(2*mass,M))/band)
                checks['empirical']+=1
    print('max positive excess over diagonal allowance / band',peak)


def costs():
    greatest = F(0)
    for i, table, _ in levels(10):
        B = trit2(table)
        n = len(B)
        for w in (1,2):
            for r in (1,2):
                size = 3**(w+r)
                for h in range(i-w-r):
                    for j in range(i-w-r-h):
                        first, second = 3**(i-1-w-j),3**(i-1-w-j-h-r)
                        keys=[((u//first)%3**w)*3**r+(u//second)%3**r for u in range(n)]
                        assert set(Counter(keys).values()) == {n//size}
                        hist = Counter(B)
                        for s in range(min(B),max(B)+1):
                            a = Counter(k for k,v in zip(keys,B) if v>=s)
                            mass = sum(a.values())
                            band = sum(hist[s-jj] for jj in (1,2,3))
                            err = max(abs(size*a[k]-mass) for k in range(size))
                            tv=F(sum(abs(size*a[k]-mass) for k in range(size)),2*size)
                            assert tv<=17*size*band*upper[w,h]
                            checks['joint_tv']+=1
                            assert err <= 17*size*band*upper[w,h]
                            if band:
                                greatest=max(greatest,F(err,size*band))
                            checks['event_thresholds']+=size
    print("max absolute joint discrepancy / preceding three-layer mass",greatest)


if __name__ == '__main__':
    upper = {}
    print("w h  sum of Delta_l through l=12, upper bound including remainder")
    for w in (1,2):
        for h in range(8):
            low=sum(discrepancy(w,h,l) for l in range(13))
            upper[w,h] = low+F(3**h+2,2**12)
            print(w,h,str(low),str(upper[w,h]))
    for l in range(2,12):
        # Exponent 2^l is enough to hit the grid resonance.
        assert pow(3,2**l,2**l)==1
        assert F((2**l+2)//3,2**l)-F(1,9)>=F(2,9)
        checks['resonances']+=1
    short_relations()
    costs()
    print("t mean_U maximum_U gaps_attaining_maximum")
    relation_levels()
    empirical()
    print(sorted(checks.items()))
