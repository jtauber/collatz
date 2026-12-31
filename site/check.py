#!/usr/bin/env python3
"""Static HTML checker for the built Collatz website (stdlib only, no network).

Written by Gemini (collaboration/SiteCheck/); site/deploy.sh runs it on every build and refuses
to publish a site that fails checks 1-5.

Checks performed on a built site directory:
  1. Internal `href`/`src` resolution under `/` and `#fragment` target `id` existence.
  2. No unrendered maths in text outside `<code>`/`<pre>`: stray `$`, TeX braces `{n}`,
     raw carets (`^(`, `2^71`, `2^N`), or raw LaTeX commands (`\\frac`, `\\log`, ...).
  3. Unicode superscript digits (`⁰`..`⁹`) in text outside `<code>`/`<pre>`, with context.
  4. Page metadata (`<title>`, `<meta name="description">`, `<meta property="og:image">`,
     and `<link rel="canonical">` or `<meta property="og:url">` on the site origin) and
     `sitemap.xml` coverage of every HTML page.
  5. GitHub-style `owner/repo` names (such as `duyvt6663/collatz`) in running text must
     be wrapped in `<code>` (or `<pre>`).
  6. Inventory of external links grouped by host (informational; no network fetches).

Exits 0 if checks 1–5 have zero errors, nonzero otherwise.
"""

from __future__ import annotations

import argparse
import posixpath
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import unquote, urljoin, urlsplit

DEFAULT_ORIGIN = "https://collatz.jtauber.com/"

VOID_TAGS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
})

SKIP_TEXT_TAGS = frozenset({"script", "style", "code", "pre", "textarea", "noscript"})

# Check 2: unrendered maths outside code/pre.
MATH_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("stray '$'", re.compile(r"\$")),
    ("TeX subscript/superscript braces", re.compile(r"[_^]\{[^}\n]{1,40}\}")),
    ("TeX braces", re.compile(r"\{[A-Za-z0-9_+\-\\^]{1,24}\}")),
    ("caret-paren '^('", re.compile(r"\^\(")),
    ("raw caret exponent", re.compile(r"\^(?!\()[A-Za-z0-9+-](?:[A-Za-z0-9._+-]*[A-Za-z0-9+-])?")),
    (
        "raw LaTeX command",
        re.compile(
            r"\\(?:frac|sqrt|log|ln|sum|prod|cdot|times|le|ge|leq|geq|neq|approx|"
            r"asymp|equiv|to|infty|mathbb|mathrm|text|operatorname|lfloor|rfloor|"
            r"lceil|rceil)\b"
        ),
    ),
)

# Check 3: Unicode superscript digits ⁰ ¹ ² ³ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹.
UNICODE_SUP_RE = re.compile(r"[\u2070\u00b9\u00b2\u00b3\u2074-\u2079]+")

# Check 5: bare owner/repo tokens outside code/pre.
OWNER_REPO_CAND_RE = re.compile(
    r"(?<![A-Za-z0-9_./:-])"
    r"([A-Za-z0-9][A-Za-z0-9-]{1,38}/[A-Za-z0-9][A-Za-z0-9._-]{1,99})"
    r"(?![A-Za-z0-9_./-])"
)
FILE_EXT_RE = re.compile(
    r"\.(?:py|lean|md|txt|sh|c|h|cpp|hpp|js|ts|css|html|htm|json|tsv|csv|pdf|png|jpg|jpeg|svg|xml|zip|gz|tar|yml|yaml|toml|bib|tex)$",
    re.IGNORECASE,
)
COMMON_SLASH_PAIRS = frozenset({
    "and/or", "yes/no", "true/false", "on/off", "up/down", "odd/even", "even/odd",
    "left/right", "start/end", "min/max", "if/else", "his/her", "he/she",
    "before/after", "upper/lower", "read/write", "input/output", "cpu/wall",
    "wall/cpu", "user/wall", "time/memory", "in/out", "pro/con", "pass/fail",
    "win/loss", "plus/minus", "high/low", "low/high", "fast/slow", "old/new",
    "before/during", "either/or",
})

META_REFRESH_URL_RE = re.compile(r"url\s*=\s*['\"]?([^'\"\s;]+)", re.IGNORECASE)


@dataclass
class LinkRef:
    attr: str
    tag: str
    url: str
    line: int


@dataclass
class TextFinding:
    page: str
    line: int
    kind: str
    match: str
    context: str


@dataclass
class PageData:
    rel_path: str
    url_path: str
    ids: Set[str] = field(default_factory=set)
    links: List[LinkRef] = field(default_factory=list)
    title: str = ""
    description: str = ""
    og_image: str = ""
    og_url: str = ""
    canonical: str = ""
    math_findings: List[TextFinding] = field(default_factory=list)
    sup_findings: List[TextFinding] = field(default_factory=list)
    repo_findings: List[TextFinding] = field(default_factory=list)


def snippet(text: str, start: int, end: int, radius: int = 28) -> str:
    lo = max(0, start - radius)
    hi = min(len(text), end + radius)
    s = re.sub(r"\s+", " ", text[lo:hi]).strip()
    if lo > 0:
        s = "…" + s
    if hi < len(text):
        s = s + "…"
    return s


def is_owner_repo(raw_token: str) -> Optional[str]:
    tok = raw_token.rstrip(".,;:!?)]}")
    if "/" not in tok:
        return None
    owner, repo = tok.split("/", 1)
    if len(owner) < 2 or len(repo) < 2:
        return None
    if owner.endswith("-") or "--" in owner:
        return None
    # Both sides must contain at least one letter (excludes pure fractions & `3/log`).
    if not re.search(r"[A-Za-z]", owner) or not re.search(r"[A-Za-z]", repo):
        return None
    # Exclude relative source/asset file paths like `cycles/lean_hcert.py`.
    if FILE_EXT_RE.search(repo):
        return None
    if tok.lower() in COMMON_SLASH_PAIRS:
        return None
    return tok


class SiteHTMLParser(HTMLParser):
    """Single-pass stdlib HTML parser extracting links, IDs, metadata, and visible text."""

    def __init__(self, page: PageData) -> None:
        super().__init__(convert_charrefs=True)
        self.page = page
        self.stack: List[str] = []
        self.title_chunks: List[str] = []
        self._buf: List[str] = []
        self._buf_line: int = 1
        self._buf_active: bool = False

    def _in_skipped(self) -> bool:
        return any(t in SKIP_TEXT_TAGS for t in self.stack)

    def _in_visible_text(self) -> bool:
        return ("body" in self.stack or "title" in self.stack) and not self._in_skipped()

    def _flush_text(self) -> None:
        if not self._buf:
            self._buf_active = False
            return
        text = "".join(self._buf)
        line = self._buf_line
        self._buf.clear()
        self._buf_active = False

        if not text.strip():
            return

        # Check 2: unrendered maths.
        for kind, rx in MATH_PATTERNS:
            for m in rx.finditer(text):
                self.page.math_findings.append(
                    TextFinding(self.page.rel_path, line, kind, m.group(0), snippet(text, m.start(), m.end()))
                )

        # Check 3: Unicode superscript digits.
        for m in UNICODE_SUP_RE.finditer(text):
            self.page.sup_findings.append(
                TextFinding(self.page.rel_path, line, "unicode superscript", m.group(0), snippet(text, m.start(), m.end()))
            )

        # Check 5: bare owner/repo outside code/pre (body text only).
        if "body" in self.stack:
            for m in OWNER_REPO_CAND_RE.finditer(text):
                tok = is_owner_repo(m.group(1))
                if tok is not None:
                    self.page.repo_findings.append(
                        TextFinding(self.page.rel_path, line, "owner/repo outside <code>", tok, snippet(text, m.start(), m.end()))
                    )

    def _process_tag_attrs(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        line = self.getpos()[0]
        adict: Dict[str, str] = {}
        for k, v in attrs:
            if v is not None:
                adict[k.lower()] = v

        if "id" in adict and adict["id"]:
            self.page.ids.add(adict["id"])
        if tag == "a" and "name" in adict and adict["name"]:
            self.page.ids.add(adict["name"])

        if tag == "meta":
            name = adict.get("name", "").lower()
            prop = adict.get("property", "").lower()
            http_equiv = adict.get("http-equiv", "").lower()
            content = adict.get("content", "").strip()
            if name == "description" and content and not self.page.description:
                self.page.description = content
            if prop == "og:image" and content and not self.page.og_image:
                self.page.og_image = content
            if prop == "og:url" and content and not self.page.og_url:
                self.page.og_url = content
            if http_equiv == "refresh" and content:
                m = META_REFRESH_URL_RE.search(content)
                if m:
                    self.page.links.append(LinkRef("meta-refresh", tag, m.group(1), line))
            return

        if tag == "link":
            rels = set(adict.get("rel", "").lower().split())
            href = adict.get("href", "").strip()
            if "canonical" in rels and href and not self.page.canonical:
                self.page.canonical = href
            if href and "canonical" not in rels and "preconnect" not in rels and "dns-prefetch" not in rels:
                self.page.links.append(LinkRef("href", tag, href, line))
            return

        if "href" in adict and tag in ("a", "area"):
            href = adict["href"].strip()
            if href:
                self.page.links.append(LinkRef("href", tag, href, line))

        if "src" in adict and tag in ("img", "script", "source", "iframe", "audio", "video", "embed"):
            src = adict["src"].strip()
            if src:
                self.page.links.append(LinkRef("src", tag, src, line))

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        self._flush_text()
        if t == "body" and "head" in self.stack:
            while self.stack and self.stack.pop() != "head":
                pass
        self._process_tag_attrs(t, attrs)
        if t not in VOID_TAGS:
            self.stack.append(t)

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        self._flush_text()
        self._process_tag_attrs(t, attrs)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        self._flush_text()
        if t in self.stack:
            while self.stack and self.stack.pop() != t:
                pass

    def handle_data(self, data: str) -> None:
        if "title" in self.stack and "body" not in self.stack:
            self.title_chunks.append(data)
        if self._in_visible_text():
            if not self._buf_active:
                self._buf_line = self.getpos()[0]
                self._buf_active = True
            self._buf.append(data)

    def close(self) -> None:
        self._flush_text()
        self.page.title = re.sub(r"\s+", " ", "".join(self.title_chunks)).strip()
        super().close()


def page_url_path(rel_path: str) -> str:
    """Map relative HTML file path to canonical URL path under `/`."""
    if rel_path == "index.html":
        return "/"
    if rel_path.endswith("/index.html"):
        return "/" + rel_path[: -len("index.html")]
    return "/" + rel_path


def resolve_disk_target(site_dir: Path, url_path: str) -> Tuple[Optional[Path], Optional[str]]:
    """Resolve an absolute URL path `/...` to a file under `site_dir`.

    Returns `(resolved_file, error_message)`.
    """
    decoded = unquote(url_path)
    if not decoded.startswith("/"):
        return (None, f"URL path does not start with '/': {url_path}")
    # Normalize and verify it stays strictly under `/`.
    trailing_slash = decoded.endswith("/")
    norm = posixpath.normpath(decoded)
    if not norm.startswith("/"):
        return (None, f"path escapes site root: {url_path}")
    rel = norm.lstrip("/")

    root_real = site_dir.resolve()
    if rel == "":
        cand = site_dir / "index.html"
    elif trailing_slash:
        cand = site_dir / rel / "index.html"
    else:
        direct = site_dir / rel
        if direct.is_file():
            cand = direct
        elif (direct / "index.html").is_file():
            cand = direct / "index.html"
        else:
            cand = direct

    try:
        cand_real = cand.resolve()
        cand_real.relative_to(root_real)
    except ValueError:
        return (None, f"resolved path escapes site root: {url_path}")

    if not cand.is_file():
        return (None, f"missing target for '{url_path}' (looked for '{cand.relative_to(site_dir)}')")
    return (cand, None)


def check_sitemap(
    site_dir: Path,
    pages: Dict[str, PageData],
    origin: str,
) -> List[str]:
    """Verify `sitemap.xml` exists, parses, and matches all HTML pages."""
    errors: List[str] = []
    sm_path = site_dir / "sitemap.xml"
    if not sm_path.is_file():
        errors.append("sitemap.xml is missing at site root")
        return errors

    try:
        tree = ET.parse(sm_path)
    except ET.ParseError as exc:
        errors.append(f"sitemap.xml XML parse error: {exc}")
        return errors

    root = tree.getroot()
    locs: Set[str] = set()
    for elem in root.iter():
        tag = elem.tag.rsplit("}", 1)[-1]
        if tag == "loc" and elem.text and elem.text.strip():
            locs.add(elem.text.strip())

    origin_base = origin.rstrip("/")
    expected_urls: Dict[str, str] = {}
    for rel, pg in pages.items():
        expected_urls[origin_base + pg.url_path] = rel

    for url, rel in sorted(expected_urls.items()):
        if url not in locs:
            errors.append(f"sitemap.xml missing page '{rel}' ({url})")

    for url in sorted(locs):
        if url not in expected_urls:
            errors.append(f"sitemap.xml lists unknown/non-existent page: {url}")

    return errors


def check_site(site_dir: Path, origin: str) -> Tuple[int, Dict[str, List[str]], Dict[str, Dict[str, Set[str]]], int]:
    """Run all 6 checks on `site_dir`.

    Returns `(error_count, errors_by_section, external_hosts, page_count)`.
    """
    html_files = sorted(site_dir.rglob("*.html"))
    pages: Dict[str, PageData] = {}
    file_to_page: Dict[Path, PageData] = {}

    for p in html_files:
        rel = p.relative_to(site_dir).as_posix()
        pg = PageData(rel_path=rel, url_path=page_url_path(rel))
        parser = SiteHTMLParser(pg)
        parser.feed(p.read_text(encoding="utf-8"))
        parser.close()
        pages[rel] = pg
        file_to_page[p.resolve()] = pg

    origin_norm = origin.rstrip("/") + "/"
    origin_host = urlsplit(origin_norm).netloc.lower()

    errors: Dict[str, List[str]] = {
        "1_links": [],
        "2_maths": [],
        "3_superscripts": [],
        "4_metadata_sitemap": [],
        "5_owner_repo": [],
    }
    # host -> {url -> set of source pages}
    external_hosts: Dict[str, Dict[str, Set[str]]] = defaultdict(lambda: defaultdict(set))

    for rel, pg in sorted(pages.items()):
        # --- Check 1 & Check 6: links & fragments ---
        for ref in pg.links:
            raw = ref.url
            lower = raw.lower()
            if lower.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue

            sp = urlsplit(raw)
            if sp.scheme in ("http", "https") or raw.startswith("//"):
                full_url = ("https:" + raw) if raw.startswith("//") else raw
                host = urlsplit(full_url).netloc.lower()
                if host == origin_host:
                    # Same-origin absolute link: verify path & fragment locally as well.
                    target_path = urlsplit(full_url).path or "/"
                    frag = unquote(urlsplit(full_url).fragment)
                    cand, err = resolve_disk_target(site_dir, target_path)
                    if err:
                        errors["1_links"].append(f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: {err}")
                    elif frag:
                        tpage = file_to_page.get(cand.resolve())
                        if tpage is None or frag not in tpage.ids:
                            errors["1_links"].append(
                                f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: missing fragment '#{frag}' on '{target_path}'"
                            )
                else:
                    external_hosts[host][full_url].add(rel)
                continue

            if sp.scheme:
                # Other non-http schemes.
                continue

            # Internal link (root-relative `/...`, fragment-only `#...`, or relative path).
            if raw.startswith("#"):
                frag = unquote(raw[1:])
                if frag and frag not in pg.ids:
                    errors["1_links"].append(
                        f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: missing local fragment '#{frag}'"
                    )
                continue

            # Resolve against current page's URL path.
            joined = urljoin(pg.url_path, raw)
            jsp = urlsplit(joined)
            target_path = jsp.path or "/"
            frag = unquote(jsp.fragment)
            cand, err = resolve_disk_target(site_dir, target_path)
            if err:
                errors["1_links"].append(f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: {err}")
            elif frag:
                tpage = file_to_page.get(cand.resolve())
                if tpage is None:
                    errors["1_links"].append(
                        f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: fragment '#{frag}' targets non-HTML file '{target_path}'"
                    )
                elif frag not in tpage.ids:
                    errors["1_links"].append(
                        f"{rel}:{ref.line} <{ref.tag} {ref.attr}={raw!r}>: missing fragment '#{frag}' on '{tpage.rel_path}'"
                    )

        # --- Check 2: unrendered maths ---
        for f in pg.math_findings:
            errors["2_maths"].append(f"{f.page}:{f.line} [{f.kind}] {f.match!r} in {f.context!r}")

        # --- Check 3: Unicode superscript digits ---
        for f in pg.sup_findings:
            errors["3_superscripts"].append(f"{f.page}:{f.line} {f.match!r} in {f.context!r}")

        # --- Check 4: page metadata ---
        if not pg.title:
            errors["4_metadata_sitemap"].append(f"{rel}: missing <title>")
        if not pg.description:
            errors["4_metadata_sitemap"].append(f"{rel}: missing <meta name=\"description\">")
        if not pg.og_image:
            errors["4_metadata_sitemap"].append(f"{rel}: missing <meta property=\"og:image\">")
        elif pg.og_image.startswith(origin_norm):
            img_path = urlsplit(pg.og_image).path
            _, img_err = resolve_disk_target(site_dir, img_path)
            if img_err:
                errors["4_metadata_sitemap"].append(f"{rel}: og:image '{pg.og_image}': {img_err}")

        url_tag = pg.canonical or pg.og_url
        if not url_tag:
            errors["4_metadata_sitemap"].append(
                f"{rel}: missing <link rel=\"canonical\"> and <meta property=\"og:url\">"
            )
        elif not url_tag.startswith(origin_norm):
            errors["4_metadata_sitemap"].append(
                f"{rel}: canonical/og:url '{url_tag}' is not on '{origin_norm}'"
            )

        # --- Check 5: bare owner/repo ---
        for f in pg.repo_findings:
            errors["5_owner_repo"].append(f"{f.page}:{f.line} {f.match!r} in {f.context!r}")

    # --- Check 4 (continued): sitemap.xml ---
    errors["4_metadata_sitemap"].extend(check_sitemap(site_dir, pages, origin_norm))

    total_errors = sum(len(v) for v in errors.values())
    return total_errors, errors, external_hosts, len(pages)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site_dir", help="Path to the built static site directory.")
    ap.add_argument(
        "--origin",
        default=DEFAULT_ORIGIN,
        help=f"Expected canonical/og:url/sitemap origin (default: {DEFAULT_ORIGIN}).",
    )
    args = ap.parse_args()

    site_dir = Path(args.site_dir)
    if not site_dir.is_dir():
        print(f"ERROR: site directory does not exist: {site_dir}", file=sys.stderr)
        return 2

    t0 = time.monotonic()
    total_errors, errors, external_hosts, n_pages = check_site(site_dir, args.origin)
    dt = time.monotonic() - t0

    print(f"=== Site check: {site_dir} ({n_pages} HTML pages, {dt:.3f}s) ===")

    sections = [
        ("1_links", "1. Internal links & fragments"),
        ("2_maths", "2. Unrendered maths outside <code>/<pre>"),
        ("3_superscripts", "3. Unicode superscript digits (⁰..⁹) outside <code>/<pre>"),
        ("4_metadata_sitemap", "4. Page metadata & sitemap.xml"),
        ("5_owner_repo", "5. Bare owner/repo outside <code>/<pre>"),
    ]
    for key, title in sections:
        items = errors[key]
        status = "OK" if not items else f"{len(items)} ERROR(S)"
        print(f"\n[{status}] {title}")
        for msg in items:
            print(f"  - {msg}")

    total_ext_urls = sum(len(u) for u in external_hosts.values())
    total_ext_refs = sum(len(pgs) for u in external_hosts.values() for pgs in u.values())
    print(f"\n[INFO] 6. External links by host ({len(external_hosts)} host(s), {total_ext_urls} unique URL(s), {total_ext_refs} page ref(s); not fetched)")
    for host in sorted(external_hosts):
        url_map = external_hosts[host]
        refs = sum(len(pgs) for pgs in url_map.values())
        print(f"  {host} ({len(url_map)} URL(s), {refs} ref(s)):")
        for url in sorted(url_map):
            pgs = sorted(url_map[url])
            pg_str = ", ".join(pgs[:4]) + (f", +{len(pgs) - 4} more" if len(pgs) > 4 else "")
            print(f"    - {url}  [{pg_str}]")

    print(f"\nSummary: {total_errors} error(s) across {n_pages} HTML pages in {dt:.3f}s.")
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
