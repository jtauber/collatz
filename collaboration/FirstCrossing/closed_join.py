"""Reassemble the four closed_paths.cpp partitions in serial order."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")


def first_rise(line):
    x = int(line.split()[1], 16)
    return ((x+1) & -(x+1)).bit_length()-1


def join(directory):
    rows = []
    counts = [0]*9
    for i in range(4):
        lines = (directory/f"part{i}").read_text().splitlines()
        t = lines.pop().split()
        assert len(t)==13 and t[:3]==["counts","6","1"]
        assert t[9]=="leaves" and t[11]=="wide"
        values = list(map(int,t[2:9]+[t[10],t[12]]))
        assert values[-2]==sum(l.startswith("L ") for l in lines)
        assert values[-1]==sum(l.startswith("W ") for l in lines)
        assert len(lines)==sum(values[-2:])
        assert all((first_rise(l)-1)%4==i for l in lines)
        rows.extend(lines)
        counts = [x+y for x,y in zip(counts,values)]
    counts[0] = 1
    for row in sorted(rows,key=first_rise):
        print(row)
    print("counts 6",*counts[:7],"leaves",counts[7],"wide",counts[8])


if __name__=="__main__":
    join(Path(sys.argv[1]))
