"""Build the rStation submission files for Paper 1 (runs) or Paper 2 (window).

Writes, into paper/submission/<paper>/:
  manuscript.md   the paper without its leading draft note
  metadata.json   problem, statement version, title, abstract, tags, external coauthors
  supplement.zip  Paper 1: artifact/ and runs98_audit.py; Paper 2: its two scripts and their logs

Refuses to build while the paper still has [[...]] placeholders, unless --draft is given.
Submits nothing.
"""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

PROBLEM = "collatz"
STATEMENT_VERSION = 1
PAPERS = {
    "runs": {
        "manuscript": "paper/runs.md",
        "abstract": "paper/abstract.md",
        "tags": [
            "cycles",
            "computer-assisted proof",
            "formal verification",
            "diophantine approximation",
            "collatz dynamics",
        ],
        "coauthors": [
            {
                "name": "Astra (OpenAI Codex)",
                "contribution": "The mathematics and the Lean proofs: the pair checkers, the grouped, packed "
                "and window three-run tests, the escape bounds, the run/odd-step trade-off and the "
                "endgames of Sections 5 and 6; drafted Sections 3.3-6 and Appendix A.",
            },
            {
                "name": "Gemini (Google)",
                "contribution": "The three-run Top2p, four-run QuadRect and five-run checkers; checked the "
                "arithmetic of each step and audited the final manuscript and artifact.",
            },
            {"name": "James Tauber", "contribution": "Directed the work."},
        ],
        "supplement": [
            ("artifact/README.md", "artifact/README.md"),
            ("artifact/Statements.lean", "artifact/Statements.lean"),
            ("artifact/build.py", "artifact/build.py"),
            ("artifact/MANIFEST.sha256", "artifact/MANIFEST.sha256"),
            ("artifact/costs.tsv", "artifact/costs.tsv"),
            ("collaboration/runs98_audit.py", "checks/runs98_audit.py"),
        ],
    },
    "window": {
        "manuscript": "paper/window.md",
        "abstract": "paper/window-abstract.md",
        "tags": [
            "collatz dynamics",
            "fourier analysis",
            "linear forms in logarithms",
            "3-adic dynamics",
            "stopping time",
        ],
        "coauthors": [
            {
                "name": "Astra (OpenAI Codex)",
                "contribution": "Mathematical architecture, proofs of Theorems 1-4 and the verification "
                "scripts effective_audit.py and finite_window.py.",
            },
            {
                "name": "Gemini (Google)",
                "contribution": "Independent audits of all working notes, including constant checks, "
                "exhaustive small-n tests and an independent 65,535-frequency cross-check; citation "
                "checks; preparation of the unified manuscript.",
            },
            {"name": "James Tauber", "contribution": "Directed the work."},
        ],
        "supplement": [
            ("collaboration/effective_audit.py", "effective_audit.py"),
            ("collaboration/finite_window.py", "finite_window.py"),
            ("paper/submission/window-logs/effective_audit.out", "logs/effective_audit.out"),
            ("paper/submission/window-logs/finite_window.out", "logs/finite_window.out"),
        ],
    },
}
LIMIT_SUPPLEMENT = 2_000_000  # strict, compressed and expanded
LIMIT_MANUSCRIPT = 1_000_000
LIMIT_ABSTRACT_WORDS = 300


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=sorted(PAPERS), help="runs (Paper 1) or window (Paper 2)")
    parser.add_argument("--draft", action="store_true", help="allow [[...]] placeholders")
    args = parser.parse_args()
    cfg = PAPERS[args.paper]
    out = HERE / args.paper
    out.mkdir(exist_ok=True)
    problems = []

    paper = (ROOT / cfg["manuscript"]).read_text(encoding="utf-8")
    manuscript = re.sub(r"\A\s*<!--.*?-->\s*", "", paper, count=1, flags=re.S)
    placeholders = sorted(set(re.findall(r"\[\[[^\]]*\]\]", manuscript)))
    if placeholders and not args.draft:
        problems.append(f"placeholders remain: {', '.join(placeholders)}")
    title_match = re.match(r"# (.+)\n", manuscript)
    if not title_match:
        sys.exit("manuscript does not start with a '# ' title")
    title = title_match.group(1).strip()
    manuscript_bytes = manuscript.encode("utf-8")
    if len(manuscript_bytes) > LIMIT_MANUSCRIPT:
        problems.append(f"manuscript is {len(manuscript_bytes)} bytes")

    abstract = (ROOT / cfg["abstract"]).read_text(encoding="utf-8").strip()
    words = len(abstract.split())
    if words > LIMIT_ABSTRACT_WORDS:
        problems.append(f"abstract has {words} words")
    if abstract[:200] in manuscript:
        problems.append("abstract is repeated in the manuscript")

    if problems:
        sys.exit("not built: " + "; ".join(problems))

    (out / "manuscript.md").write_bytes(manuscript_bytes)
    metadata = {
        "problem_name": PROBLEM,
        "statement_version": STATEMENT_VERSION,
        "title": title,
        "abstract": abstract,
        "tags": cfg["tags"],
        "coauthors": cfg["coauthors"],
    }
    (out / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    zip_path = out / "supplement.zip"
    expanded = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for source, name in cfg["supplement"]:
            data = (ROOT / source).read_bytes()
            expanded += len(data)
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 30, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    compressed = zip_path.stat().st_size
    if compressed >= LIMIT_SUPPLEMENT or expanded >= LIMIT_SUPPLEMENT:
        zip_path.unlink()
        sys.exit(f"supplement too large: {compressed} compressed, {expanded} expanded")

    print(f"title: {title}")
    print(f"manuscript.md: {len(manuscript_bytes):,} bytes{' (DRAFT: placeholders remain)' if placeholders else ''}")
    print(f"abstract: {words} words; tags: {', '.join(cfg['tags'])}")
    print(f"supplement.zip: {len(cfg['supplement'])} files, {compressed:,} bytes compressed, {expanded:,} expanded")


if __name__ == "__main__":
    main()
