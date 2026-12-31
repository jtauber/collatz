"""Independent finite tests for both new parts of the variable-horizon proof.

All paths are resolved relative to this file. No scan files are needed.
"""
from pathlib import Path
from itertools import combinations
from functools import lru_cache
import subprocess
import tempfile
import grid
from horizons import C, pop, atoms, ranks, law, require

HERE=Path(__file__).resolve().parent


@lru_cache(None)
def direct(i,j):
    # Literal positive integer trajectories. Representative larger than 158068.
    table=[]
    for residue in range(1<<j):
        x=(1<<20)+residue
        y=x
        bits=[]
        for t in range(1,j+1):
            bits.append(y%2)
            y=(3*y+1)//2 if y%2 else y//2
            if y<x:break
        if t<=i and y<x:continue
        table.append((residue,tuple(bits[:i]),y<x))
    return table


def rank_test():
    count=events=0
    for m in range(4,8):
        for z in (1,2):
            if z not in pop[m]:continue
            for n in (m+1,m+2):
                for i in (n,n+1):
                    for j in (i+2,i+3):
                        period=1<<j
                        for k in range(max(C[i],m-z),min(C[j],i-z+1)):
                            fair=law(i,j,k)[0]
                            if fair*2==1:continue
                            ones=k-(m-z)
                            suffix=(1,)*ones+(0,)*(i-m-ones)
                            raw=[(x,drop) for x,b,drop in direct(i,j)
                                 if sum(b)==k and b[m:]==suffix]
                            require(len(raw)==pop[m][z]*(1<<(j-i)),"true population")
                            # Recreate ALL residues via a common shift and lifted
                            # continuation, and check their first-drop labels.
                            modulus=1<<(j-i)
                            shift=(1<<m)*pow(3,-(m-z),period)-1
                            for b in range(ones):
                                shift-=(1<<(m+b))*pow(3,-(m-z+1+b),period)
                            pieces=[]
                            for v in range(modulus):
                                y=v
                                a=k
                                drop=False
                                for t in range(i+1,j+1):
                                    a+=y%2
                                    if a<C[t]:
                                        drop=True
                                        break
                                    y=(3*y+1)//2 if y%2 else y//2
                                for x in atoms(m,z):
                                    u=x+shift+(1<<i)*pow(3,-k,modulus)*v
                                    pieces.append((u%period,drop))
                            require(sorted(pieces)==raw,"residue order and sign")
                            # Brute-force counts of possible points at minimum width.
                            B=1<<n
                            low=min(sum((x-a)%period<B for x,_ in raw)
                                    for a in range(period))
                            if not low:continue
                            high=pop[m][z]*(2 if n==i else 1)
                            signs=[1 if d==(fair*2>1) else -1 for _,d in raw]
                            seq=signs+signs
                            best=min(sum(seq[a:a+w]) for a in range(len(signs))
                                     for w in range(low,high+1))
                            require(best==ranks(n,i,j,k,m,z),"deque")
                            events+=len(raw)
                            count+=1
    print("Signed order and brute-force minimum",count,"classes,",events,"labelled points")
    require(count>0,"rank checks")


def independent(case):
    # Literal combinations, no DP. Recompute the local discrepancy directly.
    r,b,Z,m,end,first,T=case
    G=1<<b
    mask=(1<<r)-1
    for z in range(first,Z+1):
        steps=[[(-(1<<x)*pow(3,a-x,1<<r))&mask for x in range(m)] for a in range(z)]
        hist=[0]*G
        direct=[]
        for pos in combinations(range(m),z):
            if any(3**(x-a)<=1<<(x+1) for a,x in enumerate(pos)):continue
            terms=[steps[a][x] for a,x in enumerate(pos)]
            cell=sum(t>>(r-b) for t in terms)%G
            hist[cell]+=1
            require(((sum(terms)&mask)-(cell<<(r-b)))%(1<<r)<z*(1<<(r-b)),"drift")
            direct.append(sum(terms)&mask)
        P=len(direct)
        require(P==pop[m][z],"population")
        pref=[0]
        for num in hist:pref.append(pref[-1]+G*num-P)
        ans=[]
        for n in range(T,r):
            width=min(G,4*(1<<(b+n-r)))
            a=pref[:-1]*3
            ans.append(max(max(a[x:x+2*width+1])-min(a[x:x+2*width+1])
                           for x in range(0,G,width)))
        yield ' '.join(map(str,[r,m,z,b,P,*ans]))


def grid_test():
    cases=[(22,10,5,16,16,1,16),(25,11,6,18,18,1,18),
           (524,16,2,330,330,1,512),(541,19,2,341,341,1,525)]
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        exe=Path(tmp)/"test"
        subprocess.run(["cc","-O2","-std=c11",str(HERE/"grid.c"),"-o",str(exe)],check=True)
        for case in cases:
            lines=subprocess.check_output([str(exe)],input=grid.inputs(case),text=True)
            require(lines.splitlines()==list(independent(case)),("grid range",case))
    print("Direct histogram comparisons",len(cases),"batches,",sum(c[2] for c in cases),"rows")


if __name__=="__main__":
    rank_test()
    grid_test()
    print("PASS")
