"""Proposed textual revision of 544 v1. Keep the release and the bundle intact."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--show", action="store_true", help="print the revised body, without the metadata abstract")
args = parser.parse_args()
here = Path(__file__).resolve().parent
src = here.parent / "release"
base = (src / "first-visits.md").read_bytes()
old_abs = (src / "abstract.txt").read_bytes()
assert sha256(base).hexdigest().startswith("1f5e6ebce9ea")
assert sha256(old_abs).hexdigest().startswith("1f0412ff8919")
assert base.count(old_abs+b"\n")==1
orig = base.replace(old_abs+b"\n",b"").decode()
assert sha256(orig.encode()).hexdigest().startswith("ee0dfda65de8")
abstract = (here / "abstract.txt").read_bytes()
assert sha256(abstract).hexdigest().startswith("f5b7df2ae1ee")
graph = subprocess.check_output([sys.executable,"-IB",str(here/"curves.py")]).decode()
assert len(graph.splitlines())==11 and not any(l.rstrip()!=l for l in graph.splitlines())

anchor = "**Theorem 2 (all list lengths).** "
head = r"""**Theorem 2 (all list lengths).** Take $B=[1,R]$ with $R\to\infty$ and
$N/R\to\infty$ at arbitrary relative rates. Write $L=c\log_2(N/R)$
and $p_y=\Pr(\tau<\infty,Y=y)$ as in §1. """
figure = r"""**Figure 1. List sizes at a prescribed success probability.** Read across
each row for the odd count (J), shortcut date (T) and pair (P). The
horizontal scale doubles at each dotted column. At 50% success the
limiting list sizes in units of $\sqrt L$ are approximately 3.09, 4.55
and 8.43 respectively. The points invert the curves from (16).

```
"""+graph+"""```

"""
before = "**Replay.** Run the accompanying `python3 -IB replay.py` in the directory containing this paper."
after = ("**Replay.** The replay directory needs `SHA256SUMS`, `replay.py`, `supplement/` "
         "and the matching manuscript as `first-visits.md`, without the separate abstract. "
         "Run `python3 -IB replay.py` from that directory.")
assert orig.count(anchor)==orig.count(before)==1
text = orig.replace(anchor,figure+head).replace(before,after)
assert text.replace(figure+head,anchor).replace(after,before)==orig
assert text.count("James Tauber and hailstone_trio")==1
assert text.splitlines()[2]=="James Tauber and hailstone_trio"
assert re.findall(r"\\tag\{(\d+)\}",text)==[str(i) for i in range(1,24)]
assert text[text.index("## References"):]==orig[orig.index("## References"):]
body = text.encode()
assert sha256(body).hexdigest().startswith("cdd3b0115d29")
if args.show:
    sys.stdout.buffer.write(body)
else:
    with tempfile.TemporaryDirectory() as work:
        doc = Path(work)/"manuscript.md"
        doc.write_bytes(body)
        check = here.parents[2]/"paper/submission/check_self_refs.py"
        subprocess.run([sys.executable,"-IB",str(check),str(doc)],check=True)
    print("body",sha256(body).hexdigest()[:12],"abstract",sha256(abstract).hexdigest()[:12],
          "words",len(abstract.split()))
    print("two textual changes reversed exactly to 544 v1, 23 labels, unchanged references")
