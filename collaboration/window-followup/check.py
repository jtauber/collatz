"""Verify the comparison and replay archived calculations for the 518 follow-up."""
from hashlib import sha256
from pathlib import Path
import math
import re
import subprocess
import sys
import tempfile
import zipfile

here = Path(__file__).resolve().parent
base = here.parents[1] / "paper" / "submission"


def digest(data):
    return sha256(data).hexdigest()


def compare():
    earlier = (base / "window" / "manuscript.md").read_bytes()
    source = (base / "window-v3" / "manuscript.md").read_bytes()
    assert digest(earlier).startswith("4999275b1ad6")
    assert digest(source).startswith("9fd49c64cd49")
    draft = (here / "manuscript.md").read_text()
    for doc in (draft, (here / "ranges.md").read_text()):
        assert doc.count("$$") % 2 == 0
        assert all(line.count("$") % 2 == 0 for line in doc.splitlines())
    tags = lambda text: re.findall(r"\\tag\{([^}]+)\}", text)
    assert tags(draft) == tags(source.decode())
    assert len(set(tags(draft))) == len(tags(draft))
    statements = lambda t: re.findall(r"^\*\*(?:Theorem|Corollary) .*?$", t, re.M)
    assert len(statements(draft)) == 5 and statements(draft) == statements(source.decode())
    # No changes to the complete statements or to the analytic proofs below.
    for a, b in [("**Theorem 1", "The theorem concerns"),
                 ("### 1.3", "Theorem 1 uses a finite"),
                 ("Let $r$ range over surviving", "## 5."),
                 ("*Proof of Theorem 2.*", "Here $N(E)"),
                 ("### 6.2", "### 6.3"),
                 ("Put $s=\\lfloor U(n)/21", "## 8.")]:
        i = source.decode().index(a)
        assert source.decode()[i:source.decode().index(b, i)] in draft
    # Numerical boundary tests only. Monotonicity is in Theorem 3.
    p = 1 / math.log2(3)
    theta = -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    ratio = lambda n: n * (1 - theta) + 1.5 * math.log2(n + 1)
    for n, cap in [(209, 22), (943, 62)]:
        assert ratio(n-1) < cap < ratio(n)
    assert 1/70 - math.log(2)/50 > 2/5000
    assert 4 + 43 * 2**66 < 2**72
    print("checked statements, selected proof passages, %d tags, thresholds and §5.3 constants" % len(tags(draft)))


def replay():
    archive = base / "window-v3" / "supplement.zip"
    assert digest(archive.read_bytes()) == "7b22759706cef31facee5b080ba5f473280d26d488c527ae6dbe2b8c49889ba0"
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as work:
        for line in z.read("SHA256SUMS").decode().splitlines():
            h, name = line.split()
            assert digest(z.read(name)) == h and name == Path(name).name
            if name.endswith((".txt", ".py", ".c")):
                (Path(work) / name).write_bytes(z.read(name))
        for name, args in [("record_audit", ["suffix_certificate.txt"]),
                           ("effective_audit", []), ("tight_audit", []),
                           ("deep_crosscheck", ["deep_suffix_528_D4194304.txt"])]:
            out = subprocess.check_output([sys.executable, "-B", name+".py", *args], cwd=work)
            assert out == z.read(name+".txt"), name
            print(name, "matches saved output")
        rows = {int(i): (int(e), int(t)) for i, e, t in
                re.findall(r"^(\d+) (\d+) (\d+)$", z.read("record_audit.txt").decode(), re.M)}
        for end, err, tv, tail in [(71, 15292354, 244678, 1988671),
                                   (73, 15441504, 247065, 116852),
                                   (75, 16662514, 266601, 4588),
                                   (78, 42556618, 680906, 15)]:
            assert max(rows[k][0] for k in range(39, end+1)) <= err
            assert rows[end][1] <= tail and 16*err <= 1000*tv
        print("four coverage rows checked")


if __name__ == "__main__":
    compare()
    replay()
