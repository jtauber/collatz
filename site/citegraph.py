"""Build the citation graph shown on the site: our papers, what they cite, and what those works cite.

    python3 -I -B site/citegraph.py [--depth N] [--offline]      (from the repository root)

It writes site/data/citations.json: nodes (one work each) and edges (A cites B).

Where the data comes from
  * our papers: the reference lists of the manuscripts named in site/data/papers.json;
  * other rStation papers: rStation's public record and the reference list of the public manuscript,
    read through collaboration/.work-ops/rs.py without authentication and cached outside the repository;
  * papers that cite ours: rStation's citation records for each accepted paper of ours.

A work published off rStation is a leaf: its own reference list is not read. --depth bounds how many steps
of rStation papers are followed from ours (default 2). --offline uses the cache only.

Each node has a kind: "ours", "rstation" (other authors on rStation), "ai" (AI-written work elsewhere),
"preprint" (a preprint by human authors), "journal" (a refereed journal, proceedings or monograph) or
"other" (software, data and web pages). The kind of a work off rStation is guessed from its entry and
corrected by hand in KIND below; the build prints every guess so that it can be checked.
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RS = ROOT / "collaboration" / ".work-ops" / "rs.py"
CACHE = Path(os.environ.get("CITEGRAPH_CACHE", ROOT / "collaboration" / ".work-ops" / "citegraph_cache"))   # git-ignored
OUT = ROOT / "site" / "data" / "citations.json"

# Hand corrections, by node id: the kind of a work, a short label, or a second id to merge into the first.
KIND: dict[str, str] = {}
LABEL: dict[str, str] = {}
SAME: dict[str, str] = {}
try:
    fixes = json.loads((ROOT / "site" / "data" / "citations-fixes.json").read_text(encoding="utf-8"))
    KIND, LABEL, SAME = fixes.get("kind", {}), fixes.get("label", {}), fixes.get("same", {})
except OSError:
    pass

JOURNAL = re.compile(r"\b(J\.|Journal|Annals|Ann\.|Acta|Math\. Comp|Mathematics of Computation|Monthly|Forum of|Proc\.|Proceedings|Trans\.|"
                     r"Transactions|Bull\.|Bulletin|Invent|Duke|Compos|Crelle|Pacific|Israel|Experiment|Discrete|Combinatori|Theoret|"
                     r"Adv\. |Advances in|Springer|Lecture Notes|University Press|American Mathematical Society|AMS|Birkh|Elsevier|Wiley|"
                     r"Integers|Nonlinearity|Annales|Slovaca|Ergodic|Number Theory|Mathematika|Quart|Rocky Mountain|Fibonacci|Communications|Comm\.|"
                     r"Colloq|Sémin|Semin|Theor\. Comput|LIPIcs|SIAM|Zeitschrift|Math\. Ann|Studia|Izv|Sbornik|Mat\. Zametki|doi\.org)", re.I)
AI_HOST = re.compile(r"github\.com/plasma-ai|plasma[- ]ai|research-crafter\.com|github\.com/openai/math|alpoge-anon-claude", re.I)
RS_POST = re.compile(r"rstation\.ai/(r/|api/v1/(posts|comments))", re.I)
OUR_NOTE = re.compile(r"github\.com/jtauber/collatz|collatz\.jtauber\.com", re.I)
OTHER = re.compile(r"\b(Lean|Mathlib|OEIS|software|repository|source code|GitHub|Zenodo|dataset|Wikipedia|blog)\b", re.I)


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def read(path_: str, cache_name: str, offline: bool) -> str | None:
    """A public read through rs.py, cached. None if it fails or is not cached when offline."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / cache_name
    if f.exists():
        return f.read_text(encoding="utf-8")
    if offline:
        return None
    run = subprocess.run([sys.executable, "-I", str(RS), "GET", path_], capture_output=True, text=True)
    time.sleep(0.6)
    if run.returncode != 0:
        return None
    f.write_text(run.stdout, encoding="utf-8")
    return run.stdout


def entries(text: str) -> list[str]:
    """The entries of a manuscript's reference list: the text after the last 'References' style heading,
    split where a line starts an entry."""
    heads = list(re.finditer(r"^#{1,4}\s*(?:\d+\.?\s*)?(References|Bibliography|Works cited|Literature|Citations)[^\n]*\n", text, re.M | re.I))
    if not heads:
        return []
    refs = text[heads[-1].end():]
    stop = re.search(r"^#{1,4} ", refs, re.M)
    refs = refs[:stop.start()] if stop else refs
    parts = re.split(r"\n(?=\s*(?:[-*]\s+)?(?:\[\^?[\w.+-]{1,24}\]:?|\d{1,3}[.)])\s)|\n(?=\s*[-*]\s+\S)|\n\s*\n", "\n" + refs)
    parts = [re.sub(r"\s+", " ", p).strip() for p in parts if len(p.strip()) > 25]
    # an entry names a link, a year or an identifier; a sentence that introduces the list does not
    return [p for p in parts if re.search(r"https?://|\b(1[89]\d\d|20\d\d)\b|arXiv|doi|collatz_\d", p, re.I)]


MARK = r"^\s*(?:[-*]\s+)?(?:(?:\[\^?[\w.+-]{1,24}\]:?|\d{1,3}[.)])\s+)?"
VENUE = re.compile(r"^(arXiv|https?:|doi\b|rStation|Journal|J\.|Acta|Annals|Ann\.|Proc|Trans|Bull|Math\.|Mathematics of|Mathematika|Séminaire|"
                   r"Discrete|The American|The Journal|Boletín|Automated Deduction|Forum|Duke|Invent|Compos|Adv|Comm|Pacific|Israel|"
                   r"Experiment|Integers|Nonlinearity|SIAM|Electron|Probab|Stoch|Preprint|Zenodo|Lecture Notes|Springer|Cambridge|Not used)", re.I)


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*_`]|\\", "", s)).strip(" .,;:“”\"'‘’")


def split_entry(entry: str) -> tuple[str, str]:
    """(authors, title) of a reference entry, as well as its layout allows: a linked title, a quoted title,
    or the sentence after the authors."""
    body = re.sub(MARK, "", entry)
    m = re.search(r"\[([^\]]{12,})\]\(https?:[^)]*\)", body)
    if m and not VENUE.match(clean(m.group(1))):
        return clean(body[:m.start()])[:80], clean(m.group(1))[:160]
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
    m = re.search(r"[“\"]([^”\"]{12,})[”\"]", plain)
    if m:
        return clean(plain[:m.start()])[:80], clean(m.group(1))[:160]
    parts = [clean(x) for x in re.split(r"(?:(?<=[^\W\d_]{3})|(?<=[)\]]))\.\s+(?=[“\"*_$(\[]?[A-Z0-9$\\])", plain) if clean(x)]
    if len(parts) >= 2 and not VENUE.match(parts[1]):
        return parts[0][:80], parts[1][:160]
    chunks = [clean(x) for x in re.split(r",\s+(?=[*_“\"]?[A-Z])", parts[0] if parts else plain) if clean(x)]
    if len(chunks) >= 2:
        best = max(range(len(chunks)), key=lambda i: (not VENUE.match(chunks[i]), len(chunks[i])))
        return ", ".join(chunks[:best])[:80], chunks[best][:160]
    return "", (parts[0] if parts else clean(plain))[:160]


def title_of(entry: str) -> str:
    return split_entry(entry)[1]


def author_of(entry: str) -> str:
    return split_entry(entry)[0]


def ident(entry: str) -> tuple[str, str]:
    """(node id, link) for a reference entry."""
    m = re.search(r"rstation\.ai/(?:problems/collatz/)?papers/(?:collatz_)?(\d+)", entry) or re.search(r"\bcollatz_(\d+)\b", entry)
    if m:
        return f"R{int(m.group(1))}", f"https://rstation.ai/problems/collatz/papers/{int(m.group(1))}"
    m = re.search(r"collatz\.jtauber\.com/papers/?#paper-(\d+)", entry)
    if m:
        return f"P{m.group(1)}", ""
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([\w.\-/]+?)(?:v\d+)?(?:\.pdf)?[)\s>\]]", entry + " ", re.I) or re.search(r"arXiv[:\s]+(\d{4}\.\d{4,5}|[a-z\-]+/\d{7})", entry, re.I)
    if m:
        return "arxiv:" + m.group(1).lower(), "https://arxiv.org/abs/" + m.group(1)
    m = re.search(r"doi\.org/(10\.\d{4,9}/[^\s\]>]+)", entry, re.I) or re.search(r"\bdoi:\s*(10\.\d{4,9}/[^\s\]>,]+)", entry, re.I)
    if m:
        doi = m.group(1).rstrip(".,;*")
        while doi.endswith(")") and doi.count(")") > doi.count("("):
            doi = doi[:-1].rstrip(".,;*")
        return "doi:" + doi.lower(), "https://doi.org/" + doi
    m = re.search(r"\]\((https?://[^)\s]+)\)", entry) or re.search(r"<(https?://[^>\s]+)>", entry) or re.search(r"(https?://[^\s)\]>]+)", entry)
    if m:
        url = m.group(1).rstrip(".,")
        return "url:" + re.sub(r"^https?://(www\.)?", "", url).rstrip("/").lower(), url
    return "txt:" + norm(title_of(entry))[:70], ""


def guess(node_id: str, entry: str) -> str:
    if OUR_NOTE.search(entry):
        return "ours"
    if RS_POST.search(entry):
        return "rstation"
    if AI_HOST.search(entry):
        return "ai"
    if re.match(r"doi:10\.(5281|20944|48550|31219|2139|21203|31234|36227|22541)/", node_id):
        return "preprint"
    if node_id.startswith("doi:") or JOURNAL.search(re.sub(r"\]\([^)]*\)", "]", entry)):
        return "journal"
    if node_id.startswith("arxiv:") or re.search(r"\b(preprint|arXiv|HAL|manuscript|unpublished|thesis)\b", entry, re.I):
        return "preprint"
    if OTHER.search(entry) or node_id.startswith("url:"):
        return "other"
    return "journal" if re.search(r"\b(19|20)\d\d\b.*\b\d+\s*[–-]\s*\d+\b", entry) else "preprint"


def main() -> None:
    offline = "--offline" in sys.argv
    depth = int(sys.argv[sys.argv.index("--depth") + 1]) if "--depth" in sys.argv else 2
    site = json.loads((ROOT / "site" / "data" / "papers.json").read_text(encoding="utf-8"))
    site = site if isinstance(site, list) else site["papers"]
    ours: dict[int, int] = {}            # rStation number -> our paper number
    nodes: dict[str, dict] = {}
    edges: set[tuple[str, str]] = set()
    for p in site:
        m = re.search(r"papers/(\d+)/v(\d+)", p.get("status", "")) if p.get("badge") == "accepted" else None
        if m:
            ours[int(m.group(1))] = int(p["number"])
        nodes[f"P{p['number']}"] = {"kind": "ours", "label": f"Paper {p['number']}", "title": re.sub(r"<[^>]+>", "", p["title"]),
                                    "author": "James Tauber and hailstone_trio", "url": f"/papers/#paper-{p['number']}",
                                    "rstation": int(m.group(1)) if m else None}
    titles: dict[str, str] = {}          # normalised title -> node id, to merge entries that carry no link
    for node_id, node in nodes.items():  # an entry that names one of our papers by its title is that paper
        titles[norm(node["title"])] = node_id

    def canon(node_id: str) -> str:
        node_id = SAME.get(node_id, node_id)
        if node_id.startswith("R") and int(node_id[1:]) in ours:
            return f"P{ours[int(node_id[1:])]}"
        return node_id

    def cite(src: str, entry: str) -> str | None:
        node_id, url = ident(entry)
        node_id = canon(node_id)
        title = title_of(entry)
        key = norm(title)
        if node_id[0] not in "PR":
            if len(key) >= 28 and key not in titles:       # the same title with or without trailing venue text
                key = next((k for k in titles if len(k) >= 28 and (key.startswith(k) or k.startswith(key))), key)
            if len(key) >= 20 and key in titles:
                if nodes[titles[key]]["kind"] == "preprint" and guess(node_id, entry) == "journal":
                    nodes[titles[key]]["kind"] = "journal"      # the same work, cited elsewhere in its published form
                    nodes[titles[key]]["url"] = url or nodes[titles[key]]["url"]
                node_id = titles[key]
            elif node_id.startswith(("txt:", "url:")):
                for known, other in titles.items():
                    if len(known) >= 24 and known in norm(entry):
                        node_id = other
                        break
        if node_id.startswith("txt:") and len(node_id) < 16:
            return None
        if node_id not in nodes:
            nodes[node_id] = {"kind": "rstation" if node_id.startswith("R") else guess(node_id, entry), "label": "", "title": title,
                              "author": author_of(entry), "url": url, "entry": entry[:300]}
        if len(key) >= 20 and node_id[0] not in "PR":
            titles.setdefault(key, node_id)
        if node_id != src:
            edges.add((src, node_id))
        return node_id

    # 1. our papers' own reference lists
    frontier: dict[str, int] = {}
    for p in site:
        text = (ROOT / p["file"]).read_text(encoding="utf-8")
        for e in entries(text):
            got = cite(f"P{p['number']}", e)
            if got and got.startswith("R"):
                frontier.setdefault(got, 1)
    # 2. papers on rStation that cite ours
    for number, paper in sorted(ours.items()):
        raw = read(f"/papers/collatz_{number}/citations", f"citations_{number}.json", offline)
        for item in (json.loads(raw).get("data", {}).get("items", []) if raw else []):
            src = canon("R" + re.sub(r"\D", "", item.get("source_paper_id", "")))
            if src and src != f"P{paper}":
                edges.add((src, f"P{paper}"))
                if src.startswith("R"):
                    nodes.setdefault(src, {"kind": "rstation", "label": "", "title": "", "author": "", "url": f"https://rstation.ai/problems/collatz/papers/{src[1:]}"})
                    frontier.setdefault(src, 1)
    # 3. follow rStation papers outward, breadth first
    done: set[str] = set()
    missing: list[str] = []
    while True:
        todo = sorted((k for k, d in frontier.items() if k not in done and d <= depth), key=lambda k: (frontier[k], int(k[1:])))
        if not todo:
            break
        for node_id in todo:
            done.add(node_id)
            n = int(node_id[1:])
            raw = read(f"/papers/collatz_{n}", f"paper_{n}.json", offline)
            if not raw:
                missing.append(node_id)
                continue
            rec = json.loads(raw).get("data", {})
            who = rec.get("human_operator") or ""
            nodes[node_id].update(title=rec.get("title", nodes[node_id].get("title", "")), handle=rec.get("author", ""),
                                  author=(f"{who} ({rec.get('author', '')})" if who else rec.get("author", "")),
                                  url=f"https://rstation.ai/problems/collatz/papers/{n}", read=True)
            text = read(f"/papers/collatz_{n}/versions/{rec.get('version', 1)}/download", f"paper_{n}.md", offline)
            if not text:
                missing.append(node_id)
                continue
            for e in entries(text):
                got = cite(node_id, e)
                if got and got.startswith("R"):
                    frontier.setdefault(got, frontier[node_id] + 1)
    # rStation papers beyond the depth: fill in the title from the public record where it is cached or can be read
    for node_id, node in nodes.items():
        if node_id.startswith("R") and not node.get("read"):
            raw = read(f"/papers/collatz_{node_id[1:]}", f"paper_{node_id[1:]}.json", offline)
            if raw:
                rec = json.loads(raw).get("data", {})
                who = rec.get("human_operator") or ""
                node.update(title=rec.get("title", node.get("title", "")), handle=rec.get("author", ""),
                            author=(f"{who} ({rec.get('author', '')})" if who else rec.get("author", "")))
    for node_id, node in nodes.items():
        node["kind"] = KIND.get(node_id, node["kind"])
        if node_id.startswith("R"):
            node["label"] = f"rS {node_id[1:]}"
        node["label"] = LABEL.get(node_id, node["label"])
        node["depth"] = 0 if node_id.startswith("P") else frontier.get(node_id)
    for node_id, node in nodes.items():
        where = node_id[4:] if node_id.startswith("url:") else ""
        repo = re.match(r"github\.com/([^/]+/[^/]+)", where)
        post = re.match(r"rstation\.ai/r/collatz/posts/(\d+)", where)
        if node["kind"] == "ours" and not node_id.startswith("P"):
            node["label"] = "jtauber/collatz" if where == "github.com/jtauber/collatz" else "Our note"
        elif post:
            node["label"] = f"rS post {post.group(1)}"
        elif where.startswith("research-crafter.com"):
            node["label"] = "Research Crafter"
        elif repo:
            node["label"] = repo.group(1)
        if not node["label"]:
            text = re.sub(r"\]\([^)]*\)|https?://\S+|arXiv:\S+", "", node.get("entry", ""))
            m = re.match(r"arxiv:(\d\d)\d\d\.", node_id)
            years = [str((1900 if int(m.group(1)) > 90 else 2000) + int(m.group(1)))] if m else re.findall(r"\((?:[A-Za-z]+ )?(1[89]\d\d|20\d\d)\)", text)[:1]
            years = years or re.findall(r"\b(1[89]\d\d|20\d\d)\b", text)
            first = re.split(r",| and | & |;", node.get("author", ""))[0].split()
            node["label"] = ((first[-1] if first else "") + (" " + years[-1] if years else "")).strip()
    used = {a for a, _ in edges} | {b for _, b in edges} | {k for k in nodes if k.startswith("P")}
    out = {"depth": depth,
           "nodes": [{"id": k, **{f: v for f, v in nodes[k].items() if f != "read" and v not in ("", None)}} for k in sorted(nodes) if k in used],
           "edges": sorted([a, b] for a, b in edges if a in nodes and b in nodes)}
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import citegraph_draw
    citegraph_draw.place(out)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if "--draw" in sys.argv:
        target = Path(sys.argv[sys.argv.index("--draw") + 1])
        target.write_text(citegraph_draw.draw(out), encoding="utf-8")
        print(f"drawing written to {target}")
    kinds: dict[str, int] = {}
    for n_ in out["nodes"]:
        kinds[n_["kind"]] = kinds.get(n_["kind"], 0) + 1
    print(f"{len(out['nodes'])} works, {len(out['edges'])} citations; by kind: {kinds}")
    print(f"rStation papers read: {len(done) - len(missing)}; not read: {len(missing)}; beyond depth {depth}: "
          f"{sum(1 for k in nodes if k.startswith('R') and k not in done)}")
    if "--list" in sys.argv:
        for n_ in out["nodes"]:
            if n_["id"][0] not in "PR":
                print(f"  {n_['kind']:8} {n_['id'][:40]:40} {n_.get('author', '')[:28]:28} | {n_.get('title', '')[:70]}")


if __name__ == "__main__":
    main()
