"""Integer and rational checker for the sharp 178-bit bound. No float decisions."""
from bounds import Q, M, N, D, A, H, C, HERE, check, weights
from forecast import forecast, transfer, up

S = 2**60
B = 256


def fixed_budget():
    # 120-bit half-angle powers and eight-factor lookup.
    R = 2**120
    check((1+Q(7,R))**255-1 < Q(4000,R), "power table")
    check((1+Q(4002,R))**8-1 < Q(65536,R), "lookup")
    check(Q(65536,R)+Q(7,2**64)+Q(2,S) < Q(4,S), "input rotations")
    # In scale-S units a multiplication adds at most 4*(1+error)+2.
    rot = 4+7*(4095+255)
    check(rot < 32768 and 4*rot < S, "phase induction")
    # The normalized node error obeys e' <= e + (32769*(1+e)+2)/S.
    check(32769*334*32772 < S and 334*32772*2**36 < S, "state induction")
    check(3*(2*S)**2 < 2**127 and D*2**34*2**62 < 2**128, "integer widths")
    check(22016*2**48*2**62 < 2**128, "extra accumulator")


def read_int(path):
    data = iter(path.read_text().splitlines())
    rows = [[0]*16 for z in range(M-C[M]+1)]
    for start in range(0,D,D//4):
        check(next(data)==f"{start} {start+D//4}", "range")
        for z,row in enumerate(rows):
            j,*nums=next(data).split()
            check(int(j)==z and len(nums)==16, "row")
            for t,val in enumerate(nums):
                check(len(val)==32 and 0<=int(val,16)<2**118, "integer column")
                row[t] += int(val,16)
    check(next(data,None) is None,"trailing data")
    return rows


def certify(rows):
    ws=weights()
    for b,w in enumerate(ws):
        check(abs(Q(rows[0][b], A*S)-w) <= w*Q(1,2**36),"all-ones column")
    out={}
    for z,row in enumerate(rows):
        for q in range(1,17):
            stride=2**(16-q)
            mag=Q(sum(row[16-q:]),A*S)
            correction=sum(ws[16-q:])*Q(1,2**36)
            out[z,q] = stride*(Q(1,D)+mag+correction)
    return out


def survival_test():
    check(all(3**(C[i]-1)<2**i<3**C[i] for i in range(1,N+1)),"barrier")
    cutoff=max(i*3**(C[i]-1)//(3*(2**i-3**(C[i]-1))) for i in range(1,N+1))
    check(cutoff==158068,"small starts")
    for x in range(2,cutoff+1):
        a,y=0,x
        for i in range(1,N+1):
            a+=y%2
            y=(3*y+1)//2 if y%2 else y//2
            check((a<C[i])==(y<x),("first fall",x,i))
            if y<x:
                break
    x=(1<<333)*pow(3**333,-1,2**195)-1
    y=x
    for i in range(1,N+1):
        check(y%2==int(i<=333),"obstruction word")
        y=(3*y+1)//2 if y%2 else y//2
        check((i==N)==(y<x),"obstruction date")
    check(C[527]==333 and C[528]==334, "reference obstruction")
    print("Small-start test and 179-bit obstruction passed. Witness",x)


def at_512(k):
    # Counts of 16-bit words by first drop (529 = censored).
    nums=[1]
    result={}
    for j in range(513,N+1):
        nums=[x+y for x,y in zip([0]+nums,nums+[0])]
        dead=max(0,C[j]-k)
        result[j]=sum(nums[:dead])<<(N-j)
        nums[:dead]=[0]*dead
    result[N+1]=sum(nums)
    check(sum(result.values())==H,"partition")
    return result


def verify_decisions(costs):
    rows,ties=forecast(costs)
    check(len(rows)==490 and len(ties)==22 and all(i>512 for i,j,k in ties),"decisions")
    check(all(r[0]<1 for r in rows),"strict decision signs")
    print("Strict states",len(rows),"ties",len(ties))
    print("Ten closest states. Costs and cost/gap rounded up in units of 1e-12.")
    for rel,i,j,k,p,gap,cost,a,b in sorted(rows,reverse=True)[:10]:
        print(i,j,k,p,gap,up(cost),up(rel))
    check(max(row[0] for row in rows)<Q("0.93"),"relative slack")
    lookup={(i,j,k):p for _,i,j,k,p,*_ in rows}
    print("512-step observations. k, median, mode, relative width x1e12, reference drops by 528")
    for k in range(C[512],C[528]):
        dist=at_512(k)
        med={324:517,325:525}.get(k,529)
        mode=514 if k==324 else 529
        for j in range(513,529):
            p=Q(sum(m for d,m in dist.items() if d<=j),H)
            check(p==lookup.get((512,j,k),0) and (p>Q(1,2))==(j>=med) and p!=Q(1,2),
                  ("median",j,k))
        a=costs[512,k,16]
        if k<=325:
            check(a<Q("0.0167"),"small widths")
            other=max(m for d,m in dist.items() if d!=mode)
            check((1-a)*dist[mode]>(1+a)*other,"mode")
        else:
            check(p<Q(1,2) and mode==529,"majority implies mode")
        print(k, med, mode, up(a), H-dist[529])
    print("Reference ties",sorted(ties))


if __name__=="__main__":
    fixed_budget()
    survival_test()
    widths=certify(read_int(HERE/"integer.txt"))
    verify_decisions(transfer(widths))
    print("Sharp length 178 verified.")
