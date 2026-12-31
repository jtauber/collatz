"""Data generation only: rebuild the vector v of SplitExponent.md §3 with the
author's own recipe (indices, then `lower` 55 times from 2^60), and write it
to a binary file. Nothing here is a check; check_certificate.py verifies the
result with independent code.

Run from collaboration/reviews/claude/split-exponent:
  python3 -B gen_author_h.py OUTFILE
"""
import sys
from array import array

sys.path.insert(0, "../../..")  # collaboration/, for split_exponent.py
from split_exponent import indices, lower  # noqa: E402

a, b = indices(14)
v = [1 << 60] * len(a)
for _ in range(55):
    v = lower(v, a, b)
out = array("q", v)
with open(sys.argv[1], "wb") as fh:
    out.tofile(fh)
print("entries", len(v), "min", min(v), "max", max(v))
