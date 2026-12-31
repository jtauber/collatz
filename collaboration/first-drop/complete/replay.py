"""Regenerate the 334-bit scan from scratch. Python 3.9+, C11, strict binary64."""
import argparse
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
M,N,D = 334,528,1<<22
P = 1<<120


def thresholds():
    out = [0]
    for i in range(1,N+1):
        a = out[-1]
        out.append(a+int(3**a < 2**i))
    return out


def table():
    # Four tiers. Root accuracy 240 bits. Keep powers at 120 bits.
    cs = 0
    S = P*P
    for d in range(3,53):
        sn = isqrt(S*(S-cs)//2)
        cs = isqrt(S*(S+cs)//2)
        if d%13==0:
            a,b = cs//P,sn//P
            x,y = P,0
            for _ in range(8192):
                yield x>>60,y>>60
                x,y = (x*a-y*b)>>120,(x*b+y*a)>>120


def prepare(path):
    minimum = thresholds()
    with path.open('w') as f:
        for x,y in table():
            print(x,y,file=f)
        for i in range(1,M+1):
            print(i-minimum[i],file=f)
            for z in range(1,i-minimum[i]+1):
                # New zero at bit i-1, after i-z ones.
                num = (-(1<<(i-1))*pow(3,z-i,1<<N))%(1<<N)
                print(num>>(N-64), file=f)


def scan(dest, workers, size=D):
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        exe = Path(tmp)/"kernel"
        tablefile = Path(tmp)/"angles"
        prepare(tablefile)
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-ffp-contract=off",
                        str(HERE/"kernel.c"),"-lm","-o",str(exe)],check=True)
        def run(pair):
            with tablefile.open("rb") as f:
                return subprocess.check_output([str(exe),*map(str,pair)],stdin=f)
        pairs = [(j,min(size,j+(1<<20))) for j in range(0,size,1<<20)]
        with ThreadPoolExecutor(max_workers=workers) as pool:
            result = list(pool.map(run,pairs))
        dest.write_bytes(b"".join(result))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out",type=Path)
    ap.add_argument("--workers",type=int,choices=[1,2,3,4],default=2)
    ap.add_argument("--quick",action="store_true")
    args = ap.parse_args()
    scan(args.out,args.workers,16384 if args.quick else D)
