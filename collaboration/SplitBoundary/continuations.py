"""Verify continuation classes on the two lifts of every prefix."""
from math import fsum, log, log1p


def atom(k,x):
    return (k+1,(3*x+1)//2) if x&1 else (k,x//2)


def solve(n):
    a=1.6417941206
    B=int(a*n+1.5*log(n+1)/log(a/(a-1)))
    H=1+2**B//3**n
    u=1/(a-1)
    loss = [0.]*B
    spread = [0.]*B
    mixed = [0]*B
    logs = []
    maxima = []
    counts = [0]*(B+1)
    def visit(i,rows):
        classes=set(rows)
        if i==B:
            k=max(classes)[0]
            maxima.append(k)
            logs.append(log(fsum(u**j for j,x in classes)))
            for j,x in classes:
                counts[j]+=1
            return
        leaders=max(classes)[0]
        both=len({x%2 for j,x in classes if j==leaders})==2
        if H>=2**(i+1):
            assert both
        mixed[i]+=both
        pairs=[j for j,x in classes if (j+1,3*x+1) in classes]
        children=[]
        for e in (0,1):
            child=[atom(j,x+e*3**j) for j,x in rows]
            assert set(child)=={atom(j,x+e*3**j) for j,x in classes}
            children.append(child)
        # Compare coefficients over the integers at every weight.
        poly=Counter(j for row in children for j,x in set(row))
        expected=Counter(y for j,x in classes for y in (j,j+1))
        expected.subtract(j+1 for j in pairs)
        assert poly==expected
        S=fsum(u**j for j,x in classes)
        C=fsum(u**j for j in pairs)
        x,y=(fsum(u**j for j,_ in set(row)) for row in children)
        loss[i]-=log1p(-u*C/((1+u)*S))
        spread[i]-=log1p(-((x-y)/(x+y))**2)/2
        for child in children:
            visit(i+1,child)
    from collections import Counter
    visit(0,[(0,i) for i in range(H)])
    mean=lambda seq: fsum(v/2**i for i,v in enumerate(seq))
    assert mean(mixed)+B==sum(maxima)*2/2**B
    assert abs(mean(loss)+mean(spread)+fsum(logs)/2**B-log(H)-B*log((1+u)/2))<1e-10
    print(n,B,H,sum(maxima),sum(counts),f"{mean(loss):.8f}",f"{mean(spread):.8f}")


print("n B H sum_max sum_classes merger_loss imbalance_loss")
for n in range(1,9):
    solve(n)
