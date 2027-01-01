"""Recover the current and all displaced histories from three binary changes."""
from check import barrier, walk, safe, label, tied, need


def table(g):
    w=3 if g==1 else 1
    code={}
    low={}
    for j in range(8):
        bits=tuple(int(label(g*(j+i+w)%8)!=label(g*(j+i)%8)) for i in (0,1,4))
        code[bits]=j
        low[(j%2,*bits[:2])]=j
    need(len(code)==len(low)==8,"injection")
    return code


def decode(n,obs):
    k,B=barrier(n),1<<n
    code=table(3**k%8)
    inv=pow(3,-k,8*B)
    out={}
    for z,bits,changes in obs:
        j=code[changes]
        need(z not in out,"new root")
        out[z]=(bits,j)
        for r in range(1,n-k+1):
            if bits[-r-1]:
                break
            delta=((B//2-(B>>(r+1)))*inv)%(8*B)
            a,t=divmod(z+delta,B)
            p=bits[:-r-1]+[1]+[0]*r
            need(t not in out,"new sibling")
            out[t]=(p,(j-a)%8)
    return out


def test(n):
    k,B=barrier(n),1<<n
    g=3**k%8
    w=3 if g==1 else 1
    truth={}
    for z in range(3,B,4):
        y,bits=walk(z,n)
        if sum(bits)==k and safe(bits):
            truth[z]=(bits,g*y%8)
    special=[z for z,(bits,j) in truth.items() if bits[-3:]==[1,1,0]]
    if len(special)%2==0:
        special=special[:1]
    obs={z:[] for z,(bits,j) in truth.items() if bits[-1]}
    special=set(special)
    for i in (0,1,4):
        def vote(j):
            return sum(label(g*(j+i+a)%8) for a in range(w))
        A=sum(vote(truth[z][1]) for z in obs)
        T=sum(vote(truth[z][1]) for z in special)
        for z,(bits,j) in truth.items():
            u=A*T
            # Compute the entering and departing labels by actual iteration.
            change=label(walk(z+B*(i+w),n)[0]%8)-label(walk(z+B*i,n)[0]%8)
            if bits[-1]:
                A+=change
                obs[z].append(((u//2)^(A*T//2))&1)
            elif z in special:
                T+=change
        need(A==sum(vote(truth[z][1]+1) for z in obs),"right boundary A")
        need(T==sum(vote(truth[z][1]+1) for z in special),"right boundary T")
    data=[(z,truth[z][0],tuple(changes)) for z,changes in obs.items()]
    out=decode(n,data)
    need(out==truth,"complete signed table")
    print(n,k,w,len(obs),len(truth)-len(obs),
          sum(bits[-3:]==[0,0,0] for bits,j in out.values()))


if __name__=="__main__":
    for g in (1,3):
        print(g,*[''.join(map(str,b)) for b in table(g)])
    print("n k w* roots moved all_zero_at_depth_3")
    for n in filter(tied,range(5,22)):
        test(n)
    print("PASS")
