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
    uv run site/build.py --url-root /collatz/   for a site served under /collatz/
                                                (GitHub Pages; see deploy.sh)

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

Every diagram, derivation and outline is compiled during the build, so one that
is broken stops the build instead of shipping.
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

from euleri.build import SETTINGS, Embed, Mistake, Page, Writer, near, player
from ryland import Ryland
from ryland.helpers import get_context
from ryland.tubes import load, markdown
from sauvignon import compile_string

SITE_DIR = Path(__file__).resolve().parent
PAGES_DIR = SITE_DIR / "pages"
DIAGRAMS_DIR = SITE_DIR / "diagrams"
DERIVATIONS_DIR = SITE_DIR / "derivations"
OUTLINES_DIR = SITE_DIR / "outlines"
PANTRY_DIR = SITE_DIR / "pantry"
SOURCE_URL = "https://github.com/jtauber/collatz"

parser = argparse.ArgumentParser(description="Build the documentation site into site/output/.")
parser.add_argument("--url-root", default="/", help="path the site is served under, e.g. /collatz/")
URL_ROOT = "/" + parser.parse_args().url_root.strip("/") + "/"
URL_ROOT = URL_ROOT.replace("//", "/")

ryland = Ryland(__file__, url_root=URL_ROOT, markdown_extensions=["fenced_code", "tables", "toc", "attr_list"])

STASH_OPEN, STASH_CLOSE = "\u27e6", "\u27e7"  # ⟦ ⟧ survive Markdown untouched
DISPLAY = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE = re.compile(r"(?<![\\$])\$(?!\$)(.+?)(?<!\\)\$")
DIRECTIVE = re.compile(r"(?:<p>)?\{\{\s*(diagram|derivation|outline):\s*([\w-]+)\s*\}\}(?:</p>)?")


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


def caption(source: str) -> str:
    m = re.search(r"<!--(.*?)-->", source, re.S)
    return " ".join(m[1].split()) if m else ""


def diagram(name: str) -> str:
    path = DIAGRAMS_DIR / f"{name}.svgn"
    source = path.read_text(encoding="utf-8")
    try:
        svg = compile_string(source)
    except Exception as e:  # Sauvignon names the problem; say which file it was in
        raise SystemExit(f"Not built. {path.name}: {e}")
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    words = caption(source)
    cap = f"<figcaption>{html.escape(words)}</figcaption>" if words else ""
    return f'<figure class="diagram" role="img" aria-label="{html.escape(words)}">{svg}{cap}</figure>'


def derivation(name: str) -> str:
    path = DERIVATIONS_DIR / f"{name}.txt"
    try:
        script = Embed(path).show()
    except Mistake as mistake:
        raise SystemExit(f"Not built. {mistake}")
    return f'<div class="derivation"><script>{script}</script></div>'


OUTLINES: dict[str, dict] = {}


def outline(name: str) -> str:
    o = OUTLINES[name]
    return (f'<a class="outline-card" href="{ryland.url_root}explore/{name}.html">'
            f'<span class="kicker">Explore, one sentence at a time</span>'
            f'<span class="headline">{html.escape(o["title"])}</span>'
            f'<span class="blurb">{html.escape(o["description"])}</span></a>')


def directives(ryland: Ryland, context: dict) -> dict:
    uses = set()

    def expand(m: re.Match) -> str:
        kind, name = m[1], m[2]
        uses.add(kind)
        return {"diagram": diagram, "derivation": derivation, "outline": outline}[kind](name)

    content = DIRECTIVE.sub(expand, context["content"])
    return {**context, "content": content, "needs_player": "derivation" in uses}


BACK = ('<a href="{root}index.html" style="display:inline-block;margin-top:clamp(6px,2vh,16px);'
        'color:var(--dusk);font-size:.875rem;font-weight:500;text-decoration:none">← Collatz cycles: theory and results</a>')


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
        written = page.out.read_text(encoding="utf-8")
        page.out.write_text(written.replace("<main>", "<main>\n" + BACK.format(root=ryland.url_root), 1), encoding="utf-8")
        OUTLINES[path.stem] = {"title": page.settings["title"], "description": page.settings["description"]}


# --- the site ----------------------------------------------------------------------


def site_css() -> str:
    """Euleri's palette (dark, and light on request) and its styles for maths, then ours."""
    palette = "".join(re.findall(r"^:root(?:\[data-theme=light\])?\{color-scheme.*?\}\n", near("template.html"), re.S | re.M))
    return palette + near("words.css") + (PANTRY_DIR / "site.css").read_text(encoding="utf-8")


def main() -> None:
    ryland.clear_output()
    ryland.write_output("site.css", site_css())
    ryland.write_output("player.js", player())
    ryland.add_hash("site.css")
    ryland.add_hash("player.js")
    build_outlines()

    pages = []
    for page_file in sorted(PAGES_DIR.glob("*.md")):
        pages.append(ryland.process(
            load(page_file),
            stash_maths,
            markdown(frontmatter=True),
            render_maths,
            directives,
            {"url": get_context("frontmatter.url", "/index.html" if page_file.stem == "index" else f"/{page_file.stem}/")},
            {"template_name": get_context("frontmatter.template_name", "page.html")},
        ))
    pages.sort(key=lambda p: p["frontmatter"].get("order", 99))
    ryland.set_global("source_url", SOURCE_URL)
    ryland.set_global("nav", [{"url": p["url"], "title": p["frontmatter"].get("nav", p["frontmatter"]["title"])} for p in pages])
    for context in ryland.paginated(pages, fields=["url", "frontmatter"]):
        ryland.render(context)
    print(f"{ryland.output_dir}: {len(pages)} pages, {len(OUTLINES)} outlines")


if __name__ == "__main__":
    sys.exit(main())
