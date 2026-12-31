"""Cross-check the integer certificate with the independent zero-position scan.
The binary64 calculations below are diagnostics, outside the proof.
"""
from certify import read_int, S, A, HERE, check, Q
from bounds import read, counts, M


def compare():
    odd = read_int(HERE/'integer.txt')
    even = read(HERE/'columns.txt')
    size = counts()[M]
    gaps = [abs(Q(a,A*S)-b/size[z]) for z in range(len(size))
            for a,b in zip(odd[z],even[z])]
    check(len(gaps)==1984 and max(gaps)<Q(2,10**15),"full transforms")
    print("1984 weighted buckets agree within 2e-15.")
    print("Largest absolute discrepancy in units of 1e-18, rounded up:",
          -(-max(gaps)*10**18//1))


def cases():
    from collections import Counter
    total=0
    for m in range(1,13):
        N=m+4
        modulus=1<<N
        seen=Counter()
        for w in range(1<<m):
            a,x,y,c=0,0,-1,0
            good=True
            for i in range(m):
                if (w>>i)&1:
                    a+=1
                    x-=(1<<i)*pow(3,-a,modulus)
                    c=3*c+(1<<i)
                else:
                    y-=(1<<i)*pow(3,-a,modulus)
                good &= 3**a>1<<(i+1)
            check((x-y-(1<<m)*pow(3,-a,modulus))%modulus==0,"affine shift")
            check((3**a*x+c)%modulus==0,"odd inverse")
            t=x%modulus
            for i in range(N):
                check(t%2==(w>>i)&1,"parity word")
                t=(3*t+1)//2 if t%2 else t//2
            if good:
                seen[a]+=1
            total+=1
        check(len(seen)>0,"positive cells")
    print(total,"small words agree under both source formulas.")


if __name__=="__main__":
    compare()
    cases()
