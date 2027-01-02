# /// script
# requires-python = ">=3.12"
# dependencies = ["ryland>=0.17", "euleri", "sauvignon"]
#
# [tool.uv.sources]
# euleri = { path = "../../euleri", editable = true }
# sauvignon = { path = "../../sauvignon", editable = true }
# ///
"""Build the documentation site with Ryland, Sauvignon and Euleri.

    uv run site/build.py                        writes site/output/, served from /
                                                (as at collatz.jtauber.com; see deploy.sh)
    uv run site/build.py --url-root /sub/       for a site served under a path, /sub/

Euleri and Sauvignon are read from checkouts beside this repository
(../euleri and ../sauvignon; see the script header above).

A page is a Markdown file in pages/ with YAML frontmatter: title, order (its place
in the navigation), description, and optionally highlight (the variables Euleri
shows in pink). Beyond Markdown, a page can contain

    $ … $                 maths, written the way Euleri writes it: {n} is a variable,
                          2^(n) a power, [top over bottom] is not available inline
    $$ … $$               maths on a line of its own (a paragraph by itself)
    {{diagram: name}}     diagrams/name.svgn, compiled by Sauvignon; its leading
                          XML comment is the caption
    {{derivation: name}}  derivations/name.txt, an Euleri derivation played in the page
    {{outline: name}}     a link to the Euleri page built from outlines/name.txt (its
                          animations are read from derivations/ too)

    {{widget: name}}      a "try a number" box, run by pantry/learn.js: trajectory
                          (the 3n + 1 rule) or shortcut (the shortcut map, with parities)
    {{papers: name}}      the papers listed in data/name.json
    {{citations: name}}   the citation graph in data/name.json (written by citegraph.py),
                          drawn by pantry/citations.js, with its most cited works in a table
    {{proofs: name}}      the Lean theorems listed in data/name.json, as a table; its
                          headline bounds must match the last row of charts/race.json
    {{theorems: name}}    the original theorems listed in data/name.json, as a table: the
                          statement, where it is written up and whether it has a Lean proof

Every diagram, derivation and outline is compiled during the build, so one that
is broken stops the build instead of shipping.

The navigation is grouped by each page's section (frontmatter `section`, in the order
of SECTIONS); a page with no section comes first. The tutorial lessons are in
pages/learn/, served under /learn/, and are numbered in the navigation by their order
within each series (SERIES): the first tutorial, then the series on searches.

A page with `draft: true` in its frontmatter is left out of the build, and so out of
deploy.sh, unless --drafts is given.
The overview's tiles must show the last values in charts/race.json, or the build stops.

Every page carries link-preview tags (Open Graph) that point to pantry/card.png, the
social card. card.py draws it; rerun that when the headline numbers change.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from euleri.build import SETTINGS, Embed, Mistake, Page, Writer, near, player
from markupsafe import Markup
from ryland import Ryland
from ryland.helpers import get_context
from ryland.tubes import load, markdown
from sauvignon import compile_string

SITE_DIR = Path(__file__).resolve().parent
PAGES_DIR = SITE_DIR / "pages"
DIAGRAMS_DIR = SITE_DIR / "diagrams"
DERIVATIONS_DIR = SITE_DIR / "derivations"
OUTLINES_DIR = SITE_DIR / "outlines"
CHARTS_DIR = SITE_DIR / "charts"
DATA_DIR = SITE_DIR / "data"
PANTRY_DIR = SITE_DIR / "pantry"
LEARN_DIR = PAGES_DIR / "learn"
PREPRINTS_DIR = SITE_DIR.parent / "paper" / "preprints"  # PDF reading copies, served at /preprints/
BADGES = {"accepted": "Accepted on rStation", "review": "Under review on rStation", "preprint": "Preprint",
          "audited": "Audited", "conditional": "Audited, conditional"}
SECTIONS = ["Tutorial", "Searches", "Results", "Methods", "Reference"]
# Sections whose pages with `lesson: true` form a numbered series of lessons.
SERIES = ["Tutorial", "Searches"]
WIDGETS = {"trajectory": "27", "shortcut": "7"}  # each widget and the start it shows first
SOURCE_URL = "https://github.com/jtauber/collatz"
SITE_NAME = "The 3n + 1 problem"
ORIGIN = "https://collatz.jtauber.com"  # where deploy.sh publishes; link previews need full addresses
CARD_ALT = ("The 3n + 1 problem: cycles, stopping times and machine-checked proofs. Any nontrivial cycle "
            "climbs at least 100 times, proved in Lean with no hypothesis, and 143 times if every n below 2⁷¹ reaches 1. "
            "Four papers accepted on rStation, on cycles, stopping times and survivor histories.")

parser = argparse.ArgumentParser(description="Build the documentation site into site/output/.")
parser.add_argument("--url-root", default="/", help="path the site is served under, e.g. /sub/")
parser.add_argument("--drafts", action="store_true", help="also build pages marked draft: true (never for deploys)")
ARGS = parser.parse_args()
URL_ROOT = "/" + ARGS.url_root.strip("/") + "/"
URL_ROOT = URL_ROOT.replace("//", "/")

ryland = Ryland(__file__, url_root=URL_ROOT, markdown_extensions=["fenced_code", "tables", "toc", "attr_list"])

STASH_OPEN, STASH_CLOSE = "\u27e6", "\u27e7"  # ⟦ ⟧ survive Markdown untouched
DISPLAY = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE = re.compile(r"(?<![\\$])\$(?!\$)(.+?)(?<!\\)\$")
DIRECTIVE = re.compile(r"(?:<p>)?\{\{\s*(diagram|derivation|outline|chart|history|widget|papers|proofs|results|theorems|citations):\s*([\w-]+)\s*\}\}(?:</p>)?")


# --- maths ------------------------------------------------------------------------


def stash_maths(ryland: Ryland, context: dict) -> dict:
    """Take the maths out before Markdown sees it, leaving ⟦D3⟧ / ⟦I7⟧ in its place."""
    found: list[tuple[str, str]] = []

    def keep(kind: str):
        def sub(m: re.Match) -> str:
            found.append((kind, " ".join(m[1].split())))
            return f"{STASH_OPEN}{kind}{len(found) - 1}{STASH_CLOSE}"
        return sub

    text = context["source_content"]
    head, body = ("", text)
    if text.startswith("---\n"):  # leave the frontmatter alone
        end = text.index("\n---\n", 4) + 5
        head, body = text[:end], text[end:]
    body = DISPLAY.sub(keep("D"), body)
    body = INLINE.sub(keep("I"), body)
    return {**context, "source_content": head + body, "maths": found}


def render_maths(ryland: Ryland, context: dict) -> dict:
    """Put the maths back, typeset by Euleri."""
    name = Path(context["source_path"]).name
    writer = Writer(Path(name), {"maths": "marked", "highlight": context["frontmatter"].get("highlight", "")})
    found = context["maths"]

    def typeset(i: int) -> str:
        kind, text = found[i]
        try:
            if kind == "D":
                return f'<div class="display">{writer.words(f"<<{text}>>", 0)}</div>'
            return writer.words(f"[[{text}]]", 0)
        except Mistake as mistake:
            raise SystemExit(f"Not built. {name}: in the maths ${text}$: {mistake}")

    content = context["content"]
    content = re.sub(rf"<p>{STASH_OPEN}D(\d+){STASH_CLOSE}</p>", lambda m: typeset(int(m[1])), content)
    content = re.sub(rf"{STASH_OPEN}[DI](\d+){STASH_CLOSE}", lambda m: typeset(int(m[1])), content)
    return {**context, "content": content}


# --- diagrams, derivations and outlines ----------------------------------------------


# Repository names cited in the text are set in monospace. Pages use Markdown backticks;
# outlines and diagram captions have no code markup, so code_repos wraps them after the build.
REPOS = re.compile(r"(?<![\w/.-])(?:duyvt6663/collatz|mmusson/collatz|jtauber/collatz"
                   r"|LeanPool/lean-pool|bohemian-miser/solve-collatz)(?![\w/-])")


def code_repos(markup: str) -> str:
    """Wrap each repository name in <code>, in text only: never inside a tag, a script, a style or code."""
    out, skip = [], 0
    for part in re.split(r"(<[^>]+>)", markup):
        if part.startswith("<"):
            if re.match(r"<(code|script|style)\b", part):
                skip += 1
            elif re.match(r"</(code|script|style)\b", part):
                skip -= 1
            out.append(part)
        else:
            out.append(part if skip else REPOS.sub(lambda m: f"<code>{m[0]}</code>", part))
    return "".join(out)


def caption(source: str) -> str:
    m = re.search(r"<!--(.*?)-->", source, re.S)
    return " ".join(m[1].split()) if m else ""


# Captions are plain text, so their powers are written with carets: 2^67.56, 2^N.
CARET = re.compile(r"(?<=\d)\^(?:(\d+(?:\.\d+)?)|([A-Za-z])\b)")


def carets(text: str) -> str:
    """Set caret powers in escaped plain text as superscripts, a letter as a variable, as Euleri does."""
    return CARET.sub(lambda m: f"<sup>{m[1]}</sup>" if m[1] else f"<sup><var>{m[2]}</var></sup>", text)


def diagram(name: str) -> str:
    path = DIAGRAMS_DIR / f"{name}.svgn"
    source = path.read_text(encoding="utf-8")
    try:
        svg = compile_string(source)
    except Exception as e:  # Sauvignon names the problem; say which file it was in
        raise SystemExit(f"Not built. {path.name}: {e}")
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    words = caption(source)
    cap = f"<figcaption>{code_repos(carets(html.escape(words)))}</figcaption>" if words else ""
    return f'<figure class="diagram" role="img" aria-label="{html.escape(words)}">{svg}{cap}</figure>'


def derivation(name: str) -> str:
    path = DERIVATIONS_DIR / f"{name}.txt"
    try:
        script = Embed(path).show()
    except Mistake as mistake:
        raise SystemExit(f"Not built. {mistake}")
    return f'<div class="derivation"><script>{script}</script></div>'


SUPERSCRIPT = re.compile("[\u2070\u00b9\u00b2\u00b3\u2074-\u2079]+")


def sup(text: str) -> str:
    """Escape text for HTML, with runs of Unicode superscript digits as <sup> markup.

    The Unicode digits come from different blocks, so fonts draw ¹²³ unlike ⁰⁴⁵⁶⁷⁸⁹."""
    return SUPERSCRIPT.sub(lambda m: "<sup>" + m[0].translate(str.maketrans("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079", "0123456789")) + "</sup>",
                           html.escape(text))


SUP_DIGITS = str.maketrans("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079", "0123456789")
SKIP_TAGS = {"script", "style", "code", "pre", "math", "title", "textarea"}
TAG = re.compile(r"(<[^>]*>)")


def sup_html(page: str) -> str:
    """Runs of Unicode superscript digits in an HTML fragment's text become markup.

    <sup> in HTML, and a raised <tspan> inside SVG, where <sup> means nothing. Tags,
    attributes, and the text of code, scripts, styles and maths are left as they are."""
    out, skip, svg = [], 0, 0
    for part in TAG.split(page):
        if part.startswith("<"):
            name = re.match(r"</?\s*([a-zA-Z][\w:-]*)", part)
            tag = name[1].lower() if name else ""
            closing, selfclosing = part.startswith("</"), part.endswith("/>")
            if tag in SKIP_TAGS and not selfclosing:
                skip += -1 if closing else 1
            if tag == "svg" and not selfclosing:
                svg += -1 if closing else 1
            out.append(part)
        elif skip > 0:
            out.append(part)
        elif svg > 0:
            out.append(SUPERSCRIPT.sub(lambda m: '<tspan baseline-shift="super" font-size="70%">'
                                       + m[0].translate(SUP_DIGITS) + "</tspan>", part))
        else:
            out.append(SUPERSCRIPT.sub(lambda m: "<sup>" + m[0].translate(SUP_DIGITS) + "</sup>", part))
    return "".join(out)


def superscripts(ryland: Ryland, context: dict) -> dict:
    return {**context, "content": sup_html(context["content"])}


def chart(name: str) -> str:
    """charts/name.json drawn by charts.js, with the same numbers in a table under it.

    The table is written here, so the values are on the page without JavaScript."""
    path = CHARTS_DIR / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        series, rows = data["series"], data["milestones"]
        e = sup
        legend = "".join(f'<li><span class="key s{k + 1}"></span>{e(s["name"])} <span class="muted">{e(s["detail"])}</span></li>'
                         for k, s in enumerate(series))
        named: dict[str, list[str]] = {}
        for r in data["records"]:
            named.setdefault(r["who"], []).append(str(r["value"]))
        who_html = lambda who: f"<code>{e(who)}</code>" if "/" in who else e(who)  # repositories in monospace
        best = ", ".join(f"{who_html(who)} {' and '.join(values)}" for who, values in named.items())
        legend += (f'<li><span class="key ref"></span>Best in Lean elsewhere: {best}</li>'
                   + ('' if rows[-1]["checked"] == "yes" else
                      '<li><span class="key open"></span>Hollow end: independent check in progress</li>'))
        head = "".join(f"<th>{e(s['name'])}</th>" for s in series)
        body = "".join(
            f"<tr><td>{e(r['label'])}</td><td><code>{e(r['file'])}</code></td>"
            + "".join(f"<td>{r[s['key']]}</td>" for s in series)
            + f"<td>{e(r['checked'])}</td></tr>" for r in rows)
        refs = "".join(
            f"<tr><td>{who_html(r['who'])}</td><td>{e(r.get('note', ''))}</td>"
            + "".join(f"<td>{r['value'] if r['series'] == s['key'] else ''}</td>" for s in series)
            + "<td></td></tr>" for r in data["records"])
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name}: {problem}")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return (f'<figure class="chart" id="chart-{name}">'
            f'<div class="chart-title">{e(data["title"])}</div><p class="chart-sub">{e(data["subtitle"])}</p>'
            f'<ul class="legend">{legend}</ul>'
            f'<div class="plot-wrap"><div class="plot"></div><div class="tip" role="status" hidden></div></div>'
            f'<details class="chart-table"><summary>Table</summary><table>'
            f'<thead><tr><th>Milestone</th><th>Lean file</th>{head}<th>Checked independently</th></tr></thead>'
            f'<tbody>{body}{refs}</tbody></table></details>'
            f'<script type="application/json">{blob}</script></figure>')


def history(name: str) -> str:
    """The status history: every change to the headline numbers, newest first.

    It reads the same charts/name.json as the chart, so the two cannot disagree."""
    path = CHARTS_DIR / f"{name}.json"
    months = MONTHS
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        series = data["series"]
        rows = [{**r, "source": f'<a href="{SOURCE_URL}/commit/{r["commit"]}"><code>{r["commit"]}</code></a>'}
                for r in data["earlier"]]
        for r in data["milestones"]:
            if "commit" in r:
                source = f'<a href="{SOURCE_URL}/commit/{r["commit"]}"><code>{r["commit"]}</code></a>'
            else:
                source = ", ".join(f'<a href="{SOURCE_URL}/blob/main/collaboration/{f.strip()}"><code>{f.strip()}</code></a>'
                                   for f in r["file"].split(","))
            rows.append({**r, "source": source})
        rows.sort(key=lambda r: r["when"])
        last = {s["key"]: None for s in series}
        lines = []
        for r in rows:
            day, clock = r["when"].split()
            _, month, date = day.split("-")
            cells = ""
            for s in series:
                value = r.get(s["key"])
                if value is None:
                    value = last[s["key"]]
                changed = value is not None and value != last[s["key"]]
                last[s["key"]] = value
                text = "—" if value is None else str(value)
                cells += (f'<td class="num"><span class="lab">{sup(s["name"])}: </span>'
                          f'{"<b>" + text + "</b>" if changed else text}</td>')
            checked = "" if r.get("checked", "yes") == "yes" else ' <span class="muted">(independent check in progress)</span>'
            lines.append(f'<tr><td class="when">{int(date)} {months[int(month) - 1]} {clock}</td>{cells}'
                         f'<td>{code_repos(sup(r["note"][0].upper() + r["note"][1:]))}.{checked} <span class="src">{r["source"]}</span></td></tr>')
        head = "".join(f'<th class="num">{sup(s["name"])}</th>' for s in series)
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name} (history): {problem}")
    return (f'<div class="history"><table><thead><tr><th>When</th>{head}<th>What changed, and the proof</th></tr></thead>'
            f'<tbody>{"".join(reversed(lines))}</tbody></table>'
            f'<p class="fine">{sup(data["history_note"])} A bold number is one that changed in that row; '
            f'a dash means Lean had no bound of that kind yet.</p></div>')


def latest_bounds() -> dict[str, int]:
    """The headline climb bounds now: the last milestone in charts/race.json, one value per series."""
    data = json.loads((CHARTS_DIR / "race.json").read_text(encoding="utf-8"))
    return {s["key"]: data["milestones"][-1][s["key"]] for s in data["series"]}


def at_tag(data: dict, file: str, ref: str | None = None) -> str:
    """A link to a file of the repository as it is at the papers' tag, or at `ref` for a result
    that came after the papers."""
    return f'<a href="{SOURCE_URL}/blob/{ref or data["tag"]}/{file}"><code>{html.escape(file)}</code></a>'


def papers(name: str) -> str:
    """Our papers, one card each, from data/name.json. Its text is HTML; the superscripts pass after
    the directives turns Unicode superscript digits into <sup>."""
    path = DATA_DIR / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        cards = []
        for p in data["papers"]:
            if "file" in p:
                links = [f'Read it: {at_tag(data, p["file"], p.get("ref"))}'
                         + (f' or as a <a href="../preprints/{p["pdf"]}">PDF</a>' if "pdf" in p else "")]
            else:  # a paper not in the repository: its rStation page carries the text and supplement
                links = [f'Read it: <a href="{html.escape(p["url"])}">on rStation</a>']
            if "artifact" in p:
                links.append(f'Check it: {at_tag(data, p["artifact"], p.get("ref"))}')
            if p["theorems"]:
                links.append(f'<a href="#paper-{p["number"]}-theorems">Its theorems in Lean</a>')
            badge = (f'<span class="badge badge-{p["badge"]}">{BADGES[p["badge"]]}</span>' if "badge" in p else "")
            cited = "".join(f'<p class="cited"><span class="lead">Cited by</span> rStation <a href="https://rstation.ai/problems/collatz/papers/'
                            f'{c["paper"]}/v{c["version"]}">paper {c["paper"]}</a>, <i>{c["title"]}</i>, by '
                            f'u/{html.escape(c["author"])}. {c["note"]}</p>'
                            for c in p.get("cited_by", []))
            if "next_version" in p:  # a revision of an accepted paper, posted while it waits for its rStation slot
                v = p["next_version"]
                cited += (f'<p class="cited"><span class="lead">Version {v["version"]}</span> {v["note"]} {v["status"]} '
                          f'Read it: {at_tag(data, v["file"], v["ref"])} or as a <a href="../preprints/{v["pdf"]}">PDF</a> · '
                          f'Check it: {at_tag(data, v["artifact"], v["ref"])}</p>')
            cards.append(f'<li class="paper" id="paper-{p["number"]}"><span class="paper-head">'
                         f'<span class="kicker">Paper {p["number"]}</span>{badge}</span>'
                         f'<b>{p["title"]}</b><p>{p["summary"]}</p>'
                         f'<p class="sure">{p["checked"]} {p["status"]}</p>{cited}'
                         f'<p class="links">{" · ".join(links)}</p></li>')
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name} (papers): {problem}")
    return f'<ol class="papers">{"".join(cards)}</ol>'


def results(name: str) -> str:
    """Audited results that are not yet in a paper, one card each, from data/name.json. Each card
    gives the statement, what it rests on, who checked it and how, and links to the notes at a
    fixed commit. Its text is HTML, like the papers' summaries."""
    path = DATA_DIR / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        cards = []
        for r in data["results"]:
            badge = f'<span class="badge badge-{r["badge"]}">{BADGES[r["badge"]]}</span>'
            # a folder of the repository is shown by GitHub under /tree/, a file under /blob/
            links = " · ".join(at_tag(data, f, r["ref"]).replace("/blob/", "/tree/", 1)
                               if (SITE_DIR.parent / f).is_dir() else at_tag(data, f, r["ref"]) for f in r["files"])
            cards.append(f'<li class="paper" id="{r["id"]}"><span class="paper-head">'
                         f'<span class="kicker">{r["topic"]}</span>{badge}</span>'
                         f'<b>{r["title"]}</b><p>{r["statement"]}</p>'
                         + "".join(f"<p>{x}</p>" for x in r.get("context", []))
                         + f'<p class="sure">{r["checked"]} {r["status"]}</p>'
                         f'<p class="links">Sources: {links}</p></li>')
        # a short index by topic above the cards, so a reader can jump to one
        topics: dict[str, list[str]] = {}
        for r in data["results"]:
            topics.setdefault(r["topic"], []).append(f'<li><a href="#{r["id"]}">{r["title"]}</a></li>')
        index = "".join(f'<div><p class="kicker">{t}</p><ul>{"".join(items)}</ul></div>' for t, items in topics.items())
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name} (results): {problem}")
    return f'<nav class="result-index" aria-label="Results on this page">{index}</nav><ol class="papers">{"".join(cards)}</ol>'


def proofs(name: str) -> str:
    """The Lean theorems in data/name.json, as one table.

    A row marked with a headline series must carry the value that charts/race.json ends on,
    so this table, the chart, the status history and the overview cannot disagree."""
    path = DATA_DIR / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        latest = latest_bounds()
        seen = set()
        body = ""
        for group in data["groups"]:
            body += f'<tr class="group"><th colspan="2">{group["title"]}</th></tr>'
            for r in group["rows"]:
                if "headline" in r:
                    seen.add(r["headline"])
                    if r["value"] != latest[r["headline"]]:
                        raise ValueError(f'row {r["id"]} says {r["value"]}, but race.json ends on {latest[r["headline"]]}')
                paper = (f'<span class="src"><a href="#paper-{r["paper"]}">Paper {r["paper"]}</a></span>'
                         if "paper" in r else "")
                anchor = f' id="paper-{r["paper"]}-theorems"' if "paper" in r and f'paper-{r["paper"]}' not in seen else ""
                if "paper" in r:
                    seen.add(f'paper-{r["paper"]}')
                body += (f'<tr{anchor}><td><span class="what">{r["result"]}</span>'
                         f'<span class="hyp">Hypothesis: {r["hypothesis"]}</span>{paper}</td>'
                         f'<td><code>{html.escape(r["theorem"])}</code> in {at_tag(data, r["file"], r.get("ref"))}'
                         f'<span class="who">Proof by {r["by"]}. Independent check: {r["checked"]}.</span></td></tr>')
        if missing := set(latest) - seen:
            raise ValueError(f"no row for the headline series {', '.join(sorted(missing))}")
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name} (proofs): {problem}")
    return ('<div class="proofs"><table><thead><tr><th>What is proved</th><th>The Lean theorem, its proof and its check</th>'
            f'</tr></thead><tbody>{body}</tbody></table></div>')


def theorems(name: str) -> str:
    """The original theorems we believe we have proved, from data/name.json, as one table by topic.

    Each row gives the statement, where it is written up and whether it has a Lean proof. The review
    status and the paper's title come from papers.json, and the Lean theorem names from its Lean
    table, so this page cannot disagree with Papers and proofs. A theorem with "result" takes its
    statement from that card of results.json. Every paper in papers.json must have a row here, so a
    new paper cannot be left off."""
    path = DATA_DIR / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        lib = json.loads((DATA_DIR / "papers.json").read_text(encoding="utf-8"))
        cards = {r["id"]: r for r in json.loads((DATA_DIR / "results.json").read_text(encoding="utf-8"))["results"]}
        by_number = {p["number"]: p for p in lib["papers"]}
        lean_rows = {r["id"]: r for g in lib["groups"] for r in g["rows"]}
        body, seen, tally = "", set(), {"yes": 0, "part": 0, "no": 0}
        for group in data["groups"]:
            body += f'<tr class="group"><th colspan="3">{group["title"]}</th></tr>'
            if "intro" in group:
                body += f'<tr class="note"><td colspan="3"><span class="hyp">{group["intro"]}</span></td></tr>'
            for t in group["theorems"]:
                if "result" in t:
                    card = cards[t["result"]]
                    statement, badge = card["statement"], card["badge"]
                    where = f'<a href="../results/#{card["id"]}">Audited results</a>: {card["title"]}'
                elif "paper" in t:
                    p = by_number[t["paper"]]
                    seen.add(p["number"])
                    statement, badge = t["statement"], p["badge"]
                    where = f'<a href="../papers/#paper-{p["number"]}">Paper {p["number"]}</a>: {p["title"]}'
                else:
                    statement, badge = t["statement"], "audited"
                    where = f'<a href="../{t["page"][0]}/">{t["page"][1]}</a>'
                kind = t["lean"]["kind"]
                tally[kind] += 1
                named = "; ".join(f'<code>{html.escape(lean_rows[i]["theorem"])}</code> in '
                                  f'{at_tag(lib, lean_rows[i]["file"], lean_rows[i].get("ref"))}' for i in t["lean"].get("rows", []))
                lean = ({"yes": "<b>Yes.</b>", "part": "<b>In part.</b>", "no": "<b>No.</b>"}[kind]
                        + (f' {t["lean"]["note"]}' if "note" in t["lean"] else "")
                        + (f'<span class="who">{named}</span>' if named else ""))
                body += (f'<tr id="{t["id"]}"><td><span class="what">{statement}</span>'
                         + (f'<span class="hyp">New here: {t["new"]}</span>' if "new" in t else "")
                         + (f'<span class="hyp">Rests on: {t["rests"]}</span>' if "rests" in t else "")
                         + f'</td><td>{where}<span class="src"><span class="badge badge-{badge}">{BADGES[badge]}</span></span></td>'
                         f'<td>{lean}</td></tr>')
        if missing := set(by_number) - seen:
            raise ValueError(f"no row for Paper {', '.join(str(n) for n in sorted(missing))}")
    except (OSError, ValueError, KeyError) as problem:
        raise SystemExit(f"Not built. {path.name} (theorems): {problem}")
    total = sum(tally.values())
    return (f'<p class="sure">{total} theorems: {tally["yes"]} with a Lean proof, {tally["part"]} with part of the proof in Lean, '
            f'and {tally["no"]} proved on paper.</p>'
            '<div class="proofs theorems"><table><thead><tr><th>Theorem</th><th>Where it is written up</th><th>Lean proof</th>'
            f'</tr></thead><tbody>{body}</tbody></table></div>')


def check_tiles(pages: list[dict]) -> None:
    """Stop the build if the overview's tiles do not show the headline bounds in charts/race.json."""
    overview = next(p for p in pages if p["url"] == "/index.html")
    for key, value in latest_bounds().items():
        if f'<span class="value">{value}</span>' not in overview["content"]:
            raise SystemExit(f"Not built. The overview has no tile showing {value} ({key}), the last value in race.json.")


OUTLINES: dict[str, dict] = {}


def outline(name: str) -> str:
    o = OUTLINES[name]
    return (f'<a class="outline-card" href="{ryland.url_root}explore/{name}.html">'
            f'<span class="kicker">Explore, one sentence at a time</span>'
            f'<span class="headline">{html.escape(o["title"])}</span>'
            f'<span class="blurb">{html.escape(o["description"])}</span></a>')


def widget(name: str) -> str:
    """A form that follows any start to 1, drawn by pantry/learn.js."""
    if name not in WIDGETS:
        raise SystemExit(f"Not built. No widget called {name}; there are {', '.join(WIDGETS)}.")
    what = "the shortcut map" if name == "shortcut" else "the 3n + 1 rule"
    return (f'<form class="widget" data-widget="{name}" aria-label="Try a number with {what}">'
            f'<label>Start at <input name="n" inputmode="numeric" autocomplete="off" value="{WIDGETS[name]}"></label>'
            f'<button>Follow it</button><div class="widget-out" aria-live="polite"></div>'
            f'<noscript><p class="fine">This box needs JavaScript.</p></noscript></form>')


CITE_ORDER = ["ours", "rstation", "ai", "preprint", "journal", "other"]
CITE_KINDS = ["Our papers", "Other work on rStation", "AI-written work elsewhere", "Preprints",
              "Refereed journals and books", "Software, data and web pages"]


def citations(name: str) -> str:
    """The citation graph in data/name.json (written by citegraph.py, which also places the marks),
    drawn by pantry/citations.js, with its counts in a sentence and the most cited works in a table.
    Titles and addresses come from other people's reference lists, so every one is escaped, and an
    address becomes a link only when it is ours, rStation's, arXiv's or a DOI, or when one of our
    own papers cites it."""
    path = DATA_DIR / f"{name}.json"
    try:
        graph = json.loads(path.read_text(encoding="utf-8"))
        nodes, edges = graph["nodes"], graph["edges"]
        at = {n["id"]: i for i, n in enumerate(nodes)}
        chosen = {b for a, b in edges if re.match(r"P\d", a)}

        def link(n: dict) -> str:
            url = n.get("url", "")
            if re.match(r"P\d", n["id"]) and url.startswith("/"):
                return url
            known = n["id"].startswith(("R", "arxiv:", "doi:")) or n["id"] in chosen
            return url if known and url.startswith("https://") else ""

        packed = {"n": [[n["id"], CITE_ORDER.index(n["kind"]), n.get("label", ""), n.get("title", "").replace("$", ""), n.get("author", ""),
                         link(n), n["x"], n["y"], n["cites"], n["cited"]] for n in nodes],
                  "e": [[at[a], at[b]] for a, b in edges]}
    except (OSError, KeyError, ValueError) as error:
        raise SystemExit(f"{path.name}: {error!r}")
    blob = json.dumps(packed, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    read = sum(1 for n in nodes if n["cites"])
    mine = sum(1 for n in nodes if re.match(r"P\d", n["id"]))
    rows = []
    for n in sorted(nodes, key=lambda n: -n["cited"])[:30]:
        text = html.escape((n.get("title") or n.get("label", "")).replace("$", ""))
        url = link(n)
        if url.startswith("/"):
            url = ".." + url
        work = f'<a href="{html.escape(url)}">{text}</a>' if url else text
        who = html.escape(n["author"]) + ". " if n.get("author") else ""
        rows.append(f'<tr><td>{who}{work}</td><td>{CITE_KINDS[CITE_ORDER.index(n["kind"])]}</td><td class="num">{n["cited"]}</td></tr>')
    return (f'<figure class="cites"><div class="cites-legend"></div>'
            f'<div class="cites-stage"><svg viewBox="0 0 1400 1000" role="img" aria-label="A network of {len(nodes):,} works joined by '
            f'{len(edges):,} citations. The table under the drawing lists the most cited."></svg><div class="cites-tip"></div></div>'
            f'<figcaption class="cites-hint">Point at a work to see what it cites (solid lines) and what cites it (dashed lines), and select '
            f'it to keep it. The buttons zoom, as does a pinch, and a drag moves a zoomed drawing. Zooming in shows more names.</figcaption>'
            f'<div class="cites-panel" aria-live="polite">Select a work to list what it cites and what cites it.</div>'
            f'<script type="application/json">{blob}</script>'
            f'<noscript><p class="fine">The drawing needs JavaScript. The table below lists the most cited works.</p></noscript></figure>'
            f'<p class="cites-count">The drawing has {len(nodes):,} works and {len(edges):,} citations. It holds the reference lists of '
            f'{read} of them: our {mine} papers and {read - mine} others on rStation. The other {len(nodes) - read:,} works are here only '
            f'because one of those cites them.</p>'
            f'<details class="cites-table"><summary>The 30 most cited works, as a table</summary><table><thead><tr><th>Work</th>'
            f'<th>Kind</th><th class="num">Cited here by</th></tr></thead><tbody>{"".join(rows)}</tbody></table></details>')


INPUTS = {"diagram": (DIAGRAMS_DIR, ".svgn"), "derivation": (DERIVATIONS_DIR, ".txt"), "outline": (OUTLINES_DIR, ".txt"),
          "chart": (CHARTS_DIR, ".json"), "history": (CHARTS_DIR, ".json"), "widget": (PANTRY_DIR, ".js"),
          "papers": (DATA_DIR, ".json"), "proofs": (DATA_DIR, ".json"), "results": (DATA_DIR, ".json"),
          "theorems": (DATA_DIR, ".json"), "citations": (DATA_DIR, ".json")}


def directives(ryland: Ryland, context: dict) -> dict:
    uses, inputs = set(), [Path(context["source_path"])]

    def expand(m: re.Match) -> str:
        kind, name = m[1], m[2]
        uses.add(kind)
        folder, suffix = INPUTS[kind]
        inputs.append(folder / (f"learn{suffix}" if kind == "widget" else f"{name}{suffix}"))
        if kind == "proofs":
            inputs.append(CHARTS_DIR / "race.json")
        if kind == "theorems":  # its review status and Lean names come from these two
            inputs.extend([DATA_DIR / "papers.json", DATA_DIR / "results.json"])
        return {"diagram": diagram, "derivation": derivation, "outline": outline, "chart": chart, "history": history,
                "widget": widget, "papers": papers, "proofs": proofs, "results": results, "theorems": theorems, "citations": citations}[kind](name)

    content = DIRECTIVE.sub(expand, context["content"])
    return {**context, "content": content, "inputs": inputs,
            "needs_player": "derivation" in uses, "needs_chart": "chart" in uses, "needs_learn": "widget" in uses,
            "needs_cites": "citations" in uses}


# --- last updated ------------------------------------------------------------------


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(SITE_DIR), *args], capture_output=True, text=True, check=True).stdout.strip()


def changed(path: Path) -> datetime:
    """When a file last changed: its last commit, or its own modification time while it
    has changes not yet committed. Committed files go by git because a fresh clone
    resets modification times."""
    committed = git("log", "-1", "--format=%cI", "--", str(path))
    if committed and not git("status", "--porcelain", "--", str(path)):
        return datetime.fromisoformat(committed)
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)


def site_changed() -> datetime:
    """When anything under site/ last changed, by the same rule as changed()."""
    times = [datetime.fromisoformat(git("log", "-1", "--format=%cI", "--", str(SITE_DIR)))]
    for line in git("status", "--porcelain", "--untracked-files=all", "--", str(SITE_DIR)).splitlines():
        path = SITE_DIR.parent / line[3:].split(" -> ")[-1].strip('"')
        if path.is_file():
            times.append(datetime.fromtimestamp(path.stat().st_mtime, timezone.utc))
    return max(times)


def dated(ryland: Ryland, context: dict) -> dict:
    """The page's own time: the latest change to its source or to anything it embeds."""
    return {**context, "updated": max(changed(p) for p in context["inputs"])}


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def stamp(t: datetime) -> Markup:
    """A <time> in UTC, which a script on the page turns into the reader's own time zone."""
    u = t.astimezone(timezone.utc)
    return Markup(f'<time datetime="{u.isoformat(timespec="seconds").replace("+00:00", "Z")}">'
                  f'{u.day} {MONTHS[u.month - 1]} {u.year}, {u:%H:%M} UTC</time>')


BACK = ('<a href="{root}index.html" style="display:inline-block;margin-top:clamp(6px,2vh,16px);'
        'color:var(--dusk);font-size:.875rem;font-weight:500;text-decoration:none">← The 3n + 1 problem</a>')


def build_outlines() -> None:
    """Each outlines/name.txt becomes an Euleri page at explore/name.html.

    An outline's animations are the derivations in derivations/, the same files the
    pages embed, so there is one copy of each."""
    (ryland.output_dir / "explore").mkdir(parents=True, exist_ok=True)
    for path in sorted(OUTLINES_DIR.glob("*.txt")):
        try:
            page = Page(path)
            page.pictures = DERIVATIONS_DIR
            page.out = ryland.output_dir / "explore" / f"{path.stem}.html"
            page.build()
        except Mistake as mistake:
            raise SystemExit(f"Not built. {mistake}")
        # The link goes inside the side column: Euleri lays <main> out as a two-column
        # grid on wide screens, and a direct child of <main> takes the first cell,
        # pushing the sentences into the narrow column.
        written = page.out.read_text(encoding="utf-8")
        side = '<div class="side">\n'
        if written.count(side) != 1:
            raise SystemExit(f"Not built. {page.out.name}: expected one {side.strip()} to hold the link home.")
        written = code_repos(written.replace(side, side + BACK.format(root=ryland.url_root) + "\n", 1))
        if written.count("</head>") != 1:
            raise SystemExit(f"Not built. {page.out.name}: expected one </head> to hold the link-preview tags.")
        tags = social(page.settings["title"], page.settings["description"], f"/explore/{path.stem}.html")
        written = written.replace("</head>", tags + "\n</head>", 1)
        page.out.write_text(written, encoding="utf-8")
        OUTLINES[path.stem] = {"title": page.settings["title"], "description": page.settings["description"]}


# --- the site ----------------------------------------------------------------------


def site_css() -> str:
    """Euleri's palette (dark, and light on request) and its styles for maths, then ours."""
    palette = "".join(re.findall(r"^:root(?:\[data-theme=light\])?\{color-scheme.*?\}\n", near("template.html"), re.S | re.M))
    return palette + near("words.css") + (PANTRY_DIR / "site.css").read_text(encoding="utf-8")


def published(url: str) -> str:
    """The full address a page is published at."""
    return ORIGIN + ryland.url_root + ("" if url == "/index.html" else url.lstrip("/"))


def sitemap(pages: list[dict]) -> None:
    """sitemap.xml lists every page and outline by its published address; robots.txt points to it."""
    urls = [published(p["url"]) for p in pages] + [published(f"/explore/{name}.html") for name in sorted(OUTLINES)]
    entries = "".join(f"<url><loc>{html.escape(u)}</loc></url>\n" for u in urls)
    ryland.write_output("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
                        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}</urlset>\n')
    ryland.write_output("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {published('/sitemap.xml')}\n")


def social(title: str, description: str, url: str) -> Markup:
    """Open Graph and Twitter tags: what a link preview shows, with the card that card.py draws."""
    address = published(url)
    tags = {"og:type": "website", "og:site_name": SITE_NAME, "og:title": title, "og:description": description,
            "og:url": address, "og:image": ORIGIN + ryland.calc_url("card.png"),
            "og:image:width": "1200", "og:image:height": "630", "og:image:alt": CARD_ALT}
    lines = [f'<meta property="{key}" content="{html.escape(value)}">' for key, value in tags.items()]
    return Markup("\n".join(lines + ['<meta name="twitter:card" content="summary_large_image">']))


def place(page: dict) -> tuple:
    """Where a page goes: pages with no section first, then each section in turn."""
    section = page["frontmatter"].get("section")
    if section is not None and section not in SECTIONS:
        raise SystemExit(f"Not built. {page['url']}: no section called {section}; there are {', '.join(SECTIONS)}.")
    return (SECTIONS.index(section) + 1 if section else 0, page["frontmatter"].get("order", 99))


def navigation(pages: list[dict]) -> list[dict]:
    """The navigation as groups, one per section, each a list of links."""
    groups: list[dict] = []
    for page in pages:
        section = page["frontmatter"].get("section")
        if not groups or groups[-1]["title"] != section:
            groups.append({"title": section, "items": []})
        groups[-1]["items"].append({"url": page["url"], "lesson": page.get("lesson"),
                                    "title": page["frontmatter"].get("nav", page["frontmatter"]["title"])})
    return groups


def main() -> None:
    ryland.clear_output()
    ryland.write_output("site.css", site_css())
    ryland.write_output("player.js", player())
    ryland.add_hash("site.css")
    ryland.add_hash("player.js")
    ryland.write_output("charts.js", (PANTRY_DIR / "charts.js").read_text(encoding="utf-8"))
    ryland.add_hash("charts.js")
    ryland.write_output("citations.js", (PANTRY_DIR / "citations.js").read_text(encoding="utf-8"))
    ryland.add_hash("citations.js")
    ryland.copy_to_output(PANTRY_DIR / "card.png")
    for pdf in sorted(PREPRINTS_DIR.glob("*.pdf")):
        ryland.copy_to_output(pdf, f"preprints/{pdf.name}")
    ryland.add_hash("card.png")
    build_outlines()

    ryland.write_output("learn.js", (PANTRY_DIR / "learn.js").read_text(encoding="utf-8"))
    ryland.add_hash("learn.js")

    pages = []
    for page_file in sorted(PAGES_DIR.glob("*.md")) + sorted(LEARN_DIR.glob("*.md")):
        folder = "/learn/" if page_file.parent == LEARN_DIR else "/"
        url = folder if page_file.stem == "index" else f"{folder}{page_file.stem}/"
        if url == "/":
            url = "/index.html"
        pages.append(ryland.process(
            load(page_file),
            stash_maths,
            markdown(frontmatter=True),
            render_maths,
            directives,
            dated,
            superscripts,
            {"url": get_context("frontmatter.url", url)},
            {"template_name": get_context("frontmatter.template_name", "page.html")},
        ))
    pages = [p for p in pages if ARGS.drafts or not p["frontmatter"].get("draft")]
    check_tiles(pages)
    pages.sort(key=place)
    for series in SERIES:
        lessons = [p for p in pages if p["frontmatter"].get("lesson") and p["frontmatter"].get("section") == series]
        for i, page in enumerate(lessons, 1):
            page["kicker"] = f"{series} · lesson {i} of {len(lessons)}"
            page["lesson"] = i
    ryland.add_filter("sup", sup)
    ryland.add_filter("stamp", stamp)
    ryland.add_template_global("social", social)
    ryland.set_global("site_updated", site_changed())
    ryland.set_global("source_url", SOURCE_URL)
    ryland.set_global("nav", navigation(pages))
    for context in ryland.paginated(pages, fields=["url", "frontmatter"]):
        ryland.render(context)
    sitemap(pages)
    print(f"{ryland.output_dir}: {len(pages)} pages, {len(OUTLINES)} outlines")


if __name__ == "__main__":
    sys.exit(main())
