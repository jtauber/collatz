"""153 rises, long block of 151. Exact progressions for its opening start."""
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")

N = 28*10**18
G = 2**80-1


def intersect(L, H, e, f):
    # e*y+f >= 0
    if e > 0:
        L=max(L,-(f//e))
    elif e < 0:
        H=min(H,f//(-e))
    elif f < 0:
        H=L-1
    return L,H


def ranges(delta,h):
    lower = 2**66 if delta==0 else N+1
    res = [0]*4
    for a in range(1,80):
        q=3**a
        peak0=(G*q >> a)-1
        for b in range(1,peak0.bit_length()):
            top=peak0>>b
            if top<lower: break
            u=a+b
            for c in range(1,(top+1).bit_length()):
                # w0=2^a t-1; 3^a t=1+2^b (w1 + seam), w1=-1 mod 2^c
                t=((1+((delta*(h==1)-1)<<b))*pow(q,-1,1<<(b+c))) % (1<<(b+c))
                if (t<<a)>G: continue
                r=3**c
                den=q*r
                peak1=((top+1)*r>>c)-1
                for d in range(1,peak1.bit_length()):
                    if peak1>>d<lower: break
                    v=c+d
                    z=1<<(u+v)
                    # C=R0 R1 c_a + R1 c_c + 1 - delta R[h:2].
                    num=den-(r<<a)+((r-(1<<c))<<u)+z-delta*(den,r<<u,z)[h]
                    L=max(lower,N*num*100000//(75514*z)+1)
                    H=min(G-1,(N*num*10000-1)//(7516*z))
                    if H<L: continue
                    res[0]+=1
                    # w_i=(e_i*y+f_i)/den where y=w2.
                    E=q<<v
                    F=q*((delta*(h==2)<<v)+(1<<c)-r)
                    U=((F//q)<<u)+r*((delta*(h==1)<<u)+(1<<a)-q)
                    L,H=intersect(L,H,-z,(G-1)*den-U)
                    pts=((z,U),(E,F),(den,0))
                    e0,f0=pts[h]
                    L,H=intersect(L,H,-e0,4*N*den-f0)
                    for e,f in pts:
                        L,H=intersect(L,H,e,f-lower*den)
                        L,H=intersect(L,H,e-e0,f-f0)
                    if L>H: continue
                    res[1]+=1
                    ell=1
                    while (H+1)*3**ell < (2*G+1)<<ell: ell+=1
                    # w0 integral forces w1 integral. w2=-1 mod 2^ell.
                    step=den<<ell
                    base=((z-U)*pow(z<<ell,-1,den)%den<<ell)-1
                    first=L+(base-L)%step
                    if first>H: continue
                    count=(H-first)//step+1
                    for y in [first,first+(count-1)*step]:
                        assert L<=y<=H and (y+1)%(1<<ell)==0
                        ws=[(e*y+f)//den for e,f in pts]
                        assert min(ws)==ws[h] and lower<=ws[h]<=4*N and max(ws[0],y)<G
                        for i,(aa,bb) in enumerate(((a,b),(c,d))):
                            assert (ws[i]+1)%(2**(aa+1))==2**aa
                            assert ((ws[i]+1)>>aa)*3**aa-1==(ws[i+1]+delta*(i+1==h))<<bb
                    res[2]+=1
                    res[3]+=count
                    if '--rows' in sys.argv:
                        print(delta,h,a,b,c,d,first,step if count>1 else 0,count)
    print("triple",delta,h,*res,file=sys.stderr if '--rows' in sys.argv else sys.stdout,flush=True)


if __name__=="__main__":
    for delta in range(3):
        for h in range(3):
            ranges(delta,h)
