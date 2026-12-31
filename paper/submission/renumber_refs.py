"""Renumber a manuscript's references in order of first citation, as rStation's guide requires.

Usage: python3 -B paper/submission/renumber_refs.py IN.md OUT.md

A mechanical edit only. Citations are bracket groups outside math and code whose first item is
a reference number: [7], [2, 3] (all items numbers) or [8, Theorem 4.1] (first item only).
The entries under '## References' are renumbered and sorted to match. Nothing else changes.
The script refuses to write if any check fails.
"""

import re
import sys

MASK = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`", re.S)
CITE = re.compile(r"\[(\d+)([^\]\[]*)\]")


def cited_numbers(group_rest: str, first: int) -> tuple[list[int], bool]:
    items = [s.strip() for s in group_rest.split(",")[1:]] if group_rest else []
    if group_rest and all(re.fullmatch(r"\d+", s) for s in items) and group_rest.lstrip().startswith(","):
        return [first] + [int(s) for s in items], True
    return [first], False


def main() -> None:
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()
    head, sep, refs = text.rpartition("\n## References\n")
    if not sep:
        sys.exit("no '## References' section")
    masked = MASK.sub(lambda m: " " * len(m.group(0)), head)
    entries = dict(re.findall(r"^\[(\d+)\] (.*)$", refs, re.M))
    entries = {int(k): v for k, v in entries.items()}
    n_refs = len(entries)
    if sorted(entries) != list(range(1, n_refs + 1)):
        sys.exit("reference entries are not 1..N")

    order: list[int] = []
    spans = []
    for m in CITE.finditer(masked):
        first = int(m.group(1))
        if not 1 <= first <= n_refs:
            continue
        nums, is_list = cited_numbers(m.group(2), first)
        spans.append((m.start(), m.end(), nums, is_list))
        for x in nums:
            if x not in order:
                order.append(x)
    if sorted(order) != list(range(1, n_refs + 1)):
        sys.exit(f"not every reference is cited: {sorted(set(range(1, n_refs + 1)) - set(order))}")
    new_of = {old: i + 1 for i, old in enumerate(order)}

    out, pos = [], 0
    for start, end, nums, is_list in spans:
        original = head[start:end]
        if is_list:
            replacement = "[" + ", ".join(str(new_of[x]) for x in sorted(nums, key=new_of.get)) + "]"
        else:
            replacement = re.sub(r"^\[\d+", "[" + str(new_of[nums[0]]), original)
        out.append(head[pos:start])
        out.append(replacement)
        pos = end
    out.append(head[pos:])
    new_head = "".join(out)

    ref_lines = refs.splitlines(keepends=True)
    entry_lines = [l for l in ref_lines if re.match(r"^\[\d+\] ", l)]
    first_idx = ref_lines.index(entry_lines[0])
    last_idx = ref_lines.index(entry_lines[-1])
    block = ref_lines[first_idx:last_idx + 1]
    if any(not re.match(r"^\[\d+\] ", l) and l.strip() for l in block):
        sys.exit("unexpected text between reference entries")
    sep_line = "\n" if "\n" in block and block.count("\n") >= len(entry_lines) - 1 else ""
    new_entries = []
    for old in order:
        new_entries.append(f"[{new_of[old]}] {entries[old]}\n")
    new_block = (sep_line.join(new_entries)) if sep_line else "".join(new_entries)
    new_refs = "".join(ref_lines[:first_idx]) + new_block + "".join(ref_lines[last_idx + 1:])
    result = new_head + sep + new_refs

    # Checks: only citation numbers changed, and the new order is 1..N.
    strip = lambda s: re.sub(r"\d", "", s)
    if strip(MASK.sub("", new_head)) != strip(MASK.sub("", head)):
        sys.exit("text outside citations changed")
    if MASK.findall(new_head) != MASK.findall(head):
        sys.exit("math or code changed")
    new_masked = MASK.sub(lambda m: " " * len(m.group(0)), new_head)
    seen: list[int] = []
    for m in CITE.finditer(new_masked):
        if 1 <= int(m.group(1)) <= n_refs:
            for x in cited_numbers(m.group(2), int(m.group(1)))[0]:
                if x not in seen:
                    seen.append(x)
    if seen != list(range(1, n_refs + 1)):
        sys.exit(f"new first-citation order is wrong: {seen}")
    if sorted(re.findall(r"^\[\d+\] (.*)$", new_refs, re.M)) != sorted(entries.values()):
        sys.exit("reference entry texts changed")
    open(dst, "w", encoding="utf-8").write(result)
    print("old -> new:", ", ".join(f"{o}->{n}" for o, n in sorted(new_of.items())))
    print(f"{len(spans)} citations renumbered; {n_refs} entries reordered; checks passed")


if __name__ == "__main__":
    main()
