"""Independent integer check of the two engineered mark tables in onebit.md.
No genuine Collatz votes are altered in split.txt. These are formal responses.
"""
from collections import Counter
from check import need, walk, label


def put0(d,h,t,v):
    # Role of a k-prefix whose zero-ending vote starts in column t at row 0.
    h[(-t)%(8*d)] += v


def form(L,top):
    d=2**L
    Q=8*d
    A,B=Counter(),Counter()
    t = 0
    # The written test uses the two high-bit differences or one full vote.
    for j,weight in ([(0,1),(2,1),(4,-1),(6,-1)] if top else [(0,1)]):
        y=((d*j-t-d//2)*pow(3,-1,Q))%Q
        B[y]+=weight
        put0(d,A,t-d*j,weight)
        for i in range(L-1):
            u=t+d//2-2**i
            if top:
                put0(d,A,u-d*j,-weight)
            else:
                for alt in range(1,8):
                    put0(d,A,u-d*alt,weight)
    if top:
        for H in A,B:
            need(all(H[y]==-H[(y+4*d)%Q] for y in range(Q)), "top bit only")
    else:
        need(min(A.values())>=0 and min(B.values())>=0, "nonnegative")
        need(sum(A.values())==7*L-6 and sum(B.values())==1, "cost")
    return A,B


def check(L,top):
    A,B=form(L,top)
    d=2**L
    for mult in [1,3]:
        for w in [1,3,5,7]:
            for t in range(8*d):
                score=[0,0]
                for r,H in enumerate([A,B]):
                    for y,num in H.items():
                        # All w*d lifted inputs, including the other columns.
                        for j in range(w*d):
                            arg = y+(t+j*mult)*pow(3,-r,8*d)
                            end,bits=walk(arg%(8*d),L)
                            if sum(bits)==r:
                                score[bits[-1]]+=num*label(end%8)
                # Compare also to the closed-form single-column response.
                j = -t*pow(mult,-1,d)%d
                i = (t+mult*j)//d
                def V(a):
                    return sum(label((a+mult*z)%8) for z in range(w))
                expected=V(i)+V(i+2)-V(i+4)-V(i+6) if top else V(i)
                need(score == [expected]*2, (score,expected))
                need(score[0]==score[1]!=0,(L,top,mult,w,t,score))
                if top:
                    need(score[0]%4==2,"two mod four")
    print("depth",L,"top bit only" if top else "nonnegative","sites",8*d,"all odd widths mod 8, both strides")


if __name__=="__main__":
    for depth in range(1,6):
        for method in (False,True):
            check(depth,method)
    print("PASS. Full windows, all lifts.")
