"""Generate the inputs to odd.c and run all four integer scan ranges."""
from pathlib import Path
from math import isqrt
import argparse
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
S, A, B, D = 2**60, 2**120, 256, 2**22


def cmul(u,v):
    x,y=u
    a,b=v
    return (x*a-y*b)//A,(y*a+x*b)//A


def roots():
    Q=A*A
    c=0
    table=[]
    for d in range(3,65):
        s=isqrt(Q*(Q-c)//2)
        c=isqrt(Q*(Q+c)//2)
        if d%8==0:
            row=[(A,0)]
            for j in range(255):
                row.append(cmul(row[-1],(c//A,s//A)))
            table.append(row)
    return table


def angle(t, num, den, scale_num=1, scale_den=1):
    y=((num%den)<<64)//den
    w=(A,0)
    for i in range(8):
        w=cmul(w,t[i][(y>>(56-8*i))%256])
    return tuple((z*scale_num*S)//(scale_den*A) for z in w)


def inputs(path, start):
    t=roots()
    counts=[1]
    with path.open('w') as f:
        for i in range(1,335):
            nxt = [x+y for x,y in zip(counts+[0],[0]+counts)]
            while 3**(i+1-len(nxt)) <= (1<<i):
                nxt.pop()
            print(len(nxt)-1,file=f)
            for z,c in enumerate(counts):
                # New odd departure at i-1. Odd count after it is i-z.
                den=1<<(528-i+1)
                u=-pow(3,-(i-z),den)
                beta=(nxt[z]-c)*S//nxt[z]
                print(beta,*angle(t,u,den),*angle(t,B*u,den),
                      *angle(t,(start+1)*u,den,c,nxt[z]),file=f)
            counts=nxt
    if len(counts)!=124:
        raise ArithmeticError("invalid shape")


def replay(dest, workers, total=D, extra=False):
    with tempfile.TemporaryDirectory(dir=HERE) as folder:
        prog=Path(folder)/"odd"
        subprocess.run(["cc","-Wall","-Wextra","-std=c11","-O3",*(["-DEXTRA"] if extra else []),str(HERE/"odd.c"),
                        "-o",str(prog)],check=True)
        def run(start):
            path=Path(folder)/str(start)
            inputs(path,start)
            with path.open("rb") as f:
                return subprocess.check_output([str(prog),str(start),str(min(total,start+D//4))],
                                               stdin=f)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            chunks=list(pool.map(run,range(0,total,D//4)))
        dest.write_bytes(b"".join(chunks))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("out",type=Path)
    ap.add_argument("--workers",type=int,choices=[1,2,3,4],default=2)
    group=ap.add_mutually_exclusive_group()
    group.add_argument("--quick",action="store_true")
    group.add_argument("--extra",action="store_true")
    args=ap.parse_args()
    replay(args.out,args.workers,22016 if args.extra else (16384 if args.quick else D),args.extra)
