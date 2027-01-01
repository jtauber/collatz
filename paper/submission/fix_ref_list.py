"""Put a manuscript's citations and reference list in the form rStation's guide asks for:
"Use numbered citations [1], [2], and matching references with ordinary paper URLs."

Usage: python3 -I -B paper/submission/fix_ref_list.py IN.md OUT.md

A mechanical edit only. Entries under the last '## References' heading may be bullets, may use the
number as a link ('* [48](url) Author. *Title*. …') and may be keyed by rStation paper numbers. They
are rewritten as '[n] Author. *[Title](url)*. …', one paragraph each, numbered 1..N in order of first
citation, and every citation in the text is renumbered to match. A sentence that explains the old
numbering scheme is dropped and reported. Nothing else changes; the script refuses to write if a
check fails. A status header ('<!-- status … -->') is left untouched.
"""
import re
import sys
from collections import Counter

MASK = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`", re.S)
ENTRY = re.compile(r"^(?:[*+-] )?\[(\d+)\](?:\((\S+?)\))? (.*)$")
CITE = re.compile(r"\[(\d+)(?: v\d+)?((?:,[^\]\[]*)?)\](?!\()")  # "[48 v2]" is read as [48]: the entry gives the version
SCHEME = re.compile(r"^(Numbers from \[\d+\] onwards are paper numbers|Entries .* use the paper numbers|Numbers refer to the Collatz collection)")
URL = re.compile(r"https?://[^\s)>\]]+")


def cites(region, keys):
    """(start, end, numbers, is a list of citations) for each citation group in a stretch of text."""
    masked = MASK.sub(lambda m: " " * len(m.group(0)), region)
    out = []
    for m in CITE.finditer(masked):
        first = int(m.group(1))
        if first not in keys:
            continue
        items = [s.strip() for s in m.group(2).split(",")[1:]]
        if items and all(re.fullmatch(r"\d+", s) and int(s) in keys for s in items):
            out.append((m.start(), m.end(), [first] + [int(s) for s in items], True))
        else:
            out.append((m.start(), m.end(), [first], False))
    return out


def renumber(region, keys, new_of, table):
    out, pos = [], 0
    for start, end, nums, is_list in cites(region, keys):
        old = region[start:end]
        new = ("[" + ", ".join(str(x) for x in sorted(new_of[n] for n in nums)) + "]" if is_list
               else re.sub(r"^\[\d+(?: v\d+)?", "[" + str(new_of[nums[0]]), old))
        table[(old, new)] += 1
        out += [region[pos:start], new]
        pos = end
    return "".join(out) + region[pos:]


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    status = re.match(r"\A<!-- status.*?-->\n*", text, flags=re.S)
    header, text = (status.group(0), text[status.end():]) if status else ("", text)
    heads = list(re.finditer(r"^## References\b.*\n", text, flags=re.M))
    if not heads:
        sys.exit("no '## References' section")
    head, heading, tail = text[:heads[-1].start()], heads[-1].group(0), text[heads[-1].end():]
    lines = tail.split("\n")
    idx = [i for i, l in enumerate(lines) if ENTRY.match(l)]
    if not idx:
        sys.exit("no numbered entries under the heading")
    if any(lines[i].strip() and i not in idx for i in range(idx[0], idx[-1] + 1)):
        sys.exit("unexpected text between reference entries")
    entries = [ENTRY.match(lines[i]).groups() for i in idx]
    keys = [int(k) for k, _, _ in entries]
    if len(set(keys)) != len(keys):
        sys.exit("duplicate reference numbers")
    before, after = "\n".join(lines[:idx[0]]), "\n".join(lines[idx[-1] + 1:])
    kept = []
    for para in re.split(r"\n{2,}", before.strip("\n")):
        if para and SCHEME.match(para):
            print(f"dropped the numbering note: {para!r}")
        elif para:
            kept.append(para)
    order = []
    for _, _, nums, _ in cites(head, set(keys)):
        order += [n for n in nums if n not in order]
    uncited = [k for k in keys if k not in order]
    if uncited:
        print(f"warning: not cited in the text, placed last: {uncited}")
    new_of = {old: i + 1 for i, old in enumerate(order + uncited)}
    table = Counter()
    new_head = renumber(head, set(keys), new_of, table)
    new_entries = {}
    for key, url, rest in entries:
        rest = renumber(rest, set(keys), new_of, table)
        if url:
            rest, n = re.subn(r"\*([^*\[\]]+)\*", lambda m: f"*[{m.group(1)}]({url})*", rest, count=1)
            if n != 1:
                sys.exit(f"entry [{key}]: no italic title to carry its link")
        new_entries[new_of[int(key)]] = rest
    block = "\n\n".join(f"[{n}] {new_entries[n]}" for n in sorted(new_entries))
    new_after = renumber(after, set(keys), new_of, table)
    new_tail = "\n" + "".join(p + "\n\n" for p in kept) + block + "\n" + (new_after if new_after.startswith("\n") or not new_after else "\n" + new_after)
    result = header + new_head + heading + new_tail
    if Counter(URL.findall(header + text)) != Counter(URL.findall(result)):
        sys.exit("the set of links changed")
    if len(new_entries) != len(entries):
        sys.exit("an entry was lost")
    masked = MASK.sub(lambda m: " " * len(m.group(0)), new_head)
    stray = [s for s in re.findall(r"\[\d+[^\]\[]*\]\(?", masked)
             if s.endswith("(") or not 1 <= int(re.match(r"\[(\d+)", s).group(1)) <= len(entries) or re.match(r"\[\d+ ", s)]
    if stray:
        sys.exit(f"bracketed numbers that are not citations of 1..{len(entries)}: {stray[:6]}")
    print("old -> new: " + ", ".join(f"{o}->{n}" for o, n in sorted(new_of.items(), key=lambda x: x[1])))
    for (old, new), c in sorted(table.items(), key=lambda x: (new_of[int(re.match(r'\[(\d+)', x[0][0]).group(1))], x[0][0])):
        print(f"  {c:3d} x {old} -> {new}")
    open(dst, "w", encoding="utf-8").write(result)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
