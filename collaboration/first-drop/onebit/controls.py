"""Finite algebra for controls.md. Python 3.9+, no dependencies, no inputs."""
from fractions import Fraction as Q
from itertools import product


def need(v, name):
    if not v:
        raise ArithmeticError(name)


def walk(x, n):
    w = []
    for _ in range(n):
        w.append(x%2)
        x = (3*x+1)//2 if w[-1] else x//2
    return x, w


ell = [1 if sum(walk(x,3)[1]) < 2 else -1 for x in range(8)]
A = [1]*4+[-1]*4
J = [Q(1), Q(3,2), Q(2), -Q(1,4), -Q(1), -Q(1), -Q(2), -Q(1,4)]
C = A[1:]+A[:1]


def width(v, w):
    return [sum(v[(j+i)%8] for i in range(w)) for j in range(8)]


def det(m):
    if len(m)==1:
        return m[0][0]
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in m[1:]])
               for i,a in enumerate(m[0]))


def vectors():
    need(ell==[1,-1,1,-1,1,1,-1,-1],"label")
    auto=[sum(ell[j]*ell[(j+i)%8] for j in range(8)) for i in range(8)]
    need(auto==[8,-4,0,0,0,0,0,-4], "autocorrelation")
    print("ell",ell,"autocorrelation",auto)
    for g in (1,3):
        v=[ell[g*j%8] for j in range(8)]
        for w in (1,3):
            u=width(v,w)
            a=[u[(j+1)%8]-u[j] for j in range(8)]
            need(set(a[::2])=={-2,0}, "tuning pair")
            need(2 in a[1::2] and min(a[1::2])<=0, "odd rows")
            # Basis e_j - e_(6+j%2), coordinates in the first six rows.
            matrix=[[a[(i+j)%8]-a[(i+6+j%2)%8] for j in range(6)]
                    for i in range(6)]
            D=det(matrix)
            need(D!=0,"derivative invertibility")
            print("stride",g,"width",w,"delta",a,"det",D)


def schedule():
    for v in A,J,C:
        need(sum(v[::2])==sum(v[1::2])==0,"template in E")
    cross=[]
    for w in (1,3):
        x,y,z=[width(v,w) for v in (A,J,C)]
        need(all(x+y+z),"no zero knot")
        print("width",w,"middle",*[str(u) for u in y])
        for h,(l,r) in enumerate(((x,y),(y,z))):
            for i,(a,b) in enumerate(zip(l,r)):
                if a*b<0:
                    t=Q(h,2)+Q(a,2*(a-b))
                    cross.append((w,i,t,"down" if a>0 else "up"))
    need(cross==[(1,3,Q(2,5),"down"),(1,7,Q(3,5),"up"),
                 (3,2,Q(5,7),"down"),(3,6,Q(7,9),"up")],"crossings")
    times=[Q(0)]+[z[2] for z in cross]
    for i,t in enumerate(times):
        for u in times[:i]:
            d=(t-u).denominator
            need(d>1 and d%2==1,"distinct modulo every dyadic grid")
    print("crossings",*[(w,j,str(t),o) for w,j,t,o in cross])


def impulses():
    # Physical translates. Check the baseline is smeared, single changes
    # are not, and y -> y+2d*a retains both low information and spill offsets.
    cases=0
    for L in range(1,5):
        d=1<<L
        for u in (3,4):
            for y in range(2*d):
                for a in range(4):
                    mark=y+2*d*a
                    for t in range(d):
                        value,bits=walk(mark+t*(3**u),L)
                        orig,prior=walk(y+t*(3**u),L)
                        k=u+sum(bits)
                        g=3**k
                        r=value*pow(g,-1,8)%8
                        need(bits==prior and (value-orig)%2==0,"low mark")
                        need((r-orig*pow(g,-1,8)-2*a*pow(3,-u,8))%8==0,
                             "common rotation")
                        for w,j in product((1,3),range(8)):
                            pos=t+d*j
                            def response(t0):
                                # Score only the fixed suffix bits.
                                total=0
                                for i in range(w*d):
                                    z,b=walk(mark+(t0+i)*3**u,L)
                                    if b==bits:
                                        total+=ell[z%8]
                                return total
                            expect=sum(ell[(g*(r+j+i))%8] for i in range(w))
                            need(response(pos)==expect,"whole baseline")
                            change=ell[(g*(r+j+w))%8]-ell[(g*(r+j))%8]
                            need(response(pos+1)-expect==change,"single update")
                            cases+=1
    print("literal lifted response and slide checks",cases)


if __name__=="__main__":
    vectors()
    schedule()
    impulses()
    print("PASS")
