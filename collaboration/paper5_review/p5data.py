"""Data loaders for Claude's Paper 5 checks (31 Dec 2026). Reads DATA only, never executes Astra's code.

returns.py and eight_lower.py are parsed with ast; the two names eight.U and seven.U inside the tuples
are resolved from my own earlier loaders (../paper4_review/eight/check8_construction.py and
../paper4_review/check_construction.py, which read the certificate constants of eight.py / seven.py).
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLAB = HERE.parent
sys.path.insert(0, str(COLLAB / "paper4_review" / "eight"))
sys.path.insert(0, str(COLLAB / "paper4_review"))
import check8_construction as c8  # noqa: E402
import check_construction as c7  # noqa: E402

P5 = COLLAB / "first-drop" / "paper5"
P4 = COLLAB / "first-drop" / "paper4"
NAMES = {("eight", "U"): c8.U, ("seven", "U"): c7.U}


def _value(node):
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        return NAMES[(node.value.id, node.attr)]
    if isinstance(node, ast.Tuple):
        return tuple(_value(e) for e in node.elts)
    return ast.literal_eval(node)


def assignments(path):
    out = {}
    for node in ast.parse(Path(path).read_text()).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = _value(node.value)
            except (ValueError, KeyError):
                pass
    return out


R = assignments(P5 / "returns.py")
TWO, THREE, EXTRA = R["TWO"], R["THREE"], R["EXTRA"]
LOWER = assignments(P4 / "eight_lower.py")["LOWER"]
EIGHT = assignments(P4 / "eight.py")
END = {**{r: LOWER[r] for r in LOWER}, **{r: EXTRA[r] for r in EXTRA}}
assert set(END) == set(range(9)) and not set(LOWER) & set(EXTRA)
assert EIGHT["Y"] == (0, 3, 11, 54, 57, 24, 21, 14) and EIGHT["U"] == c8.U and EIGHT["J"] == c8.J
