"""Build the small-support histogram bounds. No floating point."""
from pathlib import Path
import tempfile, subprocess

HERE=Path(__file__).resolve().parent

def cases():
    for r in range(513,529):
        yield r,max(16,r-512+3),3,324,336,1,512
    for r in (520,522,527,528):
        yield r,19,4,328,334,4,512
    yield 524,22,8,330,332,4,512
    for r in range(526,542):
        yield r,max(16,r-525+3),3,332,344,1,525
    for r in (531,533,535,536,538,539,541):
        yield r,19,5,334,344,4,525

def inputs(case):
    r,bits,Z,start,end,first,T=case
    lines=[' '.join(map(str,case))]
    for m in range(1,end+1):
        for z in range(Z,0,-1):
            h=-1
            if m>=z and 3**(m-z)>2**m:
                phase=(-(1<<(m-1))*pow(3,-(m-z),1<<r))%(1<<r)
                h=phase>>(r-bits)
            lines.append(str(h))
    return '\n'.join(lines)+'\n'

def main():
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        exe=Path(tmp)/'grid'
        subprocess.run(['cc','-std=c11','-O3','-Wall','-Wextra','-Werror',
                        str(HERE/'grid.c'),'-o',str(exe)],check=True)
        for case in cases():
            print("base",case[-1],flush=True)
            subprocess.run([str(exe)],input=inputs(case),text=True,check=True)
if __name__=='__main__':
    main()
