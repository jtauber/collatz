"""Verify every available independent row and collect only a full 24-row run.

With --watch, check every minute and report at least every ten minutes.
The output directory must contain the files 0.out through 23.out, written
with -DWITNESSES and the optional row number. Incomplete runs never create
a transcript in the source directory.
"""
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO
from datetime import datetime, timezone
from time import sleep, monotonic
import argparse

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).parent
verify=run_path(str(here/'eight_check.py'))['verify']
header='delta h nodes[0:8] wide tested score longest full'


def available(folder):
    for i in range(24):
        path=folder/f'{i}.out'
        if not path.exists(): continue
        data=path.read_text()
        if not data.endswith('\n'): continue
        lines=data.splitlines()
        if not lines or lines[0]!=header: continue
        if not lines[-1][0].isdigit(): continue
        row=list(map(int,lines[-1].split()))
        assert len(row)==15 and row[:2]==[i//8+1,i%8] and row[-1]==0
        assert all(x.startswith(('case ','wide ')) for x in lines[1:-1])
        yield i,lines


def collect(folder,watch,save):
    known={}
    start=last=monotonic()
    while True:
        rows=dict(available(folder))
        assert all(rows.get(i)==v for i,v in known.items())
        if rows!=known or not watch or monotonic()-last>530:
            now=datetime.now(timezone.utc).isoformat(timespec='seconds')
            print(now, 'monitor_minutes',int((monotonic()-start)/60),
                  'verified_so_far',len(known),'available',len(rows),
                  'missing',sorted(set(range(24))-rows.keys()),flush=True)
            last=monotonic()
        for i in sorted(rows.keys()-known.keys()):
            print('Checking row',i)
            verify(rows[i],{(i//8+1,i%8)})
            print('Verified row',i,flush=True)
        known=rows
        if len(rows)==24: break
        if not watch:
            print('INCOMPLETE. No transcripts written.')
            return False
        sleep(60)
    data=[s for i in range(24) for s in rows[i]]
    out=StringIO()
    with redirect_stdout(out):
        verify(data,{(d,h) for d in (1,2,3) for h in range(8)})
    print(out.getvalue(),end='')
    table='\n'.join([header]+[rows[i][-1] for i in range(24)])+'\n'
    if save:
        for name,value in [('eight.txt',table),('eight_check.txt',out.getvalue())]:
            path=here/name
            if path.exists():
                assert path.read_text()==value
            else:
                with path.open('x') as stream: stream.write(value)
        print('Saved full verified tables. Independent review remains necessary.')
    return True


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--watch',action='store_true')
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    if not collect(args.folder,args.watch,args.save):
        raise SystemExit(2)
